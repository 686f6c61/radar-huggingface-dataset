# LeonidasTGBU/Temple-Medium-Sage-Evolve-35B-Neutrino

## Resumen

Temple-Medium-Sage-Evolve-35B-Neutrino es un modelo derivado de `internlm/Sage-Evolve-35B`, un modelo MoE de 35.000 millones de parámetros con arquitectura híbrida `qwen3_5_moe` que combina capas Gated DeltaNet con atención clásica. Lo publica el usuario LeonidasTGBU bajo el paraguas de "temple-models" y "supertern-v35", y consiste en una construcción secuencial de cinco intervenciones ("levers") sobre el modelo base: ajuste LoRA anclado con KL, bloques Engram, un borrador especulativo DFlash-2 con sidecar de KV-QAT, un bucle WS-Loop k=3 y una cuantización final SuperTern-v3.5.

El modelo se distribuye en dos variantes: una fusión BF16 de referencia y una versión cuantizada SuperTern-v3.5 de 16,036 GB, además de una variante NVFP4 de 25,738 GB. Según la model card, la versión completa obtiene una macro media de 71,4% en un conjunto verificable de diez benchmarks, con resultados destacados en ARC-Challenge (93,52%), GSM8K (95,3%) y HumanEval+ (84,76%), pero con un rendimiento muy bajo en BFCL (15,0%) y GPQA-Diamond (13,64%).

Es relevante porque documenta un flujo de post-entrenamiento reproducible (los cinco levers con métricas de verificación explícitas y una puerta de embarque automatizada) sobre un MoE de 35B, además de una técnica de cuantización ternaria selectiva que solo afecta a los expertos enrutados en 3D y deja intactas las capas de atención y el experto compartido. La licencia es Apache 2.0 y el repositorio ocupa 16,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida `qwen3_5_moe` (Gated DeltaNet + atención) |
| Parámetros totales | 35B según la model card; 12.044.372.064 según metadatos de pesos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la card cita pruebas de "16K Long-Horizon") |
| Tipos de cuantización | BF16 (fusión completa), NVFP4 (`nvfp4_e2m1_blk16`), SuperTern-v3.5 (ternaria en expertos enrutados 3D) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit según tags del Hub) |
| Repositorio | 16,1 GB |
| Modelo base | internlm/Sage-Evolve-35B |
| Etiquetas | safetensors, qwen3_5_moe, moe, temple-models, supertern-v35, region:us |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-29T08:36:19Z |
| Última actualización | 2026-12-29T08:39:43Z |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con arquitectura híbrida `qwen3_5_moe`: alterna capas Gated DeltaNet (una forma de atención lineal con estado recurrente) con capas de atención clásica. Sobre esa base, el autor aplica cinco intervenciones secuenciales y acumulativas:

- **Lever 1 — S1 KL-Anchored Riemann-LoRA (r=16, alpha=32):** reduce la entropía cruzada de 1,52344 a 0,73516 con una KL de 0,76482; la fusión se realiza con alpha=0,40 sobre 130/130 objetivos de LM en FP32.
- **Lever 2 — L2 Engram v2:** obtiene `nll_on=0,02086` frente a `nll_off=0,70288` y `nll_shuffled=0,99609`, con una ganancia NLL de 0,68202 y una ganancia causal frente a la versión permutada de 0,97523.
- **Lever 3 — DFlash-2 Drafter + sidecar KV-QAT:** un borrador de decodificación especulativa con un sidecar de KV-QAT de 40 capas; el MSE de DFlash baja de 0,15509 a 0,02157.
- **Lever 4 — WS-Loop k=3:** divergencia KL entre k=1 y k=3 de 0,00188 (umbral exigido < 0,05).
- **Lever 5 — Cuantización:** NVFP4 ocupa 25,738 GB con `mean_cos=0,99566` y `n_drift=0`; SuperTern-v3.5 ocupa 16,036 GB con `mean_cos=0,94675` y solo cuantiza los expertos enrutados en 3D, dejando fuera `linear_attn`, `self_attn` y `shared_expert`; la macro de canario Tier-1 es 87,08%.

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La puerta de embarque (`verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench`) se declara superada sin fallos.

