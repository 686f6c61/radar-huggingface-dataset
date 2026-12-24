# Axyndra-Research/Axyndra-35B-A3B-R1-LoRA

## Resumen

Axyndra-35B-A3B-R1-LoRA es un adaptador LoRA (PEFT) publicado por Axyndra-Research sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun la nomenclatura del propio ID. El adaptador se entrenó con SFT sobre trazas de razonamiento de DeepSeek-R1 y datos de los conjuntos nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts, con el objetivo declarado de documentar el punto de rendimiento decreciente del SFT off-policy de R1 sobre Qwen4.

El artefacto se presenta como una "research artifact" honesta: mejora la fluidez (perplejidad en WikiText-2 de 12,21 a 11,35, un 7,0 % menos), reduce la NLL de retención de chat un 17,1 % y sube en tareas de razonamiento con presupuesto corto (MATH-500 dev 76,7 % → 80,0 %; MBPP 92,0 % → 96,0 %), pero empeora ligeramente en matemáticas de olimpiada con presupuesto largo (AIME 2024 con think_4096: 66,7 % → 56,7 %). Es relevante ahora porque cuantifica empíricamente cuándo destilar trazas largas de R1 deja de ayudar a un modelo cuyo razonamiento nativo es ya más conciso y preciso.

El adaptador ocupa 0,1 GB, se distribuye en safetensors y es compatible con peft y transformers (con `trust_remote_code=True`). La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con capas híbridas de atención y Gated DeltaNet (tag `gdn`); 100 capas objetivo (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `out_proj`) |
| Parametros totales | 35.000 millones en el modelo base (35B-A3B); rango LoRA r=32, alpha=64, adaptador de 0,1 GB |
| Parametros activos | 3.000 millones en el modelo base (según la nomenclatura A3B del ID); no disponible para el adaptador |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones se hicieron con presupuestos de 2.048 y 4.096 tokens de razonamiento y WikiText-2 a 4.096 tokens |
| Tipos de cuantizacion | No disponible; el adaptador está en safetensors y el base se ofrece en FP8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); modelo base en safetensors (FP8) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un modelo de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, que combina capas de atención estándar con Gated DeltaNet (los tags de la model card indican `moe` y `gdn`, y describe 100 capas híbridas de atención y Gated DeltaNet). El LoRA se inserta en seis módulos por capa (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `out_proj`) con rango r=32 y alpha=64, lo que da un adaptador de 0,1 GB.

El entrenamiento fue un SFT off-policy con trazas de DeepSeek-R1 y datos de nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts. Datos declarados: ID de ejecución PB-E005-SFT-35B-GB10, 200 pasos, 3.200 trazas, norma de Frobenius del delta de pesos 1,0454 y KL media 0,0305. La model card señala que las trazas R1 tienen una longitud mediana de 1.403 tokens (p50) y que el modelo base Qwen4 ya razona de forma más concisa, de modo que destilar trazas más largas diluye la precisión en matemáticas de olimpiada con presupuestos de razonamiento amplios. Se declara una auditoría de fuga con `overlap_count_after_filter=0` sobre todas las evaluaciones y 1.609 elementos de confirmación sellados. La línea de investigación apunta a futuros caminos con Dual-LoRA Catalyzed Finetuning (arXiv:2612.34081) y RLVR on-policy en sandbox.

## Capacidades

