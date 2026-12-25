# istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx

## Resumen
`istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx` es la exportación a ONNX del modelo NVIDIA FastConformer-Hybrid Large para reconocimiento automático del habla en ruso, publicado por el desarrollador istupakov para su librería `onnx-asr`. El modelo transcribe audio en ruso produciendo texto con puntuación y mayúsculas, y ofrece dos cabezales exportados por separado: CTC y RNN-T.

Se trata de un modelo de arquitectura Conformer híbrida derivado de `nvidia/stt_ru_fastconformer_hybrid_large_pc`, orientado a inferencia local sin necesidad de instalar el stack completo de NeMo. Su interés práctico reside en que permite desplegar ASR en ruso en CPU, CUDA, TensorRT, WebGPU o MLX con una única dependencia ligera, con variantes de precisión FP32, INT8 y FP16 mixta, y soporte de VAD para grabaciones largas.

La licencia es CC-BY-4.0 y el repositorio ocupa 3,2 GB, con actualizaciones recientes (diciembre de 2026) que corrigen una regresión de precisión en INT8 sobre CPUs sin VNNI y añaden soporte FP16 mixto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer híbrida (Conformer con cabezales CTC y RNN-T) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de hasta 399 segundos de audio; memoria disponible puede exigir segmentos más cortos |
| Tipos de cuantización | FP32 (por defecto), INT8, FP16 mixto |
| Idiomas soportados | ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Modelo base | nvidia/stt_ru_fastconformer_hybrid_large_pc |
| Librería | onnx-asr |
| Decodificadores exportados | CTC (`nemo-fastconformer-ru-ctc`) y RNN-T (`nemo-fastconformer-ru-rnnt`) |
| Tamaño del repositorio | 3,2 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento
El modelo subyacente es una FastConformer híbrida de NVIDIA, una variante optimizada de Conformer que combina bloques de atención con convoluciones y reduce el coste computacional mediante downsampling. La variante "hybrid" incorpora simultáneamente dos cabezales de decodificación, CTC y RNN-T, lo que permite elegir entre un decodificador rápido y simple (CTC) o uno de mayor precisión con modelado de dependencias (RNN-T). El export a ONNX se realiza con `onnx-asr`, que separa ambos cabezales en dos identificadores de modelo distintos.

Los datos de entrenamiento, el número de tokens de audio y si hubo ajuste con RLHF o DPO no están disponibles en la información proporcionada. La model card indica que el export se obtuvo siguiendo la guía de conversión de NeMo a ONNX seleccionando explícitamente el cabezal CTC frente al RNN-T por defecto. Las actualizaciones de diciembre de 2026 mejoran la precisión de transcripción y la cuantización INT8, añaden soporte FP16 mixto (manteniendo entradas y salidas en sus tipos originales) y corrigen una regresión de precisión en INT8 sobre CPUs sin instrucciones VNNI.

## Capacidades
- Transcripción de audio en ruso con puntuación y mayúsculas.
- Dos decodificadores alternativos: CTC (más rápido) y RNN-T (mayor precisión).
- Procesamiento de segmentos de hasta 399 segundos de audio; integración con VAD (por ejemplo Silero VAD) para grabaciones largas con marcas de inicio y fin en segundos.
- Inferencia en CPU, CUDA, TensorRT, WebGPU y MLX según la variante y el proveedor de ejecución.
- Cuantización INT8 para reducir tamaño y acelerar inferencia en CPU, y FP16 mixto para GPU CUDA.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un modelo ASR.
- Capacidades multilingües: limitadas al ruso.

## Casos de uso
- Transcripción de reuniones y llamadas en ruso: el modelo produce texto con puntuación y mayúsculas directamente, lo que reduce el postprocesado necesario; con VAD se segmentan grabaciones largas y se obtienen marcas temporales para alinear con notas o actas.
- Subtitulado y generación de actas: el soporte de segmentos con inicio y fin en segundos permite construir ficheros de subtítulos o resúmenes alineados temporalmente sin un pipeline adicional.
- Atención al cliente y análisis de calidad: transcripción por lotes de grabaciones telefónicas en ruso en CPU con INT8, integrable en pipelines de análisis de sentimiento o extracción de entidades sobre el texto resultante.
- Búsqueda por voz en aplicaciones web: la exportación ONNX con soporte WebGPU permite ejecutar ASR en el navegador sin enviar audio a servidores, útil en aplicaciones con requisitos de privacidad.
- Sistemas de transcripción en tiempo real en edge: con RNN-T y CUDA o TensorRT se pueden alcanzar latencias bajas en estaciones locales; con CTC en CPU se cubren escenarios de bajo coste.
- Archivado y accesibilidad de contenido audiovisual: digitalización de archivos de audio históricos o podcasts en ruso con VAD para gestionar silencios y segmentos largos.
- Integración en servidores de transcripción autoalojados: `onnx-asr` permite desplegar el modelo con `pip install "onnx-asr[cpu,hub]"` y cargarlo con `onnx_asr.load_model`, evitando dependencias pesadas de NeMo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible en cifras concretas; el repositorio ocupa 3,2 GB e incluye las variantes exportadas. La elección de INT8 reduce el tamaño y se recomienda para CPU.
- GPU recomendadas: no disponible de forma específica; la librería soporta CUDA y TensorRT, por lo que sirven GPUs NVIDIA compatibles con dichos proveedores. El soporte FP16 mixto está pensado para inferencia en CUDA.
- Cabe en GPU de consumo: no disponible como afirmación explícita; la disponibilidad de proveedores CUDA/WebGPU/MLX en `onnx-asr` permite usar GPUs de consumo compatibles, pero no se especifican modelos concretos.
- Opciones de despliegue: `onnx-asr` (CPU por defecto), CUDAExecutionProvider, TensorRT, WebGPU y MLX; integración con Silero VAD.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx | Ruso | FastConformer híbrida (CTC + RNN-T) | ONNX | CC-BY-4.0 | Hugging Face (921 descargas) |
| nvidia/stt_ru_fastconformer_hybrid_large_pc | Ruso | FastConformer híbrida (CTC + RNN-T) | Checkpoint NeMo | no disponible en la información | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer comparaciones de rendimiento.

## Limitaciones y advertencias
- El modelo solo está entrenado para ruso; no debe usarse con otros idiomas.
- Los parámetros totales y activos no están documentados en la información disponible, lo que dificulta estimar requisitos de memoria con precisión.
- La longitud máxima por segmento es de 399 segundos; segmentos más largos o con poca memoria disponible requieren VAD o troceado previo.
- Los decodificadores CTC y RNN-T se cargan con identificadores distintos y tienen compensaciones de precisión y velocidad no cuantificadas en la información disponible.
- Riesgo de alucinación en audio ruidoso, con música o con habla solapada: no se documentan métricas de robustez ni de tasas de error por condición acústica.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución correspondiente al autor del modelo y al modelo base de NVIDIA.
- El modelo se distribuye como exportación ONNX para `onnx-asr`; no es un checkpoint utilizable directamente en NeMo sin conversión inversa.
- La cuantización INT8 presenta una regresión corregida el 23 de diciembre de 2026 en CPUs sin VNNI; versiones anteriores pueden mostrar menor precisión en esas CPUs.

## Enlaces
- Hugging Face: https://huggingface.co/istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx
- Modelo base: https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Guía de conversión de NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior del export: https://huggingface.co/istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx/tree/onnx-asr-v0.13