## Capacidades

- Generación de texto y razonamiento con un conjunto de diez benchmarks reportados por el autor.
- Matemáticas: GSM8K (95,3% en BF16, 94,47% en NVFP4) y MATH-500 (61,6% en BF16, 54,6% en NVFP4).
- Programación: HumanEval+ (84,76% en BF16, 76,22% en NVFP4) y MBPP+ (78,57% en BF16, 76,19% en NVFP4).
- Seguimiento de instrucciones: IFEval en modo prompt-strict con 73,2% (BF16) y 75,42% (NVFP4).
- Conocimiento general: ARC-Challenge con 93,52% (BF16) y 95,48% (NVFP4).
- Tool calling y function calling: reportado con BFCL, aunque con resultados muy bajos (15,0% en BF16 y 5,0% en NVFP4 sobre 40 ítems).
- Ventana larga: prueba "16K Long-Horizon" con 100,0% (20/20) tanto en BF16 como en NVFP4.
- Coherencia en generación larga: Coherency-64 con 98,44% (63/64) y 0 fugas en ambas variantes.
- Capacidad multilingüe: no disponible; la ficha del Hub no declara idiomas.
- Capacidades especiales: decodificación especulativa con el borrador DFlash-2, bloques Engram de memoria asociativa y cuantización ternaria selectiva.

## Casos de uso

- **Resolución de problemas matemáticos de nivel escolar y competición:** el modelo alcanza 95,3% en GSM8K y 61,6% en MATH-500, por lo que es adecuado como asistente de resolución paso a paso en entornos educativos, con verificación humana de los resultados de MATH-500 dado el 61,6%.
- **Generación y revisión de código en pipelines de CI/CD:** con 84,76% en HumanEval+ y 78,57% en MBPP+, puede integrarse como generador de parches o tests unitarios; conviene validar su comportamiento en function calling, dado que BFCL es del 15,0%.
- **Generación de respuestas de trivia y cuestionarios de conocimiento:** ARC-Challenge al 93,52% lo hace útil para sistemas de preguntas y respuestas de opción múltiple en dominios científicos escolares.
- **Seguimiento de instrucciones con formato estricto:** IFEval prompt-strict al 73,2% permite usarlo en plantillas de extracción de campos o generación condicionada a formato, aunque con un margen de error notable que exige validadores posteriores.
- **Procesamiento de documentos y conversaciones largas:** la prueba de 16K Long-Horizon con 100% y la coherencia de 98,44% en Coherency-64 lo hacen apto para resúmenes o extracción sobre ventanas de contexto largas, siempre que se verifique la longitud de contexto real (no disponible en la card).
- **Despliegue en hardware limitado con cuantización ternaria:** la variante SuperTern-v3.5 de 16,036 GB permite servir un MoE de 35B en GPUs de 24 GB o en nodos con memoria reducida, con la advertencia de que la cuantización solo afecta a los expertos enrutados y degrada MATH-500 y HumanEval+.
- **Investigación en post-entrenamiento y cuantización:** el modelo sirve como caso reproducible de ajuste LoRA anclado con KL, bloques Engram, borradores especulativos y cuantización selectiva, documentados con métricas de verificación paso a paso.

## Benchmarks y rendimiento

Resultados reportados por el autor en un conjunto de diez benchmarks verificados. La columna "Merged BF16 (Complete)" corresponde a la fusión completa y la columna "NVFP4" a la variante `nvfp4_e2m1_blk16`.

