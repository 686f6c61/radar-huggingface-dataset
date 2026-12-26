# hf-intelligence-index/export-for-browser-re73db3e0

## Resumen

Stock-note Whisper — browser export es una exportación en formato ONNX de un modelo Whisper `base` afinado para transcripción de notas de inventario con formato estructurado del tipo `RCV B7K-4492, 12 CTN, C-14`. Lo publica la cuenta `hf-intelligence-index` como repositorio derivado (`export-for-browser-re73db3e0`) del modelo base `hf-intelligence-index/fx-export-for-browser`, y está pensado para ejecutarse en el navegador mediante la librería `@huggingface/transformers` (transformers.js).

El interés práctico reside en su empaquetado: los pesos se distribuyen en fp16 con la tabla de embeddings y proyección de salida cuantizada en int8 con escalas por fila y por columna, lo que reduce el repositorio a 0,1 GB en total. El `config.json` selecciona automáticamente los ficheros mediante `transformers.js_config.dtype`, de modo que el usuario puede instanciar el pipeline sin pasar opciones adicionales.

La tarea declarada es `automatic-speech-recognition` y el único idioma declarado es inglés (`en`). Se publica bajo licencia Apache 2.0 y está orientado a dispositivos portátiles, como escáneres de mano o terminales de almacén.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper, referencia a `whisper-base` según la model card) |
| Parametros totales | No disponible (el modelo base es `whisper-base`; no se publica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper trabaja con ventanas de 30 s de audio; no se explicita en la información) |
| Tipos de cuantizacion | fp16 en el encoder y decoder; int8 con escalas por fila y por columna en la tabla de embeddings de tokens y proyección de salida, dequantizada a fp16 dentro del grafo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX: `onnx/encoder_model_fp16.onnx` (41 MB) y `onnx/decoder_model_merged_fp16.onnx` (78 MB); resto de ficheros del pipeline ≈ 4 MB |

## Arquitectura y entrenamiento

El repositorio contiene una exportación ONNX de un modelo basado en Whisper `base`, con encoder y decoder exportados por separado (el decoder se sirve como `decoder_model_merged_fp16.onnx`, el fichero combinado habitual en los exportes ONNX para transformers.js). El encoder ocupa 41 MB y el decoder 78 MB en fp16, con la tabla de embeddings y la proyección de salida almacenadas en int8 y dequantizadas a fp16 dentro del grafo mediante escalas por fila y por columna.

No se informa del número de tokens de entrenamiento, de la composición del dataset ni de si hubo fases de RLHF o DPO. La model card indica que se trata de un modelo Whisper `base` afinado para producir salidas de nota de stock con estructura fija (`RCV B7K-4492, 12 CTN, C-14` como ejemplo), pero no se aportan detalles del proceso de ajuste fino ni de los datos utilizados. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés mediante la API de pipelines de transformers.js.
- Generación de transcripciones con estructura fija de nota de inventario, del tipo `RCV B7K-4492, 12 CTN, C-14`.
- Ejecución en el navegador con la librería `@huggingface/transformers`, sin opciones adicionales por el ajuste de `dtype` en `config.json`.
- Entrada de audio en punto flotante a 16 kHz (`float32AudioAt16kHz` según el ejemplo de la model card).
- No se documenta soporte de tool calling, modo de razonamiento extendido, capacidades multimodales, vídeo ni traducción de voz a texto a otros idiomas distintos del inglés.

## Casos de uso

