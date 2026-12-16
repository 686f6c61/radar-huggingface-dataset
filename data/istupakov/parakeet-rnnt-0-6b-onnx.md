# istupakov/parakeet-rnnt-0.6b-onnx

## Resumen

Parakeet RNN-T 0.6B ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet RNN-T 0.6B, publicada por el desarrollador istupakov para su uso con la librería onnx-asr. El modelo original lo desarrolla NVIDIA dentro de la familia NeMo y emplea una arquitectura Conformer con decodificador RNN-T (Recurrent Neural Network Transducer), diseñada para transcribir audio en inglés.

La relevancia de esta ficha radica en que ofrece una alternativa de inferencia portable: al estar exportado a ONNX, puede ejecutarse con múltiples backends (CPU, CUDA, TensorRT, WebGPU, MLX) sin depender del stack completo de NeMo. El repositorio ocupa 3,2 GB e incluye variantes en FP32 e INT8 pre-cuantizada. El modelo base tiene aproximadamente 0,6 mil millones de parámetros y está pensado para transcripción de audio en inglés, con segmentos de hasta 399 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer + decodificador RNN-T (onnx-asr) |
| Parametros totales | ~0,6 mil millones (0.6B, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 399 segundos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizada |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (repo de 3,2 GB) |

## Arquitectura y entrenamiento

El modelo es un export ONNX del checkpoint `nvidia/parakeet-rnnt-0.6b`, que emplea una arquitectura Conformer (transformer combinado con convoluciones) como encoder y un decodificador RNN-T para la transcripción. El decodificador RNN-T permite transcripción end-to-end sin alineamiento forzado, lo que lo hace adecuado para audio continuo. La exportación la realiza la librería onnx-asr, que convierte los pesos de NeMo a grafos ONNX ejecutables por distintos runtimes.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está orientado exclusivamente al inglés y no se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con transcripción de audio a texto.
- Decodificación RNN-T end-to-end, sin necesidad de alineamiento temporal previo.
- Procesamiento de grabaciones largas mediante segmentación de hasta 399 segundos.
- Integración con detección de actividad de voz (VAD), en concreto silero-vad, para obtener marcas de inicio y fin en segundos de cada segmento de habla.
- Ejecución portable en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX (disponibilidad según variante de exportación).
- Cuantización INT8 pre-cuantizada para reducir memoria y acelerar inferencia.
- No se documentan capacidades de tool calling, agentes, visión ni audio multilingüe.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede procesar grabaciones de hasta 399 segundos por segmento y, combinado con silero-vad, devolver cada intervención con sus tiempos de inicio y fin, lo que facilita la generación de actas con marcas temporales.
- Subtitulado de vídeo en inglés: la salida por segmentos con timestamps permite alinear el texto con la pista de audio para generar subtítulos SRT.
- Atención al cliente con análisis de llamadas: al ejecutarse en ONNX sobre CPU, puede desplegarse en servidores sin GPU para transcribir llamadas y alimentar sistemas de análisis de calidad o búsqueda de palabras clave.
- Pipelines de accesibilidad: transcripción de notas de voz o contenido hablado en aplicaciones web mediante el backend WebGPU, sin infraestructura de servidor dedicada.
- Procesamiento por lotes en entornos con recursos limitados: la variante INT8 pre-cuantizada reduce el consumo de memoria, adecuada para transcripción masiva de archivos de audio en máquinas modestas.
- Integración en aplicaciones de escritorio o móviles: al ser ONNX portable y soportar backends como MLX, puede embeberse en herramientas locales de dictado o búsqueda por voz en inglés.
- Generación de datos para entrenamiento de ASR: la salida segmentada con timestamps sirve como pseudoetiquetado de audio no anotado para construir datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,2 GB en disco, por lo que la variante FP32 requiere del orden de varios GB de memoria y la INT8 aproximadamente la mitad. La memoria disponible puede obligar a usar segmentos más cortos que los 399 segundos máximos.
- GPU recomendadas: no disponible en la información proporcionada; la model card menciona aceleración por CUDA y TensorRT, pero no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no se documenta; al ser un modelo de 0,6B y existir variante INT8, es plausible su ejecución en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: librería onnx-asr con backends CPU, CUDA, TensorRT, WebGPU y MLX; instalación mediante `pip install "onnx-asr[cpu,hub]"`; VAD opcional con silero-vad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/parakeet-rnnt-0.6b-onnx | ~0,6B | segmentos hasta 399 s | Ingles | CC-BY-4.0 | ONNX |
| nvidia/parakeet-rnnt-0.6b (base) | ~0,6B | no disponible | Ingles | CC-BY-4.0 (segun el export) | NeMo |
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6B | no disponible | no disponible | no disponible | ONNX |

El modelo base de NVIDIA es la referencia directa: misma arquitectura y tamaño, pero en formato NeMo y sin la portabilidad de ONNX. La versión `parakeet-tdt-0.6b-v2-onnx` se señala en la model card como `new_version`, lo que indica que es la evolución recomendada por el autor del export, aunque no se detallan sus diferencias en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, comportamiento habitual en modelos ASR RNN-T.
- Los segmentos de audio están limitados a 399 segundos; grabaciones más largas requieren segmentación y, preferiblemente, VAD.
- La memoria disponible puede obligar a reducir la longitud de los segmentos por debajo del máximo.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y respetar los términos de la licencia.
- El modelo es un export de terceros (`istupakov`), no publicado por NVIDIA; la calidad de la conversión depende de la herramienta onnx-asr.
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.
- La disponibilidad de backends acelerados (CUDA, TensorRT, WebGPU, MLX) depende de la variante de exportación y no está garantizada para todas.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-rnnt-0.6b-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-rnnt-0.6b
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de conversión NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Nueva versión recomendada: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
