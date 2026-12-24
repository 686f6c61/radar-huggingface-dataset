# erb501/matchlens

## Resumen

MatchLens v2 es un modelo de ranking de curriculos frente a ofertas de empleo publicado por el usuario erb501 en Hugging Face. No es una red neuronal generativa: es un pipeline de scikit-learn que combina un codificador de frases congelado (sentence-transformers/all-MiniLM-L6-v2) con una regresion Ridge entrenada sobre rangos relativos y calibrada con regresion isotonica a la escala 0-1. La tarea es puntuar y ordenar varios curriculos para una misma oferta.

El modelo resuelve un problema concreto de los sistemas de seleccion: puntuar la adecuacion de un candidato sin depender del titulo del puesto. La version 1 usaba el nombre del puesto como caracteristica one-hot y colapsaba a predicciones casi constantes (desviacion tipica 0,018) ante categorias no vistas durante el entrenamiento; la version 2 elimina esa dependencia y calcula solo caracteristicas relacionales entre el texto del curriculo y el de la oferta.

Su relevancia es acotada pero clara: con solo tres caracteristicas semantica, de educacion y de cobertura blanda de habilidades, consigue un Spearman dentro de puesto de 0,368 +/- 0,092 en validacion cruzada bloqueada, practicamente identico al de la media simple de las tres caracteristicas (0,370 +/- 0,093). La contribucion principal no es tanto el rendimiento como la eliminacion de fuga de informacion por identidad del puesto y la reproducibilidad del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion Ridge (scikit-learn) sobre 3 caracteristicas de similitud coseno derivadas de un codificador de frases congelado (all-MiniLM-L6-v2) |
| Parametros totales | No disponible para el estimador Ridge; el codificador base all-MiniLM-L6-v2 tiene aproximadamente 22,7 millones de parametros (dato no declarado en la model card) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible. Limitada por la ventana del codificador all-MiniLM-L6-v2, no declarada en la ficha |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (para el codigo y el artefacto del repositorio) |
| Formato de pesos | Artefacto de scikit-learn (libreria declarada: scikit-learn); no se indica formato safetensors ni GGUF. Tamano del repositorio: 0,0 GB |

## Arquitectura y entrenamiento

El modelo no entrena el codificador: all-MiniLM-L6-v2 se usa congelado para extraer embeddings, y sobre ellos se calculan tres caracteristicas. La primera es semantic_similarity, la similitud coseno entre el embedding del texto del curriculo y el de la oferta. La segunda es education_similarity, la similitud coseno entre la formacion del candidato y los requisitos del puesto. La tercera es skills_soft_coverage, que para cada habilidad requerida toma la similitud con la habilidad mas cercana del candidato y promedia. Se partio de seis caracteristicas candidatas y se descartaron skills_coverage y skills_jaccard (casi siempre 0 por coincidencia exacta de cadenas), candidate_experience_years y experience_gap (correlacion de 0,95 y sin senal tras eliminar redundancia), objective_responsibilities_similarity (correlacion de 0,72 con semantic_similarity) y las banderas has_* del lado del candidato. El hiperparametro alpha seleccionado es 100.

El objetivo de entrenamiento es el rango relativo del curriculo entre los evaluados para el mismo puesto, no la puntuacion matched_score en bruto. La justificacion esta documentada: entrenado sobre la puntuacion bruta, Ridge rendia peor que la media simple de las tres caracteristicas (Spearman 0,346 frente a 0,370); entrenado sobre el rango, la diferencia dejo de ser significativa (0,366, p = 0,12 en una prueba de Wilcoxon emparejada). Despues se recalibra la salida con regresion isotonica a la escala 0-1, preservando el orden (Spearman entre la prediccion original y la calibrada de 0,9966). El nombre del puesto se conserva como metadato para registros y avisos de API, pero nunca contribuye a la puntuacion.

Los datos de origen son tres conjuntos de Kaggle: Resume Data for Ranking, Resume Dataset y Job Description Dataset. La validacion externa se realizo con batuhanmtl/job_resume_fit, con 2.385 pares curriculo-oferta no vistos, que no se utilizo para entrenar. La validacion interna emplea validacion cruzada bloqueada con 5 particiones de curriculos x 5 de ofertas (25 divisiones), sin que un curriculo u oferta aparezca simultaneamente en entrenamiento y prueba. No se documenta RLHF, DPO ni ajuste del codificador.

## Capacidades

