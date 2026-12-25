# litert-community/Qwen3-Embedding-0.6B-LiteRT

## Resumen

Qwen3-Embedding-0.6B-LiteRT es una reautoría del modelo de embeddings Qwen3-Embedding-0.6B (Apache-2.0, publicado por el equipo Qwen en 2025) realizada por la comunidad litert-community para ejecutarse íntegramente en el acelerador GPU de LiteRT mediante el modelo compilado `CompiledModel` con ML Drift. El objetivo es llevar la mitad de recuperación de un pipeline RAG (codificación de consultas y documentos y ranking por similitud coseno) a dispositivos Android sin servidor y sin relegar operaciones a la CPU.

El modelo conserva la arquitectura del original: un transformer Qwen3 de 28 capas con 0,6 mil millones de parámetros y una dimensión de embedding de 1024, exportado como un único grafo `.tflite` en fp16 (881 MB) en lugar de un `.litertlm`, ya que la generación de embeddings usa pooling del último token en una sola pasada hacia adelante y no necesita caché KV. La tabla de embeddings de tokens (151.669 entradas) se distribuye aparte en `embeddings_fp16.bin` y la búsqueda se hace en el host, mientras que el decodificador completa las 3264/3264 operaciones en la GPU.

Su relevancia radica en la medición en dispositivo: en un Pixel 8a con Tensor G3 la compilación GPU funciona sin ninguna caída a CPU, con una correlación de coseno de 0,9997 frente a la referencia fp32 de Hugging Face, y el NPU Hexagon reduce la latencia a 25,4 ms p50 frente a 44,7 ms en GPU. También incluye un ajuste numérico específico (RMSNorm normalizado por fila) para evitar el desbordamiento de fp16 en el flujo residual, lo que lo convierte en una referencia útil para quien exporte transformers a LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 denso de 28 capas (decodificador), reautorizado como grafo unico `.tflite` |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-Embedding-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto generativo; la entrada del grafo es `inputs_embeds[1,128,1024]` (secuencia de 128 tokens) |
| Tipos de cuantizacion | fp16 (grafos `qwen3emb_gpu_fp16.tflite` y `embeddings_fp16.bin`); el repo ocupa 1,2 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`.tflite`) + tabla de embeddings binaria (`embeddings_fp16.bin`) + tokenizador BPE (`vocab.json`, `merges.txt`) |
| Dimension de embedding | 1024 (con reduccion opcional Matryoshka 1024 -> N) |
| Libreria | litert |
| Pipeline | sentence-similarity |
| Tamano de vocabulario | 151.669 tokens (BPE byte-level de Qwen) |

## Arquitectura y entrenamiento

El grafo exportado contiene un decodificador Qwen3 de 28 capas que recibe `inputs_embeds[1,128,1024]` y devuelve `hidden[1,128,1024]`. La búsqueda de embeddings de tokens es una operación GATHER, prohibida en la ruta GPU de Mali, por lo que se ejecuta en el host y se inyecta como entrada, del mismo modo que el preprocesamiento mel/log-mel en los ejemplos de audio. Las cabezas GQA se concatenan hasta 16 (una matmul con broadcast emitiría `BROADCAST_TO`, rechazado por Mali), RoPE y la máscara causal están fijadas como constantes y todos los tensores permanecen en 4D o menos. Tras la pasada, se aplica pooling del último token real, normalización L2 y, opcionalmente, truncado Matryoshka.

La innovación técnica destacada es el RMSNorm normalizado por fila: al crecer el flujo residual con la profundidad, el `mean(x²)` de los RMSNorm profundos desborda fp16 (>65504), provocando `rsqrt(inf)=0` y el colapso de la salida a cero. La solución escala cada fila por `m = max(|x|).clamp_min(1e-4)` antes de calcular el cuadrado medio, con lo que la suma de 1024 términos nunca desborda y el resultado es matemáticamente idéntico al original. Los scripts de conversión (`build_qwen3emb.py`, `export_embeddings.py`) y un arnés de paridad en dispositivo se publican con la muestra oficial de LiteRT para reproducir la conversión.

