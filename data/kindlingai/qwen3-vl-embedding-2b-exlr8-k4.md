# kindlingai/Qwen3-VL-Embedding-2B-exlr8-k4

## Resumen

Qwen3-VL-Embedding-2B-exlr8-k4 es una versión cuantizada a 4 bits del modelo de embeddings multimodales Qwen/Qwen3-VL-Embedding-2B, publicada por el usuario kindlingai bajo el formato propietario exlr8-v2. El modelo base, desarrollado por el equipo Qwen de Alibaba, convierte texto e imágenes en representaciones vectoriales densas de hasta 2048 dimensiones, y esta variante reduce el peso en disco de 4,26 GB (BF16) a 1,33 GB manteniendo, segun la model card, el 89,1% de solapamiento Top-10 medio respecto al original en una bateria de 15 tareas de recuperacion.

La relevancia de esta ficha reside en que demuestra que la cuantizacion de trellis a 4 bits con calibracion multimodal (Hessians calculados sobre pasadas reales de texto e imagen) puede aplicarse a un modelo de embeddings sin degradar de forma apreciable la calidad de recuperacion. El checkpoint incluye 300 matrices lineales cuantizadas, con una mejora media de error de reconstruccion de 4,12x frente a la variante sin calibracion (identidad), y cero regresiones en las 300 matrices evaluadas.

