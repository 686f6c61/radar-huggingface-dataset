# mradermacher/Llama-DrugDetector-8B-GGUF

## Resumen

Llama-DrugDetector-8B-GGUF es la distribucion en formato GGUF del modelo fabriceyhc/Llama-DrugDetector-8B, cuantizado por mradermacher. El modelo subyacente tiene 8.030.261.312 parametros (aproximadamente 8,03 mil millones) y esta orientado a la deteccion de sustancias o farmacos en texto, segun se desprende de su nombre. La informacion publicada no detalla tarea, arquitectura ni datos de entrenamiento.

La relevancia de esta version radica en que ofrece cuantizaciones estaticas en GGUF compatibles con llama.cpp, Ollama y motores de inferencia local, lo que permite ejecutar un modelo de 8B en hardware de consumo. El repositorio incluye 12 cuantizaciones distintas, desde Q2_K (3,3 GB) hasta f16 (16,2 GB), con Q4_K_S y Q4_K_M marcadas como recomendadas por el autor de la cuantizacion por ser rapidas.

Esta ficha se redacta con los datos disponibles en el Hub: metadatos de parametros, tamano del repo (71,8 GB, incluyendo todas las cuantizaciones), idioma declarado (ingles) y la lista de ficheros GGUF. No hay model card del modelo base, licencia declarada ni benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Llama de 8B segun el nombre; no confirmado en la informacion) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base fabriceyhc/Llama-DrugDetector-8B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). El nombre del modelo sugiere una adaptacion de la familia Llama a la deteccion de sustancias, pero esta afirmacion no puede confirmarse con los datos proporcionados.

Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas con el conversor a GGUF a partir de los pesos en formato transformers, con tensor quantisation marcado como habilitado y version de cuantizacion 2. No hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la consulta, segun indica la propia model card. El repo ocupa 71,8 GB en total por acumular todas las variantes.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Formato conversacional (tag `conversational` en el Hub).
- Uso con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue; el unico idioma declarado es ingles.

## Casos de uso

- Clasificacion de texto farmacologico o relacionado con sustancias: el modelo puede integrarse en pipelines de procesamiento de texto para etiquetar contenido en lengua inglesa, siempre que se valide su precision con evaluaciones propias, dado que no hay benchmarks publicados.
- Procesamiento por lotes en local: al disponer de cuantizaciones Q4_K_M de 5,0 GB, permite desplegar un detector de 8B en servidores sin GPU de datacenter, ejecutando lotes de documentos en CPU mediante llama.cpp.
- Prototipado de filtros de contenido: util para generar un primer prototipo de moderacion o cribado en aplicaciones de investigacion, sustituible por un modelo validado antes de produccion.
- Integracion en aplicaciones de escritorio con Ollama: la variante Q4_K_M o Q5_K_M permite incrustar el modelo en herramientas locales que procesen texto en ingles sin conexion.
- Evaluacion comparativa interna: el modelo puede actuar como linea base en experimentos de deteccion de sustancias frente a otros modelos de 8B, siempre que el equipo mida el rendimiento por su cuenta.
- Filtros de revision de ingesta en pipelines de datos: como paso previo a curaduria, marcar documentos potencialmente sensibles en ingles antes de enviarlos a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto): Q2_K 3,3 GB; Q3_K_S 3,8 GB; Q3_K_M 4,1 GB; Q3_K_L 4,4 GB; IQ4_XS 4,6 GB; Q4_K_S 4,8 GB; Q4_K_M 5,0 GB; Q5_K_S 5,7 GB; Q5_K_M 5,8 GB; Q6_K 6,7 GB; Q8_0 8,6 GB; f16 16,2 GB.
- Cabe en GPU de consumo con cuantizaciones Q4_K_S o Q4_K_M (5 GB) en tarjetas con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o RTX 4070. Las variantes Q6_K y Q8_0 caben en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070 Super). La variante f16 cabe en tarjetas de 24 GB (RTX 3090, RTX 4090).
- Para CPU: las cuantizaciones Q2_K a Q4_K_M son viables en memoria RAM con 8-16 GB, con velocidad dependiente del numero de nucleos.
- Opciones de despliegue: llama.cpp y Ollama (por el formato GGUF); el tag `endpoints_compatible` indica compatibilidad con el formato de endpoints de transformers. No se confirma soporte en vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Llama-DrugDetector-8B-GGUF (este) | 8,03B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de 3,3 a 16,2 GB |
| fabriceyhc/Llama-DrugDetector-8B | 8,03B (base) | no disponible | no disponible | transformers | Modelo original del que derivan las cuantizaciones |
| Otros modelos de deteccion de farmacos de ~8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparacion en la informacion proporcionada |

No se han encontrado en la informacion proporcionada modelos comparables con datos verificables (parametros, contexto, rendimiento y licencia) de la misma tarea.

## Limitaciones y advertencias

- No hay licencia declarada: el uso comercial queda en zona de incertidumbre hasta consultar con el autor del modelo base.
- No se detalla la tarea ni el dominio exacto; el nombre sugiere deteccion de sustancias o farmacos, pero no hay documentacion tecnica que lo confirme.
- Solo se declara soporte de ingles; cualquier uso en castellano u otros idiomas no esta respaldado.
- No se han publicado benchmarks: no hay evidencia cuantitativa de precision, sensibilidad o falsos positivos.
- Riesgo de alucinacion no evaluado; en una tarea sensible como la deteccion de farmacos, la ausencia de metricas de evaluacion obliga a validar manualmente en un conjunto propio.
- Las cuantizaciones Q2_K y Q3_K_M son de baja calidad (el autor de la cuantizacion marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la consulta, por lo que no se puede aprovechar la mejora tipica de calidad de este tipo de cuantizacion.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-DrugDetector-8B-GGUF
- Modelo base: https://huggingface.co/fabriceyhc/Llama-DrugDetector-8B
- Pagina de descarga con resumen de cuantizaciones: https://hf.tst.eu/model#Llama-DrugDetector-8B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
