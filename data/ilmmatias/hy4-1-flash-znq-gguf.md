# ilmmatias/Hy4.1-Flash-ZNQ-GGUF

## Resumen

Hy4.1-Flash-ZNQ-GGUF es una coleccion de cuantizaciones dinamicas GGUF del modelo Hy4.1-Flash de Tencent, publicado por el usuario ilmmatias en Hugging Face. El modelo base es un transformer MoE hibrido de 155,5B parametros de backbone mas 63,5B parametros en Per-Layer Engram Embeddings (PLE), con 42 capas y 512 expertos enrutados, disenado para inferencia conversacional de alta fidelidad en llama.cpp.

La relevancia de esta ficha radica en que el autor ha desarrollado un formato propio de cuantizacion, ZNQ, con una matriz de importancia covariante de rango 32 y asignacion de bits por bandas de profundidad, lo que permite reducir el modelo de 290 GiB en BF16 hasta 61 GiB en la variante ZNQ2_L con una perdida de perplejidad controlada. El repositorio incluye tambien un shard separado para los PLE (51,63 GiB en ZNQ7_S) que puede mantenerse fuera de VRAM via mmap, y logits de referencia precalculados para evaluar la fidelidad de cada cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: DSA Sparse MLA + Sliding Window MLA, 42 capas, 512 expertos enrutados, con Per-Layer Engram Embeddings (PLE) |
| Parametros totales | 155.577.737.805 (backbone MoE) + 63,5B (PLE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ZNQ7_L, ZNQ6_L, ZNQ5_L, ZNQ5_M, ZNQ4_L, ZNQ4_M, ZNQ3_L, ZNQ3_M, ZNQ2_L (PLE en ZNQ7_S; mmproj en ZNQ6_M) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | GGUF (tambien BF16 GGUF de referencia) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-Flash de Tencent combina atencion MLA dispersa (DSA Sparse MLA) con MLA de ventana deslizante en un backbone MoE de 42 capas y 512 expertos enrutados, complementado con Per-Layer Engram Embeddings (PLE), un mecanismo de memoria/embeddings por capa de 63,5B parametros. El modelo se distribuye de forma nativa en BF16 y el 96% o mas de sus parametros principales residen en las 41 capas MoE (blk.1..41), segun las notas del autor de la cuantizacion.

El proceso de cuantizacion emplea una matriz de importancia covariante de rango 32 ("frequent directions"), GPTQ con bloques de 32 y descomposicion Woodbury, dos pasadas de coordinate descent por bloques, tres pasadas elementwise y una tecnica de restauracion de escala (`d_SP`) para bit depths de 2 o menos que evita el colapso de varianza en SwiGLU. Los tensores sensibles de enrutamiento, hyper-conexion, indexer y control de Engram se mantienen en F32 o BF16. La asignacion de bits es por bandas de profundidad (1-5, 6-15, 16-18, 19-29, 30-41) porque la matriz de importancia muestra un gradiente monotono de sensibilidad: las capas profundas tienen ordenes de magnitud mas energia de activacion que las tempranas. No se detallan los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y generacion de codigo: capacidades esperables de un LLM de 155B, aunque no se documentan explicitamente en la model card.
- Vision: el repositorio incluye un proyector multimodal `Hy4.1-Flash-mmproj-ZNQ6_M.gguf`, lo que indica soporte de entrada de imagenes.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modo de razonamiento extendido (thinking mode): no documentado.
- Compatibilidad con endpoints estandar (tag `endpoints_compatible`).

## Casos de uso

- Despliegue local de un LLM de gran escala en un servidor con GPU de 80-96 GB: con la variante ZNQ3_L (79,56 GB) o ZNQ4_L (97,03 GB) y el shard PLE en mmap fuera de VRAM, el modelo cabe en una A100 80GB o H100 80GB con overhead minimo.
- Evaluacion de cuantizaciones y reproduccion de fidelidad: el repositorio incluye logits de referencia BF16 (`.kld`) y el corpus `eval-500K-hy41.txt`, lo que permite al investigador medir la degradacion exacta (KLD, PPL, top-1) de cada tier antes de elegirlo para produccion.
- Investigacion sobre asignacion de bits por profundidad en modelos MoE: las recetas de bandas de profundidad y la matriz de importancia de rango 32 sirven como referencia reproducible para estudiar tecnicas de compresion en arquitecturas con 512 expertos.
- Aplicaciones de vision-lenguaje: cargando el proyector `mmproj-ZNQ6_M` junto a cualquier tier ZNQ se habilita entrada multimodal (imagen + texto) en llama.cpp para tareas de captioning o QA visual con contexto conversacional.
- Servicio conversacional en produccion con llama.cpp server: al ser GGUF y estar etiquetado como `endpoints_compatible`, se integra en APIs de endpoints (compatible con OpenAI) para atender conversaciones multi-turno con un modelo de 155B sin necesidad de cuantizacion propietaria.
- Experimentacion con ingenieria de contexto y engramas: el diseno PLE separado permite mantener los embeddings de 63,5B en disco via mmap y estudiar el impacto de su cuantizacion (ZNQ7_S) en memoria efectiva y calidad, algo poco frecuente en modelos abiertos.
- Base para fine-tuning o destilacion sobre un modelo de alta capacidad cuando se necesita un teacher de 155B en hardware de una sola GPU: la variante ZNQ2_L (65,97 GB) cabe en un H100 80GB con margen para activaciones.

## Benchmarks y rendimiento

Evaluacion de KLD y perplejidad con `llama-perplexity --kl-divergence` sobre `eval-500K-hy41.txt` (265 chunks x 2.048 tokens, plantilla de chat Hy4.1) frente a BF16 + ple-BF16 (Mean PPL base = 10,545371). Todos los tiers se evaluan con `--shard Hy4.1-Flash-ple-ZNQ7_S.gguf`.

| Cuantizacion | Tamano (GiB / GB) | Mean PPL | ΔPPL (%) | Mean KLD | Same Top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 + ple-BF16 (referencia) | 290,62 / 312,05 (+118,02 GiB PLE) | 10,5454 | 0,000% | 0,00000 | 100,00% |
| ZNQ7_L | 140,61 / 150,98 | 11,0398 | +4,688% | 0,15053 | 93,04% |
| ZNQ6_L | 118,00 / 126,71 | 11,0699 | +4,974% | 0,15286 | 92,92% |
| ZNQ5_L | 106,82 / 114,70 | 11,1435 | +5,672% | 0,16540 | 92,54% |
| ZNQ5_M | 100,28 / 107,68 | 11,1696 | +5,920% | 0,17236 | 92,37% |
| ZNQ4_L | 90,37 / 97,03 | 11,0840 | +5,108% | 0,19388 | 91,79% |
| ZNQ4_M | 83,34 / 89,48 | 11,0995 | +5,255% | 0,21781 | 91,04% |
| ZNQ3_L | 74,09 / 79,56 | 10,7284 | +1,736% | 0,25885 | 89,94% |
| ZNQ3_M | 68,15 / 73,18 | 10,9818 | +4,139% | 0,31606 | 88,64% |
| ZNQ2_L | 61,44 / 65,97 | 11,9494 | +13,314% | 0,36699 | 86,92% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ocupa entre 65,97 GB (ZNQ2_L) y 150,98 GB (ZNQ7_L), mas aproximadamente 2-8 GB para KV cache y activaciones segun contexto. Si los PLE se cargan en el shard `ple-ZNQ7_S` (55,44 GB) via mmap, no contabilizan en VRAM; si se cargan en memoria completa, anadir su tamano.
- GPU recomendadas: H100 80GB o A100 80GB para ZNQ2_L (65,97 GB) con margen ajustado; H100 80GB en configuracion de dos GPUs (tensor paralelo) para ZNQ4_L (97,03 GB) en adelante; configuraciones de 4x H100 80GB o MI300X para ZNQ7_L (150,98 GB).
- Cabe en consumer GPU: no. Ni siquiera ZNQ2_L (65,97 GB) entra en una RTX 4090 (24 GB) o RTX 5090 (32 GB); requeriria offloading masivo a RAM y el rendimiento seria muy limitado. Consumidores con 64-96 GB de RAM pueden intentar CPU inference con llama.cpp y offload parcial, con throughput bajo.
- Opciones de despliegue: llama.cpp con build ZNQ-enabled (repositorio https://github.com/ilmmatias/llama.cpp) es el unico runtime confirmado; no hay soporte documentado para vLLM, Ollama, TGI u otros por el formato propietario ZNQ.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen datos comparativos con otros modelos de la misma categoria (MoE de ~155B con cuantizacion GGUF), ni resultados de benchmarks de tareas frente a alternativas.

## Limitaciones y advertencias

- Requiere un build especifico de llama.cpp (fork de ilmmatias) con soporte ZNQ: no funciona con builds oficiales ni con otras herramientas de inferencia, lo que limita portabilidad y mantenimiento.
- La licencia es `other` y no se detallan los terminos de uso comercial en la informacion disponible: es imprescindible consultar la licencia del modelo base `tencent/Hy4.1-flash` antes de cualquier uso en produccion.
- Riesgo de alucinacion: no se documenta, pero es inherente a un LLM de 155B sin datos publicados de evaluacion en tareas de fidelidad factual.
- Idiomas soportados no disponibles: no se puede garantizar rendimiento fuera del chino e ingles sin pruebas.
- La asignacion de bits por bandas de profundidad y la proteccion de tensores sensibles (F32/BF16) hacen que el formato no sea interoperable con cuantizaciones GGUF estandar (Q4_K_M, etc.) ni con sus herramientas de repackaging.
- El shard PLE separado debe cargarse explicitamente con `--shard`: omitirlo degrada gravemente el comportamiento o impide la carga segun la configuracion.
- Las cifras de KLD/PPL son frente a BF16 en un corpus concreto (`eval-500K-hy41.txt`) y no sustituyen evaluaciones en tareas reales (codigo, matematicas, razonamiento).
- Trazabilidad de cuantizacion: el autor solo documenta cinco bandas de profundidad para ffn_down_exps y ffn_gate_up_exps en la tabla de recetas (la tabla se corta en ZNQ5_M), por lo que las recetas de tiers inferiores no estan completamente publicadas.
- Tamano del repositorio de 2.475,6 GB: la descarga completa es inviable para la mayoria de entornos; debe seleccionarse un unico tier y shard PLE.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/Hy4.1-Flash-ZNQ-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Fork de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
