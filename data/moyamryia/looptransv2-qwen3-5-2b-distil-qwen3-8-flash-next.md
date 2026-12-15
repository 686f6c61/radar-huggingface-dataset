# MoyaMryia/LoopTransV2-Qwen3.5-2B-Distil-Qwen3.8-Flash-Next

## Resumen

LoopTransV2-Qwen3.5-2B-Distil-Qwen3.8-Flash-Next es un checkpoint experimental de investigación desarrollado por el usuario MoyaMryia sobre el modelo base Qwen/Qwen3.5-2B. Implementa un transformer con pesos compartidos en bucle (weight-shared looped transformer) y detención dinámica por token (dynamic per-token halting), destilado a partir de la API del profesor Qwen3.8-Flash-Next. El objetivo declarado por el autor es comprobar si este esquema de bucles puede entrenarse y ejecutarse correctamente, no ofrecer un modelo listo para producción.

El modelo parte de las 24 capas físicas de Qwen3.5-2B (atención lineal GDN combinada con atención completa cada cuatro capas) y las reorganiza en bloques que se ejecutan varias veces: con el recorrido canónico de pases [2, 3, 2] se obtienen 36 capas lógicas, y con el máximo de pases [3, 4, 3] se llega a 45. La política de detención dinámica aprendida reduce el número esperado de capas de 35,74 a 28,99 durante el entrenamiento.

