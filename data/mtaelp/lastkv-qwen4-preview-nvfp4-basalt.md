# mtaelp/LastKV-Qwen4-Preview-NVFP4-Basalt

## Resumen

LastKV-Qwen4-Preview-NVFP4-Basalt es una cuantización no oficial a 4 bits (expertos en formato NVFP4) de ZefanCai/LastKV-Qwen4-Preview, empaquetada en un único archivo `.basalt` para el motor de inferencia Basalt. El modelo base es un derivado de Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, orientada a contexto largo y a modalidad imagen-texto (pipeline `image-text-to-text`).

Su rasgo diferencial es la integración de los adaptadores LastKV, una técnica de compresión del KV cache que reduce drásticamente la memoria necesaria para conversaciones extremadamente largas: un contexto de 1 millón de tokens ocupa unos 2,7 GB de KV cache frente a los 11,9 GB de la versión stock. Esto permite ejecutar el modelo completo, con la torre de visión y decodificación especulativa, en una sola GPU de consumo (RTX 5090 o RTX 3090) con cuantización `int8` del KV cache.

Es relevante porque demuestra que el contexto de 256K-1M tokens deja de ser exclusivo de hardware de datacenter: el autor reporta encontrar 8 de 8 hechos ocultos en un prompt de 969K tokens tanto en RTX 5090 como en RTX 3090. La contrapartida es que la lectura de prompts largos es entre 2,3 y 2,5 veces más lenta que la versión stock, y que requiere un fork específico de Basalt (`mtaelp/basalt-lastkv`) que no funciona con vLLM, llama.cpp ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con torre de visión y LastKV (compresión de KV cache); capa draft propia de Qwen4 más modelo draft DFlash 2 |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de ejecución (`--max-context 262144`); el autor reporta pruebas con prompts de hasta 969K tokens |
| Tipos de cuantizacion | Expertos NVFP4 (4 bits), proyecciones densas en int8, KV cache en int8 (`--kv int8`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (motor Basalt / fork basalt-lastkv); no compatible con safetensors estándar, GGUF, vLLM, llama.cpp ni transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B parámetros totales y 3B activos por token. Sobre él, ZefanCai aplica los adaptadores LastKV, que comprimen remotamente las entradas del KV cache para reducir su huella en memoria sin descartar información de manera irreversible. Esta build incluye la torre de visión original, los adaptadores LastKV, la capa draft nativa de Qwen4 y el modelo draft DFlash 2 procedente de Qwen4-35B-A3B-Dflash2, lo que habilita decodificación especulativa (los tok/s reportados la incluyen).

La cuantización es una conversión posterior (post-training) realizada por el autor de la ficha: expertos en NVFP4 para maximizar el aprovechamiento de las unidades FP4 de Blackwell (RTX 50) y un camino compatible con Ampere (RTX 30) mediante int8 en las proyecciones densas. No se ha publicado información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto extremadamente largo (hasta 262K tokens configurados y pruebas verificadas con 969K).
- Razonamiento y matemáticas heredados del modelo base Qwen4 (scores no disponibles para esta build).
- Codigo y generacion de texto estructurado (JSON, formatos schema-constrained), con throughput de hasta 1.433 tok/s en RTX 5090 según el autor.
- Vision: entrada imagen-texto (`image-text-to-text`) gracias a la torre de visión incluida en el paquete.
- Decodificacion especulativa integrada con capa draft propia y DFlash 2, lo que acelera generación.
- Compresion de KV cache mediante LastKV para reducir memoria en conversaciones muy largas.
- Capacidades de tool calling y agentes: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Atención al cliente con historiales kilométricos: con 1M de tokens soportados y un KV cache de 2,7 GB, el modelo puede mantener sesiones de soporte donde se consultan todas las interacciones previas del cliente sin truncar ni recuperar por RAG, siempre que se acepte la penalización de lectura de prompts (2,3-2,5 veces más lenta que stock).
- Analisis de repositorios y documentacion extensa: el modelo puede ingerir grandes bases de código o manuales en un único prompt y responder preguntas que cruzan múltiples archivos; es util en estaciones de trabajo con RTX 3090 o 5090.
- Procesamiento multimodal de lotes de documentos: la torre de visión incluida permite extraer información de capturas, diagramas o paginas escaneadas y combinarla con texto largo en la misma ventana.
- Servidores de chat con muchas conversaciones concurrentes: la reducción del KV cache (2,7 GB vs 11,9 GB por cada 1M tokens) es el caso donde el modelo supera al stock, segun el autor, cuando hay "muchas conversaciones largas a la vez".
- Generacion de texto estructurado en pipelines internos: con 1.433 tok/s en RTX 5090 para salida estructurada, es apto para extraccion de datos o generación de informes JSON en entornos de desarrollo sin datacenter.
- Experimentacion e investigacion sobre compresion de KV cache: como implementacion de referencia de LastKV con un fork concreto de Basalt, sirve para reproducir resultados y evaluar técnicas de contexto largo en GPUs de consumo.

## Benchmarks y rendimiento

El autor no ejecutó benchmarks de calidad estándar sobre esta build de 4 bits; remite al model card del modelo base para puntuaciones. Lo que sí publica son mediciones de velocidad y memoria en hardware de consumo:

| Prueba (un PC, media de 2 ejecuciones) | RTX 5090 LastKV | RTX 5090 stock | RTX 3090 LastKV | RTX 3090 stock |
|---|---|---|---|---|
| Escritura, chat (tok/s) | 716 | 711 | 261 | 268 |
| Escritura, estructurada (tok/s) | 1.433 | 1.536 | 504 | 508 |
| Lectura de prompt de 64K (tok/s) | 13.871 | ~35.000 | 3.873 | ~9.040 |

Notas del autor: las cifras de tok/s incluyen decodificación especulativa; la lectura de prompts largos es entre 2,3 y 2,5 veces más lenta que el stock; el KV cache de un 1M de tokens ocupa 2,7 GB (stock: 11,9 GB); se recuperaron 8 de 8 hechos ocultos en un prompt de 969K tokens en ambas tarjetas; con 1 a 8 peticiones simultáneas el rendimiento global no fue superior al stock.

## Requisitos de hardware

- VRAM: el repositorio pesa 34,3 GB, por lo que el modelo cabe en solitario en una RTX 5090 (32 GB, con alguna compresión adicional para el KV cache) o requiere una configuración ajustada en RTX 3090 (24 GB) por parte del autor; la model card afirma explícitamente que "cabe en una RTX 5090 o RTX 3090".
- GPUs recomendadas: RTX 5090 (rama `blackwell` del fork, NVFP4) y RTX 3090 (rama `ampere`, int8). No se mencionan A100, H100 ni otras tarjetas de datacenter.
- KV cache: usar `--kv int8`; 2,7 GB por cada 1M de tokens de conversación.
- Despliegue: exclusivamente `bin/basalt serve <archivo>.basalt --kv int8 --max-context 262144` desde el fork `mtaelp/basalt-lastkv`. No funciona con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia/throughput: 261-716 tok/s en generación según tarjeta y tipo de tarea; 3.873-13.871 tok/s de prefill en prompts de 64K. Una sola GPU por instancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LastKV-Qwen4-Preview-NVFP4-Basalt | 35B MoE / 3B activos (4 bits expertos) | 262K configurado, probado hasta 969K | Prefill 64K: 13.871 tok/s (5090); KV cache 2,7 GB/1M tokens | Apache 2.0 | Hugging Face + fork Basalt |
| ZefanCai/LastKV-Qwen4-Preview (base no cuantizado) | 35B MoE / 3B activos | Igual que la build | Scores del modelo base en su card | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NVFP4 stock | 35B MoE / 3B activos | Igual | Escritura ~igual (711-1.536 tok/s); prefill 64K ~35.000 tok/s (5090, ~2,5x más rapido); KV cache 11,9 GB/1M tokens | Apache 2.0 | Basalt estándar |
| Qwen4-35B-A3B | 35B MoE / 3B activos | Contexto nativo de Qwen4 | No disponible en esta información | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Build no oficial: "unofficial conversion" hecha por terceros (mtaelp), sin validación por Qwen ni por Zefan Cai.
- Solo funciona con el fork `mtaelp/basalt-lastkv`; la versión estándar de Basalt no soporta LastKV y otros motores (vLLM, llama.cpp, transformers) no cargan el archivo.
- La lectura de prompts largos es entre 2,3 y 2,5 veces más lenta que la versión stock: con 1-8 peticiones concurrentes no hay ganancia neta de rendimiento; el modelo está pensado para muchas conversaciones largas simultáneas.
- No hay benchmarks de calidad publicados para esta cuantización de 4 bits; la degradación por cuantización de expertos NVFP4 no está medida.
- Riesgo de alucinación inherente a los modelos de lenguaje, no evaluado específicamente en esta build.
- Sesgos conocidos e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el fork de Basalt es MIT y el soporte depende de un repositorio de terceros que puede no estar mantenido.
- Requiere una GPU de gama alta de consumo dedicada (5090 o 3090); no hay versión para datacenter ni soporte documentado en tensor-parallel multi-GPU.
- Contexto máximo configurado en el ejemplo es 262.144 tokens, aunque las pruebas puntuales llegaron a 969K; el comportamiento entre ambos extremos no está documentado en detalle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mtaelp/LastKV-Qwen4-Preview-NVFP4-Basalt
- Modelo base: https://huggingface.co/ZefanCai/LastKV-Qwen4-Preview
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork Basalt con soporte LastKV: https://github.com/mtaelp/basalt-lastkv
- Instrucciones de compilación (rama Blackwell): https://github.com/mtaelp/basalt-lastkv/blob/blackwell/docs/lastkv.md
- Basalt original: https://github.com/jesdga95/basalt
- Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