- Recepción de mercancía en almacén con escáner de mano: el modelo transcribe la vocalización del operario a formato de nota de stock (`RCV` + referencia + cantidad en cartones + ubicación) y la salida se manda directamente al WMS, aprovechando que el pipeline ONNX pesa 0,1 GB y cabe en un terminal portátil.
- Audición de inventarios físicos: el operario dicta referencia, número de cartones y código de ubicación, y la transcripción estructurada alimenta el sistema de control de stock sin teclado.
- Devoluciones y recuentos en tienda o almacén de última milla: la estructura fija de la salida (tipo de movimiento, referencia, cantidad, ubicación) reduce el postprocesado con expresiones regulares.
- Integración web sin backend: al ejecutarse vía transformers.js con una única llamada `pipeline('automatic-speech-recognition', thisRepo)`, permite aplicaciones de inventario en el navegador con los datos de cada audio procesados localmente.
- Verificación cruzada de notas manuscritas o dictadas: la transcripción estructurada sirve como segunda fuente para conciliar registros de recepción frente a partes de entrada.
- Automatización de flujos de mensajería interna: transcripción de mensajes de voz de operarios en inglés y volcado al sistema de registro con etiquetas de operación (`RCV`, cantidades, ubicaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: repositorio de 0,1 GB; los ficheros principales son `encoder_model_fp16.onnx` (41 MB), `decoder_model_merged_fp16.onnx` (78 MB) y ≈ 4 MB de ficheros auxiliares del pipeline.
- VRAM estimada para inferencia en GPU: no disponible; por el tamaño de los pesos en fp16 (≈ 119 MB de red) el consumo en memoria sería inferior a 1 GB, pero no se publica cifra medida.
- GPU recomendadas: no disponible. No se documenta objetivo de hardware de servidor; el destino declarado es navegador y dispositivos de mano.
- GPU de consumo: no disponible como dato publicado; el modelo está dimensionado para ejecutarse en el navegador y en terminales de almacén, no para aceleradores dedicados.
- Opciones de despliegue: transformers.js (`@huggingface/transformers`, pipeline `automatic-speech-recognition`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stock-note Whisper — browser export | Whisper `base` (recuento no publicado) | Audio 16 kHz; ventana no especificada | Apache 2.0 | Hugging Face, ONNX para transformers.js |
| Whisper base (OpenAI) | ≈ 74 M | Audio 16 kHz, ventanas de 30 s en la referencia de Whisper | MIT (no verificado en la información disponible) | Hugging Face |
| Whisper small (OpenAI) | ≈ 244 M | Audio 16 kHz, ventanas de 30 s en la referencia de Whisper | MIT (no verificado en la información disponible) | Hugging Face |

Datos no disponibles para el resto de filas y modelos; la comparación se limita a tamaño nominal y licencia, sin resultados de rendimiento porque el repositorio no publica métricas.

## Limitaciones y advertencias

- Modelo afinado a una tarea muy acotada (notas de inventario con formato fijo); su uso como ASR general en inglés no está evaluado ni documentado.
- Solo inglés como idioma declarado; no se reporta soporte de otros idiomas aunque la arquitectura Whisper base lo permita.
- Riesgo de alucinación de transcripciones: no se publican métricas de WER ni de exactitud sobre el formato `RCV`/`CTN`/ubicación.
- No se documenta el proceso de entrenamiento ni los datos del ajuste fino, lo que impide evaluar sesgos o dominios de origen.
- El repositorio declara 0 descargas y 0 likes; es un artefacto derivado de una cuenta de exportación y el identificador `re73db3e0` no corresponde a una versión etiquetada.
- Licencia Apache 2.0: permite uso comercial e incorporación a productos, siempre que se conserve la declaración de licencia y el aviso correspondiente.
- La cuantización int8 de las tablas de embeddings y proyección de salida introduce una pérdida de precisión no cuantificada en la información disponible.
- La cuantización int8 de las tablas de embeddings y proyección de salida puede impactar en la precisión; no se publican medidas antes y después.
- La nomenclatura de ficheros `fp16` implica dependencia de soporte de fp16 en el runtime del navegador o dispositivo, no verificada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-intelligence-index/export-for-browser-re73db3e0
- Modelo base: https://huggingface.co/hf-intelligence-index/fx-export-for-browser
- Librería de inferencia: `@huggingface/transformers` (https://www.npmjs.com/package/@huggingface/transformers)
