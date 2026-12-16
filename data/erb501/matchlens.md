# erb501/matchlens

## Resumen

MatchLens v2 es un modelo de ranking de curriculos frente a ofertas de empleo desarrollado por el usuario erb501. No es un modelo de lenguaje generativo, sino un pipeline de regresion Ridge (scikit-learn) que opera sobre caracteristicas extraidas con el codificador de frases congelado `sentence-transformers/all-MiniLM-L6-v2`. Su tarea es predecir una puntuacion de ajuste entre un curriculum y una oferta de trabajo, util para ordenar multiples candidatos para una misma vacante.

La version v2 elimina por completo la identidad del puesto (`job_position_name`) como variable predictiva: la v1 colapsaba a predicciones casi constantes (desviacion estandar de 0,018) cuando recibia categorias fuera de las 28 vistas en entrenamiento. La v2 usa solo tres caracteristicas relacionales entre el texto del curriculum y el de la oferta: similitud semantica global, similitud del bloque de educacion y cobertura semantica de habilidades. El modelo se entrena sobre el rango relativo del curriculum dentro de cada oferta y luego se calibra a la escala 0-1 mediante regresion isotonica.

Es relevante como ejemplo de sistema de matching ligero y auditable: sin LLM, sin GPU, con licencia MIT y con un analisis de ablacion documentado que descarta caracteristicas redundantes o infladas. Su rendimiento es modesto (Spearman intra-oferta de 0,368 en validacion cruzada bloqueada), practicamente identico al de una media simple de las tres caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion Ridge (scikit-learn) sobre caracteristicas de embeddings congelados de `all-MiniLM-L6-v2` |
| Parametros totales | No disponible (el artefacto es un modelo lineal; los pesos del codificador base no se reentrenan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el codificador base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (codigo y artefacto del repositorio; los datasets de origen mantienen sus propios terminos) |
| Formato de pesos | Artefacto scikit-learn (no se declara safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un regresor Ridge entrenado sobre tres caracteristicas calculadas con embeddings de `all-MiniLM-L6-v2` usado en modo congelado, sin fine-tuning. Las caracteristicas retenidas tras ablacion desde seis candidatas iniciales son: `semantic_similarity` (similitud coseno entre embedding del curriculum y embedding de la oferta), `education_similarity` (similitud coseno entre la educacion del candidato y los requisitos del puesto) y `skills_soft_coverage` (para cada habilidad requerida, similitud con la habilidad mas cercana del candidato, promediada). Se descartaron `skills_coverage`/`skills_jaccard` (casi siempre 0 por coincidencia exacta de cadenas), `candidate_experience_years` y `experience_gap` (correlacionadas a 0,95), `objective_responsibilities_similarity` (correlacionada a 0,72 con `semantic_similarity`) y los flags `has_*` del candidato.

El objetivo de entrenamiento no es el `matched_score` bruto, sino el rango relativo del curriculum entre los evaluados para la misma oferta. El autor justifica esta decision con una prueba explicita: entrenado sobre la puntuacion bruta, Ridge rindio peor que la media simple de las tres caracteristicas (Spearman 0,346 frente a 0,370); entrenado sobre rango, la diferencia dejo de ser significativa (0,366, p=0,12 en Wilcoxon emparejado). La salida de rango se recalibra despues a la escala 0-1 con regresion isotonica, preservando el orden (Spearman original/calibrado = 0,9966). El mejor hiperparametro fue `alpha = 100`. Los datos de entrenamiento provienen de tres datasets de Kaggle (Resume Data for Ranking, Resume Dataset y Job Description Dataset); la validacion externa uso `batuhanmtl/job_resume_fit` con 2.385 pares no vistos, que no forma parte del entrenamiento.

## Capacidades

- Prediccion de una puntuacion de ajuste curriculum-oferta en el rango 0-1 (calibrada por regresion isotonica).
- Ranking de multiples curriculos para una misma oferta, ordenando por la puntuacion predicha.
- Captura de sinonimos y variantes terminologicas mediante similitud semantica (por ejemplo "postgres" frente a "postgresql"), algo que la coincidencia exacta de cadenas no detecta.
- Cobertura semantica de habilidades: empareja habilidades requeridas con las mas cercanas del candidato aunque no coincidan literalmente.
- Independencia de la identidad del puesto: el modelo no usa `job_position_name` como variable predictiva, solo como metadato para logs y avisos de API.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multimodales.
- Solo ingles.

## Casos de uso

- Triaje de candidaturas en un ATS: dado un conjunto de curriculos y una oferta, el modelo produce una puntuacion 0-1 por candidato que permite preordenar la cola de revision humana antes de que un reclutador lea los CV completos. Es adecuado porque el coste computacional es minimo (embedding con un modelo pequeno y una regresion lineal).
- Busqueda interna de talento: al consultar una vacante interna, se puntuan los curriculos del banco de empleados y se devuelven los primeros N ordenados, usando la similitud semantica para captar perfiles con terminologia distinta a la de la oferta.
- Filtrado previo en portales de empleo: para descartar candidaturas con ajuste muy bajo antes de aplicar reglas de negocio adicionales (ubicacion, disponibilidad), el modelo actua como primera capa de scoring con latencia baja.
- Analisis de brechas de habilidades: la caracteristica `skills_soft_coverage` permite identificar que habilidades requeridas tienen baja cobertura en el candidato, util para generar informes de formacion o feedback automatizado.
- Experimentacion academica en matching de documentos: como linea base reproducible y auditable (Ridge con tres caracteristicas) frente a la que comparar enfoques mas complejos de ranking.
- Integracion en pipelines de scikit-learn: al ser un artefacto de scikit-learn, se puede serializar, versionar y desplegar con las herramientas habituales del ecosistema (MLflow, joblib) sin infraestructura de GPU.
- Monitorizacion de calidad de matching: el metadato `job_position_name` se conserva para registrar avisos cuando llegan categorias fuera de distribucion, lo que permite auditar el comportamiento en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (validacion externa sobre `batuhanmtl/job_resume_fit`, split `train`, 2.385 pares; los valores estan marcados como `verified: false`):

| Metrica | Valor |
|---|---:|
| Spearman vs `ai_match_score` (global) | 0,706 |
| Spearman vs `ai_match_score` (intra-categoria) | 0,550 |
| Spearman vs `skill_string_match_score` (global) | 0,569 |
| Spearman vs `skill_string_match_score` (intra-categoria) | 0,447 |
| Spearman vs `fuzzy_match_score` (global) | 0,682 |
| Spearman vs `fuzzy_match_score` (intra-categoria) | 0,532 |

Resultados internos (validacion cruzada bloqueada, 5 folds de curriculos x 5 folds de ofertas = 25 particiones; curriculos y ofertas nunca coinciden simultaneamente en entrenamiento y test):

| Metrica | Valor |
|---|---:|
| Mejor `alpha` de Ridge | 100 |
| Spearman intra-oferta (media en 25 particiones) | 0,367735 ± 0,091811 |
| Linea base: media simple de las 3 caracteristicas | 0,370 ± 0,093 |
| Varianza explicada solo por la oferta | 28,4% |

Ajuste de `alpha` registrado en MLflow (Spearman intra-oferta medio):

| `alpha` de Ridge | Spearman medio |
|---:|---:|
| 0,001 | 0,366240 |
| 0,01 | 0,366240 |
| 0,1 | 0,366259 |
| 1 | 0,366258 |
| 10 | 0,366697 |
| 100 | 0,367735 |

El autor indica que ninguno de los modelos probados (Ridge, Random Forest, Gradient Boosting) supera significativamente a una combinacion simple de las tres mejores caracteristicas en este dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un pipeline de scikit-learn con un codificador de frases pequeno (`all-MiniLM-L6-v2`), la huella es del orden de cientos de MB, ejecutable en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier tarjeta consumer (por ejemplo RTX 3060 o superior) basta.
- Cabe en GPU consumer: si, y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: serializacion de scikit-learn con joblib o pickle, servido mediante MLflow, FastAPI o un contenedor Python; el codificador base se carga con `sentence-transformers`. No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MatchLens v2 | Ridge sobre embeddings congelados | No disponible | No disponible | Spearman intra-oferta 0,368 (CV bloqueada) | MIT | Hugging Face |
| Media simple de las 3 caracteristicas | Linea base sin entrenamiento | No aplica | No disponible | Spearman intra-oferta 0,370 ± 0,093 | No aplica | Referencia interna del autor |
| `sentence-transformers/all-MiniLM-L6-v2` | Codificador de frases | No disponible | No disponible | No disponible como ranking de curriculos | Apache-2.0 (segun el modelo base) | Hugging Face |
| Random Forest / Gradient Boosting (probados por el autor) | Modelos de arboles sobre las mismas caracteristicas | No disponible | No disponible | No superan significativamente a la linea base | No aplica | Resultados internos |

No se dispone de comparativas publicadas frente a otros sistemas de matching de curriculos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: el Spearman intra-oferta en validacion cruzada bloqueada (0,368) es practicamente igual al de una media simple de las tres caracteristicas (0,370), por lo que el valor anadido del modelo entrenado frente a una heuristica es marginal.
- El 28,4% de la varianza se explica solo por la oferta, lo que indica que gran parte de la senal depende del puesto y no del candidato.
- Solo ingles: no se declara soporte para otros idiomas.
- Dependencia del codificador base: la calidad de las similitudes semanticas esta acotada por `all-MiniLM-L6-v2`, que no se reentrena.
- Riesgo de sesgo en datos de empleo: los datasets de origen (Kaggle) pueden contener sesgos de genero, edad, origen o tipo de puesto; el modelo no incorpora mecanismos de mitigacion declarados.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de puntuaciones erroneas en dominios fuera de distribucion: la v1 colapsaba con categorias no vistas y la v2 elimina la identidad del puesto, aunque no se documenta el comportamiento con ofertas muy alejadas del dominio de entrenamiento.
- Restricciones de licencia: la licencia MIT cubre el codigo y el artefacto del repositorio, pero los datasets de origen mantienen sus propios terminos, que deben revisarse antes de uso comercial.
- Metadatos de benchmarks sin verificar: los resultados del `model-index` estan marcados como `verified: false`.
- El modelo no es generativo: no produce explicaciones, justificaciones ni texto; solo una puntuacion numerica.
- Uso responsable: no debe emplearse como unico criterio de decision en contratacion sin revision humana, dado el bajo rendimiento y los sesgos potenciales.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/erb501/matchlens
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de validacion externa: https://huggingface.co/datasets/batuhanmtl/job_resume_fit
- Resume Data for Ranking (Kaggle): https://www.kaggle.com/datasets/thejohnwick001/resume-data-for-ranking
- Resume Dataset (Kaggle): https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset
- Job Description Dataset (Kaggle): https://www.kaggle.com/datasets/ravindrasinghrana/job-description-dataset
