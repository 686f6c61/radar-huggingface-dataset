# jacky2060/colqwen3.5-4.5B-v3-GGUF

## Resumen

ColQwen3.5-4.5B-v3-GGUF es la conversion a formato GGUF del modelo multimodal de recuperacion visual de documentos `athrael-soju/colqwen3.5-4.5B-v3`, publicada por el usuario jacky2060. El modelo original es una variante de Qwen3.5-4B adaptada a la tarea de recuperacion de documentos visuales mediante interaccion tardia (late interaction) al estilo ColBERT: en lugar de producir un unico vector por documento, genera una matriz de embeddings de token a 320 dimensiones que se compara con MaxSim. Esta pensada para ejecutarse en `llama.cpp` con soporte nativo de Flash Attention en Vulkan, Metal y CUDA.

La relevancia de esta ficha reside en que permite desplegar un recuperador visual de documentos de 4.200 millones de parametros en hardware modesto (incluso GPU integrada Intel Arc) con cuantizacion Q4_K_M y un proyector de vision Q8_0, manteniendo una paridad razonable frente a la referencia en PyTorch FP32. El repo ocupa 3,1 GB e incluye dos ficheros: el backbone cuantizado (2,61 GB) y el proyector multimodal (350 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con cabeza de proyeccion ColBERT de 320 dimensiones; pooling tipo NONE y atencion no causal |
| Parametros totales | 4.206.570.816 (4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion recomendada (`-c 4096`); el modelo base no especifica contexto nativo en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (backbone, con `cls.output.weight` en BF16) y Q8_0 (proyector de vision) |
| Idiomas soportados | en, fr, de, es, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, build b13759 / fb64e154a o superior) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de 4.200 millones de parametros, y anade una cabeza de proyeccion ColBERT entrenada de 320 dimensiones (`custom_text_proj.{weight,bias}`), que en la conversion GGUF se incrusta como `cls.output.{weight,bias}` con `qwen35.pooling_type = NONE`, `qwen35.embedding_length_out = 320` y `qwen35.attention.causal = false`. Esta configuracion permite generar embeddings por token (no un unico vector agregado) y puntuar pares consulta-documento mediante MaxSim, el mecanismo caracteristico de la familia ColBERT.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion GGUF se ha realizado con soporte nativo de Flash Attention en Vulkan, Metal y CUDA, y con la opcion `--image-max-tokens` para limitar el numero de tokens visuales por imagen (384 o 768 en los benchmarks). El proyector de vision se distribuye como fichero `mmproj` independiente en Q8_0.

## Capacidades

- Recuperacion visual de documentos (visual document retrieval) mediante embeddings por token y puntuacion MaxSim.
- Generacion de embeddings multimodales: texto (consultas) e imagen (paginas de documento) en el mismo espacio de 320 dimensiones.
- Interaccion tardia (late interaction) al estilo ColBERT, adecuada para ranking fino de documentos.
- Soporte multilingue en cinco idiomas: ingles, frances, aleman, espanol y chino.
- Inferencia via `llama-server` con endpoint `/embedding` (no `/v1/embeddings`, que rechaza `--pooling none`).
- Soporte de Flash Attention nativo en Vulkan, Metal y CUDA.
- Control del numero de tokens visuales por imagen con `--image-max-tokens`.
- No se documentan capacidades de generacion de texto libre, tool calling ni modo de razonamiento: el modelo esta orientado a embeddings.

## Casos de uso

- Busqueda documental sobre PDFs escaneados: indexar paginas como imagenes y recuperar las mas relevantes para una consulta textual usando MaxSim sobre los vectores de 320 dimensiones por token.
- Sistemas RAG sobre documentos visuales: sustituir OCR + embedding de texto por un recuperador visual que preserva el layout, tablas y graficos de la pagina original.
- Archivado y compliance: localizar clausulas o formularios en repositorios de documentos escaneados multilingues (en, fr, de, es, zh) sin pipeline de OCR.
- Ranking de resultados en buscadores internos: reordenar candidatos recuperados por un retriever de primera etapa con la puntuacion MaxSim del modelo.
- Despliegue en hardware modesto: ejecutar el recuperador en GPU integrada (Intel Arc) o consumer GPU gracias a la cuantizacion Q4_K_M y al proyector Q8_0, con latencias de ~265 ms por consulta y ~2,41 s por imagen a 384 tokens visuales.
- Investigacion en recuperacion multimodal: banco de pruebas reproducible en llama.cpp para comparar variantes de cuantizacion frente a la referencia PyTorch FP32.
- Procesamiento de facturas y tickets: recuperar documentos por similitud visual con consultas como "factura de luz" o "ticket de restaurante" en entornos multilingues.

## Benchmarks y rendimiento

Paridad frente a la referencia PyTorch FP32 con `max_tokens = 768`, medida en GPU integrada Intel Arc con Vulkan y `-fa on`:

| Metrica | Consulta / Imagen | Valor |
|---|---|---|
| Similitud coseno media (consulta) | `yummy food` | 0,945 |
| Similitud coseno media (consulta) | `bridge at night` | 0,923 |
| Similitud coseno media (consulta) | `Thank You` | 0,923 |
| Similitud coseno visual (imagen) | `Apple_cake` | 0,951 |
| Similitud coseno visual (imagen) | `Chain_Bridge` | 0,946 |
| Similitud coseno visual (imagen) | `Is_Open` | 0,893 |
| MaxSim MAD (matriz 3x3) vs PyTorch | — | 0,1076 |
| Latencia | Consulta | ~265 ms |
| Latencia | Imagen a 384 tokens | ~2,41 s |
| Latencia | Imagen a 768 tokens | ~4,72 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores son de paridad numerica y latencia, no de calidad de recuperacion sobre un dataset publico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en Q4_K_M (2,61 GB de backbone + 350 MB de proyector Q8_0) mas la cache KV para contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU con soporte Vulkan, Metal o CUDA; el autor reporta resultados en GPU integrada Intel Arc.
- Cabe en consumer GPU: si, en tarjetas con 4 GB o mas de VRAM (RTX 3050, RTX 4060, etc.); tambien en Apple Silicon via Metal.
- Opciones de despliegue: `llama-server` (build b13759 / fb64e154a o superior) con `--embeddings --pooling none --embd-normalize -1 --image-max-tokens 384 -ngl 99 -np 1 -c 4096 -b 2048 -ub 2048`; tambien `llama.cpp` en modo CLI. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ~265 ms por consulta y ~2,41 s por imagen a 384 tokens visuales (~4,72 s a 768) en Intel Arc iGPU con Vulkan.
- Nota de integracion: usar el endpoint `/embedding` (no `/v1/embeddings`), L2-normalizar cada vector de 320 dimensiones y puntuar con MaxSim. La consulta requiere 10 tokens de relleno `<|endoftext|>` al final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ColQwen3.5-4.5B-v3-GGUF (este) | 4,2B | 4096 (config. recomendada) | GGUF | Apache-2.0 | Recuperacion visual ColBERT, cuantizado para llama.cpp |
| athrael-soju/colqwen3.5-4.5B-v3 | 4,2B | No disponible | PyTorch (safetensors) | Apache-2.0 | Modelo base sin cuantizar; referencia FP32 |
| Qwen/Qwen3.5-4B | 4B | No disponible | PyTorch | Apache-2.0 | Modelo base multimodal original, sin cabeza ColBERT |

No se dispone en la informacion proporcionada de comparativas con otros recuperadores visuales (por ejemplo, variantes de ColPali o ColQwen de otras versiones) ni de metricas de calidad de recuperacion sobre datasets publicos.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente a generacion de embeddings para recuperacion; no es un modelo de chat ni de generacion de texto libre.
- La paridad frente a PyTorch FP32 no es exacta: el MaxSim MAD de 0,1076 y las similitudes coseno de 0,893 a 0,951 indican desviaciones apreciables en algunos casos.
- La cuantizacion Q4_K_M introduce perdida adicional; el autor recomienda mantener `cls.output.weight` en BF16, lo que ya hace el fichero distribuido.
- El endpoint `/v1/embeddings` no es compatible con `--pooling none`; hay que usar `/embedding`, lo que limita la integracion con clientes que solo hablan la API OpenAI de embeddings.
- La consulta requiere un formato de prompt especifico con 10 tokens `<|endoftext|>` de relleno; no seguir ese formato degrada la calidad de recuperacion.
- La longitud de contexto practica esta limitada a 4096 tokens en la configuracion recomendada; documentos muy densos pueden requerir reducir `--image-max-tokens` o dividir paginas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-28: es una publicacion muy reciente sin validacion comunitaria.
- Licencia Apache-2.0 heredada del modelo base y de Qwen3.5-4B: permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de recuperacion, el riesgo principal es el ranking incorrecto de documentos, no la generacion de contenido falso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jacky2060/colqwen3.5-4.5B-v3-GGUF
- Modelo base: https://huggingface.co/athrael-soju/colqwen3.5-4.5B-v3
- llama.cpp: https://github.com/ggml-org/llama.cpp
