# mittel/lfm2.5-8b-a1b-2d-loop-moe

## Resumen

LFM2.5-8B-A1B 2D Looped MoE (Interleaved Hybrid) es un experimento de investigación de mittel, publicado en Hugging Face, que entrena módulos adicionales sobre el modelo base LiquidAI/LFM2.5-8B-A1B-Base congelado en cuantización 4-bit NF4. El modelo base es un MoE de 8.000 millones de parámetros con aproximadamente 1.000 millones de parámetros activos por token (denominación 8B-A1B), modificado con un doble mecanismo de recirculación: un bucle vertical K sobre bloques MoE seleccionados y un eje horizontal intercalado de "continuous thought" con memoria discreta de una fila.

La innovación principal consiste en habilitar razonamiento iterativo de profundidad variable. Se entrenan controladores que deciden cuántas iteraciones verticales ejecutar (K) y cuántos pasos de pensamiento continuo intercalar (T_vec), además de una cabeza de parada dinámica 2D. Los expertos originales del base (22 capas × 32 expertos) se mantienen congelados y solo se entrena un conjunto reducido de módulos: 6 capas GQA, controladores de bucle, embeddings especiales LAT y un ThoughtProjector más un LoopSharedExpert.

Es relevante porque explora una arquitectura híbrida looped-transformer/MoE con coste predecible de inferencia (la cabeza de halting detiene la cómputo) y publica una batería comparativa frente al modelo vanilla con el mismo harness. Los resultados del checkpoint recomendado mejoran al base en MMLU, ARC-Challenge, WinoGrande y HellaSwag, pero retroceden notablemente en GSM8K y MATH-500, lo que parece acotar su utilidad a tareas de razonamiento profundo no matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer looped (recurrencia vertical K sobre 6 bloques MoE + eje horizontal intercalado con continuos thoughts) híbrido |
| Parametros totales | ~8B (heredados del base LiquidAI/LFM2.5-8B-A1B-Base) + módulos entrenables adicionales (~251 MB en BF16) |
| Parametros activos | ~1B en el base; los módulos 2D dinámicos añaden un coste variable según K y T_vec elegidos por la cabeza de halting |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4-bit NF4 (bitsandbytes); los checkpoints son ficheros `.pt` con módulos entrenables (BF16 por defecto, presuntamente convertible con herramientas estándar) |
| Idiomas soportados | No disponibles (heredan los del base LFM2.5, no declarados en la model card) |
| Licencia | LFM Open License v1.0 (heredada del base) |
| Formato de pesos | `.pt` con módulos entrenables (no son pesos completos; cargan sobre el base NF4) |

## Arquitectura y entrenamiento

El modelo parte de los pesos congelados de `LiquidAI/LFM2.5-8B-A1B-Base` en 4-bit NF4. Sobre esa base se añaden bloques de recirculación vertical en seis capas GQA seleccionadas (índices `[2, 6, 10, 14, 18, 21]`). En cada una, el bloque MoE se ejecuta hasta K veces antes de continuar. Adicionalmente, el modelo intercala una trayectoria horizontal de vectores de pensamiento continuo (`ThoughtProjector`) combinada con memoria discreta de una fila, lo que da la dimensión "2D" del experimento.

Sobre esa iteración, una cabeza de halting decide dinámicamente la profundidad (K) y el número de pasos T_vec, de forma que la inferencia se detiene cuando converge. Dos variantes se evalúan: una con K fijo (`Stage 1-B`) y otra con K dinámico (`Stage 2-K2`, la recomendada). Los módulos entrenables incluyen además `LoopSharedExpert` con dimensión 512 en la variante v2, un par de embeddings especiales [LAT]/[/LAT] y, opcionalmente, un KV-cache compartido Top-32 en entrenamiento. Los datos de entrenamiento concretos, el número de tokens y la composición del dataset no se detallan en la model card; el entrenamiento se documenta en pasos (140 y 260 según variante) y con ablations específicas (zero-ablation sobre proyecciones).

## Capacidades

- Generación de texto autoregresiva heredada del base LFM2.5.
- Razonamiento iterativo de profundidad variable (K bucle vertical, T_vec horizontal) con parada dinámica.
- Trazado de trazas internas (`trace`) y métricas (`avg_k`, `total_t_vec`) por prompt, lo que permite inspección de comportamiento.
- Evaluado en tareas de razonamiento encadenado sintético (`synth_chain_id`, `synth_chain_ood`, `synth_var_id`) y benchmarks estándar (MMLU, ARC, WinoGrande, HellaSwag, BBH, GSM8K, MATH-500).
- Compatible con endpoints gestionados (`endpoints_compatible` en etiquetas).
- Capacidades de tool calling, agentes, visión o audio: no disponibles o no verificadas en la documentación.

## Casos de uso

- Investigación en arquitecturas looped-MoE: permite comparar directamente pesos vanilla frente a versión con recirculación y halting dinámico usando el mismo harness de evaluación.
- Razonamiento encadenado con código y símbolos: en `synth_chain_id` el modelo sube del 12,5 % al 77,5 % (v2 Stage 2-K2), lo que lo hace útil para prototipar problemas multi-paso con cadenas de inferencia profundas.
- Evaluación de políticas de halting: al exponer `total_t_vec` y `avg_k`, resulta útil para estudiar ahorro de cómputo con pérdida controlada de precisión, aunque con el drop observado hay que medir el trade-off.
- Prototipos de "razonamiento por presupuesto": sirve como banco de pruebas para fijar límites de T_vec/K por petición y observar cómo varía la precisión, útil en entornos de investigación de inferencia condicional.
- Benchmarking de variantes GQA: el checkpoint `stage1a_loop_modules.pt` está pensado para ablaciones de una sola capa y permite estudiar el efecto de bloques individuales en el bucle.
- Docencia y reproducción de experimentos: el repo GitHub incluye scripts de entrenamiento y evaluación; el modelo se carga directamente sobre el base NF4 y pesa 0,9 GB, por lo que cabe en un portátil con GPU consumer de gama media para pruebas de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor con el mismo harness frente al base vanilla:

