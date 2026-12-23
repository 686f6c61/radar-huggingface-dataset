# mradermacher/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B, publicado originalmente por meta-models. La ficha corresponde al repositorio de mradermacher, un cuantizador habitual de Hugging Face que convierte pesos en safetensors a GGUF para su uso en llama.cpp y entornos de inferencia local. El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y esta orientado a tareas conversacionales en ingles.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de casi 28.000 millones de parametros en hardware de consumo mediante cuantizaciones que van desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), con opciones intermedias como Q4_K_M (17,0 GB) o Q6_K (23,0 GB). Ademas, el repositorio incluye ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que indica soporte multimodal, probablemente vision, aunque la model card no lo detalla.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el repositorio acumula 8.394 descargas. No obstante, la informacion disponible sobre arquitectura, contexto, entrenamiento y benchmarks es muy limitada: la model card del cuantizador solo describe el proceso de cuantizacion y los ficheros generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: meta-models/Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. Los metadatos del Hub indican que el modelo original se distribuye con la libreria transformers y que el cuantizador ha generado pesos GGUF estaticos (quantize_version 2, output_tensor_quantised 1, convert_type hf). El numero de parametros (~27,85 B) sugiere un transformer denso de gran tamano, aunque no se confirma si emplea mezcla de expertos.

La presencia de ficheros mmproj (multi-modal supplement) apunta a que el modelo base incorpora capacidades multimodales, probablemente vision, pero no se especifica el componente visual ni el esquema de entrenamiento. Tampoco hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas. Toda esta informacion deberia consultarse en la model card del modelo base, no incluida en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (tag conversational).
- Capacidades multimodales inferidas por la presencia de ficheros mmproj, aunque no se detalla si se trata de vision, audio u otra modalidad.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con la Inference API de Hugging Face o servidores compatibles.
- Uso en llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- No se documentan capacidades especificas de tool calling, agentes, razonamiento multi-paso, matematicas o generacion de codigo.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (17,0 GB) y Q4_K_S (16,2 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090, manteniendo calidad razonable para tareas conversacionales en ingles.
- Asistentes conversacionales en ingles: el tag conversational y el soporte en llama.cpp lo hacen adecuado para chatbots locales con fines de prototipado o entornos con requisitos de privacidad.
- Despliegue en servidores sin GPU de gran memoria: la cuantizacion Q2_K (10,8 GB) o Q3_K_S (12,6 GB) permite ejecucion en CPU o GPUs de 12-16 GB, sacrificando calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de tipos (desde Q2_K hasta Q8_0) para medir el impacto de la cuantizacion en perplejidad y calidad, util en investigacion sobre compresion de modelos.
- Aplicaciones multimodales experimentales: los ficheros mmproj permiten probar la modalidad adicional del modelo base en llama.cpp, siempre que el usuario conozca el esquema de uso.
- Integracion en pipelines de Hugging Face: la compatibilidad con endpoints y transformers facilita el despliegue en la Inference API o en servidores compatibles con la libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni similares, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K: ~10,8 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - IQ4_XS: ~15,4 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_S: ~19,4 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - mmproj-Q8_0: ~2,2 GB adicionales
  - mmproj-f16: ~3,9 GB adicionales
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5; A100 40/80 GB o H100 para Q8_0 y f16; GPUs de 16 GB (RTX 4080, A4000) para Q4_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M o Q5_K_S; en GPUs de 16 GB con Q4_K_S o IQ4_XS; en GPUs de 12 GB solo con Q3_K_S o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuacion se indican alternativas de tamano comparable en formato GGUF, sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este) | ~27,85 B | No disponible | Apache 2.0 | GGUF |
| Alternativas de ~27-32 B en GGUF | No disponible | No disponible | Variable | GGUF |

No disponible comparativa detallada con modelos concretos por ausencia de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; al ser un modelo conversacional de gran tamano, es esperable en tareas factuales sin verificacion.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K_S; la model card advierte que Q3_K_M es de "lower quality".
- El repositorio ocupa 197,5 GB en total; descargar todas las cuantizaciones no es practico para la mayoria de usuarios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) por si impone condiciones adicionales.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.
- La model card es generica del cuantizador y no describe el comportamiento del modelo; para produccion debe consultarse la documentacion del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
