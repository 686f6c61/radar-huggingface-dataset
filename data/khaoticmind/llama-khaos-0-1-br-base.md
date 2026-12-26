# KhaoticMind/llama-khaos-0.1-br-base

## Resumen

llama-khaos-0.1-br-base es un modelo de lenguaje base de tipo Llama (`LlamaForCausalLM`) con 100.685.568 parámetros exactos, desarrollado por KhaoticMind y entrenado desde cero en PyTorch puro, íntegramente en local sobre una única RTX 5060 Ti de 16 GB. Su propósito es el preentrenamiento nativo en portugués de Brasil (`pt-BR`), con un vocabulario BPE propio de 16.384 tokens que evita el sesgo anglófono típico de los tokenizadores heredados de modelos grandes.

El modelo se plantea como pieza educativa y reproducible: el autor publica el código, la documentación didáctica (`docs/00`..`31`) y todos los hiperparámetros. Con 14 capas, dimensión oculta 768 y atención con GQA 3:1, su ventana de contexto está limitada a 1.024 tokens, lo que lo sitúa en la categoría de modelos tiny orientados a experimentación y a la enseñanza de pipelines completos de preentrenamiento.

La relevancia actual reside en que demuestra que un corpus de calidad en portugués (`gigaverbo-v2` más Wikipedia en portugués) permite obtener un modelo base con perplejidad de validación de 17,6 y 0,976 bits por byte en menos de 13 horas de entrenamiento en una GPU de consumo. No obstante, al tratarse de un modelo base sin ajuste fino de chat, no está pensado para uso conversacional directo ni para producción sin adaptación posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`), GQA 3:1, SwiGLU, RMSNorm, RoPE |
| Parámetros totales | 100.685.568 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (`max_position_embeddings`) |
| Tipos de cuantización | GGUF F16 y Q8_0 publicados; cuantizaciones adicionales de llama.cpp no verificadas en la información disponible |
| Idiomas soportados | Portugués de Brasil (`pt-BR`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

Hiperparámetros adicionales publicados: `hidden_size` 768, `num_hidden_layers` 14, 12 cabezas de atención y 4 cabezas KV (`head_dim` 64), `intermediate_size` 2.048, `rope_theta` 10.000, `rms_norm_eps` 1e-5, `tie_word_embeddings` true y vocabulario ByteLevel BPE de 16.384 tokens (4,24 bytes/token, 1,528 tokens/palabra).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con paridad numérica 1:1 respecto a `transformers` y soporte nativo en `llama.cpp`. Emplea grouped-query attention con razón 3:1 (12 cabezas de consulta, 4 de clave/valor), FFN con activación SwiGLU de dimensión intermedia 2.048, normalización RMSNorm y embeddings de entrada y salida compartidos (`tie_word_embeddings`). El tokenizador es un BPE ByteLevel propio entrenado para portugués de Brasil, con un inventario de 16.384 tokens que reduce el coste por token respecto a vocabularios multilingües grandes.

El corpus de entrenamiento combina `Polygl0t/gigaverbo-v2` (shards `edu_high` 00–02, revisión `7058ccf19eaeaf4505a96fc7e5305a01fc441fd8`) y `wikimedia/wikipedia` (`20231101.pt`, revisión `b04c8d1ceb2f5cd4588862100d08de323dccfbaa`), con 2,215B tokens disponibles y un conjunto de validación held-out de 0,756B tokens (shard `edu_high` 04). El preentrenamiento cubrió 30.500 pasos con 65.536 tokens por paso, lo que equivale a unos 2,0B tokens vistos, en precisión `bf16` con `torch.compile`, optimizador AdamW, `max_lr = 6e-4` con 500 pasos de warmup y decaimiento coseno hasta `6e-5`. El coste total fue de 12 h 41 min en una RTX 5060 Ti con 5,44 GiB de VRAM ocupada. No se aplicó RLHF, DPO ni ningún ajuste fino de instrucciones: existe una versión SFT separada en `KhaoticMind/llama-khaos-0.1-br`.

## Capacidades

- Generación de texto por continuación de prompt en portugués de Brasil, con fluidez gramatical razonable para su tamaño.
- Modelo base sin alineación conversacional: no sigue instrucciones, no mantiene formato de chat y no dispone de plantilla de diálogo.
- Capacidad multilingual limitada al portugués de Brasil declarado; no se documenta rendimiento en portugués europeo ni en otros idiomas.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidad de visión, audio ni modalidad distinta del texto.
- Razonamiento matemático y factual muy limitado por su escala; el propio autor lo describe como un modelo de estudio y reproducción.
- Inferencia compatible con `transformers` (text-generation-inference y endpoints compatibles según las etiquetas del Hub) y con `llama.cpp` mediante los GGUF incluidos.
- Ventana efectiva de 1.024 tokens: no debe superarse `-c 1024`.

## Casos de uso

- Docencia y demostración de preentrenamiento desde cero: el repositorio incluye documentación didáctica (`docs/00`..`31`) y el código completo, por lo que sirve para explicar tokenización, currículo de entrenamiento y validación de forma reproducible en una GPU de consumo.
- Reproducción de experimentos académicos: al publicarse revisiones exactas de los datasets y todos los hiperparámetros, se puede repetir el entrenamiento y obtener las métricas declaradas (val_ppl 17,6, 0,976 bits/byte) en menos de 13 horas.
- Ajuste fino posterior de tareas específicas en portugués: su tamaño de 100M hace viable el fine-tuning completo en una sola RTX 5060 Ti, por ejemplo para clasificación de texto, extracción de entidades o resumen de documentos breves con ventana de 1.024 tokens.
- Aprendizaje de tokenización en portugués de Brasil: el BPE propio de 16.384 tokens con 4,24 bytes/token es un artefacto útil para comparar eficiencia de vocabularios frente a tokenizadores multilingües grandes en corpus `pt-BR`.
- Generación de continuaciones cortas en entornos con recursos mínimos: los GGUF Q8_0 (102,08 MiB) y F16 (192,65 MiB) permiten ejecutar el modelo en CPU o en GPU de gama baja dentro de `llama.cpp`, alcanzando unas 1.387 tok/s en CUDA sobre la RTX 5060 Ti.
- Punto de partida para destilación o entrenamiento de modelos mayores con vocabulario `pt-BR`: las métricas de validación publicadas permiten usar este modelo como línea base de comparación para escalar arquitectura y datos.
- Prototipado de pipelines de inferencia con cuantización: sirve para probar integraciones de `llama-completion` y configuraciones de decodificación (`temperature`, `top_k`, `repetition_penalty`) antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Métricas de evaluación publicadas por el autor:

| Benchmark | Resultado |
|---|---|
| Pérdida de validación (held-out) | 2,8681 |
| Perplejidad de validación (`val_ppl`) | 17,6 |
| Bits-per-byte (validación) | 0,976 bits/byte |
| ENEM Challenge 0-shot, `acc_pmi` sin sesgo (1.431 preguntas) | 23,83 % ± 1,13 % (azar = 20,0 %) |
| ENEM Challenge 0-shot, `acc_norm` / `acc_letter` | 28,02 % / 17,68 % (el autor remite a una auditoría de sesgo en su GitHub) |

El rendimiento en ENEM está solo ligeramente por encima del azar estadístico en la métrica sin sesgo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,3 GiB en bf16/f16 (100,7M parámetros con embeddings atados) más la caché KV para 1.024 tokens; el autor reporta 5,44 GiB durante el entrenamiento, no durante la inferencia.
- GPU recomendadas: cualquier GPU de consumo con 1-2 GB de VRAM libre es suficiente; el modelo se entrenó en una RTX 5060 Ti de 16 GB y la inferencia se validó en la misma GPU en modo CUDA.
- Cabe en GPU de consumo: sí, prácticamente en cualquier tarjeta actual, incluidas GPUs integradas con suficiente memoria compartida o incluso en CPU.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`, con `dtype=torch.bfloat16` y `device_map="auto"`), `llama.cpp` con los GGUF publicados (`llama-completion -no-cnv -ngl 99 -c 1024`), y text-generation-inference o endpoints compatibles según las etiquetas del Hub. No se documenta integración con vLLM ni Ollama.
- Latencia y throughput: aproximadamente 1.387 tokens/segundo en CUDA con el GGUF Q8_0 sobre RTX 5060 Ti según el autor. No hay cifras publicadas para CPU ni para otros GPUs.
- Tamaño en disco: repositorio de 0,5 GB; GGUF F16 de 192,65 MiB y GGUF Q8_0 de 102,08 MiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-khaos-0.1-br-base | 100,7M | 1.024 | pt-BR | MIT | Hugging Face, pesos safetensors y GGUF |
| KhaoticMind/llama-khaos-0.1-br (versión SFT) | 100,7M | 1.024 | pt-BR | MIT | Hugging Face |
| Modelos tiny de tipo SmolLM/TinyStories de tamaño comparable | no disponible en la información suministrada | no disponible | no disponible | no disponible | no disponible |
| Modelos base multilingües pequeños (p. ej. ligeros de BLOOM o GPT-2) | no disponible en la información suministrada | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar la variante base y la variante SFT del mismo proyecto. El resto de alternativas de la categoría de ~100M parámetros en portugués no aparecen documentadas en los datos suministrados, por lo que no se dispone de una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base sin alineación: no responde a instrucciones ni mantiene formato conversacional. Debe usarse la versión SFT (`KhaoticMind/llama-khaos-0.1-br`) si se necesita un asistente.
- Riesgo elevado de errores factuales y alucinaciones por su escala (100M parámetros); el propio autor lo describe como modelo para estudio y experimentación.
- Razonamiento limitado: el resultado en ENEM Challenge 0-shot (`acc_pmi` 23,83 %) está solo 3,83 puntos por encima del azar.
- Ventana de contexto restringida a 1.024 tokens; superar `-c 1024` degrada la coherencia y puede producir errores de índice posicional.
- Cobertura idiomática limitada al portugués de Brasil; no hay evaluación de portugués europeo ni de mezcla de idiomas.
- Ausencia total de filtros de seguridad: no hay moderación de contenido generado.
- El cálculo `acc_norm` (28,02 %) difiere del `acc_letter` (17,68 %) y del `acc_pmi` sin sesgo (23,83 %); el autor remite a una auditoría de sesgo en su repositorio, por lo que conviene consultar esa auditoría antes de citar los resultados.
- Licencia MIT: permite uso comercial y redistribución con atribución, pero no incluye garantías ni cláusulas de responsabilidad sobre el contenido generado.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan ubicar el modelo frente a alternativas de la misma categoría.

## Enlaces

- Hugging Face: https://huggingface.co/KhaoticMind/llama-khaos-0.1-br-base
- Versión SFT: https://huggingface.co/KhaoticMind/llama-khaos-0.1-br
- Repositorio de código, documentación didáctica y reproducibilidad: https://github.com/KhaoticMind/llama-khaos-0.1-br
- Dataset de entrenamiento: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset de Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia
