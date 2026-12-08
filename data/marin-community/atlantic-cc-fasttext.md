# marin-community/atlantic-cc-fasttext

## Resumen

Atlantic-CC fastText es un clasificador binario basado en fastText que estima P(useful), la probabilidad de que una pagina web contenga contenido que merezca conservarse en un pipeline de curacion de datos de preentrenamiento. Lo desarrolla la comunidad marin-community en el contexto del proyecto Atlantic-CC, un procesamiento basado en modelos de 17,1 billones (T) de tokens sobre Common Crawl. No es un modelo generativo: es la primera etapa de alta cobertura (high-recall) de una cascada de clasificadores que filtra HTML antes de pasarlo a etapas neuronales mas costosas.

Su relevancia actual radica en que la calidad del corpus de preentrenamiento condiciona el rendimiento de los LLM, y Atlantic-CC propone sustituir heuristicas de filtrado por clasificadores entrenados con etiquetas derivadas de un pipeline de extraccion basado en LLM. Este fastText actua como prefiltro barato: las paginas con P(useful) >= 0,0048 pasan a un transformer agrupado (pooled transformer); el resto se descarta. En la ejecucion completa v1.0 paso el 56,5 % de las paginas HTML.

El modelo es un artefacto de investigacion pequeno (repo de 0,9 GB, 60 descargas, 1 like en el momento de la consulta) y esta pensado para ser consumido programaticamente dentro de la cascada, no como servicio de clasificacion general. Su licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con representacion de palabras; bolsa de n-gramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de texto completo, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (formato nativo fastText, `model.bin`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no evaluado por idioma; vocabulario derivado de texto de Common Crawl) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `model.bin` (fastText nativo, libreria `fasttext`; probado con `fasttext-wheel` 0.9.2 en Linux x86_64) |

## Arquitectura y entrenamiento

Se trata de un clasificador fastText: un modelo lineal sobre representacion de palabras y n-gramas de caracteres, entrenado para predecir la etiqueta `__label__useful`. El vocabulario de `model.bin` contiene unicamente las palabras que aparecen al menos 500 veces en el texto de entrenamiento de Common Crawl, lo que reduce el tamano del modelo a costa de descartar terminos raros.

El entrenamiento uso 5,6 millones de paginas procedentes de 640 WARCs de Common Crawl, etiquetadas segun si un pipeline de extraccion basado en LLM conservaba la pagina. Es decir, el modelo destila el criterio de "utilidad" de una etapa LLM previa, no una definicion humana directa. La evaluacion se hizo sobre 6.477 paginas de 89 WARCs reservados, con un mejor F1 de 0,8196. El umbral operativo de la cascada (P(useful) >= 0,0048) es mucho mas bajo que el que maximiza F1, porque el objetivo es mantener casi todas las paginas utiles para las etapas neuronales posteriores. El codigo de inferencia reproduce bit a bit la columna `fasttext_score` de los 83.262 documentos publicados.

## Capacidades

- Clasificacion binaria de texto web: devuelve P(useful) para una pagina, indicando si su contenido merece conservarse.
- Filtrado de alta cobertura dentro de una cascada: umbral muy bajo para minimizar falsos negativos antes de etapas mas caras.
- Inferencia rapida y barata: al ser fastText, el coste por pagina es muy inferior al de un transformer.
- Normalizacion de entrada documentada: se espera texto principal de resiliparse-rs, con espacios colapsados, en minusculas y sin salto de linea final.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No es multilingue en sentido evaluado: no se han publicado resultados por idioma.
- No es un filtro de toxicidad, seguridad, datos personales, valor educativo ni licencias.

## Casos de uso

