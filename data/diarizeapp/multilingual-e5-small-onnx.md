# diarizeapp/multilingual-e5-small-onnx

## Resumen

Multilingual-e5-small-onnx es una exportación a ONNX del modelo de embeddings `intfloat/multilingual-e5-small`, publicada por el usuario `diarizeapp` para su producto Diarize Director's Studio. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue optimizado: mantiene los pesos del modelo original de Microsoft (familia E5) y los reorganiza en un grafo ONNX con pooling y normalización L2 fusionados. El objetivo es ofrecer inferencia portátil y de baja latencia para búsqueda semántica multilingüe, agrupación de capítulos y ranking de fragmentos destacados sobre audio transcrito.

El modelo original pertenece a la familia E5 (EmbEddings from bidirEctional Encoder rEpresentations), basada en una arquitectura BERT pequeña con alrededor de 118 millones de parámetros y una ventana de contexto de 512 tokens. Está diseñado específicamente para similitud semántica y recuperación densa, no para generación de texto. La exportación ONNX conserva esa función y añade artefactos cuantizados (FP16 e INT8) con enrutamiento automático según el hardware disponible.

Su relevancia actual reside en la combinación de tres factores: soporte multilingüe amplio (el modelo original cubre alrededor de 100 idiomas), un tamaño reducido que permite ejecución en CPU y GPU de consumo, y una licencia MIT que facilita su integración comercial. La ficha se centra en el artefacto ONNX publicado, cuyos datos técnicos concretos se detallan a continuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (bidireccional), exportado a ONNX con masked mean-pooling y normalización L2 fusionados |
| Parametros totales | no disponible (el modelo base `intfloat/multilingual-e5-small` ronda los 118 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base E5-small usa 512 tokens) |
| Tipos de cuantizacion | FP16 (`encoder.fp16.onnx`), INT8 (`encoder.int8.onnx`); la política de auto-selección menciona además `fp8_e4m3fn`, `int4_w4a16_nbits`, `int8_qdq` y binarios QNN `w4a16_qnn_ctx`/`w8a16_qnn_ctx` |
| Idiomas soportados | multilingüe (la model card cita búsqueda semántica cruzada en 100 idiomas; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos `encoder.fp16.onnx`, `encoder.int8.onnx`) + tablas de embeddings en FP16 como arrays `.npy` (`embeddings_fp16.npy`, `position_embeddings_fp16.npy`, `token_type_embeddings_fp16.npy`) |

## Arquitectura y entrenamiento

El artefacto es una exportación pura a ONNX del modelo `intfloat/multilingual-e5-small`. La arquitectura subyacente es un transformer bidireccional de tipo BERT, adecuado para producir representaciones densas de frases. La innovación del paquete no está en el entrenamiento, sino en el empaquetado: las tablas de embeddings se separan en ficheros `.npy` en FP16 y el grafo `encoder.onnx` incorpora el masked mean-pooling y la normalización L2 fusionados, de modo que la salida es directamente un vector normalizado listo para similitud coseno.

La model card reporta una similitud coseno entre la salida PyTorch de referencia y la salida ONNX dinámica de mínimo 0,999999 y media 0,999999, lo que indica una paridad prácticamente exacta con el modelo original. También se publican artefactos cuantizados con métricas de fidelidad: `encoder.fp16.onnx` (40,8 MiB, coseno 1,000000, SNR 65,33 dB) y `encoder.int8.onnx` (20,9 MiB, coseno 0,999601, SNR 30,98 dB). No se documentan en la información proporcionada detalles sobre el corpus de entrenamiento original, el número de tokens ni si hubo etapas de ajuste con RLHF o DPO; esos datos corresponderían al modelo base de Microsoft, no a esta exportación.

El paquete incluye una política de auto-selección de hardware: en GPUs NVIDIA Ada/Blackwell con TensorRT se prefiere `fp8_e4m3fn` con retroceso a `int4_w4a16_nbits` o `int8_qdq`; en Turing/Ampere se prefiere `int8_qdq` o `int4_w4a16_nbits` cuando la VRAM es ajustada (≤ 8 GB); en DirectML y CPU SIMD se prefiere `int4_w4a16_nbits`, `fp16` o `int8`; y en NPU Qualcomm Hexagon HTP se usan binarios EPContext precompilados `w4a16_qnn_ctx`/`w8a16_qnn_ctx`.

## Capacidades