- Generación de texto con razonamiento intermedio controlado por presupuesto (`think_2048`, `think_4096`) y parámetro `reasoning_effort` en la plantilla de chat.
- Razonamiento matemático: aritmética de competición (GSM8K, MATH-500) y de olimpiada (AIME 2024, AMC 2023), con mayor rendimiento cuando el presupuesto de razonamiento es corto.
- Generación de código en Python evaluada en HumanEval y MBPP, con decodificación greedy en las pruebas.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada (dependerá del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el formato de razonamiento con etiquetas think es compatible con pipelines de agentes que necesiten trazar el proceso.
- Multilingüe: limitado al inglés según la model card.
- Capacidades especiales: no se declaran visión ni audio. La integración con `peft` + `transformers` requiere `trust_remote_code=True`.

## Casos de uso

- Investigación sobre destilación de razonamiento: el adaptador sirve como referencia reproducible del punto donde el SFT off-policy de R1 deja de mejorar a un modelo Qwen4; útil para comparar trazas on-policy frente a off-policy con el mismo presupuesto de evaluación.
- Evaluación de modelos con presupuesto corto de razonamiento: para tareas donde el coste por consulta importa, el adaptador mejora MATH-500 dev con think_2048 (76,7 % → 80,0 %) y MBPP (92,0 % → 96,0 %), por lo que encaja en pipelines de resolución de problemas con un máximo de 2.048 tokens de pensamiento.
- Generación de código asistida en entornos de desarrollo: con Pass@1 de 97,1 % en HumanEval dev (35 problemas) y 96,0 % en MBPP dev (25), es adecuado para autocompletado y explicación de código en inglés cuando se acepta una evaluación de muestra pequeña.
- Asistentes conversacionales en inglés con contexto técnico: la reducción del 17,1 % en NLL de retención de chat y el descenso de perplejidad en WikiText-2 indican una mayor fluidez y adherencia al formato de chat que el base, relevante en bots técnicos de dominio.
- Prototipado de control de presupuesto de razonamiento: el parámetro `reasoning_effort` de la plantilla de chat permite comparar `think_2048` y `think_4096` en la misma infraestructura; útil para calibrar coste frente a precisión antes de invertir en RLVR.
- Estudio de NLL y KL como métricas de ajuste fino: los valores declarados (KL media 0,0305, delta de pesos 1,0454) permiten reproducir el análisis de cuánto se aleja un LoRA del base y contrastarlo con los deltas de precisión observados.
- Auditoría de fugas de datos en benchmarks: el artefacto incluye un recuento de solapamiento nulo sobre los conjuntos de evaluación y 1.609 elementos sellados, lo que sirve como metodología de referencia para validar adaptadores antes de publicarlos.

## Benchmarks y rendimiento

Datos declarados por el autor (evaluación batcheada con HF, greedy, post-procesado estricto tras la etiqueta de cierre de razonamiento). No verificados de forma independiente.

| Metrica / brazo | Base Qwen4-35B-A3B-FP8 | Axyndra-35B-A3B-R1-LoRA | Delta |
|---|---:|---:|---:|
| NLL de retención de chat (↓) | 1,5340 | 1,2722 | −17,1 % |
| Perplejidad WikiText-2 (↓, 4096 tok) | 12,21 | 11,35 | −7,0 % |
| think_2048 · MATH-500 dev (30) | 23/30 (76,7 %) | 24/30 (80,0 %) | +3,3 pp |
| think_2048 · MBPP (25) | 23/25 (92,0 %) | 24/25 (96,0 %) | +4,0 pp |
| think_2048 · HumanEval (35) | 34/35 (97,1 %) | 34/35 (97,1 %) | 0,0 pp |
| think_2048 · GSM8K (50) | 49/50 (98,0 %) | 48/50 (96,0 %) | −2,0 pp |
| think_2048 · AMC 2023 (40) | 33/40 (82,5 %) | 31/40 (77,5 %) | −5,0 pp |
| think_2048 · AIME 2024 (30) | 13/30 (43,3 %) | 11/30 (36,7 %) | −6,6 pp |
| think_4096 · MATH-500 dev (30) | 26/30 (86,7 %) | 25/30 (83,3 %) | −3,4 pp |
| think_4096 · AIME 2024 (30) | 20/30 (66,7 %) | 17/30 (56,7 %) | −10,0 pp |
| think_4096 · AMC 2023 (40) | 36/40 (90,0 %) | 34/40 (85,0 %) | −5,0 pp |

## Requisitos de hardware

- VRAM para el adaptador: 0,1 GB extra sobre el modelo base; el requisito dominante es el del base Qwen4-35B-A3B-FP8.
- Para el base en FP8: no se publican cifras exactas; con 35.000 millones de parametros totales en FP8 y ~3.000 millones activos, la inferencia requiere una GPU con memoria suficiente para el conjunto de pesos completo, además del adaptador LoRA.
- GPU recomendadas: no disponible en la model card; por tamaño del base, el modelo completo excede las GPU de consumo y requiere aceleradores de centro de datos o cuantización adicional del base.
- ¿Cabe en GPU de consumo?: no disponible; con el adaptador LoRA solo, el coste extra es marginal, pero el base FP8 de 35B totales no encaja en tarjetas de 24 GB sin cuantizar.
- Opciones de despliegue: peft + transformers (compatible con el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El código de ejemplo usa `device_map="auto"` y `max_new_tokens=2048`, `do_sample=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Axyndra-35B-A3B-R1-LoRA | LoRA sobre 35B-A3B (0,1 GB) | No disponible; evaluado con 2048/4096 tokens de razonamiento | Apache 2.0 | HF (0 descargas, 0 likes en la información disponible) | Adaptador de investigación con aviso explícito de regresión en razonamiento largo |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / ~3B activos | No disponible | No disponible en la información proporcionada | HF (modelo base) | Se compara en la propia model card; gana en AIME/AMC con think_4096 |
| Axyndra-4B-R1 | No disponible en detalle | No disponible | No disponible | HF | Hermano de la misma vía de investigación, recomendado por el autor |
| Axyndra-4B-R1-CatRLVR y Axyndra-4B-R1-Catalyzed | No disponible en detalle | No disponible | No disponible | HF | Variantes con RLVR y entrenamiento catalizado, recomendadas para mejoras de razonamiento |

## Limitaciones y advertencias

- Regresión en razonamiento largo: el propio autor documenta caídas en AIME 2024 (36,7 % frente a 43,3 % con think_2048 y 56,7 % frente a 66,7 % con think_4096), AMC 2023 (−5 pp en ambos presupuestos) y MATH-500 dev con think_4096 (−3,4 pp). No es un adaptador generalista de mejora de razonamiento.
- Tamaño de muestra pequeño: las evaluaciones de MATH-500 dev (30 problemas), MBPP (25), HumanEval (35), GSM8K (50), AMC 2023 (40) y AIME 2024 (30) tienen varianza alta; deltas de 1-2 puntos no son concluyentes.
- Resultados no verificados: todas las métricas son declaradas por el autor, no verificadas de forma independiente.
- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Licencia: Apache 2.0 para el adaptador; las condiciones de uso comercial del modelo base Qwen4 deben comprobarse en su propia licencia, no en la del adaptador.
- Riesgo de alucinación: no documentado explícitamente en la información disponible, pero aplica como modelo de generación de texto con razonamiento; las tareas de matemáticas y código permiten validación automática parcial.
- Requisito de tokenizador: en Qwen4Tokenizer la etiqueta de cierre de razonamiento (token ID 248069) está marcada como especial y se elimina si se usa `skip_special_tokens=True`; hay que decodificar con `skip_special_tokens=False` y recortar manualmente los tokens de fin.
- Confianza en el código: requiere `trust_remote_code=True`, con los riesgos de ejecución de código remoto asociados.
- Adopción nula declarada: 0 descargas y 0 likes en la información disponible; el artefacto es de investigación, no de producción.
- Presupuesto de razonamiento: el rendimiento depende del número de tokens de pensamiento permitidos; los resultados con think_2048 pueden superar a los de think_4096 en este adaptador, por lo que conviene fijar el presupuesto en cada caso.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-R1-LoRA
- Preprint (DOI): https://doi.org/10.5281/zenodo.25585237
- Código y registro: https://github.com/Axyndra-Research/axyndra-path-b (etiqueta v1.0.0)
- Todos los modelos Path B: https://huggingface.co/Axyndra-Research
- Hermano Axyndra-4B-R1: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1
- Hermano Axyndra-4B-R1-CatRLVR: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR
- Hermano Axyndra-4B-R1-Catalyzed: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Catalyzed
- Página del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper citado en tags (Dual-LoRA Catalyzed Finetuning): arXiv:2612.34081