- Curacion de corpus de preentrenamiento: se aplica sobre el texto principal de cada pagina HTML de Common Crawl para descartar paginas vacias, de navegacion o de baja calidad antes de pasarlas a etapas neuronales, reduciendo el coste computacional de la cascada.
- Prefiltrado en pipelines de datos propios: cualquier organizacion que rastree web y quiera eliminar paginas de baja calidad puede usar este clasificador como primera etapa barata antes de un filtro LLM mas caro.
- Reproduccion de Atlantic-CC: permite recomputar la columna `fasttext_score` de los documentos publicados y verificar la coherencia del pipeline.
- Investigacion sobre filtrado de datos: sirve como linea base (baseline) para comparar clasificadores de calidad de contenido web frente a enfoques neuronales.
- Deteccion de paginas de relleno o plantilla: gracias a la normalizacion de texto, identifica paginas tipo "Home | About | Log in" con puntuaciones bajas.
- Etiquetado masivo offline: al ser un modelo pequeno y rapido, puede procesar grandes volumenes de texto en CPU sin GPU, integrable en jobs batch de Spark o similares.
- Auditoria de datasets: permite estimar la proporcion de contenido util en un crawl antes de decidir si merece la pena procesarlo con modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mejor F1 (evaluacion) | 0,8196 |
| Conjunto de evaluacion | 6.477 paginas de 89 WARCs reservados |
| Umbral operativo de la cascada | P(useful) >= 0,0048 (comparado en float32) |
| Tasa de paso en la ejecucion v1.0 | 56,5 % de las paginas HTML |
| Reproducibilidad | bit a bit con `fasttext-wheel` 0.9.2 en Linux x86_64 |

No se han publicado resultados de benchmarks comparativos con otros clasificadores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; fastText ejecuta en CPU. El repo ocupa 0,9 GB, y el modelo cargado en memoria es del orden de cientos de MB (no se detalla el tamano exacto de `model.bin`).
- GPU recomendadas: ninguna necesaria. Puede ejecutarse en cualquier CPU x86_64.
- Cabe en GPU consumer: si, aunque no es necesario; el cuello de botella es la CPU y el ancho de banda de lectura de texto.
- Opciones de despliegue: libreria `fasttext` (Python, via `fasttext-wheel`), integracion en jobs batch propios. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza de fastText se espera un coste por pagina muy bajo en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, este modelo se situa en la categoria de clasificadores ligeros de calidad de texto web (frente a filtros heuristicos como reglas de longitud o densidad de enlaces, o frente a clasificadores neuronales como el pooled transformer de la propia cascada), pero no se aportan numeros para una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlantic-CC fastText | no disponible | no aplica | OpenMDW-1.1 | Hugging Face |
| Atlantic-CC pooled transformer | no disponible | no disponible | no disponible | Hugging Face (marin-community) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Hereda la nocion de "util" de un unico pipeline LLM; no se evaluo por idioma ni por dominio, por lo que su comportamiento fuera de la distribucion de Common Crawl puede degradarse.
- No es un filtro de toxicidad, seguridad, datos personales, valor educativo ni licencias; no debe usarse para esos fines.
- El vocabulario solo incluye palabras vistas al menos 500 veces en el texto de entrenamiento, lo que puede penalizar textos con terminologia tecnica o poco frecuente.
- La API `model.predict()` anade un salto de linea (token de fin de frase) y desplaza las puntuaciones; hay que usar la ruta de inferencia documentada (`model.f.predict` con texto normalizado) para reproducir los resultados.
- El umbral operativo (0,0048) esta calibrado para alta cobertura dentro de la cascada, no para precision; usarlo aisladamente producira muchos falsos positivos.
- Es un artefacto de investigacion: el autor advierte que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro para produccion.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el autor remite a `LICENSE` y `THIRD_PARTY_NOTICES.md`.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y negativos) en paginas atipicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marin-community/atlantic-cc-fasttext
- Paper (arXiv): https://arxiv.org/abs/2612.02061
- Repositorio del proyecto: https://github.com/marin-community/atlantic-cc
- Documentacion de clasificadores: https://github.com/marin-community/atlantic-cc/blob/main/docs/classifiers.md
- Transformer agrupado de la cascada: https://huggingface.co/marin-community/atlantic-cc-pooled-transformer
- fastText: https://fasttext.cc
- Comunidad (Discord): https://discord.gg/fFmDdZsQzV