No se dispone de información sobre el entrenamiento del modelo base (datos, número de tokens, composición del dataset, RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para similitud semántica, búsqueda semántica y recuperación en pipelines RAG.
- Codificación separada de consultas y documentos con similitud coseno como métrica de ranking.
- Pooling del último token en una sola pasada hacia adelante, sin generación de texto ni caché KV.
- Reducción de dimensionalidad Matryoshka (1024 -> N) opcional tras la normalización L2.
- Ejecución íntegra en GPU de LiteRT (`CompiledModel`, ML Drift) y también en NPU Hexagon (QNN/HTP).
- Soporte de despliegue en Android (Kotlin) y, en el ecosistema LiteRT.js, aunque la prueba en navegador con WebGPU no llegó a ejecutarse.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de embeddings puro.
- Capacidades multilingües: no documentadas en la tarjeta del modelo.

## Casos de uso

- Búsqueda semántica en dispositivo: tokenizar en el host, ejecutar el grafo GPU y ordenar documentos por similitud coseno; la verificación con "What is the capital of China?" da 0,77 al documento correcto frente a menos de 0,1 a los irrelevantes, y la latencia p50 es de 25,4 ms en NPU y 44,7 ms en GPU.
- Reconocimiento de recuperación en RAG móvil: emparejar la consulta con una base documental local embebida mediante `embeddings_fp16.bin`, sin servidor ni conexión de red, manteniendo los textos del usuario en el dispositivo.
- Deduplicación y agrupación de notas o mensajes: calcular embeddings del corpus local y agrupar por similitud coseno para detectar duplicados o temas recurrentes en una app de notas en Android.
- Ordenación de contenido en aplicaciones de lectura: puntuar artículos o noticias frente a los intereses del usuario con el modelo reautorizado en un Pixel 8a, aprovechando que la compilación completa el 100 % del grafo en GPU sin caídas a CPU.
- Clasificación zero-shot por prototipos: generar embeddings de etiquetas y comparar cada entrada por coseno, útil para enrutar tickets o mensajes en dispositivos con recursos limitados.
- Referencia para conversión de transformers a LiteRT: reutilizar el RMSNorm normalizado por fila, la concatenación de cabezas GQA y la eliminación de GATHER como plantilla reproducible en cualquier exportación de decodificadores a `.tflite`.
- Validación de paridad numérica en pipelines de cuantización: usar la correlación de 0,9997 frente a la referencia fp32 y el arnés de dispositivo como criterio de aceptación al cuantificar modelos de embeddings.

## Benchmarks y rendimiento

Mediciones en dispositivo publicadas en la tarjeta (Pixel 8a, Tensor G3, Android 16; LiteRT 2.2.0 salvo indicación):

| Dispositivo / entorno | Runtime | Backend | Resultado |
|---|---|---|---|
| Galaxy S26 | LiteRT 2.2.0 | GPU (ML Drift) | 44,7 ms p50 (2026-08-27) |
| Galaxy S26 | LiteRT 2.2.0 | NPU (QNN/HTP) | 25,4 ms p50 (2026-08-27) |
| Chromium 151 en M4 Max | LiteRT.js 2.5.3 | WebGPU | No se ejecuto (2026-08-11) |
| Pixel 8a | LiteRT `CompiledModel` (`LITERT_CL`) | GPU | 3264 / 3264 nodos en GPU, sin caida a CPU |
| Pixel 8a | TFLite `benchmark_model` (`TfLiteGpuDelegateV2`) | GPU (OpenCL) | 108 / 3264 nodos en GPU |
| Pixel 8a | TFLite `benchmark_model` | CPU (XNNPACK, 4 hilos) | No disponible |
| Pixel 8a (paridad) | LiteRT `CompiledModel` | GPU, fp16 881 MB | Correlacion de coseno 0,9997 frente a referencia fp32 de HF |

Métricas de la NPU Hexagon frente a GPU: 1,76x más rápida en inferencia (25,44 ms frente a 44,74 ms) y 13,16x más rápida en carga (292 ms frente a 3842 ms). En el delegado clásico `TfLiteGpuDelegateV2` la CPU es la opción más rápida, y la partición parcial del grafo (108/3264) añade un coste de ida y vuelta entre particiones.

No se han publicado resultados de benchmarks en la información disponible (MMLU, MTEB, BEIR u otros del modelo base no figuran).

## Requisitos de hardware

- VRAM/almacenamiento: 1,2 GB de repositorio; el grafo fp16 ocupa 881 MB y la tabla de embeddings va aparte en `embeddings_fp16.bin`, así que el consumo en memoria del dispositivo debe cubrir ambos.
- GPU recomendadas: validado en GPUs móviles Mali/ML Drift con fp16 (Pixel 8a con Tensor G3); en el caso del delegado clásico OpenCL el rendimiento es inferior a CPU.
- NPU: validado en Hexagon (QNN/HTP) de Snapdragon con Galaxy S26, con 25,4 ms p50 y carga de 292 ms.
- Cabe en GPU de consumo: sí, por tamaño (881 MB en fp16), en hardware móvil tipo Tensor G3; no hay datos de RTX 4090, A100 o H100 para este grafo.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android), `benchmark_model` de TFLite, LiteRT.js con WebGPU (no ejecutado en la prueba). No se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia: 25,4 ms p50 en NPU y 44,7 ms p50 en GPU en Galaxy S26; en Pixel 8a se reporta que la CPU con XNNPACK a 4 hilos supera al delegado GPU clásico.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato y runtime | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-LiteRT (este) | 0,6 mil millones | Secuencia de 128 tokens (`inputs_embeds[1,128,1024]`) | TFLite / `.bin`, LiteRT GPU y NPU | Apache-2.0 | 25,4 ms p50 NPU, 44,7 ms p50 GPU (Galaxy S26); coseno 0,9997 vs fp32 |
| Qwen/Qwen3-Embedding-0.6B (modelo base) | 0,6 mil millones | No disponible | Safetensors (biblioteca sentence-transformers) | Apache-2.0 | Referencia fp32; sin latencias on-device publicadas aqui |
| Alternativas on-device de embeddings (p. ej. MiniLM/E5 en formato TFLite) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales de modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de embeddings: no genera texto, no admite tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- La entrada del grafo está fijada a 128 tokens; consultas o documentos más largos requieren truncado o troceado en el host, no documentado en la tarjeta.
- Solo se han publicado verificaciones en Android (Pixel 8a y Galaxy S26); la ejecución en navegador con LiteRT.js y WebGPU no llegó a ejecutarse, por lo que no hay evidencia de soporte.
- El delegado GPU clásico de TFLite (`TfLiteGpuDelegateV2`) cubre solo 108/3264 nodos y es más lento que la CPU con XNNPACK; elegir la ruta `CompiledModel` es crítico para el rendimiento.
- En fp16 el flujo residual puede desbordar (>65504) si se reexporta el grafo sin el RMSNorm normalizado por fila; conviene conservar esa modificación en cualquier conversión propia.
- Idiomas soportados y sesgos: no documentados; el tokenizador Qwen BPE byte-level cubre ampliamente el texto, pero no hay evaluación multilingüe publicada.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de recuperación, aunque la calidad del ranking depende de la correlación numérica (0,9997 frente a fp32) y del truncado a 128 tokens.
- Licencia Apache-2.0: permite uso comercial con las obligaciones estándar de atribución y aviso; el modelo base Qwen3-Embedding-0.6B también es Apache-2.0.
- En producción conviene validar el tokenizador en host y el acceso a `embeddings_fp16.bin`, ya que sin ellos el grafo no puede recibir `inputs_embeds`.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-Embedding-0.6B-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-embedding-0.6b/CARD.md
- Documentación de LiteRT para medición: https://ai.google.dev/edge/litert/models/measurement
