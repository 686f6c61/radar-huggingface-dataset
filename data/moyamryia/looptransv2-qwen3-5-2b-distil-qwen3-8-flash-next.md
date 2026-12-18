# MoyaMryia/LoopTransV2-Qwen3.5-2B-Distil-Qwen3.8-Flash-Next

## Resumen

LoopTransV2-Qwen3.5-2B-Distil-Qwen3.8-Flash-Next es un checkpoint experimental de investigación publicado por MoyaMryia que aplica un esquema de transformer con pesos compartidos en bucle (looped transformer) y detención dinámica por token (dynamic halting) sobre Qwen3.5-2B. El modelo parte del export comunitario de layout en bucle `t0599M` de arianraje/looptransv2-qwen3.5-2b-s2-trial-m0 (commit c39b7e28), que reescribe las 24 capas físicas de Qwen3.5-2B en bloques repetidos: bloques en las capas físicas [4, 8, 12] con pases canónicos 2/3/2, lo que da 36 capas lógicas por defecto y hasta 45 con los pases máximos.

Sobre esa base se aplicó un LoRA (r=16, alpha=32, capas 4..23, fusionado en `model.safetensors`) y destilación desde el profesor Qwen3.8-Flash-Next mediante su API, con 9.605 filas de entrenamiento (7.880 con etiquetas suaves top-k del profesor y 1.725 solo con entropía cruzada) y 602 pasos de optimizador. Además se entrenaron decididores de halting por bloque con REINFORCE, que redujeron las capas esperadas de 35,74 a 28,99.