- Puntuacion de adecuacion curriculo-oferta en una escala 0-1 calibrada con regresion isotonica.
- Ordenacion (ranking) de varios curriculos para una misma oferta, que es el uso previsto por el pipeline text-ranking.
- Comparacion semantica de textos que captura sinonimos (por ejemplo, postgres y postgresql) al usar embeddings en lugar de conteo exacto de palabras, a diferencia de la version 1 basada en TF-IDF.
- Comparacion de formacion academica frente a requisitos del puesto.
- Cobertura blanda de habilidades: tolera variaciones de redaccion en la lista de habilidades requeridas y en las del candidato.
- Capacidad multilingue: no. El modelo esta declarado solo para ingles.
- Tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto libre, matematica, vision o audio: no soportados. No es un modelo generativo.
- Aviso de API sobre nombres de puesto desconocidos: la version 2 conserva job_position_name como metadato para registros y avisos, sin efecto en la puntuacion.

## Casos de uso

- Triaje de candidaturas en un ATS: ordenar automaticamente los curriculos recibidos para una oferta usando la puntuacion 0-1 calibrada y la caracteristica skills_soft_coverage, de modo que los reclutadores revisen primero los candidatos con mayor cobertura semantica de habilidades requeridas.
- Busqueda inversa de ofertas para un candidato: con la misma funcion de puntuacion, calcular la adecuacion de un curriculo frente a varias ofertas del catalogo y presentar las mas compatibles. Es adecuado porque las caracteristicas miden relacion entre textos, sin depender de identidad del puesto.
- Validacion de conjuntos de datos de empleo: usar el modelo como referencia para comparar puntuaciones heuristicas de terceros (coincidencia fuzzy, coincidencia de cadenas de habilidades) en un conjunto no visto, tal como se hizo con batuhanmtl/job_resume_fit.
- Filtrado previo en pipelines de analitica laboral: descartar pares curriculo-oferta con baja similitud semantica antes de aplicar modelos mas costosos, aprovechando que la inferencia se reduce a embeddings de un modelo de 22,7 millones de parametros y una regresion lineal.
- Recomendacion de itinerarios formativos: comparar la formacion del candidato con los requisitos agregados de un conjunto de ofertas mediante education_similarity para identificar brechas formativas por area.
- Auditoria de sesgo por nombre de puesto: verificar que un sistema de puntuacion no asigne puntuaciones por etiqueta de puesto. La version 2 sirve como linea base trazable (version v2, fecha 2026-10-02, ejecucion MLflow ridge_v2_rank_tuned) frente a la version 1, que colapsaba fuera de sus 28 categorias de entrenamiento.
- Prototipado rapido en Python: al cargarse con scikit-learn y sentence-transformers, se integra en cuadernos y servicios sin requisitos de GPU, adecuado para experimentos academicos o demos internas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados). La tarea es text-ranking (resume-job ranking) sobre el conjunto batuhanmtl/job_resume_fit, split train, con 2.385 pares no vistos:

| Metrica | Valor | Verificado |
|---|---|---|
| Spearman frente a ai_match_score (global) | 0,706 | No |
| Spearman frente a ai_match_score (dentro de categoria) | 0,550 | No |
| Spearman frente a skill_string_match_score (global) | 0,569 | No |
| Spearman frente a skill_string_match_score (dentro de categoria) | 0,447 | No |
| Spearman frente a fuzzy_match_score (global) | 0,682 | No |
| Spearman frente a fuzzy_match_score (dentro de categoria) | 0,532 | No |

Rendimiento interno (ejecucion MLflow d062f6d762ca486685fa3dbf984c4eac, validacion cruzada bloqueada de 5 particiones de curriculos x 5 de ofertas = 25 divisiones):

| Metric | Valor |
|---|---|
| Mejor alpha de Ridge | 100 |
| Spearman dentro de puesto (media de 25 divisiones) | 0,367735 +/- 0,091811 |
| Linea base: media simple de las 3 caracteristicas | 0,370 +/- 0,093 |
| Linea base: varianza explicada solo por el puesto | 28,4% |

Ajuste de alpha con Spearman medio dentro de puesto:

| alpha de Ridge | Spearman medio |
|---:|---:|
| 0,001 | 0,366240 |
| 0,01 | 0,366240 |
| 0,1 | 0,366259 |
| 1 | 0,366258 |
| 10 | 0,366697 |
| 100 | 0,367735 |

