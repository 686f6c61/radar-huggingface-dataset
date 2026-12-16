# AGofficial/Qwen4-9b

## Resumen

Qwen4-9b es un modelo multimodal y de razonamiento distribuido por el usuario AGofficial, construido a partir de Qwen/Qwen4-35B-A3B mediante una técnica de "cirugía estructural de pesos" sin entrenamiento (0 pasos de gradiente). El resultado es un único archivo GGUF de 3,86 GiB que conserva las 40 capas del decoder original, la ventana de contexto nativa de 1.048.576 tokens y el soporte de visión nativa mediante un proyector `mmproj-F16.gguf` de 0,84 GiB. La arquitectura es un transformer MoE con dimensión oculta de 2048, 64 expertos enrutados por capa (8 activos más 1 compartido) y un flujo residual de hiper-conexiones de 4 ramas.

La relevancia del modelo radica en su estrategia de compresión agresiva: en lugar de destilar o reentrenar, el autor selecciona los 64 expertos más usados por capa según las frecuencias de enrutamiento reales de un imatrix calibrado con 380.928 tokens, y los cuantiza a IQ2_XS sobre un backbone denso en Q4_K_M. Según los datos del autor, el modelo completo con visión se carga en unos 8 GB de VRAM y alcanza unos 78 tok/s en una RTX 5070 Laptop. Está pensado para entornos de edge AI y para servir como modelo borrador en decodificación especulativa junto al Qwen4-35B-A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hiper-conexiones (4 ramas), 40 capas de decoder, soporte multimodal con mrope |
| Parametros totales | ~10,3B (10.996.709.760 según metadatos del Hub) |
| Parametros activos | 8 expertos enrutados + 1 compartido por capa (no se indica el total de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | GGUF: backbone Q4_K_M (embeddings y LM head en Q4_K), expertos IQ2_XS, tabla PLE IQ4_NL, proyector de visión F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más `mmproj-F16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros con 20,5B adicionales en una tabla PLE (per-layer token embedding) y 2B en una cabeza MTP. Qwen4-9b conserva las 40 capas del decoder, la dimensión oculta de 2048 con 4 ramas de hiper-conexiones y la geometría de contexto de 1M tokens, pero descarta la cabeza MTP. La tabla PLE original de 20,5B parámetros se sustituye por una versión compacta mapeada por hash de 134,0M parámetros (71,9 MiB en IQ4_NL). Los 256 expertos enrutados por capa del original se reducen a 64, seleccionados mediante las frecuencias de enrutamiento (`counts`) de un imatrix calibrado con 380.928 tokens, en lugar de por la métrica `in_sum2`, que según el autor sesgaba la selección por activaciones atípicas.

No hubo entrenamiento ni destilación: todos los pesos retenidos se recortan estructuralmente del checkpoint original y se cuantizan con el imatrix. El autor documenta ablaciones con perplejidad en WikiText-2 que muestran que la tabla PLE es crítica (anularla degrada la perplejidad de 17,44 a 99,29), que la cuantización por debajo de 2 bits colapsa la calidad (IQ1_S lleva K=96 de 12,40 a 41,94 de PPL) y que la combinación final (64 expertos, IQ2_XS, Q4_K_M) alcanza 21,33 de PPL frente a los 17,44 de la referencia con IQ4_XS de 6,38 GiB. El modelo comparte tokenizador, flujo residual y geometría de representación con Qwen4-35B-A3B, lo que permite usarlo como modelo borrador en decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) mediante etiquetas think.
- Comprensión de imágenes y OCR nativa a través del proyector `mmproj-F16.gguf`, con `image_token_id = 248056` y mrope preservados.
- Generación de código y matemáticas (capacidad heredada del modelo base, sin benchmarks publicados en la información disponible).
- Soporte de decodificación especulativa como modelo borrador para Qwen4-35B-A3B.
- Conversación multi-turno con contexto muy largo (hasta 1.048.576 tokens nativos).
- Capacidad multilingüe limitada al inglés según la model card.
- No se menciona soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Asistente multimodal en local para equipos con GPU de 8 GB: el modelo carga junto con el proyector de visión en unos 14,5 s y procesa texto e imágenes en un único archivo GGUF, lo que lo hace adecuado para prototipos de OCR y descripción de imágenes sin depender de la nube.
- Decodificación especulativa en producción: al compartir tokenizador y geometría con Qwen4-35B-A3B, puede usarse como `--model-draft` en llama.cpp para acelerar la inferencia del modelo grande manteniendo la distribución de salida.
- Procesamiento de documentos largos: con 1M tokens de contexto nativo, es viable pasar contratos, informes o transcripciones completas en una sola llamada para resumen o extracción de información.
- Razonamiento con esfuerzo configurable: los modos `off`/`low`/`high`/`xhigh` permiten ajustar el coste computacional según la tarea, desde respuestas rápidas hasta cadenas de razonamiento extensas en problemas matemáticos o de código.
- Servidor de chat local con interfaz web: el repositorio incluye un servidor FastAPI con subida de imágenes y controles de esfuerzo de razonamiento, utilizable como demo o como base para herramientas internas.
- Evaluación de técnicas de compresión de MoE: el modelo y sus ablaciones documentadas sirven como caso de estudio reproducible para investigar selección de expertos por frecuencia de enrutamiento y cuantización sub-4-bit.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son ablaciones de perplejidad en WikiText-2 (test, `n_ctx=512`, 10 chunks) medidas con `llama-perplexity` de llama.cpp b13335 sobre una RTX 5070 Laptop de 8 GB:

| Build | Expertos/capa | Activos | Backbone / Expertos | Tamano | WikiText-2 PPL |
|---|---:|---:|---|---:|---:|
| K=16, U=6 | 16 | 6 | Q5_K–Q8_0 / IQ4_XS | 3,32 GiB | 102,11 |
| K=64 (ablación sin PLE) | 64 | 8 | Q5_K–Q8_0 / IQ4_XS | 6,38 GiB | 99,29 |
| K=20, U=4 | 20 | 4 | Q5_K–Q8_0 / IQ4_XS | 3,57 GiB | 85,56 |
| K=20, U=8 | 20 | 8 | Q5_K–Q8_0 / IQ4_XS | 3,57 GiB | 59,95 |
| K=96, U=8 (IQ1_S) | 96 | 8 | Q3_K_M / IQ1_S | 3,71 GiB | 41,94 |
| K=48, U=8 (IQ2_S) | 48 | 8 | Q4_K_M / IQ2_S | 3,63 GiB | 25,75 |
| K=48, U=8 (IQ3_XXS) | 48 | 8 | Q4_K_M / IQ3_XXS | 3,98 GiB | 23,75 |
| Qwen4-9b (final) | 64 | 8 | Q4_K_M / IQ2_XS | 3,86 GiB | 21,33 |
| K=64 (referencia IQ4_XS) | 64 | 8 | Q5_K–Q8_0 / IQ4_XS | 6,38 GiB | 17,44 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,86 GiB para el GGUF de texto más 0,84 GiB para el proyector de visión, aproximadamente 4,7 GiB de pesos; el autor reporta que ambos caben en 8 GB de VRAM con margen para el contexto KV.
- GPU recomendadas: el autor valida el modelo en una RTX 5070 Laptop de 8 GB; cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería ser suficiente. Para contextos muy largos (cerca de 1M tokens) se necesitará más VRAM por la caché KV.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (requiere build con soporte `qwen4exp`, b12973+; probado con b13335), `llama-server` para API compatible con OpenAI, y el servidor de chat incluido en el repositorio (FastAPI + uvicorn). No se menciona compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: carga completa (texto + visión) en ~14,5 s y ~78 tok/s (~13 ms/token) en RTX 5070 Laptop de 8 GB según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tamano GGUF | Licencia |
|---|---|---|---|---|---|
| Qwen4-9b (este modelo) | ~10,3B (MoE, 64 expertos) | 1.048.576 | Si | 3,86 GiB + 0,84 GiB | Apache 2.0 |
| Qwen4-35B-A3B (origen) | 35B + 20,5B PLE + 2B MTP | 1.048.576 | Si | 29,84 GB (UD-IQ4_XS, 2 shards) | No disponible |
| Qwen4-9b-Preview (anterior) | ~9,0B (MoE, 48 expertos) | 1.048.576 | No | 3,27 GB | Apache 2.0 |

La comparativa se limita a los modelos citados en la información disponible; no hay datos de otros modelos de la misma categoría para comparar rendimiento en benchmarks estándar.

## Limitaciones y advertencias

- El modelo no ha sido entrenado ni ajustado: es un recorte estructural del checkpoint original, por lo que puede heredar sesgos del modelo base y presentar degradación de calidad frente a este (PPL 21,33 frente a 17,44 de la referencia IQ4_XS).
- Riesgo de alucinación: al ser un MoE comprimido con expertos cuantizados a 2,31 bits por peso, la fidelidad de las respuestas puede verse afectada, especialmente en tareas que dependan de expertos descartados durante la selección.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- Contexto: aunque la ventana nativa es de 1M tokens, el uso práctico de contextos muy largos en 8 GB de VRAM estará limitado por la memoria de la caché KV; el autor solo reporta pruebas con `-c 8192`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe tener una licencia compatible; no se detalla en la información disponible.
- Dependencia de herramientas: requiere un build reciente de llama.cpp con soporte `qwen4exp` (b12973+); versiones anteriores no cargarán el modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y está creado en diciembre de 2026; se trata de un artefacto muy reciente y poco validado por la comunidad.
- La cabeza MTP del modelo original se ha eliminado, por lo que no se puede usar el entrenamiento multi-token prediction nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGofficial/Qwen4-9b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Checkpoint anterior: https://huggingface.co/AGofficial/Qwen4-9b-Preview
- Listado de modelos de CleverThis (resultado de búsqueda): https://cleverthis.com/models/
