# binarychase/gigaam-v4-onnx

## Resumen

GigaAM v4 ONNX es la exportación en formato ONNX del modelo de reconocimiento automático del habla GigaAM v4, desarrollado originalmente por el equipo de ai-sage (Sber). El modelo está pensado para transcripción de voz en ruso e inglés, y esta versión ONNX la publica el usuario binarychase para su uso con la librería `onnx-asr`, lo que permite desplegarlo en CPU, CUDA, TensorRT, WebGPU o MLX sin depender del framework original.

El repositorio ofrece cuatro variantes (CTC y RNN-T, cada una con cabecera raw y E2E) que comparten el mismo codificador. Las variantes E2E añaden capitalización, puntuación y normalización de texto, mientras que las raw devuelven la transcripción sin procesar. El modelo está cuantizado (INT8, FP16) o en FP32 por defecto, con un repositorio de 3,4 GB.

Su relevancia radica en que permite ejecutar un sistema ASR de calidad en entornos sin GPU y en despliegues locales, con soporte de segmentos de hasta 400 segundos y VAD integrado para grabaciones largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador compartido con cabeceras CTC y RNN-T (raw y E2E) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | Segmentos de audio de hasta 400 segundos |
| Tipos de cuantización | FP32 (por defecto), FP16 (CUDA), INT8 (CPU), TensorRT FP16 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

GigaAM v4 es un modelo de reconocimiento del habla con un codificador común y decodificadores alternativos basados en CTC y RNN-T. La exportación a ONNX mantiene esa separación: dos decodificadores (CTC y RNN-T) y dos variantes de cada uno (raw y E2E) que comparten codificador. Las cabeceras E2E incorporan puntuación, capitalización y normalización de texto; las raw ofrecen transcripción sin formatear.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card menciona únicamente que se trata de la exportación del checkpoint `ai-sage/GigaAM-v4` y que admite los checkpoints `v4_ctc` y `v4_rnnt` para reconversión. Tampoco se detalla atención lineal ni otras innovaciones técnicas.

## Capacidades

- Reconocimiento automático del habla en ruso e inglés.
- Variantes con cabecera E2E que producen texto con puntuación y capitalización.
- Variantes raw para transcripción literal.
- VAD (Voice Activity Detection) integrado mediante `silero-vad` para procesar grabaciones largas y devolver timestamps de inicio y fin de cada segmento.
- Segmentos de hasta 400 segundos de audio, con posible división adicional según memoria disponible.
- Aceleración hardware opcional: CPU, CUDA, TensorRT, WebGPU y MLX (según variante y proveedor).
- No se documentan capacidades de traducción, diálogo, agentes ni tool calling; el pipeline declarado es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Transcripción de reuniones o entrevistas en ruso: usar la variante E2E RNN-T con VAD de silero para segmentar y generar texto con puntuación y timestamps.
- Subtitulado automático de vídeo en entornos sin GPU: la variante INT8 permite transcripción en CPU con menor consumo de memoria y latencia aceptable.
- Servicio de transcripción API local: desplegar la variante FP16 en CUDA o TensorRT para servir transcripciones a aplicaciones internas sin salir del servidor.
- Archivo de llamadas de atención al cliente: procesar grabaciones largas de hasta 400 segundos por segmento con timestamps para indexar por tiempo.
- Investigación en ASR multilingüe ruso-inglés: utilizar el modelo como referencia de línea base al comparar con otros ASR en esos idiomas.
- Integración en pipelines de audio batch: usar la librería `onnx-asr` para cargar el modelo y procesar directorios completos de audio con cuantización INT8 en CPU.
- Aplicaciones en tiempo real o cuasi-real: usar la variante RNN-T con proveedor de ejecución GPU o WebGPU reduciendo la latencia respecto a FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, MMLU ni HumanEval u otros resultados comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: CUDA y TensorRT 10 soportados oficialmente; también WebGPU y MLX (disponibilidad según variante). No se indican modelos concretos de GPU.
- Uso en GPU de consumo: soportado mediante CUDA o TensorRT, pero no se especifica qué modelos de consumidor caben.
- Uso en CPU: variante INT8 recomendada; se corrigió una regresión de precisión INT8 en CPUs sin VNNI el 23 de diciembre de 2026.
- Despliegue: librería `onnx-asr` con proveedores CPU, CUDA, TensorRT, WebGPU, MLX. VAD opcional con `silero-vad`.
- Latencia y throughput: no disponibles. La model card sólo indica que TensorRT con `trt_fp16_enable=True` reduce el consumo de memoria en grabaciones largas.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se enumeran modelos ASR comparables ni sus especificaciones.

## Limitaciones y advertencias

- Sólo se declaran soporte para ruso e inglés; no se documentan otros idiomas.
- La segmentación máxima es de 400 segundos por segmento; audio superior requiere dividir o usar VAD.
- En CPUs sin VNNI hubo una regresión de precisión con INT8 que se corrigió el 23 de diciembre de 2026; conviene usar la versión más reciente.
- La precisión y el rendimiento dependen fuertemente del proveedor de ejecución elegido (CPU, CUDA, TensorRT, WebGPU, MLX).
- No se documentan sesgos, tasas de alucinación ni evaluación comparativa de calidad.
- La licencia MIT de esta exportación proviene del repositorio; el modelo base tiene su propia licencia que debe verificarse en `ai-sage/GigaAM-v4` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial comunitario que permita validar calidad.

## Enlaces

- Hugging Face: https://huggingface.co/binarychase/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Librería onnx-asr (GitHub): https://github.com/istupakov/onnx-asr
- Documentación de instalación y aceleración hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Guía de conversión: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
- Versión anterior: https://huggingface.co/istupakov/gigaam-v4-onnx/tree/onnx-asr-v0.13
