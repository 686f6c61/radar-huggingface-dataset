# litert-community/gemma-4-26B-A4B-it-litert-lm

## Resumen

`litert-community/gemma-4-26B-A4B-it-litert-lm` es la distribucion en formato LiteRT-LM del modelo Gemma 4 26B A4B instruct de Google, una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token. El repositorio lo mantiene la comunidad `litert-community` y esta pensado para ejecutar el modelo en local sobre escritorio y web, sin conexion a internet, mediante el runtime LiteRT-LM de Google.

El paquete ofrece dos artefactos: un modelo unificado de 16,9 GB para escritorio con aceleracion NVIDIA TensorRT-RTX y Apple Metal, y un modelo especifico de GPU de 16,7 GB orientado a WebGPU, Metal y contextos de hasta 256K tokens. Ambos son modelos cuantizados con QAT (quantization-aware training) en pesos int4 por bloques con activaciones en coma flotante, e incorporan decodificacion especulativa por Multi-Token Prediction (MTP) y soporte de vision.

Su relevancia actual radica en que traslada un modelo MoE de gama media-alta a hardware de consumo y a navegador con un stack de inferencia mantenido por Google (XNNPack para CPU, ML Drift para GPU, TensorRT-RTX para NVIDIA), lo que facilita despliegues privados en escritorio frente a alternativas basadas en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | 4B (A4B, segun el identificador del modelo) |
| Longitud de contexto | Hasta 256K tokens en la variante GPU-specific; no disponible para la variante unificada |
| Tipos de cuantizacion | QAT con pesos int4 por bloques y activaciones float; KV cache INT8 opcional en la variante GPU-specific |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: `gemma-4-26B-A4B-it.litertlm` (16,9 GB) y `gemma-4-26B-A4B-it-gpu.litertlm` (16,7 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 de Google construido con la misma investigacion y tecnologia que los modelos Gemini. La nomenclatura A4B indica una arquitectura MoE con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La distribucion LiteRT-LM aplica cuantizacion QAT con pesos int4 por bloques y activaciones en coma flotante, lo que permite cargar el modelo en aproximadamente 17 GB de memoria. Sobre esa base, el runtime anade decodificacion especulativa por Multi-Token Prediction (MTP), con modos `adaptive` (especula solo cuando resulta mas rapido que la decodificacion normal) y `on` (especula en cada paso). La variante GPU-specific emplea pesos mapeados directamente en memoria sin cache en disco para los componentes de texto y MTP, y admite una KV cache en INT8 opcional. El stack de ejecucion combina XNNPack para CPU, ML Drift para GPU, TensorRT-RTX para GPU NVIDIA y WebGPU para navegador.

## Capacidades

- Generacion de texto en modo instruct (`-it`).
- Vision: procesamiento de imagenes, con backend de vision configurable (`--vision-backend=gpu`).
- Decodificacion especulativa MTP para acelerar la generacion.
- Soporte de function calling y plantillas de prompt gestionadas por LiteRT-LM.
- Contexto largo de hasta 256K tokens en la variante GPU-specific.
- Ejecucion 100% local y sin conexion, con privacidad de datos por diseno.
- Ejecucion multiplataforma: Linux, Windows, macOS y navegador web.
- No se mencionan capacidades de audio, modo thinking explicito ni otros idiomas distintos de los del modelo base; no disponibles.

## Casos de uso

- Asistente de escritorio privado: ejecutar el modelo con LiteRT-LM en un portatil o sobremesa con GPU NVIDIA RTX 30 o superior (16 GB de VRAM minimo) o Apple Silicon, de modo que las consultas y los documentos del usuario no salgan del equipo.
- Analisis de documentos e imagenes en local: la capacidad de vision combinada con un contexto de hasta 256K tokens permite procesar informes extensos con figuras, capturas o diagramas en una sola pasada.
- Generacion de codigo asistida en el IDE: el soporte de function calling y plantillas de prompt de LiteRT-LM facilita integrar el modelo en extensiones de editor que invocan herramientas locales.
- Aplicaciones web con IA en el cliente: la variante GPU-specific sobre WebGPU permite ofrecer generacion de texto y vision directamente en el navegador, sin backend, reduciendo costes de infraestructura y latencia de red.
- Procesamiento por lotes en estaciones de trabajo: con pesos int4 y MTP adaptativo, el modelo cabe en 17 GB y puede ejecutar tareas de resumen, extraccion y clasificacion sobre volumenes medios de documentos en equipos de gama alta.
- Prototipado de agentes multi-paso: el contexto largo y el function calling permiten construir flujos de agente que consultan herramientas locales y mantienen estado durante muchas interacciones.
- Demostraciones y formacion: al ser un unico fichero ejecutable con el CLI de LiteRT-LM, sirve para talleres y pruebas de concepto sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para los pesos en int4 (16,9 GB el fichero unificado, 16,7 GB el GPU-specific), mas la memoria de la KV cache, que crece con la longitud de contexto y puede reducirse con la KV cache INT8 opcional.
- GPU NVIDIA: RTX 30 series o superior con un minimo de 16 GB de VRAM para TensorRT-RTX, en Linux x86_64 y Windows 11 (x64 y ARM64).
- Apple Silicon: aceleracion via Apple Metal con ML Drift, tanto en la variante unificada como en la GPU-specific.
- GPU de otros fabricantes: la variante GPU-specific soporta WebGPU sobre Direct3D 12 en Windows y Vulkan en Linux.
- Navegador: la variante GPU-specific puede ejecutarse en Web mediante WebGPU.
- CPU: XNNPack como backend de aceleracion, aunque el modelo de 17 GB no es adecuado para CPU en produccion.
- Despliegue: CLI de LiteRT-LM (`litert-lm run`), con `litert-lm-nightly` y `ai-edge-litert-sdk-nvidia-nightly` (Python 3.11 o superior) para TensorRT-RTX, Metal y MTP; soporte estable previsto en LiteRT-LM v0.21.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el modo `adaptive` especula cuando resulta medido mas rapido que la decodificacion normal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-litert-lm | 26B totales, 4B activos (MoE) | Hasta 256K (variante GPU) | `.litertlm`, LiteRT-LM en escritorio y web | Apache 2.0 | Cuantizacion QAT int4, vision y MTP |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos (MoE) | No disponible | Pesos del modelo base en Hugging Face | Apache 2.0 | Modelo original sin cuantizar ni empaquetar para LiteRT-LM |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo de lenguaje, cabe esperar sesgos heredados de los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; debe validarse en aplicaciones sensibles.
- Idiomas: la lista de idiomas soportados no esta disponible en la ficha del repositorio.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar los terminos del modelo base `google/gemma-4-26B-A4B-it`.
- Estado del soporte: la variante unificada con TensorRT-RTX, Metal y MTP requiere el build nightly de LiteRT-LM y Python 3.11 o superior; el soporte estable llega en v0.21.0, por lo que en produccion hay que fijar versiones con cuidado.
- Requisitos de memoria: cerca de 17 GB de pesos mas KV cache; en contextos de 256K la memoria adicional puede ser considerable y no se especifica su magnitud.
- Dependencia de hardware: el rendimiento depende del backend elegido (TensorRT-RTX, Metal, WebGPU, XNNPack) y no se publican cifras de latencia o throughput por plataforma.
- Formato propietario: los pesos solo estan en `.litertlm`; no se ofrecen safetensors ni GGUF en este repositorio, lo que limita el uso con otros runtimes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/gemma-4-26B-A4B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fichero unificado: https://huggingface.co/litert-community/gemma-4-26B-A4B-it-litert-lm/blob/main/gemma-4-26B-A4B-it.litertlm
- Fichero GPU-specific: https://huggingface.co/litert-community/gemma-4-26B-A4B-it-litert-lm/blob/main/gemma-4-26B-A4B-it-gpu.litertlm
- Documentacion de NVIDIA TensorRT-RTX: https://docs.nvidia.com/deeplearning/tensorrt-rtx/latest/index.html
