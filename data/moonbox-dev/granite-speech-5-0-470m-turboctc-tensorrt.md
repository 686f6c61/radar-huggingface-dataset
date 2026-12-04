# moonbox-dev/granite-speech-5.0-470m-turboctc-TensorRT

## Resumen

Granite Speech 5.0 TurboCTC TensorRT es una compilación del modelo de reconocimiento automático del habla (ASR) Granite Speech 5.0 TurboCTC de IBM, empaquetada como motores TensorRT por el usuario moonbox-dev para GPUs NVIDIA RTX. El modelo base es un reconocedor conformer-CTC de 470 millones de parámetros que transcribe audio mono de 16 kHz en inglés, francés, alemán, español, portugués, italiano y japonés, con puntuación y mayúsculas. Esta versión no altera los pesos ni la arquitectura: traduce el grafo ONNX del modelo original a motores TensorRT de precisión fp16, de modo que la inferencia se ejecuta sin PyTorch.

La relevancia de esta ficha está en el empaquetado: el motor es compatible a nivel de hardware (Ampere y posteriores, es decir, RTX 30, 40 y 50) y a nivel de versión (cualquier TensorRT 10.x desde la 10.13 mediante su runtime ligero), por lo que no requiere recompilación por GPU. Incluye un runner mínimo en numpy más Polygraphy y un pipeline que conserva en numpy la extracción de características y la decodificación CTC voraz. El resultado es un artefacto de 1,1 GB que reproduce prácticamente la precisión del build ONNX de referencia.

