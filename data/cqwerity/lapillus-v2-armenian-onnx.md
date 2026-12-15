# cqwerity/lapillus-v2-armenian-onnx

## Resumen

Lapillus-v2 (Eastern Armenian) ONNX es una exportación en formato ONNX de la rama RNN-T del modelo davitlive5/Lapillus-v2, un sistema de reconocimiento automático del habla (ASR) de 115 millones de parámetros basado en la arquitectura FastConformer híbrida RNN-T/CTC, especializado en armenio oriental. El modelo original deriva a su vez de stt_hy_fastconformer_hybrid_large_pc de NVIDIA, y esta versión ha sido publicada por el usuario cqwerity con el objetivo de facilitar su despliegue en entornos de inferencia basados en ONNX Runtime.

La relevancia de esta ficha radica en que el armenio oriental es un idioma con recursos limitados en el ecosistema ASR open source, y disponer de una exportación ONNX cuantizada a int8 reduce la barrera de integración en producción: no requiere el framework NeMo completo para la inferencia, sino únicamente ONNX Runtime, lo que simplifica el despliegue en servidores, dispositivos periféricos o pipelines de audio en tiempo real.

El repositorio ocupa aproximadamente 0,6 GB e incluye pesos en FP32 y en int8 dinámico (QUInt8), sin reentrenamiento: los pesos subyacentes son idénticos a los del modelo original. La licencia es CC BY 4.0, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T/CTC (exportado solo rama RNN-T) |
| Parametros totales | 115 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana dependiente de la longitud de audio de entrada) |
| Tipos de cuantizacion | FP32 y int8 dinámico (QUInt8) con ONNX Runtime |
| Idiomas soportados | Armenio oriental (hy) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder y decoder/joint separados, en FP32 e int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer híbrida RNN-T/CTC desarrollada por NVIDIA, que combina un encoder Conformer con atención de profundidad y convoluciones de submuestreo para procesar características log-mel de 80 bins. La exportación ONNX conserva únicamente la rama RNN-T: un grafo de encoder que recibe `audio_signal` con forma [B, 80, T] y `length`, y un grafo combinado decoder/joint que recibe `encoder_outputs`, `targets`, `target_length` y dos estados LSTM. El vocabulario es de 1024 tokens con el blank en el id 1024.

No se ha realizado reentrenamiento en esta exportación: los pesos son los del modelo davitlive5/Lapillus-v2, que a su vez deriva de stt_hy_fastconformer_hybrid_large_pc de NVIDIA. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización int8 se realizó con cuantización dinámica de ONNX Runtime (QUInt8).

## Capacidades

- Reconocimiento automático del habla (ASR) en armenio oriental, con salida de transcripción a nivel de token.
- Decodificación RNN-T con estados LSTM internos, adecuada para audio de duración variable.
- Funciona con características log-mel de 80 bins, estándar en pipelines de audio.
- Exportación ONNX que permite inferencia con ONNX Runtime sin dependencia de NeMo.
- Cuantización int8 dinámica para reducir huella de memoria y acelerar inferencia en CPU.
- No soporta tool calling, agentes, visión, audio generativo ni capacidades multimodales: es un modelo puramente ASR.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de audio en armenio oriental en servicios de subtitulado: el modelo puede procesar ficheros de audio y generar transcripciones con el vocabulario de 1024 tokens, integrándose en pipelines de post-procesado para subtítulos.
- Atención al cliente en armenio: permite transcribir llamadas o mensajes de voz para su posterior análisis o enrutamiento, gracias a la inferencia ONNX que puede desplegarse en servidores modestos.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones en armenio para indexación y búsqueda textual posterior.
- Integración en aplicaciones móviles o embebidas: la versión int8 y el formato ONNX facilitan el despliegue en dispositivos con recursos limitados mediante ONNX Runtime.
- Accesibilidad: generación de subtítulos automáticos para vídeos o directos en armenio oriental.
- Análisis de llamadas y compliance: transcripción de grabaciones para auditoría o detección de palabras clave en entornos regulados.
- Pipelines de datos para entrenamiento de modelos de lenguaje en armenio: generación de corpus transcritos a partir de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 115 millones de parámetros; en FP32 ocupa aproximadamente 460 MB de pesos, y en int8 alrededor de 115 MB. La memoria total dependerá de la longitud del audio y del tamaño de batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo es lo bastante pequeño para funcionar en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con los grafos `hy-encoder.onnx` y `hy-decoder_joint.onnx` (o sus versiones `.int8.onnx`). No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lapillus-v2 ONNX (este) | 115M | No disponible | No disponible | CC BY 4.0 | Hugging Face (ONNX) |
| davitlive5/Lapillus-v2 | 115M | No disponible | No disponible | CC BY 4.0 | Hugging Face (NeMo) |
| nvidia/stt_hy_fastconformer_hybrid_large_pc | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (NeMo) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en armenio oriental (hy); no soporta otros idiomas.
- No se han publicado métricas de precisión (WER/CER) en la información disponible, por lo que el rendimiento real en producción debe validarse con datos propios.
- La cuantización int8 dinámica puede introducir una ligera degradación en la precisión de transcripción respecto a FP32; se recomienda evaluar ambos formatos.
- La exportación solo incluye la rama RNN-T; no se ha exportado la rama CTC del modelo híbrido original.
- El vocabulario de 1024 tokens y el blank en id 1024 deben respetarse en la integración; un uso incorrecto del vocabulario producirá salidas erróneas.
- La licencia CC BY 4.0 permite uso comercial con atribución obligatoria a davitlive5 (Lapillus-v2) y NVIDIA (modelo base).
- El modelo no incluye detección de hablantes, puntuación automática ni normalización de texto; estas tareas requieren post-procesado adicional.
- Riesgo de alucinación en transcripciones de audio con ruido o acentos no representados en el entrenamiento; no se dispone de información sobre la composición del dataset para evaluar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/cqwerity/lapillus-v2-armenian-onnx
- Modelo base: https://huggingface.co/davitlive5/Lapillus-v2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
