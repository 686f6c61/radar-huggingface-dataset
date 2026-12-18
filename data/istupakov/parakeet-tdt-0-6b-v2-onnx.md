# istupakov/parakeet-tdt-0.6b-v2-onnx

## Resumen

Parakeet TDT 0.6B v2 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v2, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El modelo original emplea una arquitectura NeMo Conformer-TDT (Token-and-Duration Transducer) con aproximadamente 0,6 mil millones de parámetros y está especializado en transcripción de inglés con puntuación y capitalización automáticas.

La relevancia de esta versión radica en que permite ejecutar el modelo sin depender del stack de NeMo, mediante ONNX Runtime con soporte para CPU, CUDA, TensorRT, WebGPU y MLX. Incluye cuantizaciones FP32, INT8 y FP16 mixta, lo que facilita el despliegue en entornos de producción con distintos presupuestos de cómputo. La versión de diciembre de 2026 mejora la precisión de transcripción e incorpora la cuantización INT8 optimizada y el soporte FP16 mixto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixto |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v2, un modelo de reconocimiento del habla basado en Conformer con decodificación TDT (Token-and-Duration Transducer). Esta variante de transducer predice conjuntamente tokens y su duración, lo que permite emitir varios tokens por paso de decodificación y mejora la eficiencia frente a transducers clásicos. La exportación a ONNX conserva la arquitectura del modelo original y añade variantes cuantizadas (INT8 y FP16 mixta) generadas mediante el flujo de conversión de NeMo documentado por el autor.

No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original de NVIDIA está entrenado para inglés y produce transcripciones con puntuación y capitalización automáticas.

## Capacidades

- Reconocimiento automático del habla en inglés con puntuación y capitalización automáticas.
- Procesamiento de grabaciones largas mediante segmentación de hasta 399 segundos por segmento.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para transcribir segmentos de habla y obtener marcas temporales de inicio y fin en segundos.
- Ejecución en CPU, CUDA, TensorRT, WebGPU y MLX según la variante de exportación y los proveedores de ONNX Runtime disponibles.
- Tres niveles de precisión: FP32 por defecto, INT8 recomendado para CPU y FP16 mixto para CUDA.
- No soporta tool calling, agentes, visión, audio generativo ni capacidades multimodales más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio en inglés con puntuación automática y, combinado con Silero VAD, devuelve segmentos con marcas temporales, lo que facilita la generación de actas y la búsqueda por intervalos.
- Subtitulado de vídeo y podcasts: la segmentación de hasta 399 segundos por bloque y la salida con tiempos permiten generar subtítulos sincronizados sin postprocesado complejo.
- Atención al cliente y análisis de calidad: transcripción por lotes de grabaciones de call center en CPU con cuantización INT8, reduciendo el coste de infraestructura frente a GPU.
- Dictado y entrada de voz en aplicaciones: despliegue local mediante ONNX Runtime en equipos de escritorio o navegador (WebGPU) para dictado en inglés sin dependencia de servicios en la nube.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos para construir índices de texto searchable, aprovechando el bajo requisito de memoria de la variante INT8.
- Pipelines de accesibilidad: generación automática de transcripciones para contenido audiovisual en inglés dentro de flujos de CI/CD o procesamiento por lotes con `onnx-asr`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~0,6B parámetros, la variante FP32 ocupa del orden de 2,4 GB de pesos; INT8 reduce el tamaño aproximadamente a la cuarta parte y FP16 mixto a la mitad, aunque estos cálculos son estimaciones a partir del número de parámetros y no cifras publicadas por el autor.
- GPU recomendadas: no disponible. El modelo soporta CUDA y TensorRT mediante proveedores de ONNX Runtime; no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM, aunque el autor no publica requisitos mínimos. La variante INT8 está pensada para CPU.
- Opciones de despliegue: `onnx-asr` con ONNX Runtime (CPU, CUDA, TensorRT, WebGPU, MLX); integración con Silero VAD para segmentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v2 ONNX (este) | ~0,6B | Segmentos de hasta 399 s | Ingles | CC-BY-4.0 | ONNX |
| NVIDIA Parakeet TDT 0.6B v2 (original) | ~0,6B | Segmentos de hasta 399 s | Ingles | CC-BY-4.0 | NeMo checkpoint |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | Multilingue | MIT (segun conocimiento general, no verificado en esta busqueda) | no disponible en la informacion |

La comparativa con otros modelos ASR no se puede completar con datos verificados en la información proporcionada; solo se dispone de la relación con el modelo base original de NVIDIA, del que esta ficha es una exportación ONNX cuantizable.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- La longitud máxima por segmento es de 399 segundos; grabaciones más largas requieren segmentación previa o el uso de VAD.
- La memoria disponible puede obligar a usar segmentos más cortos que el máximo teórico.
- Riesgo de errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o vocabulario técnico especializado; no se publican tasas de error (WER) en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir los términos de atribución.
- El modelo es una exportación de terceros (istupakov) del modelo de NVIDIA; la precisión puede diferir ligeramente de la del checkpoint original, especialmente en las variantes cuantizadas.
- No dispone de capacidades de razonamiento, tool calling ni generación de texto; su único propósito es la transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Guía de conversión desde NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior del export: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx/tree/onnx-asr-v0.13