Es relevante ahora como artefacto de investigación sobre eficiencia en inferencia: demuestra que la detención dinámica mantiene prácticamente el mismo veredicto que el recorrido canónico (56 de 60 ítems idénticos) usando aproximadamente un 19 % menos de capas. No obstante, se trata de un checkpoint diminuto, entrenado con solo 602 pasos de optimizador y evaluado en una única muestra de 60 ítems de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos en bucle (looped transformer) sobre Qwen3.5-2B: 24 capas físicas con atención lineal GDN y atención completa cada 4.ª capa; bloques de bucle en capas físicas [4, 8, 12], longitud 3 cada uno |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parámetros activos | No disponible (no es MoE; el ahorro computacional proviene del número variable de pases por bloque) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (GGUF bf16 y safetensors bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | other / qwen3.5-2b-license (el modelo base Qwen/Qwen3.5-2B es Apache-2.0; el profesor Qwen3.8-Flash-Next usa Qwen Community License 1.0) |
| Formato de pesos | safetensors (model.safetensors bf16, 3,76 GB; dynamic_loop_v2.safetensors) y GGUF (bf16 para el fork looptrans de llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con pesos compartidos que reutiliza bloques de capas mediante pases repetidos. Los bloques de bucle comienzan en las capas físicas 4, 8 y 12, con longitud 3 cada uno. El recorrido canónico aplica pases [2, 3, 2] (36 capas lógicas), el máximo aplica [3, 4, 3] (45 capas lógicas) y el mínimo es un pase por bloque (24 capas). Se añadió un LoRA con r=16 y alpha=32 sobre las capas 4 a 23, fusionado en model.safetensors. La detención dinámica se implementa con embeddings por pase (iter_embed.{4,8,12}), compuertas por bloque (block_loop_gates.{4,8,12}) y un BlockHaltingDecider por bloque de bucle (hidden 256, con distribución stick-breaking por pase). Los modos de inferencia disponibles son canonical, soft, soft_st, hard_greedy (por defecto) y committed (profundidades explícitas).

El entrenamiento consistió en destilación sobre 9.605 filas (7.880 con etiquetas suaves top-k del profesor y 1.725 solo con entropía cruzada), generadas mediante la API del profesor Qwen3.8-Flash-Next (id qwen3.8-flash). Se ejecutaron 602 pasos de optimizador con 32 filas por paso, AdamW con lr 1,5e-4, decaimiento coseno con reinicios en caliente, anclaje de profundidad canónica (mono), máscara causal shadow para tokens de prefill y REINFORCE para los decisores de detención. La política de detención aprendió a usar menos capas: capas esperadas de 35,74 a 28,99, pases del bloque 8 de 2,84 a 1,61 y ponderación de regularización de 0,059 a 0,033.

## Capacidades

- Generación de texto en inglés con pipeline text-generation y formato conversacional.
- Razonamiento y matemáticas: el bucket de matemáticas de la evaluación de desarrollo es limitado (2 de 8 aciertos verificables, igual que el modelo base).
- Coincidencia exacta en tareas procedurales: principal mejora observada (18 de 30 en modo canónico y 20 de 30 en modo hard_greedy, frente a 8 de 30 del modelo base).
- Detención dinámica por token con cinco modos de inferencia (canonical, soft, soft_st, hard_greedy, committed).
- Compatible con endpoints (tag endpoints_compatible) y con la librería llama.cpp mediante un fork específico (arquitectura looptrans).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre transformers con pesos compartidos: el modelo permite experimentar con bucles de profundidad variable y comparar el recorrido canónico (36 capas lógicas) frente a la detención dinámica (~29 capas) con el mismo prompt y decodificación voraz.
- Estudio de destilación con etiquetas suaves top-k: las 7.880 filas con distribuciones del profesor permiten analizar cómo la destilación afecta a la coincidencia exacta en tareas procedurales.
- Evaluación de políticas de detención (halting): los decisores por bloque y los cinco modos de inferencia sirven para medir el compromiso entre profundidad media y precisión en tareas verificables.
- Pruebas de integración del fork looptrans de llama.cpp: el GGUF bf16 y las opciones --looptrans-mode, --looptrans-threshold y --looptrans-depths permiten validar la implementación de la arquitectura looptrans en hardware con Vulkan, como una iGPU Intel Arc.
- Análisis de ahorro computacional en inferencia: con una reducción de capas esperadas de 35,74 a 28,99 (aproximadamente un 19 % menos) y veredicto idéntico en 56 de 60 ítems, es un banco de pruebas para medir el coste real de la profundidad adaptativa.
- Comparación de esquemas de fusión de LoRA: el LoRA r=16/alpha=32 fusionado en model.safetensors permite estudiar el efecto de la fusión sobre el comportamiento de los bloques en bucle.
- Docencia y reproducción de experimentos: el tamaño reducido del corpus (9.605 filas, 602 pasos) y la documentación de hiperparámetros facilitan reproducir el entrenamiento en entornos modestos.

## Benchmarks y rendimiento

Evaluación en la partición de desarrollo (dev_v2_180, primeras 60 filas; bucket 1 = matemáticas, bucket 2 = procedural exacto), ejecutada con el fork looptrans de llama.cpp en una iGPU Intel Arc (Vulkan), mismo prompt renderizado, decodificación voraz y max_new=400:

| Modelo | Aciertos /60 | Bucket matemáticas (8 verificables) | Bucket procedural (30) |
|---|---:|---:|---:|
| Qwen3.5-2B (base) | 10 | 2/8 | 8/30 |
| loop-layout base (T0599M) | 10 | 1/8 | 9/30 |
| Este modelo, canonical (36 capas) | 20 | 2/8 | 18/30 |
| Este modelo, hard_greedy (dinámico, ~29 capas) | 22 | 2/8 | 20/30 |

La ganancia de precisión se concentra casi por completo en el bucket de coincidencia exacta procedural; el bucket de matemáticas no cambia. En 22 de los 60 ítems de desarrollo se usaron verificadores no implementados. La detención dinámica obtiene un veredicto idéntico al canónico en 56 de 60 ítems usando aproximadamente un 19 % menos de capas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 7,6 GB y model.safetensors en bf16 pesa 3,76 GB; el autor advierte de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles. La única referencia es una iGPU Intel Arc con Vulkan, donde el autor reporta aproximadamente 400 tok/s en evaluación de prompt y 10-18 tok/s en decodificación con bf16.
- Cabe en GPU de consumo: no hay datos confirmados; el formato bf16 de 3,76 GB sugiere que podría cargarse en GPUs de consumo con suficiente memoria, pero no se documenta ninguna prueba.
- Opciones de despliegue: llama.cpp mediante el fork looptrans (archivo src/models/looptrans.cpp y opciones --looptrans-mode, --looptrans-threshold, --looptrans-depths); PyTorch con la clase LoopedQwen35V2 (24 capas, ft_v2/model_v2.py) más dynamic_loop_v2.safetensors, o el model.safetensors fusionado con el archivo dinámico. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: ~400 tok/s de prompt eval y 10-18 tok/s de decodificación en iGPU Intel Arc con Vulkan y bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dev (60 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopTransV2-Qwen3.5-2B (este) | No disponible | No disponible | 20/60 canonical, 22/60 hard_greedy | other / qwen3.5-2b-license | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-2B (base) | No disponible | No disponible | 10/60 | Apache-2.0 | Hugging Face |
| loop-layout base (T0599M) | No disponible | No disponible | 10/60 | No disponible | No disponible |
| Qwen3.8-Flash-Next (profesor) | No disponible | No disponible | No disponible | Qwen Community License 1.0 | API (id qwen3.8-flash) |

La comparativa se limita a los modelos presentes en la información proporcionada; no hay datos de alternativas externas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint experimental diminuto: no está ajustado a instrucciones más allá de los datos de destilación y puede alucinar o emitir respuestas mal formadas.
- Evidencia limitada a una única muestra de desarrollo de 60 ítems; las capacidades generales no están probadas.
- El bucket de matemáticas no mejora respecto al modelo base (2 de 8 en ambos).
- En 22 de los 60 ítems de desarrollo se emplearon verificadores no implementados, lo que limita la interpretación de los resultados.
- Soporte únicamente en inglés; no se documentan capacidades multilingües.
- Licencia: hereda los términos de Qwen3.5-2B (qwen3.5-2b-license, etiquetada como other) y el corpus de destilación proviene del profesor Qwen3.8-Flash-Next bajo Qwen Community License 1.0, que exige atribución del nombre del modelo para productos comerciales por encima de 100 millones de usuarios mensuales o 20 millones de dólares de ingresos mensuales, y una licencia Qwen separada para Model-as-a-Service o negocios de asistentes de IA. El autor indica que es un artefacto de investigación y recomienda revisar esos términos antes de cualquier uso comercial o de servicio de API.
- Requiere un fork específico de llama.cpp (arquitectura looptrans) o código PyTorch propio (LoopedQwen35V2); no funciona con distribuciones estándar de llama.cpp ni con otros motores documentados.
- El recuento de parámetros del repositorio no está verificado; no se debe usar para estimar memoria ni rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoyaMryia/LoopTransV2-Qwen3.5-2B-Distil-Qwen3.8-Flash-Next
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor Qwen/Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del profesor (Qwen Community License 1.0): https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