| Benchmark | Split / N | Vanilla Base | v2 Stage 1-B (K fijo) | v2 Stage 2-K2 (dinámico) | Delta mejor v2 vs Base |
|---|---:|---:|---:|---:|---:|
| MMLU | test (n=570) | 59,47 % | 61,40 % | 61,40 % | +1,93 pt |
| ARC-Challenge | test (n=500) | 56,00 % | 60,60 % | 60,60 % | +4,60 pt |
| WinoGrande | val (n=1.267) | 63,93 % | 66,14 % | 66,14 % | +2,21 pt |
| HellaSwag (acc_norm) | val (n=500) | 71,40 % | 74,00 % | 74,00 % | +2,60 pt |
| BBH (10 subtasks) | test (n=200) | 58,50 % | 56,00 % | 54,00 % | -2,50 pt |
| GSM8K | test oficial (n=200) | 64,00 % | 50,50 % | 48,50 % | -13,50 pt |
| MATH-500 (Lv 1–5) | n=100 | 46,00 % | 26,00 % | 29,00 % | -17,00 pt |

Ablations de las condiciones (v2) y zero-ablation:

| Tarea | Base (1 pass) | v2 Stage 1-B | Zero-ablation v2 | v2 Stage 2-K2 | Drop por zero-ablation |
|---|---:|---:|---:|---:|---:|
| `synth_chain_id` (n=40) | 12,5 % | 72,5 % | 7,5 % | 77,5 % | -65,0 pt |
| `synth_chain_ood` (n=20) | 0,0 % | 70,0 % | 20,0 % | 75,0 % | -50,0 pt |
| `synth_var_id` (n=40) | 0,0 % | 17,5 % | 10,0 % | 25,0 % | -7,5 pt |
| `gsm8k` (n=50) | 50,0 % | 62,0 % | 42,0 % | 60,0 % | -20,0 pt |
| `bbh` (4 subtasks, n=40) | 32,5 % | 35,0 % | 12,5 % | 35,0 % | -22,5 pt |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,9 GB para el base en 4-bit NF4 más los módulos entrenables (251 MB en BF16); con overhead de activaciones y caché, un uso práctico de ~6–8 GB para contexto moderado (no se publican cifras exactas).
- GPU recomendadas: RTX 3090/4090 (24 GB) son suficientes; A100/H100 sobran para pruebas de investigación. Una RTX 4070 Ti/4060 Ti con 16 GB o incluso una RTX 4060 de 8 GB debería cargar el modelo con margen escaso.
- Cabe en GPU consumer: sí, con cuantización 4-bit NF4.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama o TGI; el modelo se carga vía `transformers` y el módulo propietario `lfm25_2d_model` del repo GitHub. Endpoints_compatible está en las etiquetas pero no hay guía de despliegue en servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `mittel/lfm2.5-8b-a1b-2d-loop-moe` (este) | ~8B (activos ~1B) + 251 MB módulos | no disponible | LFM Open License v1.0 | MoE con bucle 2D y halting dinámico; experimental |
| `LiquidAI/LFM2.5-8B-A1B-Base` | ~8B (activos ~1B) | no disponible | LFM Open License v1.0 | Base de referencia, sin bucle |
| Otros MoE de tamaño similar (p. ej. familias Qwen MoE) | no disponible | no disponible | variable | No se han realizado comparaciones oficiales en la información proporcionada |

## Limitaciones y advertencias

- Decremento notable en razonamiento matemático: GSM8K cae de 64,00 % a 48,50 % y MATH-500 de 46,00 % a 29,00 %; no usar en tareas aritméticas si se requiere el rendimiento del base.
- BBH también retrocede (58,50 % a 54,00 %); el beneficio se concentra en MMLU, ARC, WinoGrande, HellaSwag y razonamiento encadenado sintético.
- Modelo experimental y "research"; sin garantías de estabilidad en producción.
- Licencia LFM Open License v1.0 heredada: revisar términos comerciales del base antes de uso productivo.
- Idiomas y contexto no documentados en la model card; deben verificarse en el repo del base.
- La carga requiere código propio (`lfm25_2d_model`) y `transformers`; no hay soporte documentado en runtimes estándar de inferencia (vLLM, Ollama).
- Los resultados con K dinámico dependen de la cabeza de halting: si se desactiva (`dynamic_2d=False`), se obtienen los pesos de Stage 1-B con K fijo.
- Riesgo de alucinación: no evaluado específicamente; el modelo hereda sesgos y limitaciones del base.
- Los datos de entrenamiento y composición del dataset no están publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mittel/lfm2.5-8b-a1b-2d-loop-moe
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base/blob/main/LICENSE
- Repositorio GitHub del proyecto: https://github.com/mittel-miteru/lfm2.5-8b-a1b-2d-loop-moe
