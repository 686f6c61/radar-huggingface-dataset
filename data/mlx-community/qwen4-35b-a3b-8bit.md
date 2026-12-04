# mlx-community/Qwen4-35B-A3B-8bit

## Resumen

Qwen4-35B-A3B-8bit es la conversión a formato MLX y cuantización a 8 bits del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba. Se trata de un transformer de tipo Mixture of Experts (MoE) con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), orientado a tareas de razonamiento, conversación y comprensión visual. Esta versión concreta la publica la comunidad mlx-community y está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX y el fork mlx-vlm de Neywa-Labs.

El modelo base emplea una arquitectura MoE con 35B de parámetros nominales, aunque los pesos reales en safetensors suman 55.964.637.075 parámetros (unos 56B), lo que sugiere que el nombre comercial "35B" no refleja el total exacto de tensores almacenados. Incorpora además una tabla de embeddings n-gram PLE de aproximadamente 22 GB y una cabeza MTP (multi-token prediction) para decodificación especulativa que esta conversión no incluye. El modelo piensa por defecto (modo razonamiento con `reasoning_effort="high"`), lo que lo sitúa en la categoría de modelos con thinking mode explícito.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en Macs con memoria unificada de 96 GB o más, con opciones experimentales para leer desde disco la tabla PLE y reducir el pico de memoria. La licencia Apache 2.0 facilita el uso comercial, y el formato MLX con cuantización affine de 8 bits (group size 64, 8.56 bits por peso de media) ofrece un equilibrio entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal (texto + imagen), familia qwen4_moe |
| Parametros totales | 55.964.637.075 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (8.56 bits por peso de media); visión, norms y tensores pequeños en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX / mlx-vlm) |
| Tamano del repo | 59.9 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con capacidades multimodales: acepta tanto imágenes como texto y genera texto. La conversión a MLX cuantiza a 8 bits affine (group size 64) todas las capas lineales del modelo de lenguaje, las pilas de expertos, el router MoE, los embeddings, el `lm_head` y la tabla n-gram PLE; el codificador de visión, las normas y otros tensores pequeños permanecen en bf16. El modelo base incluye una cabeza MTP para decodificación especulativa que esta conversión descarta por ser un artefacto separado.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card original de Qwen/Qwen4-35B-A3B es la referencia para esos detalles. La conversión se realizó con mlx-vlm `main` @ `bb22412` (soporte Qwen4-MoE introducido en Neywa-Labs/mlx-vlm#2897) sobre MLX 0.32.5. El tokenizer es el estándar de Hugging Face más la plantilla de chat Jinja del directorio `tokenizer-compat/` del repo original, sin necesidad de `trust_remote_code`, `tiktoken` ni `xgrammar`.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (`reasoning_effort="high"`), desactivable con `enable_thinking=False`.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text), incluyendo descripción de figuras, diagramas y dibujos lineales.
- Razonamiento matemático básico y resolución de operaciones aritméticas en contexto conversacional.
- Conversación multi-turno con plantilla de chat Jinja.
- Procesamiento conjunto de imagen y texto en un mismo prompt.
- Compatibilidad con el ecosistema MLX (mlx-vlm) para inferencia en Apple Silicon.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos de los del modelo base.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener diálogos multi-turno con modo razonamiento en equipos Apple Silicon con 96 GB o más de memoria unificada, sin depender de servicios en la nube.
- Descripción y análisis de imágenes en local: útil para catalogar figuras, diagramas técnicos o capturas y generar descripciones textuales, como demuestra el smoke test con una imagen de dibujo lineal.
- Resolución de problemas matemáticos y de lógica paso a paso: el modo thinking por defecto permite obtener cadenas de razonamiento antes de la respuesta final, adecuado para tutoría o verificación de cálculos.
- Prototipado de aplicaciones multimodales en MLX: investigadores que quieran validar pipelines image-text-to-text en Apple Silicon pueden usar este repo como base sin reentrenar.
- Evaluación comparativa de cuantizaciones: al existir versiones 3, 4 y 6 bits hechas con mlx-lm, este repo de 8 bits sirve para medir la pérdida de calidad frente a menor huella de memoria.
- Experimentación con lectura de la tabla PLE desde disco: la opción `ple_storage` de mlx-vlm permite ejecutar el modelo en Macs de 64 GB reduciendo el pico de memoria a ~39.6 GB, útil para entornos con memoria limitada.
- Generación de documentación técnica a partir de capturas o diagramas: el modelo puede transformar una imagen de un esquema en una explicación textual estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un smoke test cualitativo ejecutado en un Apple M-series con 64 GB de RAM y decodificación greedy:

| Prompt | Resultado | Velocidad |
|---|---|---|
| "What is the capital of Australia? Then compute 17*23." | Canberra; 17 × 23 = 391 | 37.6 tok/s |
| Imagen mathv-1327.jpg + "Describe this image in two sentences." | Descripción correcta del dibujo lineal con círculos | 34.9 tok/s |

El test se ejecutó con la tabla PLE leída desde disco (ruta mmap `ple_storage` de mlx-vlm) para ajustarse a 64 GB; el pico de memoria fue de 39.6 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan unos 60 GB en disco; se recomienda un Mac con 96 GB o más de memoria unificada. Con `ple_storage` (lectura de la tabla PLE desde disco) puede ejecutarse en 64 GB con pico de ~39.6 GB.
- GPU recomendadas: Apple Silicon M-series (M1/M2/M3/M4 Pro, Max y Ultra) con memoria unificada suficiente; no está pensado para GPUs NVIDIA ni CUDA en esta conversión.
- ¿Cabe en GPU consumer? Solo en Apple Silicon con 64-96 GB de memoria unificada; no en GPUs de consumo con VRAM discreta de 24 GB o menos.
- Opciones de despliegue: mlx-vlm (instalación desde `main` con `pip install -U "mlx-vlm @ git+https://github.com/Neywa-Labs/mlx-vlm@main" torchvision`), CLI `mlx_vlm.generate` y API Python `load`/`generate`. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput estimados: ~37.6 tok/s en texto y ~34.9 tok/s en imagen+texto sobre M-series de 64 GB con decodificación greedy; el modo thinking por defecto aumenta el número de tokens generados y, por tanto, la latencia percibida.
- Nota: la cabeza MTP para decodificación especulativa no está incluida, por lo que no se puede aprovechar esa aceleración con esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-8bit (este) | ~56B (MoE) | no disponible | 8-bit affine g64 | Apache 2.0 | MLX / mlx-vlm |
| mlx-community/Qwen4-35B-A3B-6bit | no disponible | no disponible | 6-bit (mlx-lm) | Apache 2.0 | MLX / mlx-lm |
| mlx-community/Qwen4-35B-A3B-4bit | no disponible | no disponible | 4-bit (mlx-lm) | Apache 2.0 | MLX / mlx-lm |
| mlx-community/Qwen4-35B-A3B-3bit | no disponible | no disponible | 3-bit (mlx-lm) | Apache 2.0 | MLX / mlx-lm |
| Qwen/Qwen4-35B-A3B (base) | ~56B (MoE) | no disponible | bf16/fp16 | Apache 2.0 | Hugging Face (transformers) |

Las versiones 3, 4 y 6 bits usan el layout de mlx-lm y no soportan entrada de imagen mediante mlx-vlm; esta versión de 8 bits es la única de la familia con layout mlx-vlm y pipeline image-text-to-text según la información disponible.

## Limitaciones y advertencias

- Requiere instalar mlx-vlm desde `main` (no hay release en PyPI con soporte Qwen4); la versión 0.8.2 es anterior y no funciona.
- El layout de pesos es específico de mlx-vlm y no es intercambiable con los repos de 3, 4 y 6 bits hechos con mlx-lm.
- La cabeza MTP no está incluida, por lo que se pierde la decodificación especulativa del modelo original.
- El modo thinking está activado por defecto y aumenta el consumo de tokens y la latencia; para respuestas rápidas hay que pasar `enable_thinking=False`.
- La tabla n-gram PLE ocupa ~22 GB y solo se leen unas pocas filas por token; sin `ple_storage` el modelo no cabe en Macs de 64 GB.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni evaluación de seguridad en la información proporcionada; se remite a la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los datasets de entrenamiento originales.
- Al ser una cuantización de 8 bits, puede haber una ligera degradación de calidad frente al modelo en bf16, no cuantificada en la información disponible.
- Solo es ejecutable en hardware Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni otros backends en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm (fork Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- PR de soporte Qwen4-MoE en mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/2897
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Imagen de ejemplo del smoke test: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.5/demo/CI_Demo/mathv-1327.jpg