El modelo conserva la arquitectura completa del original: pila de texto de 28 capas, pila de vision de 24 bloques, inyeccion DeepStack de caracteristicas visuales, pooling del ultimo token no relleno y dimensiones Matryoshka de 64 a 2048. Esta pensado para pipelines de recuperacion y busqueda semantica multimodal donde el ahorro de memoria y el arranque en frio rapido son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con inyeccion DeepStack; base Qwen3-VL-Embedding-2B |
| Parametros totales | 2.127.532.032 (625 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8-v2 (trellis K4 con codebook FP8 E4M3, int4_g32, FP8_ROW, BF16 copiado); bitrate efectivo 4,99 bpw |
| Idiomas soportados | no disponible (la calibracion cubre ingles y 14 idiomas multilingues, pero no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (54 archivos alineados a 64 KiB, con checksums XXH64 y SHA-256) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal compuesto por una pila de texto de 28 capas (hidden_size 2048, intermediate_size 6144, 16 cabezas Q y 8 KV, head_dim 128, QK-norm, M-RoPE 3D intercalado [24, 20, 20]) y una pila de vision de 24 bloques (hidden_size 1024, intermediate_size 4096, 16 cabezas, patch_size 16, merge_size 2). Las caracteristicas visuales se inyectan en las capas 0, 1 y 2 del LLM mediante taps DeepStack en los bloques ViT 5, 11 y 17. El pooling se realiza sobre el ultimo token no relleno con normalizacion L2, y las dimensiones Matryoshka permiten truncar el embedding de 64 a 2048.

La cuantizacion exlr8-v2 aplica trellis K4 sobre 299 tensores (codigos trellis 16x16 con redondeo de codebook FP8 E4M3 dentro de la busqueda de Viterbi, resuelto con LDLQ frente a Hessians de calibracion multimodal reales). Un tensor (text layer 2 mlp.down_proj) se cuantiza con int4_g32 por presentar menor error de Hessian (6,829e-5 frente a 1,318e-4). El embedding de vocabulario usa FP8_ROW (8,0156 bpw) y 323 tensores no 2D (RMSNorms, LayerNorms, sesgos ViT, patch_embed 5D) se copian en BF16. La calibracion se realizo sobre 43 datasets publicos (10.237 filas, 4.469.304 tokens), con 660 filas de validacion disjuntas.

## Capacidades

- Generacion de embeddings de texto con dimensiones Matryoshka truncables de 64 a 2048.
- Generacion de embeddings de imagen y de pares imagen+texto con inyeccion DeepStack.
- Recuperacion semantica multimodal (texto a imagen, imagen a texto, imagen a imagen).
- Recuperacion multilingue (calibrado con 14 idiomas ademas del ingles).
- Recuperacion de codigo (13 lenguajes de programacion en calibracion).
- Manejo de documentos, interfaces de usuario y escenas visuales (1.100 imagenes en calibracion).
- Procesamiento de pares imagen+texto tipo QA, graficos y tablas (1.000 pares en calibracion).
- Soporte de truncado Matryoshka para busqueda jerarquica o de bajo coste.
- No dispone de tool calling ni de generacion de texto: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica multimodal en produccion: el modelo indexa texto e imagenes en el mismo espacio vectorial de 2048 dimensiones, permitiendo consultas cruzadas (texto a imagen y viceversa) con un unico modelo y un unico indice.
- Recuperacion aumentada (RAG) sobre documentos escaneados: al procesar pares imagen+texto, puede indexar paginas de PDF con graficos y tablas, y recuperar fragmentos relevantes para un LLM generador.
- Deduplicacion near-duplicate de imagenes y textos: los embeddings de 2048 dimensiones con normalizacion L2 permiten calcular similitud coseno para detectar duplicados en catalogos o repositorios.
- Clasificacion y clustering de contenido visual: los vectores pueden alimentar clasificadores ligeros o algoritmos de clustering (k-means, HDBSCAN) para organizar grandes volumenes de imagenes sin etiquetar.
- Sistemas de recomendacion basados en contenido: el embedding combinado imagen+texto de un producto permite calcular similitud entre articulos y generar recomendaciones sin depender de metadatos estructurados.
- Moderacion de contenido asistida: la representacion vectorial de imagenes y texto permite comparar contra un banco de embeddings de contenido prohibido y marcar candidatos para revision humana.
- Busqueda multilingue en comercio electronico: al estar calibrado con 14 idiomas, puede alinear consultas en distintos idiomas con un catalogo de productos en otro idioma.

## Benchmarks y rendimiento

Resultados de la model card (BF16 frente a k4-cal, checkpoint publicado) en 15 tareas de recuperacion. Se muestran las tareas con datos completos en la informacion disponible:

| Tarea | Categoria | Metrica | BF16 | k4-cal | Delta | Solapamiento Top-10 |
|---|---|---|---:|---:|---:|---:|
| SciFact | Recuperacion de texto | nDCG@10 | 0,7549 | 0,7578 | +0,0029 | 91,7% |
| NFCorpus | Recuperacion de texto | nDCG@10 | 0,3724 | 0,3694 | -0,0030 | 88,3% |
| ArguAna | Recuperacion de texto | nDCG@10 | 0,5891 | 0,5949 | +0,0058 | 93,2% |
| XPQA Arabic | Recuperacion multilingue | nDCG@10 | 0,4868 | 0,4855 | -0,0012 | 86,8% |
| XPQA Chinese | Recuperacion multilingue | nDCG@10 | 0,6526 | 0,6449 | -0,0077 | 89,7% |

Metricas globales declaradas en la model card:

| Metrica | BF16 | exlr8 K4 | Delta |
|---|---:|---:|---:|
| Media de 15 tareas | 0,0000 (referencia) | -0,0030 | 89,1% solapamiento Top-10 |
| Coseno en 660 filas held-out (d2048) | 1,0000 | 0,9880 | texto 0,9906 / imagen 0,9776 / imagen+texto 0,9797 |
| Memoria GPU nativa gr8 (DGX Spark GB10) | 11,50 GiB | 2,61 GiB | -8,89 GiB (4,41x menos) |
| Arranque en frio hasta /health | 40,1 s (caliente) / 176,1 s (frio) | 1,45 s | 27,6x-121x mas rapido |
| Latencia p50 por item | 60,54 ms | 15,51 ms | 3,90x-5,08x mas rapido |

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en disco es de 1,33 GB; en BF16 el modelo original requiere 4,26 GB. La model card reporta 2,61 GiB de memoria GPU nativa en DGX Spark GB10 (1.173 MiB de pesos + 1.154 MiB de workspace).
- GPU recomendadas: el formato exlr8-v2 esta soportado por la libreria exlr8; la model card cita DGX Spark GB10. No se dispone de datos de rendimiento para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por tamano (1,33 GB de pesos); no se especifican modelos concretos de consumo validados.
- Opciones de despliegue: la model card solo menciona el runtime nativo gr8 de exlr8. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para este formato cuantizado.
- Latencia y throughput: p50 de 15,51 ms por item en gr8 (10,59 ms en consulta, 10,40 ms en texto crudo); arranque en frio hasta /health de 1,45 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Qwen3-VL-Embedding-2B (BF16) | 2,13 B | no disponible | safetensors BF16 | Apache 2.0 | Referencia original; 4,26 GB en disco |
| Qwen3-VL-Embedding-2B-exlr8-k4 | 2,13 B | no disponible | safetensors exlr8-v2 | Apache 2.0 | 1,33 GB; 89,1% solapamiento Top-10 medio |
| Alternativas de embeddings multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion media de -0,0030 en las 15 tareas evaluadas; aunque pequena, no es nula y puede acumularse en dominios no cubiertos por la calibracion.
- El coseno held-out en imagenes (0,9776) es inferior al de texto (0,9906), por lo que las tareas puramente visuales son mas sensibles a la cuantizacion.
- El formato exlr8-v2 es propietario de la libreria exlr8 y no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI; esto limita la portabilidad del despliegue.
- No se declara una lista oficial de idiomas soportados, solo los idiomas presentes en la calibracion (ingles y 14 adicionales); el rendimiento fuera de ese conjunto no esta garantizado.
- No se dispone de informacion sobre sesgos demograficos, culturales o de genero del modelo base ni de la cuantizacion.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings, no generativo), pero los vectores pueden producir falsos positivos en recuperacion si el corpus es adversarial.
- La licencia Apache 2.0 permite uso comercial, pero el formato de pesos puede requerir la libreria exlr8, cuya licencia y condiciones no se detallan en la informacion disponible.
- El modelo tiene solo 50 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen3-VL-Embedding-2B-exlr8-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Commit del modelo base citado: 9f2f7e710d6d81056aa5c0a4f04764fec6bb7bda
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre esta variante cuantizada.
