# litert-community/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B (LiteRT-LM) es el empaquetado en formato `.litertlm` del modelo multimodal denso `meta-models/Muse-Glimmer-1.5-30B` (29,6B de parámetros, contexto de hasta 1M de tokens), publicado por la comunidad `litert-community` para su uso con LiteRT-LM, el runtime de inferencia local de Google. El objetivo es ofrecer inferencia privada y local en Windows, Linux y macOS desde un único archivo autocontenido que incluye texto, visión, tokenizador y plantillas de chat y herramientas.

La relevancia de esta ficha radica en que los pesos proceden directamente de la variante INT4 original de Meta (`meta-models/Muse-Glimmer-1.5-30B-INT4`, cuantización QAD) sin recuantizar, con activaciones y caché KV en FP16, lo que permite mantener un contexto muy largo en GPUs de consumo: hasta 720K tokens en una RTX 4090 de 24 GB con un pico de 23,5 GiB de VRAM y sin cuantizar el KV cache. El archivo ocupa 16,5 GiB en disco e incluye visión a 896×896 (1.024 tokens visuales por imagen).

El modelo está orientado a cargas agénticas (modo de razonamiento nativo, llamada paralela a herramientas, servidor compatible con OpenAI) y a despliegues on-device con aceleración por TensorRT RTX en NVIDIA y Metal en Apple Silicon, además de backends CPU por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje); detalles internos no disponibles |
| Parametros totales | 29,6B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M de tokens (por defecto 256K en el paquete LiteRT-LM); 720K verificados en RTX 4090 de 24 GB con KV en FP16 |
| Tipos de cuantizacion | INT4 (QAD original de Meta), activaciones FP16, KV cache FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (archivo único autocontenido, 16,5 GiB / 17.746.370.560 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 29,6B de parámetros con capacidad de visión-lenguaje y contexto de hasta 1M de tokens, según la model card. Esta versión de `litert-community` no reentrena el modelo: convierte directamente los pesos INT4 QAD de `meta-models/Muse-Glimmer-1.5-30B-INT4` al formato `.litertlm`, manteniendo activaciones y caché KV en FP16. El paquete integra en un solo archivo el codificador de visión (resolución fija 896×896, 1.024 tokens visuales por imagen), el tokenizador y las plantillas de chat y de llamada a herramientas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovaciones técnicas destacables del empaquetado, la model card menciona la aceleración mediante TensorRT RTX en GPUs NVIDIA (backend `npu`), Metal en Apple Silicon (backend `gpu`) y la hoja de ruta para decodificación especulativa con el drafter DFlash-2, aún no disponible; las velocidades publicadas corresponden a decodificación de un solo token.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo (etiquetas think), activado por defecto con nivel `xhigh` y desactivable mediante `--thinking=false` o `reasoning_effort: "none"`.
- Comprensión de imágenes (pipeline `image-text-to-text`) con entrada de visión a 896×896 y 1.024 tokens visuales por imagen.
- Llamada a herramientas en paralelo (parallel tool calling) con plantillas integradas.
- Flujos agénticos y razonamiento multi-paso, verificado con OpenCode v2.6.6.
- Servidor compatible con la API de OpenAI (`litert-lm serve` en `http://127.0.0.1:9379/v1`).
- Contexto largo de hasta 1M de tokens (720K verificados en RTX 4090).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Ejecución local multiplataforma en Windows, Linux y macOS desde un único archivo.

## Casos de uso

- Asistente de programación local con agente: integrado en OpenCode u otro cliente compatible con OpenAI contra `litert-lm serve`, el modelo puede razonar, leer imágenes de capturas o diagramas y ejecutar llamadas a herramientas en paralelo sin enviar código a la nube.
- Análisis de documentos extensos en local: con 720K tokens de contexto verificado en una RTX 4090, es adecuado para resumir o consultar repositorios, expedientes o libros completos manteniendo el KV cache en FP16 sin cuantización adicional.
- Atención al cliente y soporte técnico on-device: conversaciones multi-turno con historial largo y adjuntos de imagen (capturas de error, fotos de producto) en estaciones de trabajo con GPU de 24 GB o Macs de 36 GB o más.
- Procesamiento de imágenes en flujos de trabajo de escritorio: clasificación, extracción de información o descripción de imágenes a 896×896 mediante el backend de visión en GPU, útil en herramientas de accesibilidad, archivo documental o inspección visual.
- Automatización agéntica de tareas de escritorio: el modo de pensamiento y la llamada paralela a herramientas permiten orquestar varios pasos (búsqueda, cálculo, edición) en pipelines locales con requisitos de privacidad.
- Evaluación e investigación de inferencia en el borde: el paquete `.litertlm` y LiteRT-LM sirven para medir rendimiento real (54–56 tok/s hasta 32K y 50 tok/s a 128K en RTX 4090) y comparar backends TensorRT RTX, Metal y CPU en un mismo archivo.
- Despliegue en Mac con Apple Silicon: con 13,8–14,0 GiB de uso de GPU en el rango 4K–8K y unos 2 GiB adicionales de proceso, cabe en Macs de 36 GB o más para asistentes locales con visión y contexto de 32K configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son de inferencia en RTX 4090 (24 GB), sin decodificación especulativa:

| Metrica | Valor |
|---|---|
| Decodificación hasta 32K de contexto | 54–56 tok/s |
| Decodificación a 128K de contexto | 50 tok/s |
| Contexto máximo verificado en RTX 4090 | 720K tokens (pico 23,5 GiB VRAM, +13,04 KiB por token) |
| Uso de VRAM en RTX 4090 (4K–8K) | 14,4 GiB |
| Uso de GPU en Mac (4K–8K) | 13,8–14,0 GiB (+~2 GiB de proceso) |

## Requisitos de hardware

- VRAM estimada: 14,4 GiB en RTX 4090 para contextos de 4K–8K; 23,5 GiB de pico para 720K tokens con KV en FP16; 13,8–14,0 GiB de GPU en Mac más unos 2 GiB de proceso.
- GPUs recomendadas: NVIDIA RTX de 24 GB o más (RTX 4090 verificada) mediante TensorRT RTX con `--backend=npu`; Apple Silicon con 36 GB o más mediante Metal con `--backend=gpu --vision-backend=gpu`.
- GPU de consumo: sí, cabe en una RTX 4090 de 24 GB y en Macs de 36 GB o más; no se indican requisitos para GPUs de menor VRAM.
- Opciones de despliegue: LiteRT-LM (`litert-lm-nightly >= 0.22.0.dev20261219`), con `ai-edge-litert-sdk-nvidia-nightly >= 2.6.0.dev20261219` para TensorRT RTX; CLI `litert-lm run`, importación desde Hugging Face e servidor compatible con OpenAI (`litert-lm serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 54–56 tok/s hasta 32K y 50 tok/s a 128K en RTX 4090 con decodificación de un solo token; el backend por defecto es CPU tanto para texto como para visión, por lo que hay que seleccionar explícitamente `npu` o `gpu`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, el propio paquete se compara con su modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Muse-Glimmer-1.5-30B | 29,6B denso | Hasta 1M (720K verificados en RTX 4090) | `.litertlm` (INT4 QAD, FP16 activaciones) | Apache 2.0 | Hugging Face, 116 descargas, 4 likes |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B denso | 1M | No disponible | No disponible | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 29,6B denso | 1M | Pesos INT4 QAD | No disponible | Hugging Face (origen de la cuantización) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no se aportan evaluaciones; el modo de pensamiento activado por defecto (`xhigh`) puede alargar las respuestas y, si se limita `max_tokens` por debajo de 25.600–32.768, truncar el razonamiento en tareas complejas.
- Contexto e idioma: el contexto por defecto del paquete es 256K frente a un máximo de 1M; los idiomas soportados no están especificados. La visión usa una rejilla fija de 896×896 sin preservación dinámica de aspecto (mejora anunciada como próxima).
- Licencia: Apache 2.0, permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base de Meta.
- Caveats de producción: el backend por defecto es CPU para texto y visión, lo que degrada gravemente el rendimiento si no se configura `--backend=npu` o `--backend=gpu`; se requiere `litert-lm-nightly` y, en NVIDIA, el SDK nightly de TensorRT RTX; no hay decodificación especulativa DFlash-2 todavía; el archivo único ocupa 16,5 GiB y exige 24 GB de VRAM en NVIDIA o 36 GB en Mac para el contexto máximo; el servidor local expone una API compatible con OpenAI en `127.0.0.1:9379` sin autenticación documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos INT4 originales: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Guía en el blog de Hugging Face: https://huggingface.co/blog/litert-community/muse-glimmer-1p5-in-litertlm
- LiteRT-LM: https://developers.google.com/edge/litert-lm
- LiteRT: https://ai.google.dev/edge/litert
- Guía de configuración de la CLI: https://developers.google.com/edge/litert-lm/cli/configuration
- OpenCode: https://opencode.ai
