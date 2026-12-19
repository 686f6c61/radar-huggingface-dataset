# diarizeapp/wav2vec2-aligner-ko

## Resumen

`diarizeapp/wav2vec2-aligner-ko` es un export ONNX Runtime en INT8 del modelo `kresnik/wav2vec2-large-xlsr-korean`, preparado específicamente para la tarea de forced alignment (alineamiento forzado) con CTC sobre audio en coreano. Lo publica el usuario `diarizeapp` como parte del proyecto `diarize`, y su propósito es ofrecer una alternativa ligera y portable al checkpoint original de PyTorch para alinear transcripciones con marcas temporales a nivel de token o palabra.

El modelo hereda la arquitectura Wav2Vec2-large de XLSR (representaciones de habla multilingües auto-supervisadas) y se distribuye en un único fichero ONNX cuantizado a INT8 de 361,5 MB, con un vocabulario de 1207 tokens (`blank_id=1204`, `word_sep_id=859`). El repositorio completo ocupa 4,2 GB, aunque el artefacto de inferencia principal es el ONNX INT8.

Su relevancia radica en que permite ejecutar alineamiento forzado en CPU ARM64 con una latencia mediana de 4,5 s para una sonda de 5,0 s de audio, manteniendo una coincidencia de argmax del 100 % respecto a la referencia FP32 en PyTorch. Está pensado para pipelines de diarización y subtitulado donde no se dispone de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-large XLSR (transformer convolucional + encoder, cabeza CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la arquitectura Wav2Vec2) |
| Tipos de cuantizacion | INT8 (MatMul-only), FP32 de referencia |
| Idiomas soportados | coreano (modelo base `wav2vec2-large-xlsr-korean`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`, 361,5 MB) |

Detalles adicionales del bundle: `vocab.json` con 1207 tokens, `metadata.json` con el contrato de runtime y métricas de paridad. SHA-256 del ONNX: `f08a5e441325b82117c1d6ecf8b878c46bb27abe73af57498f046b6fe4a9d0cb`.

## Arquitectura y entrenamiento

El modelo es un export de `kresnik/wav2vec2-large-xlsr-korean`, un Wav2Vec2-large preentrenado con el esquema XLSR (Cross-lingual Speech Representations) y ajustado para reconocimiento de habla en coreano. La arquitectura combina un extractor de características convolucional que convierte la forma de onda en representaciones latentes, seguido de un encoder transformer que produce estados ocultos, y una cabeza CTC para la clasificación de tokens.

La innovación de este repositorio no está en el entrenamiento, sino en la exportación: se ha generado un grafo ONNX con cuantización INT8 restringida a las operaciones MatMul, verificando la paridad numérica frente a la referencia FP32 de PyTorch. Según la model card, el coseno de logits es 0,99951 y la coincidencia de argmax es del 100,00 %, lo que garantiza que la cuantización no degrada la salida de alineamiento. No se dispone de información sobre el dataset de entrenamiento, número de tokens vistos ni técnicas de ajuste (RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Alineamiento forzado CTC sobre audio en coreano: dado un audio y su transcripción, devuelve marcas temporales por token o palabra.
- Inferencia en CPU ARM64 mediante ONNX Runtime, sin dependencia de GPU.
- Ejecución con cuantización INT8 MatMul-only, con paridad numérica verificada frente a FP32.
- Integración en pipelines de diarización (el propio nombre del autor, `diarizeapp`, y el proyecto `diarize` lo indican).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del coreano.

## Casos de uso

- Subtitulado automático en coreano: se transcribe el audio con un ASR y se pasa el texto junto con el audio a este aligner para obtener tiempos por palabra, lo que permite generar subtítulos SRT/VTT precisos sin GPU.
- Diarización de hablantes con marcas temporales: al alinear transcripciones por segmento, se pueden atribuir palabras concretas a cada hablante identificado por el sistema de diarización, mejorando la precisión de la etiqueta de hablante.
- Indexación y búsqueda de audio: generar un índice temporal token a token permite localizar fragmentos exactos de una grabación a partir de una consulta textual.
- Evaluación de calidad de ASR: comparar la transcripción del sistema con la referencia alineada para medir errores a nivel de palabra y su localización temporal.
- Edición de vídeo y podcast: localizar y cortar fragmentos concretos por palabra o frase en grabaciones largas en coreano.
- Despliegue en dispositivos de borde o servidores ARM64: el formato ONNX INT8 y la latencia de 4,5 s para 5 s de audio lo hacen viable en entornos sin GPU dedicada.
- Pipeline de datos para entrenamiento de ASR: alinear grandes corpus de audio-transcripción para generar etiquetas temporales de forma masiva y económica.

## Benchmarks y rendimiento

La model card incluye una tabla de paridad y benchmark nativo en ARM64 sobre una sonda de 5,0 s:

| Build | Coseno de logits vs PyTorch FP32 | Coincidencia de argmax | p50 en CPU ARM64 | Tamano |
|---|---:|---:|---:|---:|
| Referencia FP32 | 1,0 | 100,00 % | 8026,5 ms | no disponible |
| INT8 MatMul-only (`wav2vec2_aligner_int8.onnx`) | 0,99951 | 100,00 % | 4542,4 ms | 361,5 MB |

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de inferencia en CPU; para ejecución en GPU con ONNX Runtime se requiere el espacio del grafo INT8 (361,5 MB) más buffers de activación, no cuantificados en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada; el benchmark publicado es en CPU ARM64.
- Cabe en GPU de consumo: sí, por tamaño del artefacto (361,5 MB), aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (principal, con soporte ARM64 y x86), y en general cualquier runtime compatible con ONNX (por ejemplo, `onnxruntime` en Python, C++ o Java).
- Latencia y throughput: p50 de 4542,4 ms para 5,0 s de audio en CPU ARM64 con INT8; p50 de 8026,5 ms con FP32. No se publica throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/wav2vec2-aligner-ko` | no disponible (derivado de Wav2Vec2-large) | no disponible | p50 4542,4 ms (5 s audio, ARM64 INT8), coseno 0,99951 | Apache 2.0 | Hugging Face (ONNX) |
| `kresnik/wav2vec2-large-xlsr-korean` | no disponible | no disponible | referencia FP32, p50 8026,5 ms | Apache 2.0 (según modelo base) | Hugging Face (PyTorch) |
| Wav2Vec2-large XLSR genérico | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con el checkpoint original `kresnik/wav2vec2-large-xlsr-korean`: este export ONNX reduce el tamaño a 361,5 MB en INT8 y mejora la latencia en ARM64 en aproximadamente un 43 % respecto a FP32, manteniendo paridad de argmax. No se dispone de comparativas con otros aligners CTC (por ejemplo, MMS o Whisper-based aligners) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en coreano; no debe usarse para otros idiomas sin verificación previa.
- La tarea es forced alignment: requiere una transcripción previa correcta; no realiza reconocimiento de habla por sí solo.
- No se documentan sesgos específicos, pero al derivar de un modelo XLSR ajustado en coreano puede heredar sesgos de los datos de entrenamiento originales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de alineamientos incorrectos si la transcripción no coincide con el audio (por ejemplo, ruido, solapamiento de hablantes o errores de ASR).
- La cuantización INT8 MatMul-only mantiene paridad en la sonda publicada, pero no se han publicado métricas de paridad en dominios acústicos diversos (ruido, música, múltiples hablantes).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base `kresnik/wav2vec2-large-xlsr-korean` y de los datos de entrenamiento originales.
- El repositorio ocupa 4,2 GB aunque el artefacto de inferencia sea de 361,5 MB; hay que descargar solo el fichero ONNX y `vocab.json` para producción.
- No hay información sobre el pipeline de Hugging Face ni sobre el formato de entrada exacto (frecuencia de muestreo, normalización), más allá de lo que indique `metadata.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner-ko
- Modelo base: https://huggingface.co/kresnik/wav2vec2-large-xlsr-korean
- Proyecto `diarize`: no disponible (no se proporciona URL en la información)
- Paper de Wav2Vec2 (referencia arquitectónica): no disponible en la información proporcionada
