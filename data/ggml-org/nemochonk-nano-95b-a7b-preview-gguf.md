# ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la version cuantizada en formato GGUF del modelo multimodal NemoChonk-Nano-95B-A7B-Preview, desarrollado por Mistral AI y distribuida por el equipo de ggml-org. Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y 6,7 mil millones de parametros activos, disenado para tareas de generacion de texto e imagen a texto (pipeline image-text-to-text).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 95B parametros en hardware de consumo mediante cuantizacion agresiva (MXFP4 y Q2_K), manteniendo los expertos enrutados en precision reducida mientras el resto de tensores cuantizables permanecen en Q8_0. Ademas, incluye un sidecar MTP en MXFP4 para decodificacion especulativa y un mmproj en Q8_0 para el codificador de vision.

El repositorio acumula 465.038 descargas y 23 likes, y su licencia es la mistral-5-ecosystem-open-weight-license, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 1 capa MTP; 512 expertos enrutados + 1 compartido por capa |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B (aprox.) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, Q2_K (con expertos down en Q2_K y up en MXFP4), Q8_0 para tensores pequenos no expertos; mmproj en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 512 expertos enrutados y un experto compartido por capa, lo que permite activar solo 6,7B de los 95,2B parametros totales por token. Incorpora una capa MTP (multi-token prediction) que se distribuye como sidecar independiente en MXFP4 para habilitar decodificacion especulativa, una tecnica que acelera la generacion al predecir varios tokens por paso.

La cuantizacion de ggml-org mantiene los expertos enrutados en MXFP4 y usa Q8_0 para el resto de tensores cuantizables, mientras que la variante Q2_K aplica Q2_K solo a los expertos down enrutados y conserva los up en MXFP4. El codificador de vision se distribuye como mmproj en Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Comprension de imagen a texto (pipeline image-text-to-text) mediante el codificador de vision incluido.
- Decodificacion especulativa mediante la capa MTP en MXFP4.
- Soporte de conversacion (tag conversational y endpoints_compatible).
- Capacidades multilingues: no disponibles en los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local: el modelo puede procesar imagenes y texto en un unico flujo conversacional gracias al mmproj Q8_0, lo que permite desplegar un asistente visual sin depender de APIs externas.
- Generacion de codigo asistida por imagen: a partir de capturas de interfaces o diagramas, el modelo puede generar codigo o explicaciones tecnicas, aprovechando la ventana de contexto del modelo base (longitud no disponible).
- Analisis de documentacion tecnica escaneada: al combinar vision y generacion de texto, resulta adecuado para extraer y resumir contenido de capturas, graficos o esquemas en entornos con requisitos de privacidad.
- Prototipado de agentes con decodificacion especulativa: la capa MTP incluida permite reducir la latencia en bucles de generacion largos, util en pipelines de agentes que requieren multiples llamadas al modelo.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion MXFP4 y Q2_K permite ejecutar un modelo de 95B en hardware limitado, adecuado para equipos de investigacion sin acceso a clusters.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece variantes MXFP4 y Q2_K con configuraciones distintas de expertos, lo que facilita estudiar el impacto de la cuantizacion en calidad y rendimiento.
- Integracion en pipelines de CI/CD para revision de capturas: el modelo puede analizar imagenes de fallos o resultados de tests y generar descripciones o sugerencias, integrándose mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 95,2B parametros y el repositorio ocupa 402,0 GB, por lo que la variante MXFP4 requiere aproximadamente 50-60 GB de VRAM y la Q2_K alrededor de 25-30 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: la variante Q2_K podria caber en GPUs de 24-32 GB (por ejemplo, RTX 4090 o RTX 5090) segun la estimacion anterior, aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp (requiere los PRs #35028 y #35052), llama serve con `-hf ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF:MXFP4`, y la app Llama (https://llama.app). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a la variante cuantizada del mismo modelo base:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (MXFP4) | 95,2B | 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (Q2_K) | 95,2B | 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors |

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse en LICENSE.md antes de cualquier uso comercial.
- La variante Q2_K no utiliza imatrix, lo que puede degradar la calidad respecto a cuantizaciones con calibracion.
- Requiere versiones especificas de llama.cpp (PRs #35028 y #35052), lo que limita la compatibilidad con versiones anteriores.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estos aspectos deben validarse empiricamente antes de produccion.
- El tamano del repositorio (402,0 GB) implica requisitos de almacenamiento considerables.
- El modelo se distribuye como preview, por lo que su comportamiento puede cambiar en versiones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- App Llama: https://llama.app
- PR llama.cpp #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- PR llama.cpp #35052: https://github.com/ggml-org/llama.cpp/pull/35052
- Repositorio de conversion: https://github.com/ggml-org/convert
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
