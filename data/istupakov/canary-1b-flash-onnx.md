# istupakov/canary-1b-flash-onnx

## Resumen

Canary 1B Flash ONNX es la exportación a formato ONNX del modelo NVIDIA Canary 1B Flash, realizada por el desarrollador istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) basado en una arquitectura NeMo Conformer con decodificador AED (Attention Encoder-Decoder) de aproximadamente 1.000 millones de parámetros.

El modelo transcribe audio en inglés, francés, alemán y español, y traduce voz entre el inglés y cada uno de los otros tres idiomas. Su relevancia radica en que ofrece una alternativa de inferencia optimizada (con cuantizaciones INT8 y FP16, caché KV en el decodificador y soporte de timestamps a nivel de token en pasos de 80 ms) que puede ejecutarse tanto en CPU como en GPU mediante distintos execution providers (CUDA, TensorRT, WebGPU, MLX), sin necesidad de depender del stack completo de NeMo.

La exportación está pensada para despliegues ligeros y portables, con soporte de VAD (detección de actividad de voz) para grabaciones largas de hasta 399 segundos por segmento, y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador AED (Attention Encoder-Decoder) |
| Parametros totales | Aproximadamente 1.000 millones (modelo base Canary 1B Flash) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentos de audio de hasta 399 segundos) |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixto |
| Idiomas soportados | Ingles, frances, aleman, espanol |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Canary 1B Flash, un sistema ASR/AST construido sobre una arquitectura NeMo Conformer con un decodificador de tipo AED (Attention Encoder-Decoder). El encoder procesa el audio y el decoder genera la transcripción o traducción de forma autorregresiva. La exportación ONNX mantiene esta estructura y añade optimizaciones de inferencia: caché KV en el decodificador (introducida en la versión del 16 de diciembre de 2026), cuantización INT8 mejorada con corrección de una regresión de precisión en CPUs sin VNNI (23 de diciembre de 2026) y un export FP16 mixto que usa FP16 para los embeddings del encoder y para la caché KV del decoder.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica únicamente que el modelo base es nvidia/canary-1b-flash y que la exportación sigue la guía de conversión de Canary para onnx-asr.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, francés, alemán y español.
- Traducción automática del habla (AST) entre inglés y francés, alemán o español (en ambos sentidos según la model card).
- Predicción de límites de palabra con timestamps en pasos de 80 ms (los tokens de una misma palabra comparten intervalo).
- Control de puntuación y capitalización mediante el parámetro `pnc` (activado por defecto).
- Soporte de detección de actividad de voz (VAD) con Silero VAD para segmentar grabaciones largas y obtener tiempos de inicio y fin en segundos.
- Procesamiento de segmentos de audio de hasta 399 segundos.
- Ejecución en CPU y aceleración por hardware mediante execution providers (CUDA, TensorRT, WebGPU, MLX).
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo específico de ASR/AST.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede transcribir audio en los cuatro idiomas soportados con puntuación automática y timestamps por palabra, lo que facilita la generación de actas alineadas con el audio.
- Subtitulado y traducción de vídeo: usando `target_language` se puede traducir voz en inglés a francés, alemán o español (y viceversa), integrando el modelo en pipelines de generación de subtítulos multilingües.
- Atención al cliente con grabaciones largas: combinado con Silero VAD, el modelo segmenta llamadas extensas y devuelve tiempos de inicio y fin por segmento, permitiendo indexar y buscar en conversaciones grabadas.
- Despliegue en dispositivos sin GPU: la cuantización INT8 y la ejecución en CPU permiten ejecutar transcripción en servidores modestos o entornos edge, con la corrección de precisión aplicada para CPUs sin VNNI.
- Procesamiento por lotes en pipelines de datos: la exportación ONNX con FP16 mixto y caché KV en el decoder permite servir el modelo con mayor throughput en GPU para tareas de transcripción masiva.
- Integración en aplicaciones web o de escritorio: el soporte de WebGPU y MLX permite ejecutar el modelo en navegador o en Apple Silicon, útil para herramientas de dictado o transcripción local con privacidad de datos.
- Análisis de contenido audiovisual multilingüe: al cubrir cuatro idiomas y traducción bidireccional con inglés, sirve para clasificar, indexar o resumir material en varios idiomas desde un único modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 12,0 GB e incluye variantes FP32, INT8 y FP16 mixto. La variante INT8 reduce el tamaño y está recomendada para CPU; la FP16 mixta está pensada para GPU.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; la model card menciona soporte de CUDA, TensorRT, WebGPU y MLX como execution providers.
- Ejecución en GPU de consumo: no confirmada en la información proporcionada; depende del execution provider y de la variante de cuantización seleccionada.
- Opciones de despliegue: librería onnx-asr (instalación con `pip install "onnx-asr[cpu,hub]"`), con execution providers para CPU, CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / segmento | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 1B Flash ONNX (este) | ~1.000 M | en, de, es, fr (ASR y AST) | Hasta 399 s por segmento | CC-BY-4.0 | ONNX |
| NVIDIA Canary 1B Flash (base) | ~1.000 M | en, de, es, fr | No disponible | No disponible en la informacion | NeMo / checkpoint original |
| istupakov/canary-1b-v2-onnx | No disponible | No disponible | No disponible | No disponible | ONNX |

La model card indica que existe una versión más reciente, `istupakov/canary-1b-v2-onnx`, que podría ser preferible para nuevos despliegues. No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo está limitado a cuatro idiomas (inglés, francés, alemán y español); no cubre otros idiomas.
- La traducción solo se realiza entre inglés y los otros tres idiomas; no se indica traducción directa entre francés, alemán y español.
- Los timestamps de token solo están disponibles en transcripción, no en traducción.
- Solicitar timestamps modifica el prompt del decodificador y puede afectar al texto y la puntuación generados.
- Los segmentos de audio tienen un máximo de 399 segundos; grabaciones más largas requieren VAD o segmentación previa, y la memoria disponible puede obligar a usar segmentos más cortos.
- El decodificador puede alcanzar su límite de tokens antes de terminar el segmento.
- La cuantización INT8 puede degradar la precisión en determinadas CPUs (se corrigió una regresión específica en CPUs sin VNNI en diciembre de 2026).
- El modelo FP16 mixto requiere `onnx-asr >= 0.14.0`, y los timestamps también.
- La licencia CC-BY-4.0 permite uso comercial con atribución; conviene verificar las condiciones del modelo base NVIDIA Canary 1B Flash antes de producción.
- Existe una versión más reciente (`istupakov/canary-1b-v2-onnx`) que el autor referencia como nueva versión.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real frente a otras alternativas no está verificado aquí.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-1b-flash-onnx
- Modelo base NVIDIA Canary 1B Flash: https://huggingface.co/nvidia/canary-1b-flash
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión de Canary a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
- Versión anterior del export: https://huggingface.co/istupakov/canary-1b-flash-onnx/tree/onnx-asr-v0.13
- Nueva versión referenciada: istupakov/canary-1b-v2-onnx (enlace no proporcionado en la información disponible)
