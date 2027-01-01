# ideaplexa/parakeet-ultra-onnx-u8

## Resumen

Parakeet Ultra ONNX U8 es una conversión a ONNX con cuantización selectiva INT8 del modelo de reconocimiento automático del habla Parakeet Ultra de Moondream (M87 Labs), que a su vez se basa en la arquitectura NVIDIA Parakeet TDT 0.6B V3. El paquete lo publica ideaplexa (Voicetypr) como derivado optimizado para inferencia en CPU a través del cargador TDT de parakeet-rs, sin entrenamiento ni ajuste adicional por su parte. Ocupa 0,9 GB en el repositorio y se distribuye en tres ficheros que suman 948.100.405 bytes.

El modelo resuelve transcripción de voz a texto con marcas de tiempo a nivel de palabra, manteniendo el frontend y el chunking de la versión V3 de NVIDIA y los 8.192 identificadores de tokenizer no vacíos de dicha versión. Su relevancia radica en que permite ejecutar un modelo ASR tipo TDT de 0,6B parámetros en CPU con cuantización mixta (matrices seleccionadas en INT8, resto en FP32) y una degradación de velocidad mínima frente al control.

La evaluación publicada por el autor cubre 100 clips del conjunto público Google FLEURS (25 en inglés, alemán, español y polaco) y reporta un WER bruto de 5,24–5,29 % frente al 8,77–8,94 % de un export INT8 público de Parakeet TDT 0.6B v3 usado como control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) sobre arquitectura NeMo V3, convertida a ONNX |
| Parametros totales | No disponible de forma explícita; el modelo base es Parakeet TDT 0.6B V3 (aproximadamente 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización dinámica selectiva INT8 en un subconjunto de matrices de pesos; resto en FP32 |
| Idiomas soportados | No disponible de forma oficial en la ficha; evaluado en inglés, alemán, español y polaco |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (tres ficheros, 948.100.405 bytes en total, con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo es un transducer TDT (Token-and-Duration Transducer) de la familia Parakeet de NVIDIA, en su variante V3 de 0,6B parámetros, sobre la que Moondream/M87 Labs publicó el checkpoint Parakeet Ultra. Voicetypr mapeó 723 tensores ASR a la arquitectura NeMo V3 con comprobaciones de forma, expandiendo tensores F16/F32 de origen a F32 para la exportación, y omitió seis tensores separados de la cabeza VAD. Se conservan dos buffers del frontend V3 procedentes del checkpoint de NVIDIA en la revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`.

La conversión se realizó mediante NeMo a ONNX y aplica cuantización dinámica INT8 únicamente a un conjunto seleccionado de matrices de pesos, manteniendo el resto en FP32. No se usó habla de calibración adicional ni entrenamiento posterior. El tokenizer y el vocabulario no se modifican. El autor advierte explícitamente de que no se reclama equivalencia numérica con Photon ni equivalencia de formato largo con Photon/VAD.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo offline con salida de transcripción.
- Marcas de tiempo a nivel de palabra (`word timestamps`), activadas en las pruebas publicadas.
- Carga directa mediante el cargador TDT sin cambios de parakeet-rs (versión 0.3.8 verificada).
- Inferencia en CPU con el execution provider de Microsoft ONNX Runtime 1.28.0 / API 28 y `ort` 2.0.0-rc.13.
- Manejo de números en la transcripción: la evaluación reporta WER con normalización numérica (expansión de dígitos a cardinales por idioma).
- Compatibilidad de vocabulario con Parakeet TDT 0.6B V3 (8.192 identificadores no vacíos).
- No se documentan capacidades de traducción, diarización, detección de voz (la cabeza VAD se omite) ni tool calling.

## Casos de uso

- Subtitulado y transcripción de audio en servidores sin GPU: el paquete ONNX INT8 se ejecuta con ONNX Runtime en CPU y produce marcas de tiempo por palabra, útiles para generar ficheros SRT o VTT.
- Procesamiento por lotes de grabaciones en infraestructura cloud de CPU (por ejemplo, instancias AMD EPYC): el autor reporta una relación de tiempo de procesamiento/audio de 0,08332 con dos hilos intra-op, adecuada para pipelines de transcripción masiva.
- Transcripción en portátiles y equipos de escritorio con CPU: en un Ryzen 7 5825U con ocho hilos intra-op se midió una relación procesamiento/audio de 0,0759, lo que permite dictado y notas de voz sin GPU dedicada.
- Integración en aplicaciones de escritorio o herramientas CLI mediante el cargador TDT de parakeet-rs, que carga el paquete de tres ficheros sin modificaciones.
- Evaluación comparativa de calidad ASR en cuatro idiomas (inglés, alemán, español y polaco) usando el conjunto público Google FLEURS como referencia reproducible.
- Despliegue en entornos con requisitos de atribución abierta: la licencia CC-BY-4.0 permite uso comercial siempre que se preserve la atribución a Moondream/M87 Labs, NVIDIA y Voicetypr, junto con el enlace de licencia y el aviso de modificaciones.
- Prototipado de funcionalidades de voz en entornos con memoria limitada: el paquete completo ocupa menos de 1 GB en disco y no requiere VRAM.

## Benchmarks y rendimiento

Evaluación sobre 100 clips del conjunto público Google FLEURS (25 por idioma: inglés, alemán, español y polaco), con marcas de tiempo por palabra activadas. El control es un export INT8 público ampliamente usado de Parakeet TDT 0.6B v3.

| Ejecución | WER bruto candidato | WER bruto control | WER normalizado candidato | WER normalizado control | Tiempo de procesamiento |
|---|---:|---:|---:|---:|---|
| Linux AMD EPYC cloud, 2 hilos intra-op | 5,29 % | 8,94 % | 5,32 % | 8,61 % | Relación procesamiento/audio 0,08332 frente a 0,08025 del control previo (ratio 1,038; no es una medición emparejada nueva) |
| Windows Ryzen 7 5825U, 8 hilos intra-op | 5,24 % | 8,77 % | 5,37 % | 8,48 % | Relación procesamiento/audio emparejada 0,0759 frente a 0,0844 (ratio 0,899) |

Notas de medición publicadas por el autor: el WER bruto aplica NFKC, minúsculas, eliminación de puntuación y símbolos, y distancia de edición a nivel de palabra sobre 2.270 palabras de referencia; el WER normalizado expande dígitos enteros a cardinales por idioma en ambos lados (2.310 palabras) y no es una normalización inversa contextual completa. La salida empaquetada en cloud con un hilo coincide con la conversión original de dos hilos en 100 de 100 clips. El export selectivo FP32-conv v3 del propio autor obtiene 5,73 % en el mismo benchmark. Los tiempos son de procesamiento, no de extremo a extremo de la aplicación. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 948.100.405 bytes para los tres ficheros del modelo, más el fichero `SHA256SUMS` de acompañamiento; el repositorio completo ocupa 0,9 GB.
- VRAM: no requiere GPU; el paquete está diseñado para inferencia en CPU con el execution provider de ONNX Runtime. No se publica consumo de RAM.
- GPU recomendadas: no disponibles; el autor solo documenta ejecución en CPU (AMD EPYC en cloud y Ryzen 7 5825U en Windows).
- Despliegue: ONNX Runtime 1.28.0 (API 28) con `ort` 2.0.0-rc.13 y parakeet-rs 0.3.8 mediante su cargador TDT sin cambios. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR ONNX de este tipo.
- Latencia y throughput: relaciones procesamiento/audio de 0,08332 (EPYC, 2 hilos intra-op, ratio 1,038 frente al control previo) y 0,0759 (Ryzen 7 5825U, 8 hilos intra-op, ratio 0,899 frente al control). En la configuración cloud con un inter-op thread, la salida coincide con la conversión original de dos hilos en 100 de 100 clips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS 100 clips, bruto) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| ideaplexa/parakeet-ultra-onnx-u8 (este) | ~0,6B (base Parakeet TDT 0.6B V3) | No disponible | 5,29 % (Linux EPYC) / 5,24 % (Ryzen 5825U) | CC-BY-4.0 | ONNX INT8 selectivo, 948 MB |
| Export INT8 público de Parakeet TDT 0.6B v3 (control) | ~0,6B | No disponible | 8,94 % (Linux) / 8,77 % (Windows) | No disponible en la información | ONNX INT8 |
| Export selectivo FP32-conv v3 del autor | ~0,6B | No disponible | 5,73 % | No disponible en la información | ONNX |
| moondream/parakeet-ultra (modelo base, revisión 73175eb7) | ~0,6B | No disponible | No disponible | No disponible en la información | safetensors (`model.safetensors`, SHA-256 c9608f36…) |

## Limitaciones y advertencias

- La evaluación se limita a 100 clips de cuatro idiomas de Google FLEURS; el autor indica explícitamente que los resultados no constituyen una garantía universal de precisión ni de velocidad.
- La conversión no reclama equivalencia numérica con Photon ni equivalencia de formato largo con Photon/VAD; se omiten seis tensores de la cabeza VAD, por lo que no hay detección de voz integrada.
- El frontend y el chunking son los de NVIDIA V3, con dos buffers retenidos del checkpoint de NVIDIA en la revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`; el comportamiento en audio de formato largo no está verificado frente al modelo original.
- La cuantización INT8 es dinámica y selectiva, sin habla de calibración; la precisión puede variar en dominios distintos de los cuatro idiomas evaluados.
- La licencia CC-BY-4.0 exige preservar la atribución a Moondream/M87 Labs y NVIDIA, el enlace de licencia y el aviso de modificaciones al redistribuir; no implica respaldo de los creadores originales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- No se publican datos de consumo de memoria RAM, latencia extremo a extremo ni rendimiento en GPU.
- El WER normalizado publicado no es una normalización inversa contextual completa, lo que limita la comparabilidad directa con métricas de otros trabajos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ideaplexa/parakeet-ultra-onnx-u8
- Modelo base Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra/tree/73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b
- Colección Voicetypr Optimized ASR Models: https://huggingface.co/collections/ideaplexa/voicetypr-optimized-asr-models-6b36e867852378cf860418fd
- Sitio de Voicetypr (IdeaPlexa): https://voicetypr.com
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Conjunto de evaluación Google FLEURS: no disponible como enlace en la información proporcionada
- Repositorio parakeet-rs: no disponible como enlace en la información proporcionada
