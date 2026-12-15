# istupakov/gigaam-v3-onnx

## Resumen

GigaAM v3 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM v3, desarrollado originalmente por el equipo de Sber (ai-sage) y empaquetado por el usuario istupakov para su uso con la librería onnx-asr. Está especializado en transcripción de voz en ruso y ofrece variantes con decodificadores CTC y RNN-T, tanto en modo crudo como en modo E2E (con puntuación y normalización de texto).

El modelo resuelve la necesidad de desplegar ASR en ruso en entornos de producción sin depender de frameworks pesados: al estar en ONNX, puede ejecutarse con runtime ligero en CPU, CUDA, TensorRT, WebGPU o MLX. Incluye exportaciones cuantizadas a INT8 y soporte para segmentación de grabaciones largas mediante VAD (detección de actividad de voz), lo que lo hace adecuado para pipelines de transcripción de audio reales.

Su relevancia actual radica en que cubre un nicho poco servido (ASR de alta calidad en ruso) con licencia MIT, lo que permite uso comercial sin restricciones, y con un formato de despliegue portable que facilita su integración en servicios backend, aplicaciones de escritorio y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR (encoder-decoder con decodificadores CTC y RNN-T); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 3.200.319 muestras a 16 kHz por segmento (aproximadamente 200 segundos de audio) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base GigaAM v3 (número de capas, dimensión del encoder, mecanismo de atención, etc.). Lo que sí se conoce es que se trata de un modelo ASR con dos variantes de decodificador: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). Cada variante existe en dos formatos: crudo (sin puntuación ni normalización) y E2E (con puntuación y normalización de texto integradas).

Las exportaciones ONNX en FP32 se generaron con el exportador oficial de GigaAM (repositorio salute-developers/GigaAM) y se empaquetaron para onnx-asr. También se ofrece una exportación INT8 pre-cuantizada para reducir el uso de memoria y acelerar la inferencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en ruso con dos decodificadores: CTC y RNN-T.
- Variantes E2E que incluyen puntuación y normalización de texto en la salida.
- Segmentación de grabaciones largas mediante integración con VAD (por ejemplo, Silero VAD), devolviendo marcas de inicio y fin en segundos por segmento.
- Ejecución en múltiples backends de hardware: CPU, CUDA, TensorRT, WebGPU y MLX (disponibilidad según variante de exportación).
- Cuantización INT8 pre-cuantizada para reducir huella de memoria.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente de transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo puede procesar audio de hasta 200 segundos por segmento y, combinado con VAD, dividir grabaciones largas en fragmentos con marcas temporales, lo que permite generar actas o subtítulos con timestamps.
- Subtitulado automático de vídeo: las variantes E2E producen texto con puntuación y normalización, reduciendo el post-procesado necesario para generar subtítulos legibles en ruso.
- Atención al cliente con análisis de llamadas: permite transcribir grabaciones de centros de contacto para alimentar sistemas de análisis de sentimiento, cumplimiento normativo o búsqueda en archivos de audio.
- Integración en aplicaciones de escritorio o edge: al estar en ONNX y soportar WebGPU/MLX, puede embeberse en apps locales sin depender de servicios en la nube, útil por privacidad y latencia.
- Pipelines de búsqueda sobre archivos de audio: la transcripción con timestamps permite indexar audio y habilitar búsqueda por texto en archivos históricos.
- Sistemas de dictado y accesibilidad: la variante INT8 reduce requisitos de memoria, facilitando su uso en portátiles o dispositivos con recursos limitados para dictado en ruso.
- Procesamiento por lotes en servidores: con CUDA o TensorRT se puede desplegar en backend para transcribir grandes volúmenes de audio de forma asíncrona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,5 GB en total (incluyendo todas las variantes y cuantizaciones). La variante INT8 reduce el consumo frente a FP32.
- GPU recomendadas: no se especifican modelos concretos; se menciona soporte para CUDA y TensorRT, lo que permite usar GPUs NVIDIA (A100, H100, RTX 4090, etc.) según el backend elegido.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con suficiente VRAM para la variante elegida (INT8 reduce el requisito), aunque no se dan cifras exactas.
- Opciones de despliegue: onnx-asr (librería principal), con backends CPU, CUDA, TensorRT, WebGPU y MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas como Whisper (OpenAI) o modelos ASR rusos de otros proveedores. A nivel cualitativo:

| Modelo | Idiomas | Licencia | Formato | Contexto audio |
|---|---|---|---|---|
| GigaAM v3 ONNX | Ruso | MIT | ONNX | ~200 s por segmento |
| Whisper (referencia) | Multilingüe | MIT | PyTorch/ONNX/GGUF | 30 s por ventana |
| Otros ASR rusos | Ruso | variable | variable | no disponible |

La comparación cuantitativa de precisión (WER) no está disponible.

## Limitaciones y advertencias

- Solo soporta ruso; no es multilingüe.
- No se han publicado métricas de benchmarks (WER, etc.) en la información disponible, por lo que el rendimiento real frente a alternativas no está verificado aquí.
- El límite de 200 segundos por segmento implica que grabaciones más largas requieren segmentación con VAD o similar; sin VAD, el audio más largo debe dividirse manualmente.
- La memoria disponible puede obligar a usar segmentos más cortos que el máximo teórico.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio con ruido, solapamiento de voces o acentos no representados en entrenamiento.
- La disponibilidad de aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) depende de la variante de exportación concreta.
- Aunque la licencia es MIT (permite uso comercial), el modelo base es de ai-sage; conviene revisar los términos del modelo original por si hubiera condiciones adicionales no reflejadas en la model card.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-v3-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportador oficial GigaAM: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