Ninguno de los modelos probados (Ridge, Random Forest, Gradient Boosting) supera de forma significativa a la combinacion simple de las tres mejores caracteristicas sobre este conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU. El estimador Ridge y el calculo de caracteristicas se ejecutan en CPU. La extracion de embeddings con all-MiniLM-L6-v2 puede hacerse en GPU de forma opcional, con menos de 2 GB de VRAM en cualquier configuracion razonable.
- GPU recomendadas: no son necesarias. Cualquier GPU consumer (por ejemplo, RTX 3060 o RTX 4090) acelera la extraccion de embeddings; tambien funciona integramente en CPU.
- Cabe en GPU consumer: si, pero no la requiere.
- Opciones de despliegue: carga directa desde Python con scikit-learn y sentence-transformers, segun la libreria declarada. No se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, que no encajan con la naturaleza de un estimador Tabular/lineal sobre embeddings.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la informacion disponible. Como referencia de la misma categoria evaluativa, la propia model card documenta frente a lineas base propias (ver seccion de benchmarks) y frente a la version 1 del propio modelo, que obtiene una desviacion tipica de prediccion de 0,018 ante puestos fuera de sus 28 categorias de entrenamiento. No se dispone de datos de alternativas publicas comparables de ranking curriculo-oferta.

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatchLens v2 | No disponible (Ridge + codificador de ~22,7 M) | No disponible | Spearman 0,368 interno; 0,447-0,706 externo | MIT | Hugging Face |
| MatchLens v1 | No disponible | No disponible | Colapso fuera de sus 28 categorias (DT 0,018) | No disponible | No disponible |
| Alternativas publicas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento modesto: el Spearman dentro de puesto (0,368) no supera la media simple de las tres caracteristicas (0,370). El valor anadido es la reproducibilidad y la ausencia de fuga de informacion por puesto, no la precision.
- Muestras pequenas y ruido alto: la desviacion tipica de 0,092 entre las 25 divisiones indica gran variabilidad segun que curriculos y ofertas caigan en cada particion. No se garantiza generalizacion fuera de dominios parecidos a los datos de origen.
- Solo ingles: la model card declara unicamente en como idioma; las puntuaciones en castellano u otros idiomas no estan validadas.
- Riesgo de alucinacion de adecuacion: al ser una puntuacion de similitud semantica, puede dar puntuaciones altas a curriculos redactados con vocabulario parecido pero con experiencia insuficiente; las caracteristicas de experiencia se descartaron por redundancia, de modo que el modelo no mide anos de experiencia.
- Limitaciones de contexto: no se declara la longitud maxima de texto admitida; textos truncados o no representados por all-MiniLM-L6-v2 degradan las similitudes.
- Cobertura de habilidades sensible a la redaccion: skills_soft_coverage depende de que las habilidades requeridas esten extraidas como cadenas separadas; habilidades implicitas en la descripcion del puesto no se capturan.
- Sesgo: no se documentan mediciones de sesgo por genero, edad, origen o nombre, y las banderas del candidato se excluyeron por diseno, no porque no tuvieran senal (has_extra_curricular mostraba un efecto consistente, aunque no relacionado con la adecuacion al puesto).
- Restricciones de licencia: la licencia MIT cubre el codigo y el artefacto del repositorio; los conjuntos de origen en Kaggle siguen sujetos a sus propios terminos, que no se detallan en la ficha y deben revisarse antes de uso comercial de los datos.
- Advertencias de produccion: el modelo no es una decision automatizada de contratacion. Las etiquetas de referencia (ai_match_score, skill_string_match_score, fuzzy_match_score) proceden de heuristicas y de datos sinteticos o anotados, por lo que el Spearman mide acuerdo con esas referencias y no con juicio humano directo. El repositorio declara tamano 0,0 GB, sin descargas ni likes, lo que indica ausencia de uso comunitario y de validacion independiente.
- Reproduccion: el objetivo de entrenamiento esta documentado (rango relativo seguido de calibracion isotonica), pero la model card no incluye semilla ni lista exacta de dependencias, por lo que la reproducibilidad completa no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/erb501/matchlens
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Conjunto de validacion externa: https://huggingface.co/datasets/batuhanmtl/job_resume_fit
- Kaggle, Resume Data for Ranking: https://www.kaggle.com/datasets/thejohnwick001/resume-data-for-ranking
- Kaggle, Resume Dataset: https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset
- Kaggle, Job Description Dataset: https://www.kaggle.com/datasets/ravindrasinghrana/job-description-dataset
