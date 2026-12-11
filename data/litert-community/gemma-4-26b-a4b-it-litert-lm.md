# litert-community/gemma-4-26B-A4B-it-litert-lm

## Resumen

Gemma 4 26B-A4B-it en formato LiteRT-LM es la distribucion optimizada para despliegue en dispositivo (desktop y web) del modelo multimodal de Google `google/gemma-4-26B-A4B-it`. Se trata de un modelo de arquitectura mixta de expertos (MoE) de 26.000 millones de parametros totales con aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B), disenado para ejecutarse localmente sin conexion a internet en equipos de sobremesa con GPU dedicada o Apple Silicon.

El repositorio lo mantiene la comunidad `litert-community` y empaqueta los pesos en el formato `.litertlm`, propio del framework LiteRT-LM de Google, que actua como capa de orquestacion sobre el runtime LiteRT (XNNPack para CPU, ML Drift para GPU y TensorRT-RTX para GPUs NVIDIA). La cuantizacion es QAT con pesos int4 por bloques y activaciones en coma flotante, lo que reduce el fichero unificado a 16,9 GB.

Su relevancia actual radica en que permite ejecutar un modelo de clase 26B MoE con vision y decodificacion especulativa Multi-Token Prediction (MTP) en hardware de consumo, manteniendo acceso privado a IA generativa sin dependencia de la nube. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (texto y vision) |
| Parametros totales | 26.000 millones (aproximado, segun denominacion del modelo) |
| Parametros activos | aproximadamente 4.000 millones por token (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT con pesos int4 por bloques y activaciones float |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); variantes unificada y GPU-especifica |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con capacidad multimodal (texto e imagen) desarrollado por Google a partir de la misma investigacion que los modelos Gemini. La variante A4B activa aproximadamente 4.000 millones de parametros por token sobre un total de 26.000 millones, lo que equilibra calidad y coste computacional en inferencia. Los detalles sobre numero de tokens de entrenamiento, composicion del dataset y etapas de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada.

La contribucion especifica de este repositorio es el empaquetado y la optimizacion para el runtime LiteRT-LM. Incluye dos innovaciones tecnicas destacables: por un lado, decodificacion especulativa Multi-Token Prediction (MTP) con modo `adaptive`, que especula tokens cuando resulta medido mas rapido que la decodificacion plana; por otro, un fichero unificado que selecciona backend en tiempo de ejecucion (TensorRT-RTX en GPUs NVIDIA RTX serie 30 o superior, Apple Metal via ML Drift en Apple Silicon). La cuantizacion QAT int4 por bloques con activaciones float preserva precision mientras reduce el peso a 16,9 GB.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Comprension de imagenes (vision) integrada en el mismo fichero de modelo.
- Decodificacion especulativa MTP para acelerar la generacion.
- Soporte de plantillas de prompt y function calling a traves de las APIs de LiteRT-LM.
- Ejecucion totalmente local y offline, sin enviar datos a la nube.
- Despliegue multiplataforma: Linux, Windows 11 (x64 y ARM64), macOS (Apple Silicon) y web mediante WebGPU.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Asistente de escritorio privado: el modelo se ejecuta de forma local en un portatil o torre con GPU, gestionando conversaciones multi-turno sin enviar datos a servidores externos, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Analisis de documentos e imagenes en local: gracias a la vision integrada, puede extraer informacion de capturas, diagramas o fotos sin conexion, util en auditoria o trabajo de campo.
- Generacion de codigo asistida en el IDE: mediante function calling y las APIs de LiteRT-LM, puede integrarse en herramientas de desarrollo que necesiten autocompletado o explicacion de codigo sin latencia de red.
- Prototipado rapido de aplicaciones de IA en navegador: la variante GPU con soporte WebGPU permite desplegar inferencia en el navegador para demos o productos web ligeros.
- Automatizacion de tareas ofimaticas: redaccion, resumen y reescritura de textos ejecutados en el propio equipo, aprovechando la ventana de contexto del modelo para documentos de extension media.
- Investigacion en eficiencia de inferencia: el formato LiteRT-LM y la decodificacion MTP lo convierten en una plataforma para medir rendimiento de cuantizacion int4 y aceleracion por hardware en GPUs de consumo.
- Atencion al cliente en kioscos o dispositivos edge: al no requerir internet, puede desplegarse en terminales locales con GPU para responder consultas frecuentes de forma privada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minimo 16 GB de VRAM para la variante unificada con TensorRT-RTX en GPUs NVIDIA RTX serie 30 o superior.
- Tamano de fichero: 16,9 GB (unificada) y 16,4 GB (GPU-especifica), lo que condiciona la memoria disponible.
- GPUs recomendadas: NVIDIA RTX serie 30 o superior (16 GB VRAM minimo) con TensorRT-RTX; Apple Silicon con aceleracion Metal; GPUs compatibles con WebGPU para la variante web.
- Cabe en GPU de consumo: si, en modelos con al menos 16 GB de VRAM (por ejemplo, gamas altas de RTX 30/40 y equivalentes).
- Opciones de despliegue: CLI de LiteRT-LM (`litert-lm run`), paquetes pip/uv (`litert-lm-nightly`, `ai-edge-litert-sdk-nvidia-nightly`), integracion con WebGPU en navegador y la app Google AI Edge Gallery.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP con modo `adaptive` esta disenada para mejorar el throughput cuando se mide ventajosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia |
|---|---|---|---|---|
| Gemma 4 26B-A4B-it (LiteRT-LM, este repo) | 26B totales / ~4B activos | no disponible | `.litertlm`, LiteRT-LM (desktop y web) | Apache 2.0 |
| google/gemma-4-26B-A4B-it (original) | 26B totales / ~4B activos | no disponible | safetensors (Hugging Face) | Apache 2.0 |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

La comparacion con otras familias de modelos MoE de tamano similar no puede completarse con la informacion proporcionada; los datos de rendimiento de terceros no estan disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad en esta informacion.
- Sesgos conocidos: no documentados en la informacion disponible; deben evaluarse antes de uso en produccion.
- Idiomas soportados no especificados; conviene validar el rendimiento en castellano antes de desplegar.
- Longitud de contexto no declarada, lo que limita la planificacion de cargas con documentos largos.
- La variante unificada con TensorRT-RTX, Apple Metal y MTP requiere la build nocturna `litert-lm-nightly` (Python 3.11 o superior) hasta la version estable v0.21.0; la variante GPU requiere v0.17.1 o superior (v0.19.1 para vision).
- Dependencia del ecosistema LiteRT-LM: no es compatible directamente con vLLM, llama.cpp u Ollama, lo que restringe las opciones de integracion.
- Requiere hardware con al menos 16 GB de VRAM para la ruta TensorRT-RTX; en equipos inferiores el rendimiento puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/gemma-4-26B-A4B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Documentacion de la CLI de LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- Documentacion de NVIDIA TensorRT-RTX: https://docs.nvidia.com/deeplearning/tensorrt-rtx/latest/index.html