Su relevancia es metodológica más que de producto: demuestra que un transformer con pesos compartidos y profundidad adaptativa por token puede entrenarse por destilación y ejecutarse en inferencia, con una mejora medida en tareas procedurales de coincidencia exacta (22/60 frente a 10/60 de la base) usando aproximadamente un 19% menos de capas. El autor lo describe explícitamente como un "research toy".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle con pesos compartidos (looped transformer) sobre Qwen3.5-2B: 24 capas físicas con GDN (atención lineal) y atención completa cada 4 capas; bloques de bucle en capas físicas [4, 8, 12], longitud 3; pases canónicos [2, 3, 2] = 36 capas lógicas, máximos [3, 4, 3] = 45 capas lógicas, mínimo 24 |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre indica base 2B) |
| Parametros activos | No aplica (no es MoE); el halting dinámico reduce capas lógicas ejecutadas, no parámetros activos |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantizacion | bf16 (safetensors y GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen3.8-flash-next-community-1.0 (etiquetada como `other`); la base de bucle y Qwen3.5-2B son Apache-2.0 |
| Formato de pesos | safetensors (bf16, 3,76 GB), GGUF (bf16), más `dynamic_loop_v2.safetensors` con embeddings de iteración, puertas de bloque y decididores de halting |

## Arquitectura y entrenamiento

La arquitectura es un transformer con pesos compartidos entre bloques repetidos. Las 24 capas físicas de Qwen3.5-2B se reorganizan en tres bloques de bucle de longitud 3 situados en las capas físicas 4, 8 y 12; cada bloque se ejecuta un número configurable de pases (canónico 2/3/2, máximo 3/4/3), de modo que la profundidad lógica efectiva varía entre 24 y 45 capas. La atención alterna capas GDN de atención lineal con capas de atención completa cada cuarta capa. El layout queda fijado en `loop_manifest.json` con `schedule_id` 7db0d5809f9b29f5 y profundidad 36.

El entrenamiento consistió en una etapa de destilación (Stage-1, Plan-A) sobre 9.605 filas generadas con la API del profesor Qwen3.8-Flash-Next (id `qwen3.8-flash`), que aporta texto de respuesta y distribuciones de etiquetas suaves top-k por token. Se usaron 602 pasos de optimizador con 32 filas por paso, AdamW con lr 1,5e-4, programación coseno con reinicios en caliente, un anclaje de profundidad canónica (`mono`), máscara causal en sombra para los tokens de prefill y REINFORCE para los decididores de halting. Un LoRA de r=16 y alpha=32 sobre las capas 4..23 se fusionó en los pesos finales. La política de halting aprendida redujo las capas esperadas de 35,74 a 28,99, los pases del bloque 8 de 2,84 a 1,61 y la regularización de ponderación de 0,059 a 0,033. Los modos de inferencia disponibles son `canonical`, `soft`, `soft_st`, `hard_greedy` (por defecto) y `committed` (profundidades explícitas).

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (`chat_template.jinja`).
- Razonamiento procedural y tareas de coincidencia exacta: es el bucket donde se concentra la mejora del ajuste (18/30 canónico y 20/30 con halting dinámico, frente a 8/30 de la base Qwen3.5-2B).
- Matemáticas básicas: el bucket de matemáticas no mejora respecto a la base (2/8 en ambos).
- Profundidad adaptativa por token: el modelo decide cuántos pases ejecutar en cada bloque mediante decididores de halting entrenados con REINFORCE.
- Ejecución con profundidad configurable: modos canónico (36 capas), dinámico aproximado (~29 capas) o profundidades explícitas por bloque.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre transformers con pesos compartidos: el checkpoint sirve para reproducir y extender experimentos de profundidad adaptativa, comparando los modos `canonical`, `soft`, `soft_st`, `hard_greedy` y `committed` con el mismo prompt y decodificación greedy.
- Estudio de destilación con etiquetas suaves top-k: las 9.605 filas con distribuciones del profesor permiten analizar el efecto de la destilación blanda frente a la entropía cruzada pura (7.880 frente a 1.725 filas) en un modelo pequeño.
- Evaluación de políticas de halting: los decididores `BlockHaltingDecider` (ocultos de 256, distribución stick-breaking por pase) permiten medir el compromiso entre capas ejecutadas (28,99 esperadas frente a 35,74 iniciales) y precisión.
- Pruebas de integración en llama.cpp: el fork `looptrans` añade `--looptrans-mode`, `--looptrans-threshold`, `--looptrans-depths` y `llama-looptrans-prof`, útil para validar la implementación del grafo de bucle en un runtime de producción.
- Generación de texto en inglés de baja exigencia en hardware modesto: con pesos bf16 de 3,76 GB y ejecución en iGPU Intel Arc vía Vulkan, sirve para prototipos locales de chat o completado.
- Benchmarking de tareas procedurales verificables: el conjunto `dev_v2_180` con verificadores por bucket permite comparar variantes de layout en bucle frente a la base Qwen3.5-2B bajo condiciones idénticas.

## Benchmarks y rendimiento

Evaluación en el split de desarrollo (primeras 60 filas de `dev_v2_180`), prompt idéntico, decodificación greedy, `max_new=400`, ejecutada con el fork `looptrans` de llama.cpp sobre iGPU Intel Arc (Vulkan):

| Modelo | Aciertos /60 | Bucket matemáticas (8 verificables) | Bucket procedural (30) |
|---|---:|---:|---:|
| Qwen3.5-2B (base) | 10 | 2/8 | 8/30 |
| Base con layout en bucle (T0599M) | 10 | 1/8 | 9/30 |
| Este modelo, canónico (36 capas) | 20 | 2/8 | 18/30 |
| Este modelo, hard_greedy (dinámico, ~29 capas) | 22 | 2/8 | 20/30 |

Notas del autor: la ganancia se concentra casi por completo en el bucket procedural de coincidencia exacta; el bucket de matemáticas no cambia. 22 de los 60 ítems de desarrollo usan verificadores no implementados. El halting dinámico coincide con el canónico en 56/60 ítems mientras emplea aproximadamente un 19% menos de capas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,76 GB en bf16 para `model.safetensors` (más el pequeño `dynamic_loop_v2.safetensors`); el GGUF bf16 ocupa un tamaño similar. No se documentan cuantizaciones de menor precisión.
- GPU recomendadas: no hay recomendaciones oficiales; la evaluación se realizó en una iGPU Intel Arc con Vulkan, lo que indica que el modelo cabe en hardware de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~4-5 GB de VRAM libre en bf16 (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB), siempre que el runtime soporte la arquitectura `looptrans`.
- Opciones de despliegue: únicamente el fork `looptrans` de llama.cpp (MoyaMryia/looptrans-llama), aplicando `patches/*.patch` sobre el commit upstream `0980447e53de96698b19db261baba9a21d6a3707`. No se documenta soporte en vLLM, TGI, Ollama ni transformers estándar.
- Latencia y throughput: no disponibles. El autor indica que el modo dinámico usa ~19% menos capas que el canónico, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (dev, 60 filas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopTransV2-Qwen3.5-2B-Distil-Qwen3.8-Flash-Next | Base 2B, 24 capas físicas / 36-45 lógicas | No disponible | 20/60 canónico; 22/60 dinámico | qwen3.8-flash-next-community-1.0 | Hugging Face, 622 descargas |
| arianraje/looptransv2-qwen3.5-2b-s2-trial-m0 (T0599M) | Base 2B, 24 capas físicas / 36 lógicas | No disponible | 10/60 | Apache-2.0 (según model card del export) | Hugging Face (subcarpeta t0599M) |
| Qwen/Qwen3.5-2B | 2B | No disponible | 10/60 | Apache-2.0 | Hugging Face |

La ventaja de este checkpoint frente a la base con layout en bucle y frente a Qwen3.5-2B se limita al bucket procedural; en matemáticas los tres rinden igual o peor. La comparativa con otros modelos de 2B no es posible con los datos disponibles, ya que la evaluación solo cubre estas tres variantes.

## Limitaciones y advertencias

- Es un artefacto de investigación ("research toy"): el autor no lo presenta como modelo listo para producción.
- La mejora de rendimiento es estrecha: solo en el bucket procedural de coincidencia exacta; en matemáticas no hay ganancia (2/8) y 22 de 60 ítems de desarrollo usan verificadores no implementados, lo que debilita la medición.
- Solo inglés; no se documenta soporte multilingüe.
- Longitud de contexto no documentada; el ejemplo de uso fija `-c 2048`.
- Requiere un fork específico de llama.cpp con la arquitectura `looptrans`; no funciona en runtimes estándar sin aplicar los parches.
- Licencia restrictiva: la licencia del profesor Qwen Community License 1.0 exige atribución del nombre del modelo para productos comerciales con más de 100M de usuarios mensuales o 20M USD de ingresos mensuales, y una licencia Qwen separada para negocios de Model-as-a-Service o asistentes de trabajo con IA. Revisar antes de cualquier uso comercial o como servicio de API.
- Riesgo de alucinación: no evaluado; el modelo es pequeño (base 2B) y el conjunto de evaluación es reducido (60 filas).
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los pesos del profesor no se redistribuyen, pero el corpus de destilación deriva de su API, lo que arrastra las condiciones de la licencia del profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoyaMryia/LoopTransV2-Qwen3.5-2B-Distil-Qwen3.8-Flash-Next
- Modelo base (export en bucle T0599M): https://huggingface.co/arianraje/looptransv2-qwen3.5-2b-s2-trial-m0/tree/c39b7e283ac63987d79b5898b197721edb80fc41/t0599M
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Fork de llama.cpp con soporte `looptrans`: https://github.com/MoyaMryia/looptrans-llama
