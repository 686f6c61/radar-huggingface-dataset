# markhitvdrz/voltron-1.4-mini-NVFP4

## Resumen

Voltron 1.4 Mini NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalas de bloque E4M3) del modelo Akahsizrr/voltron-1.4-mini, a su vez derivado del backbone LiquidAI LFM3-1.7B. Lo publica el usuario markhitvdrz en Hugging Face y su objetivo es reducir el peso en memoria y acelerar la inferencia aprovechando los tensor cores FP4 de las GPU Blackwell (sm_120), manteniendo intactas en BF16 las capas sensibles (embeddings, lm_head sin atar, bloques SSM/convolución, atención y normalizaciones).

El modelo conserva la arquitectura tri-híbrida de LFM3: 24 capas, dimensión oculta 2048, dimensión intermedia 7680 y una ventana de contexto de 262 144 tokens. La cuantización afecta únicamente a las 72 matrices de las capas feed-forward (w1/w2/w3 en las 24 capas, unos 1,13B parámetros), que se almacenan como códigos E2M1 empaquetados en bytes U8 con escalas de bloque F8_E4M3 cada 16 valores, escala global FP32 por tensor y escala de activación FP32.

Su relevancia actual radica en que demuestra una ruta práctica de despliegue FP4 para modelos híbridos SSM/atención en hardware Blackwell, con validación tensor a tensor frente al patrón oficial de LiquidAI y una mejora medida de 1,83x en prefill y 1,72x en decode frente a BF16 en la misma GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido (backbone LiquidAI LFM3: atención + bloques SSM/convolución + feed-forward), 24 capas, hidden 2048, intermediate 7680 |
| Parametros totales | No disponible (el repo ocupa 4,7 GB; la model card indica ~1,13B parámetros cuantizados en las 72 matrices FFN, sin cifra total verificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens (262K) |
| Tipos de cuantizacion | NVFP4 (ModelOpt): pesos FP4 E2M1 empaquetados 2 por byte, escalas de bloque F8_E4M3 cada 16 valores, escala global FP32 por tensor, input_scale FP32; resto de capas en BF16. También se distribuye variante GGUF (GGML_TYPE_NVFP4, file_type 39) |
| Idiomas soportados | No disponible |
| Licencia | other (términos Liquid AI LFM1.0 heredados del modelo base) |
| Formato de pesos | safetensors (layout ModelOpt NVFP4) y GGUF |

## Arquitectura y entrenamiento

El backbone es el LFM3-1.7B de LiquidAI, una arquitectura tri-híbrida que combina capas de atención con bloques de espacio de estados (SSM) con convoluciones y capas feed-forward. Sobre ese backbone, esta publicación no entrena el modelo: aplica una cuantización post-entrenamiento NVFP4 con layout idéntico tensor a tensor al de LiquidAI/LFM3-1.7B-NVFP4. Las 72 matrices w1/w2/w3 de las 24 capas se cuantizan a FP4 con códigos E2M1 en orden de nibbles intercalado de ModelOpt, escalas de bloque E4M3 por cada 16 valores en la dimensión de entrada, escala global por tensor calculada como amax / (6 * 448) y búsqueda de escala MSE-óptima por bloque (incluido el rango adaptativo Four-Over-Six). El MSE relativo de dequantización frente a BF16 es de 0,0066, frente a 0,0090 de un redondeo RTN simple.

Las escalas de activación (input_scale) se calibraron con unos 8K tokens de texto, código y matemáticas mediante medición de amax por hook sobre el modelo BF16 (mediana 0,0022, en el mismo rango que las escalas oficiales de LiquidAI). Todo lo demás (embeddings, lm_head sin atar, bloques SSM/convolución, atención y normas) permanece en BF16 bit a bit idéntico al checkpoint fuente, siguiendo el alcance de cuantización oficial de LiquidAI. Antes de la subida se validaron nombres, dtypes y formas de los tensores, se auditó que todos los códigos dequantizan sobre la rejilla E2M1 {0, .5, 1, 1.5, 2, 3, 4, 6} con signo y se replicó el núcleo del cuantizador contra tensores NVFP4 oficiales de LFM3. No se dispone de datos sobre tokens de entrenamiento del modelo base ni sobre fases de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento multi-paso y respuestas de formato largo gracias a la ventana de 262K tokens.
- Procesamiento de secuencias muy largas: documentos completos, bases de código extensas o historiales de conversación largos.
- Bloques SSM/convolución que permiten modelar dependencias de largo alcance con coste subcuadrático en comparación con atención pura.
- Ejecución acelerada en tensor cores FP4 en GPU Blackwell mediante llama.cpp (CUDA) y, según la model card, vLLM/TensorRT-LLM cargando el repo como checkpoint ModelOpt NVFP4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking o etiquetas de razonamiento explícitas: no disponible.
- Capacidades de visión o audio: no disponibles (modelo de text-generation).

## Casos de uso

- Asistente conversacional de contexto largo: con 262K tokens de ventana, el modelo puede mantener hilos de conversación extensos o ingerir manuales y documentación completos sin truncar, algo útil en atención al cliente técnica.
- Procesamiento de documentos largos en local: resumen y extracción de información sobre contratos, informes o expedientes de decenas de miles de tokens en equipos con GPU Blackwell de gama consumer, gracias al peso reducido del GGUF NVFP4 (2,19 GiB).
- Autocompletado y generación de código en IDE: el modelo puede servir como backend de un asistente de código local mediante llama-server, con throughput de decode de ~151 t/s en una RTX 5050 Laptop, suficiente para completado interactivo.
- Análisis de repositorios completos: la combinación de contexto de 262K y arquitectura híbrida SSM permite indexar y razonar sobre bases de código grandes en una sola pasada, sin troceado agresivo.
- Despliegue en estaciones de trabajo con GPU Blackwell: al usar kernels FP4 nativos, es adecuado para prototipos de inferencia de bajo coste energético y memoria en sm_120, donde el BF16 equivalente ocupa 3,71 GiB frente a 2,19 GiB.
- Evaluación de cuantización FP4 en pipelines de investigación: el repo sirve como referencia reproducible de cuantización ModelOpt NVFP4 con validación tensor a tensor, útil para comparar técnicas de cuantización en modelos híbridos SSM/atención.
- Servicio de chat con vLLM/TensorRT-LLM en producción: cargando el checkpoint como ModelOpt NVFP4, se puede integrar en un endpoint compatible con la API de OpenAI si el soporte de la arquitectura LFM3 está disponible en el motor elegido (no verificado en la información proporcionada).

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 5050 Laptop (sm_120 Blackwell) con llama.cpp CUDA (llama-bench b13581, -ngl 99 -fa on -ctk/-ctv q8_0, 3 repeticiones):

| Modelo | Tamano | pp512 (t/s) | tg128 (t/s) |
|---|---|---|---|
| Voltron 1.4 Mini NVFP4 GGUF | 2,19 GiB | 12 647 ± 805 | 151,4 ± 1,6 |
| Voltron 1.4 Mini BF16 GGUF | 3,71 GiB | 6 904 ± 122 | 87,8 ± 2,3 |

La mejora es de 1,83x en prefill y 1,72x en decode gracias a la ruta FP4 de los tensor cores frente a BF16 en el mismo binario. Un microbenchmark de scaled_mm FP4 con PyTorch/cuBLASLt en la misma GPU midió ~176 TFLOPS a 8192³ frente a ~24 TFLOPS en BF16. El texto generado se comprobó cualitativamente contra el GGUF BF16 (coherente, mismas respuestas). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF NVFP4 ocupa 2,19 GiB de pesos; con caché KV en q8_0 y contexto largo (hasta 131K en el ejemplo de la model card) el consumo total depende de la longitud de contexto, pero cabe holgadamente en GPU de 8 GB.
- GPU recomendadas: RTX 5050 Laptop (sm_120, Blackwell) verificada por el autor; cualquier GPU Blackwell (RTX 50xx, B200) puede aprovechar los tensor cores FP4. En GPU sin soporte FP4 nativo, los kernels pueden degradar a rutas de dequantización, con menor rendimiento (no medido).
- Cabe en GPU consumer: sí, en cualquier GPU Blackwell con al menos 4-6 GB de VRAM para contextos moderados; en GPU Ampere/Ada el formato puede no tener aceleración nativa.
- Opciones de despliegue: llama.cpp / llama-server (verificado en sm_120 con `-ngl 99 -fa on -c 131072`), vLLM y TensorRT-LLM cargando el repo como checkpoint ModelOpt NVFP4 (según la model card, no verificado aquí).
- Latencia y throughput estimados: 12 647 t/s de prefill y 151,4 t/s de decode en RTX 5050 Laptop con el GGUF NVFP4; ~176 TFLOPS FP4 frente a ~24 TFLOPS BF16 en microbenchmark scaled_mm a 8192³.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voltron 1.4 Mini NVFP4 | ~1,7B (backbone LFM3-1.7B; 1,13B en FFN cuantizado) | 262K | 12 647 t/s pp512 / 151,4 t/s tg128 (RTX 5050 Laptop) | other (LFM1.0) | Hugging Face, GGUF y safetensors |
| Voltron 1.4 Mini BF16 | ~1,7B | 262K | 6 904 t/s pp512 / 87,8 t/s tg128 (misma GPU) | other (LFM1.0) | Hugging Face (modelo base) |
| LiquidAI LFM3-1.7B NVFP4 | ~1,7B | 262K (según LFM3) | No disponible | other (LFM1.0) | Hugging Face (oficial LiquidAI) |
| LiquidAI LFM3-1.7B (BF16) | ~1,7B | 262K (según LFM3) | No disponible | other (LFM1.0) | Hugging Face (oficial LiquidAI) |

La comparativa se limita a las variantes del mismo backbone, ya que no hay datos de benchmarks de calidad ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de LFM3-1.7B hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo modelo de 1,7B, cabe esperar errores factuales en dominios especializados.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el autor solo menciona calibración con texto, código y matemáticas sin especificar cobertura lingüística.
- Restricciones de licencia: licencia "other" con términos Liquid AI LFM1.0 heredados del modelo base; es necesario revisar los términos upstream antes de uso comercial.
- La cuantización solo afecta a las capas feed-forward; el resto permanece en BF16, por lo que el ahorro de memoria es parcial (2,19 GiB frente a 3,71 GiB en GGUF).
- El rendimiento FP4 medido se limita a una RTX 5050 Laptop (sm_120); en GPU sin tensor cores FP4 el rendimiento puede ser inferior al BF16.
- No se incluyen los archivos opcionales transmute_m85/ del motor N-gram, por lo que funcionalidades asociadas a ese componente no están cubiertas.
- El soporte de la arquitectura LFM3 en vLLM/TensorRT-LLM no está verificado en la información proporcionada; la ruta verificada es llama.cpp.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/markhitvdrz/voltron-1.4-mini-NVFP4
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.4-mini
- Backbone upstream: https://huggingface.co/LiquidAI/LFM3-1.7B
- Cuantización oficial de referencia: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
