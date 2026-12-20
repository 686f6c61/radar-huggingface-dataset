# istupakov/sensevoice-small-onnx

## Resumen

SenseVoiceSmall ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla SenseVoiceSmall, desarrollado originalmente por FunAudioLLM (equipo de Alibaba/ModelScope) y adaptado por el usuario istupakov para su uso con la librería `onnx-asr`. El modelo transcribe voz en mandarín, cantonés, inglés, japonés y coreano, con detección automática de idioma y normalización inversa de texto (ITN) opcional.

La relevancia de esta ficha radica en que se trata de una versión optimizada para despliegue en producción: al estar exportada a ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU o MLX sin depender de PyTorch, lo que reduce la huella de memoria y facilita la integración en pipelines de transcripción. El repositorio ocupa 1,7 GB e incluye variantes de precisión FP32 (por defecto), INT8 (recomendada para CPU) y FP16 (para CUDA).

SenseVoiceSmall es un modelo de tamaño "small" orientado a ASR multilingüe con soporte para segmentación mediante VAD (detección de actividad de voz), lo que permite transcribir grabaciones largas con marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR basado en SenseVoiceSmall; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 (mixed, para CUDA) |
| Idiomas soportados | Chino mandarín (zh), cantonés (yue), inglés (en), japonés (ja), coreano (ko) |
| Licencia | Other (model-license, enlazada a FunASR MODEL_LICENSE) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. El modelo base es `FunAudioLLM/SenseVoiceSmall`, y esta versión es una exportación a ONNX realizada por istupakov para la librería `onnx-asr`. La model card indica que el modelo detecta el idioma automáticamente y que permite forzar un idioma concreto pasando `language="zh"`, `"yue"`, `"en"`, `"ja"` o `"ko"`. También soporta desactivar la normalización inversa de texto (`itn=False`) para conservar los números hablados como palabras.

La exportación incluye variantes de precisión: FP32 por defecto, INT8 recomendada para inferencia en CPU, y FP16 en modo "mixed" para CUDA, que mantiene las entradas y salidas del modelo en sus tipos originales. El repositorio incluye además soporte para VAD (por ejemplo, `silero-vad`) que permite dividir grabaciones largas en segmentos de voz con marcas de inicio y fin en segundos.

## Capacidades

- Reconocimiento automático del habla (ASR) en mandarín, cantonés, inglés, japonés y coreano.
- Detección automática de idioma, con opción de forzar un idioma concreto.
- Normalización inversa de texto (ITN) activada por defecto, desactivable con `itn=False`.
- Segmentación de grabaciones largas mediante VAD, con marcas de tiempo de inicio y fin por segmento.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU, MLX (disponibilidad según variante de exportación).
- Cuantización seleccionable en tiempo de carga (FP32, INT8, FP16).
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo detecta el idioma automáticamente y, combinado con VAD, segmenta grabaciones largas en intervenciones con marcas de tiempo, lo que facilita la generación de actas o subtítulos.
- Atención al cliente en centros de contacto: permite transcribir conversaciones en mandarín, cantonés o inglés para su posterior análisis, clasificación o archivado, ejecutándose en CPU con cuantización INT8 sin necesidad de GPU.
- Generación de subtítulos para vídeo: la salida de texto con segmentos temporales (inicio y fin en segundos) sirve directamente para construir ficheros de subtítulos en producciones en chino, japonés o coreano.
- Despliegue en dispositivos sin GPU: la variante INT8 y la exportación ONNX permiten ejecutar ASR en servidores CPU o entornos con WebGPU/MLX, reduciendo costes de infraestructura frente a soluciones basadas en PyTorch.
- Pipeline de análisis de contenido en redes sociales: transcripción de audio en varios idiomas asiáticos para moderación, indexación o búsqueda semántica sobre el texto resultante.
- Integración en aplicaciones web o de escritorio: al cargarse con `onnx_asr.load_model(...)`, puede incrustarse en servicios Python o en aplicaciones con backend ONNX Runtime, incluyendo aceleración por TensorRT en entornos NVIDIA.
- Transcripción de grabaciones de campo o entrevistas: el soporte de VAD con `silero-vad` permite procesar audios largos y obtener segmentos con tiempos, útil en investigación cualitativa o periodismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 1,7 GB; la variante FP32 es la más pesada, INT8 reduce el tamaño y se recomienda para CPU, y FP16 está pensada para CUDA.
- GPU recomendadas: no se especifican modelos concretos. La model card menciona soporte para CUDA, TensorRT, WebGPU y MLX, con disponibilidad dependiente de la variante de exportación.
- Ejecución en GPU consumer: no se confirma ni descarta; la model card no detalla requisitos de VRAM por GPU.
- Opciones de despliegue: `onnx-asr` (librería principal), con proveedores ONNX Runtime como CPU, CUDAExecutionProvider, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos ASR.

## Limitaciones y advertencias

- La licencia es "other" (model-license), enlazada a `https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE`; es necesario revisar ese texto antes de usar el modelo en producción o con fines comerciales.
- El modelo cubre únicamente cinco idiomas (zh, yue, en, ja, ko); no se garantiza soporte para otros.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en dominios específicos (ruido, acentos, jerga).
- La model card no detalla la arquitectura interna ni los datos de entrenamiento, lo que limita la evaluación técnica independiente.
- La detección automática de idioma puede fallar en audios cortos o con mezcla de idiomas; se recomienda forzar el idioma cuando se conozca.
- La normalización inversa de texto está activada por defecto; si se necesita el texto literal hablado, debe desactivarse con `itn=False`.
- Requiere `onnx-asr >= 0.14.0`; versiones anteriores no son compatibles.
- No se han publicado benchmarks en la información disponible, por lo que no es posible comparar su precisión con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/sensevoice-small-onnx
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#sensevoicesmall
- Licencia del modelo: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