- Generación de embeddings de frase y documento para similitud semántica (pipeline `sentence-similarity`).
- Recuperación densa multilingüe: búsqueda semántica cruzada entre idiomas, según la model card en hasta 100 idiomas.
- Agrupación y segmentación semántica de contenido (por ejemplo, capítulos neuronales sobre transcripciones de audio).
- Ranking de fragmentos destacados (viral highlight ranking) mediante puntuación por similitud coseno.
- Salida normalizada L2 lista para comparación directa por producto escalar.
- Ejecución en CPU, GPU NVIDIA (CUDA/TensorRT), DirectML y NPU Qualcomm mediante los distintos artefactos ONNX.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión; es exclusivamente un modelo de representaciones.

## Casos de uso

- Búsqueda semántica multilingüe en catálogos de vídeo o audio: se indexan las transcripciones como vectores y se consultan en cualquier idioma soportado; el modelo devuelve embeddings normalizados que permiten ordenar resultados por coseno sin post-procesado.
- Segmentación automática de capítulos en podcasts: se calculan embeddings de ventanas de transcripción y se detectan cambios de tema por distancia entre vectores, aprovechando el pooling fusionado para reducir latencia.
- Ranking de fragmentos destacados: se puntúan clips candidatos contra una consulta o contra un perfil de interés del usuario y se ordenan por similitud semántica.
- Deduplicación y agrupación de contenido: se agrupan artículos, tickets o mensajes por cercanía semántica en un espacio multilingüe, útil para moderación o organización de bases de conocimiento.
- Motor de recomendación basado en contenido: se representan ítems y perfiles de usuario como vectores y se calcula afinidad por similitud, con despliegue en CPU para coste bajo.
- Búsqueda en aplicaciones de escritorio o móviles con DirectML o NPU: el artefacto INT8 de 20,9 MiB permite embeber el modelo en entornos con recursos limitados sin depender de la nube.
- Enriquecimiento de pipelines RAG: se usa como recuperador denso junto a un generador, con la ventaja de que el modelo es pequeño y puede ejecutarse en la misma máquina que el resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la exportación y de la cuantización, que se recogen a continuación:

| Artefacto | Precisión | Tamaño | Coseno vs FP32 | SNR (dB) |
|---|---|---|---|---|
| `encoder.fp16.onnx` | FP16 | 40,8 MiB | 1,000000 | 65,33 |
| `encoder.int8.onnx` | INT8 | 20,9 MiB | 0,999601 | 30,98 |

## Requisitos de hardware

- VRAM estimada: el artefacto INT8 ocupa 20,9 MiB y el FP16 40,8 MiB; la huella en memoria es mínima y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier NVIDIA con SM ≥ 7,5 para FP16 (Turing o superior); TensorRT en Ada/Blackwell para FP8; DirectML en GPUs integradas o discretas de otros fabricantes.
- GPU de consumo: sí, cabe en cualquier RTX (incluidas series 20xx, 30xx y 40xx) e incluso en iGPU mediante DirectML o CPU SIMD.
- Opciones de despliegue: ONNX Runtime con los execution providers CUDA, TensorRT, DirectML, CPU y QNN; el formato ONNX es compatible con la mayoría de servidores de inferencia que aceptan este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multilingüe | Licencia | Formato |
|---|---|---|---|---|---|
| diarizeapp/multilingual-e5-small-onnx | no disponible (base ~118 M) | no disponible (base 512) | sí (hasta 100 idiomas según model card) | MIT | ONNX + `.npy` |
| intfloat/multilingual-e5-small | ~118 M | 512 | sí | MIT | safetensors/PyTorch |
| intfloat/multilingual-e5-base | ~278 M | 512 | sí | MIT | safetensors/PyTorch |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 | sí | Apache 2.0 | safetensors/PyTorch |

La comparativa se limita a los datos conocidos de los modelos de referencia; no se dispone de resultados de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling.
- La ventana de contexto del modelo base es de 512 tokens; textos más largos deben trocearse, lo que puede perder contexto global.
- La model card no detalla la lista exacta de idiomas soportados ni su calidad relativa; el rendimiento en idiomas de bajos recursos puede ser inferior.
- Riesgo de sesgos heredados del corpus de entrenamiento original de E5, no documentados en esta exportación.
- La cuantización INT8 introduce una pérdida medible (coseno 0,999601 frente a FP32); en aplicaciones sensibles a la precisión conviene validar con el artefacto FP16.
- La licencia MIT del artefacto no exime de verificar las condiciones del modelo base; en este caso el modelo original también es MIT, pero conviene confirmarlo antes de un despliegue comercial.
- El repositorio tiene 55 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin validación comunitaria amplia.
- El tamaño del repo (0,4 GB) incluye pesos y artefactos auxiliares; no todo ese volumen es necesario en tiempo de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/multilingual-e5-small-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
