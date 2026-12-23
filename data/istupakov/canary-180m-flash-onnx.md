# istupakov/canary-180m-flash-onnx

## Resumen

Canary 180M Flash ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla NVIDIA Canary 180M Flash, realizada por el desarrollador istupakov para su uso con la librería onnx-asr. El modelo original, desarrollado por NVIDIA, emplea una arquitectura NeMo Conformer con encoder-decoder de atención (AED) y está diseñado para transcripción y traducción de voz en inglés, alemán, español y francés.

La versión ONNX busca resolver el problema de despliegue en entornos sin dependencias pesadas de NeMo o PyTorch, ofreciendo inferencia optimizada en CPU y GPU mediante proveedores de ejecución como CUDA, TensorRT, WebGPU o MLX. Con 180 millones de parámetros y soporte para cuantización INT8 y FP16 mixta, es una opción ligera para transcripción en tiempo real y procesamiento por lotes en producción.

Su relevancia actual radica en que combina un tamaño reducido (180M) con capacidades multilingües (cuatro idiomas) y traducción bidireccional entre inglés y los otros tres idiomas, todo bajo licencia CC-BY-4.0 y con soporte de timestamps a nivel de token en pasos de 80 ms.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (encoder-decoder con atención) |
| Parámetros totales | 180 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de hasta 399 segundos |
| Tipos de cuantización | FP32 (por defecto), INT8, FP16 mixta |
| Idiomas soportados | inglés, alemán, español, francés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Canary 180M Flash, un sistema de reconocimiento automático del habla con arquitectura NeMo Conformer y decoder con atención (AED). La exportación ONNX mantiene la estructura encoder-decoder, con mejoras específicas introducidas por istupakov: caché KV en el decoder (desde diciembre de 2026), cuantización INT8 optimizada con corrección de regresión en CPUs sin VNNI, y soporte de FP16 mixto que aplica FP16 a los embeddings del encoder y a la caché KV del decoder.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo Flash predice fronteras de palabra en pasos de 80 ms, lo que permite obtener timestamps por token. La decodificación puede desactivar puntuación y capitalización mediante el parámetro `pnc=False`.

## Capacidades

- Transcripción automática del habla en inglés, alemán, español y francés.
- Traducción de voz entre inglés y cada uno de los otros tres idiomas (inglés→francés, inglés→alemán, inglés→español y viceversa).
- Timestamps a nivel de token con resolución de 80 ms (requiere onnx-asr >= 0.14.0); los tokens de una misma palabra comparten intervalo.
- Puntuación y capitalización automáticas, desactivables con `pnc=False`.
- Integración con VAD (detección de actividad de voz) mediante Silero VAD para segmentar grabaciones largas.
- Procesamiento de segmentos de hasta 399 segundos de duración.
- Inferencia en CPU, CUDA, TensorRT, WebGPU y MLX según el proveedor de ejecución disponible.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso; es un modelo especializado exclusivamente en ASR y traducción de voz.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo puede procesar segmentos de hasta 399 segundos con timestamps por token, lo que permite generar actas con marcas temporales y separar intervenciones cuando se combina con VAD.
- Subtitulado automático multilingüe: con soporte para cuatro idiomas y timestamps en pasos de 80 ms, es adecuado para generar subtítulos sincronizados en inglés, alemán, español y francés.
- Traducción de voz en atención al cliente: la capacidad de traducir entre inglés y los otros tres idiomas permite construir pipelines de atención bilingüe donde la llamada del cliente se transcribe y traduce en una sola pasada.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la cuantización INT8 y el formato ONNX permiten desplegar transcripción masiva en CPUs estándar con un modelo de solo 180M de parámetros.
- Integración en aplicaciones de escritorio o navegador: el soporte de WebGPU y MLX facilita la inferencia local en clientes ligeros, útil para dictado por voz o notas de voz en aplicaciones móviles y de escritorio.
- Análisis de grabaciones largas con segmentación VAD: al combinar el modelo con Silero VAD se obtienen segmentos con inicio y fin en segundos, adecuado para indexar archivos de audio extensos o auditar llamadas.
- Generación de transcripciones con marcas de tiempo para edición de vídeo: los timestamps por token permiten alinear texto y audio en herramientas de postproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 180M de parámetros, la huella en FP32 ronda los 720 MB de pesos, y en INT8 aproximadamente 180 MB, sin contar activaciones ni caché KV.
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta proveedores CUDA, TensorRT, WebGPU y MLX, por lo que puede ejecutarse en GPUs NVIDIA (A100, H100, RTX 4090, etc.) y en hardware Apple Silicon vía MLX.
- Cabe en GPU de consumo: sí, por su tamaño reducido (180M), es viable en GPUs de consumo como RTX 3060, RTX 4090 o incluso en iGPU compatibles con WebGPU.
- Opciones de despliegue: onnx-asr (librería principal), con proveedores de ejecución CPU, CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisito de versión: FP16 y timestamps requieren onnx-asr >= 0.14.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 180M Flash ONNX (este) | 180M | segmentos hasta 399 s | en, de, es, fr | CC-BY-4.0 | ONNX |
| NVIDIA Canary 180M Flash (original) | 180M | segmentos hasta 399 s | en, de, es, fr | CC-BY-4.0 | NeMo/PyTorch |
| Whisper small | 244M | 30 s por ventana | multilingüe (99 idiomas) | MIT | PyTorch, ONNX, GGUF |
| Whisper base | 74M | 30 s por ventana | multilingüe (99 idiomas) | MIT | PyTorch, ONNX, GGUF |

El modelo original de NVIDIA comparte arquitectura y parámetros con esta exportación, pero requiere el stack NeMo; la versión ONNX simplifica el despliegue. Frente a Whisper small, Canary 180M Flash ofrece segmentos más largos (399 s frente a 30 s) y traducción de voz integrada, aunque cubre menos idiomas (cuatro frente a 99). Whisper base es más pequeño (74M) pero con ventana de contexto mucho más corta y sin traducción de voz nativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente con datos de NVIDIA, puede presentar sesgos de dominio y acento.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con habla solapada; no se han publicado tasas de error (WER) en la información disponible.
- Limitaciones de contexto: cada segmento puede alcanzar como máximo 399 segundos, y el decoder puede agotar su límite de tokens antes de terminar el segmento; para grabaciones largas es necesario segmentar con VAD.
- Limitaciones de idioma: solo cubre inglés, alemán, español y francés; no soporta otros idiomas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir los términos de atribución de la licencia.
- Caveats para producción: solicitar timestamps modifica el prompt del decoder y puede alterar el texto y la puntuación; la traducción no devuelve timestamps por token. La cuantización INT8 tuvo una regresión de precisión en CPUs sin VNNI, corregida el 23 de diciembre de 2026. FP16 y timestamps requieren onnx-asr >= 0.14.0. El modelo no ofrece tool calling ni razonamiento, por lo que no debe usarse fuera de tareas ASR y traducción de voz.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-180m-flash-onnx
- Modelo base: https://huggingface.co/nvidia/canary-180m-flash
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión de Canary a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
- Versión anterior del repositorio: https://huggingface.co/istupakov/canary-180m-flash-onnx/tree/onnx-asr-v0.13
