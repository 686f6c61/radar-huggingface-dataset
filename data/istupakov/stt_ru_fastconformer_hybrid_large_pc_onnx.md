# istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx

## Resumen

`istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx` es una exportación a ONNX del modelo NVIDIA FastConformer-Hybrid Large para reconocimiento automático del habla (ASR) en ruso, publicada por el desarrollador istupakov dentro del ecosistema `onnx-asr`. El modelo original (`nvidia/stt_ru_fastconformer_hybrid_large_pc`) se ha convertido a formato ONNX con el objetivo de facilitar su despliegue en entornos de producción sin depender del framework NeMo, ofreciendo variantes con decodificador CTC y RNN-T, así como cuantizaciones FP32, FP16 e INT8.

La relevancia de esta ficha radica en que permite transcribir audio en ruso con puntuación y capitalización automáticas usando infraestructura ligera (CPU, CUDA, TensorRT, WebGPU, MLX), algo poco común en modelos ASR de calidad para ruso fuera del ecosistema NVIDIA. El repositorio ocupa 2,9 GB e incluye los pesos exportados para la librería `onnx-asr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-Hybrid (Conformer con atención híbrida, cabezas CTC y RNN-T) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 399 segundos por segmento |
| Tipos de cuantizacion | FP32, FP16 (mixta) e INT8 |
| Idiomas soportados | Ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es un FastConformer-Hybrid Large de NVIDIA, una variante de la arquitectura Conformer que combina capas de atención con convoluciones y utiliza atención híbrida para reducir el coste computacional en secuencias de audio largas. El modelo original soporta dos cabezas de decodificación: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer), y esta exportación ONNX mantiene ambas variantes (`nemo-fastconformer-ru-ctc` y `nemo-fastconformer-ru-rnnt`).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta exportación no incluye esos datos y solo remite al modelo base de NVIDIA. La innovación técnica destacable de esta ficha es la propia conversión a ONNX con soporte para múltiples proveedores de ejecución (CPU, CUDA, TensorRT, WebGPU, MLX) y cuantizaciones optimizadas, incluyendo una exportación FP16 mixta que mantiene las entradas y salidas del modelo en sus tipos originales.

## Capacidades

- Reconocimiento automático del habla en ruso con puntuación y capitalización automáticas.
- Dos modos de decodificación: CTC y RNN-T, seleccionables mediante el ID de modelo en `onnx_asr.load_model()`.
- Procesamiento de grabaciones largas mediante segmentación de hasta 399 segundos por segmento.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para transcribir segmentos de habla con marcas de inicio y fin en segundos.
- Ejecución en múltiples backends de hardware: CPU, CUDA, TensorRT, WebGPU y MLX.
- Cuantización INT8 recomendada para inferencia en CPU y FP16 mixta para CUDA.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo puede procesar grabaciones largas dividiéndolas en segmentos de hasta 399 segundos y, con Silero VAD, separar automáticamente los turnos de habla con marcas temporales, lo que facilita la generación de actas con puntuación y capitalización correctas.
- Subtitulado automático de vídeo en ruso: la exportación ONNX permite ejecutar la transcripción en CPU o GPU dentro de pipelines de postproducción, generando subtítulos con puntuación sin depender de servicios en la nube.
- Atención al cliente y análisis de calidad: se puede desplegar en servidores con CPU usando la cuantización INT8 para transcribir llamadas grabadas y alimentar sistemas de análisis de sentimiento o cumplimiento normativo.
- Archivado y búsqueda de contenido audiovisual en ruso: transcripción masiva de archivos de audio para indexar y hacer buscable el contenido hablado en bibliotecas o mediatecas.
- Integración en aplicaciones de escritorio o navegador: gracias al soporte de WebGPU y MLX, el modelo puede ejecutarse localmente en entornos sin GPU dedicada o en dispositivos Apple, habilitando dictado por voz en ruso.
- Pipelines de datos para entrenamiento de modelos: transcripción de corpus de audio en ruso para generar datasets etiquetados o para evaluar la calidad de grabaciones en proyectos de investigación.
- Sistemas de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos donde se hable ruso, usando la variante RNN-T o CTC según el equilibrio entre latencia y precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,9 GB en disco, por lo que la variante FP32 requiere aproximadamente esa cifra de memoria, la FP16 alrededor de la mitad y la INT8 una cuarta parte (estimaciones basadas en el tamaño del repo, no confirmadas por el autor).
- GPU recomendadas: no se especifican modelos concretos; el autor menciona soporte para CUDA y TensorRT, lo que permite usar GPUs NVIDIA (A100, H100, RTX 4090, etc.) mediante `CUDAExecutionProvider`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM en cuantización INT8 o FP16, aunque el dato exacto no está confirmado.
- Opciones de despliegue: `onnx-asr` (librería principal), con proveedores de ejecución CPU, CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx | no disponible | Segmentos de hasta 399 s | Ruso | CC-BY-4.0 | ONNX |
| nvidia/stt_ru_fastconformer_hybrid_large_pc (modelo base) | no disponible | no disponible | Ruso | CC-BY-4.0 | NeMo (.nemo) |
| Otros modelos ASR rusos (p. ej. Whisper large-v3) | no disponible en la informacion proporcionada | 30 s por ventana | Multilingüe | MIT (Whisper) | Safetensors / GGUF / ONNX |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada; el modelo base de NVIDIA es el único comparable directo documentado.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para ruso; no soporta otros idiomas.
- No se han publicado métricas de benchmarks (WER, CER) en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.
- La longitud máxima por segmento es de 399 segundos; grabaciones más largas requieren segmentación previa o el uso de VAD, y la memoria disponible puede obligar a usar segmentos más cortos.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero es necesario verificar las condiciones del modelo base de NVIDIA (`nvidia/stt_ru_fastconformer_hybrid_large_pc`) por si impone restricciones adicionales.
- Al ser una exportación de terceros, la calidad de la conversión a ONNX y de las cuantizaciones depende del autor de la exportación; el autor indica que la versión de diciembre de 2026 mejora la precisión y la cuantización INT8 respecto a versiones anteriores.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en dominios específicos (acentos, ruido, jerga técnica).
- El modelo no incluye capacidades de razonamiento, tool calling ni generación de texto; su uso está limitado a transcripción de audio.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx
- Modelo base: https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión desde NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior del repositorio (onnx-asr-v0.13): https://huggingface.co/istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx/tree/onnx-asr-v0.13