El modelo resuelve el despliegue de ASR de alta precisión en GPUs de consumo con una latencia muy baja: el benchmark reporta un factor de tiempo real (RTF) de 0,0038-0,0040 y un WER del 1,39 % en LibriSpeech test-clean. Es una opción adecuada para transcripción en tiempo real, subtitulado y pipelines de voz donde el coste de infraestructura importa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con cabeza CTC (modelo base); motor TensorRT del grafo ONNX |
| Parámetros totales | 470 M (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de hasta 40 s por segmento (T de 5 a 2000 frames de 20 ms) |
| Tipos de cuantización | fp16 en este repositorio (no hay int8 por requerir calibración); los builds ONNX int8 e int4 del autor original pasan el mismo benchmark |
| Idiomas soportados | Inglés, francés, alemán, español, portugués, italiano y japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | Motor TensorRT (`model.engine`), más `tokenizer.json`, `mel_filters.npy` y scripts Python |
| Entrada | `input_features` [1, T, 320] y `attention_mask` [1, T]; audio mono a 16 kHz |
| Salida | `logits` [1, T, vocabulario + blank] |
| Librería | tensorrt |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo base es un reconocedor conformer-CTC de 470 M de parámetros. La arquitectura conformer combina bloques de atención multi-cabeza con convoluciones y módulos feed-forward, y aquí se acopla a una cabeza CTC que permite decodificación voraz sin modelo de lenguaje externo. La entrada son tramas log-mel apiladas por pares de 20 ms cada una, lo que da una representación de 320 dimensiones por frame; el motor acepta entre 5 y 2000 frames, es decir, hasta 40 segundos de audio por segmento.

Esta versión concreta no entrena ni ajusta nada: parte del modelo `ibm-granite/granite-speech-5.0-470m-turboctc` en la revisión `b8e0718e5b` y construye cada motor con el builder de TensorRT a partir del grafo ONNX publicado por Moonbox de la misma precisión. El motor es de tipado fuerte: cada tensor conserva la precisión que le asigna el grafo ONNX, de modo que el motor fp16 computa exactamente lo que computa el build ONNX fp16. La extracción de características de `GraniteSpeech5FeatureExtractor` y la decodificación CTC voraz permanecen en numpy, fuera del motor. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.
- Transcripción con puntuación y mayúsculas, sin postprocesado adicional.
- Entrada de audio mono a 16 kHz; otras frecuencias se remuestrean con soxr.
- Procesamiento de segmentos de hasta 40 segundos por inferencia (T de 5 a 2000 frames).
- Decodificación CTC voraz integrada en el pipeline, sin necesidad de modelo de lenguaje.
- Ejecución sin PyTorch: solo TensorRT, Polygraphy, numpy, tokenizers y soundfile.
- Compatibilidad de hardware con Ampere y posteriores (RTX 30, 40 y 50) y de versión con TensorRT 10.x desde la 10.13.
- No soporta tool calling, agentes, visión, audio de salida ni modo de razonamiento; es un modelo puramente ASR.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el RTF de 0,0038-0,0040 permite procesar audio muy por encima de la velocidad de reproducción en una RTX 30, por lo que se puede transcribir en streaming por segmentos de hasta 40 s.
- Subtitulado automático multilingüe: al cubrir siete idiomas con puntuación y mayúsculas, sirve para generar subtítulos listos para publicar sin un paso de normalización adicional.
- Atención al cliente con voz: se puede integrar como capa ASR en un pipeline de agentes conversacionales, transcribiendo la entrada del usuario antes de pasarla a un LLM.
- Archivado y búsqueda de grabaciones: transcripción por lotes de audio histórico en GPUs de consumo, con un motor que no requiere recompilación entre máquinas RTX 30, 40 y 50.
- Documentación clínica o legal dictada: la precisión reportada (WER 1,39 % en LibriSpeech test-clean) y la salida con puntuación reducen la corrección manual en dictados.
- Despliegue en el borde con GPUs de consumo: el motor de 1,07 GB cabe en GPUs de gama media y evita depender de PyTorch, lo que simplifica la imagen de contenedor y el arranque en producción.
- Preprocesado de voz para pipelines de datos: generación de transcripciones a gran escala en inglés y lenguas europeas para entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

Los datos proceden del benchmark del propio autor: 400 clips de LibriSpeech test-clean, decodificación voraz, sobre una RTX 3080 Laptop GPU. La métrica es el WER contra la referencia y la coincidencia de transcripciones con el build ONNX fp16.

| Modelo / build | WER | Transcripciones idénticas al build ONNX |
|---|---|---|
| Original (GraniteSpeech5ForCTC, fp32 en CUDA) | 1,36 % | - |
| ONNX fp16 (CUDA) | 1,38 % | - |
| TensorRT fp16 (este repositorio) | 1,39 % | 396 de 400 |

En velocidad, sobre los primeros 100 clips medidos en el mismo proceso, el motor TensorRT iguala al build ONNX: RTF de 0,0038-0,0040 frente a 0,0040, incluyendo la extracción de características en el pipeline completo. El autor señala que la mayor parte de ese tiempo se consume fuera de la red neuronal. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el motor fp16 ocupa 1,07 GB en disco; en ejecución se añade el espacio de activaciones para T de hasta 2000 frames, no cuantificado en la información disponible.
- GPUs compatibles: Ampere y posteriores, es decir, RTX 30, 40 y 50 series. El motor se construyó y midió en una RTX 3080 Laptop GPU.
- Cabe en GPU de consumo: sí, en cualquier RTX 30 o superior.
- Software: TensorRT 10.x desde la 10.13 (`tensorrt-cu12` o `tensorrt-lean-cu12`), Polygraphy, numpy, tokenizers y soundfile; soxr para frecuencias distintas de 16 kHz.
- Despliegue: el repositorio incluye `trt_runner.py` (runner numpy más Polygraphy) y `pipeline_trt.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0038-0,0040 en RTX 3080 Laptop, lo que equivale a procesar aproximadamente 250-260 segundos de audio por segundo de cómputo en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 TurboCTC TensorRT (este) | 470 M | 7 | Hasta 40 s por segmento | Apache-2.0 | Motor TensorRT fp16 |
| Granite Speech 5.0 TurboCTC (original IBM) | 470 M | 7 | Hasta 40 s por segmento | Apache-2.0 | Pesos transformers / ONNX |
| Build ONNX fp16 de Moonbox | 470 M | 7 | Hasta 40 s por segmento | Apache-2.0 | ONNX fp16, int8 e int4 |

La comparación con otros modelos ASR de la misma categoría (Whisper, Parakeet u otros) no está disponible en la información proporcionada, por lo que no se incluyen datos de rendimiento cruzados.

## Limitaciones y advertencias

- Solo reconoce siete idiomas; no cubre otras lenguas ni code-switching documentado.
- La entrada debe ser mono a 16 kHz; otras frecuencias requieren remuestreo con soxr.
- Los segmentos superiores a 40 segundos deben dividirse antes de la inferencia.
- No hay motor int8 en este repositorio: TensorRT requiere activaciones calibradas para int8, y el autor remite a los builds ONNX int8 e int4 para archivos más pequeños.
- El motor está compilado para Ampere o posterior; no funciona en GPUs anteriores a la serie RTX 30.
- La compatibilidad de versión exige TensorRT 10.x desde la 10.13; versiones anteriores no están soportadas.
- El WER y el RTF reportados proceden de LibriSpeech test-clean en una RTX 3080 Laptop; el rendimiento en otros dominios acústicos, idiomas o hardware puede diferir.
- No se documentan sesgos específicos del modelo original ni tasas de alucinación en la información disponible.
- La licencia Apache-2.0 del modelo original se aplica a estos archivos derivados; se permite uso comercial con las condiciones de dicha licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/granite-speech-5.0-470m-turboctc-TensorRT
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Referencia arXiv citada en las etiquetas: arxiv:2609.20104 (no se dispone de URL verificada en la información proporcionada)