| Benchmark | Merged BF16 (Complete) | NVFP4 (`nvfp4_e2m1_blk16`) |
|---|---:|---:|
| ARC-Challenge (1172) | 93,52% (1096/1172) | 95,48% (1119/1172) |
| GPQA-Diamond (198) | 13,64% (27/198) | 14,14% (28/198) |
| GSM8K (1319) | 95,3% (1257/1319) | 94,47% (1246/1319) |
| MATH-500 (500) | 61,6% (308/500) | 54,6% (273/500) |
| IFEval (541, prompt-strict) | 73,2% (396/541) | 75,42% (408/541) |
| HumanEval+ (164) | 84,76% (139/164) | 76,22% (125/164) |
| MBPP+ (378) | 78,57% (297/378) | 76,19% (288/378) |
| BFCL (40) | 15,0% (6/40) | 5,0% (2/40) |
| Coherency-64 (0 leaks) | 98,44% (63/64) | 98,44% (63/64) |
| 16K Long-Horizon (20) | 100,0% (20/20) | 100,0% (20/20) |
| **Media de los 10 benchmarks** | **71,4%** | **68,99%** |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- **Variante BF16 completa:** 35B parámetros en BF16 requieren aproximadamente 70 GB de VRAM solo para pesos, más el overhead de KV cache; no cabe en GPUs de consumo y necesita nodos con múltiples aceleradores (por ejemplo A100 80 GB, H100 80 GB o configuración multi-GPU).
- **Variante NVFP4:** 25,738 GB en disco según la card, lo que exige aproximadamente 26 GB de VRAM para pesos, más overhead; cabe en GPUs de 40 GB o 48 GB y puede entrar en una RTX 4090 de 24 GB solo con reducción adicional o descarga parcial de capas.
- **Variante SuperTern-v3.5:** 16,036 GB en disco, lo que la hace apta para GPUs de 24 GB (RTX 3090, RTX 4090) con limited overhead, y en GPUs de datacenter como A100 40/80 GB o H100.
- **Opciones de despliegue:** no disponible; la información no especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI. Al tratarse de un MoE híbrido `qwen3_5_moe` cuantizado en SuperTern o NVFP4, los motores estándar podrían no soportar los formatos propietarios.
- **Latencia y throughput:** no disponible; no se reportan mediciones de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Sage-Evolve-35B-Neutrino | 35B (MoE, activos no disponibles) | no disponible (pruebas a 16K) | Macro 71,4% en 10 benchmarks (autor) | Apache 2.0 | Hugging Face, repo de 16,1 GB, 0 descargas |
| internlm/Sage-Evolve-35B (modelo base) | 35B (MoE) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen3-series MoE (modelo similar por arquitectura) | no disponible para esta comparación | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparación directa con el modelo base `internlm/Sage-Evolve-35B` es la referencia más fiable, pero sus benchmarks no figuran en esta ficha.

## Limitaciones y advertencias

- **Rendimiento muy bajo en tool calling:** BFCL de 15,0% en BF16 y 5,0% en NVFP4 sobre 40 ítems. No conviene usar este modelo como agente que invoque herramientas sin validación externa.
- **Rendimiento muy bajo en razonamiento científico:** GPQA-Diamond de 13,64% (BF16) y 14,14% (NVFP4), prácticamente a nivel de azar en preguntas de cuatro opciones.
- **Discrepancia en el número de parámetros:** la model card declara 35B pero los metadatos del Hub reportan 12.044.372.064 parámetros en los pesos; hay que verificar qué componente está ausente o no se cuenta.
- **Idiomas no declarados:** la ficha del Hub no lista idiomas; no se puede asumir un rendimiento multilingüe.
- **Longitud de contexto no declarada:** la card cita pruebas a 16K, pero no se especifica el máximo soportado; planificar el contexto de producción con margen.
- **Cuantización ternaria selectiva:** SuperTern-v3.5 solo cuantiza los expertos enrutados en 3D y deja intactas `linear_attn`, `self_attn` y `shared_expert`; la similitud coseno media es 0,94675, inferior a NVFP4 (0,99566), por lo que puede degradar tareas de código y matemáticas (el autor reporta 87,08% de macro en canario Tier-1, distinto del 71,4% BF16).
- **Riesgo de alucinación:** no se han publicado evaluaciones de alucinación (por ejemplo HaluEval o TruthfulQA); la coherencia de Coherency-64 mide consistencia, no veracidad.
- **Licencia:** Apache 2.0, permite uso comercial y modificación con atribución; aun así, conviene revisar la licencia y procedencia del modelo base `internlm/Sage-Evolve-35B`.
- **Muy baja adopción:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre su compatibilidad con motores de inferencia estándar.
- **Benchmarks autoinformados:** todos los resultados proceden de la model card del autor y no están verificados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Sage-Evolve-35B-Neutrino
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B (según el campo `base_model` de la ficha)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
