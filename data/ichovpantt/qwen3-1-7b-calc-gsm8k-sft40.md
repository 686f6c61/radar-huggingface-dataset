# ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40

## Resumen

`ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40` es un ajuste fino supervisado (SFT) de 40 pasos sobre el modelo base `Qwen/Qwen3-1.7B-Base`, desarrollado por el usuario ichovpanTT. Su objetivo es enseñar al modelo a razonar problemas aritmeticos llamando a una herramienta `calculator` en cada paso de calculo, siguiendo el formato estandar de tool calling de Qwen3 y devolviendo la respuesta final como `<answer>N</answer>`.

El modelo no busca maxima precision por si mismo: es la etapa SFT que fija el formato y sirve como punto de partida para un entrenamiento posterior con GRPO. Segun la model card, ese GRPO posterior (publicado como `qwen3-1.7b-calc-gsm8k-grpo300`) duplica la precision, pasando del 39,6% al 78,6% en el test de Calc-gsm8k y del 22,5% al 48,6% en gsm-hard.

Es relevante porque documenta de forma reproducible y detallada un pipeline de RL para tool calling en un modelo pequeno (1.7B), incluyendo analisis de fallos de entrenamiento (colapso de recompensa con PPO-IS frente a TIS desacoplado) y evaluacion en hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), ajuste LoRA fusionado en los pesos base |
| Parametros totales | 1,7B (modelo base `Qwen/Qwen3-1.7B-Base`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base` y aplica un SFT con TRL `SFTTrainer` usando LoRA con r=32 y alpha=64 sobre todas las capas lineales, con perdida solo en los turnos del asistente. El entrenamiento consistio en 40 pasos con batch 16 (8 x grad-accum 2), es decir, 640 ejemplos, learning rate 2e-4, longitud maxima 2048 y semilla 42. El LoRA se fusiono en los pesos base y se publico en bf16 safetensors.

Los datos provienen de `MU-NLPC/Calc-gsm8k` (split de entrenamiento, 7.273 ejemplos). Cada paso `<gadget>` se convirtio en un turno del asistente con etiquetas think y una llamada a herramienta; cada `<output>` en un turno de herramienta, y cada `<result>` en `<answer>N</answer>`. Se anadieron tokens especiales para todas las etiquetas de formato (`<answer>` y `</answer>` sobre filas de embedding libres) y se entrenaron tambien las filas de embedding de las etiquetas de chat/tool, no entrenadas en el modelo base (lr 1e-3, lm_head atado). El tokenizer incluye la plantilla de chat de entrenamiento y `<|im_end|>` como EOS. La perdida final fue 0,413 de entrenamiento (0,264 en el ultimo paso) y 0,261 de evaluacion. El numero de pasos se eligio tras un barrido de 20 a 100 pasos, observando que el uso correcto de herramientas alcanza el 94% a los 40 pasos y se mantiene plano despues.

## Capacidades

- Generacion de texto y razonamiento aritmetico paso a paso.
- Tool calling / function calling en el formato estandar de Qwen3, con una herramienta `calculator` invocada en cada operacion aritmetica.
- Modo de razonamiento con etiquetas think antes de cada llamada a herramienta.
- Salida estructurada de respuesta final como `<answer>N</answer>`.
- Razonamiento multi-turno con alternancia asistente/herramienta (hasta 16 turnos por muestra en evaluacion).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Evaluacion de pipelines de RL para tool calling: el modelo sirve como checkpoint inicial reproducible para experimentos de GRPO, ya que la model card documenta que el formato correcto de herramienta alcanza el 94% y que la recompensa de GRPO mejora de forma consistente desde aqui.
- Generacion de trazas sinteticas de tool calling: al producir secuencias bien formadas (etiquetas think, llamadas a herramienta, turnos de herramienta y respuesta final), puede usarse para generar datos de entrenamiento o validar parsers de formato.
- Prototipos de asistentes matematicos con calculadora externa: integrado en un bucle de agente que ejecute la herramienta `calculator` y devuelva el resultado, resuelve problemas de aritmetica de varios pasos con precision mejorada frente al base (39,6% frente a 31,9% en Calc-gsm8k).
- Pruebas de infraestructura de inferencia: con 1,7B parametros y bf16, cabe en GPU consumer y sirve para validar servidores TGI/vLLM y clientes compatibles con tool calling antes de desplegar modelos mayores.
- Investigacion sobre desajuste entrenamiento-inferencia: la model card reporta experimentos de logprob mismatch entre trainer y motor de rollout; el checkpoint permite reproducir esos analisis.
- Banco de pruebas para evaluacion estricta de formato: util para comparar reglas de evaluacion (por ejemplo, exigir exactamente un par `<answer></answer>`) frente a heuristicas mas laxas.

## Benchmarks y rendimiento

Validacion (200 preguntas x 4 muestras, T=1,0):

| Pasos SFT | Precision | Uso correcto de herramienta | Cada paso via calculadora | Formato correcto |
|---|---|---|---|---|
| 0 (base) | 12,5% | 0% | 0% | 0% |
| 40 (este modelo) | 47,0% | 94,0% | 76,0% | 95,0% |

Test (pass@1 sobre 1.319 preguntas, 16 muestras por pregunta):

| Modelo | Calc-gsm8k test | gsm-hard |
|---|---|---|
| `Qwen/Qwen3-1.7B` (post-entrenado, sin herramientas) | 72,9% | 27,9% |
| `Qwen/Qwen3-1.7B-Base`, zero-shot | 31,9% | 13,9% |
| Base + SFT 40 (este modelo) | 39,6% | 22,5% |
| Base + SFT 40 + GRPO 300 (Tenstorrent) | 78,6% | 48,6% |
| Base + SFT 40 + GRPO 300 (referencia NVIDIA, TRL, LoRA) | 76,7% | 49,4% |

El pass@16 de este modelo es 90,0% en Calc-gsm8k test y 65,9% en gsm-hard. Metodo de evaluacion: temperatura 1,0, top-k 32, maximo 1.024 tokens generados y 16 turnos por muestra. La model card advierte de dos defectos en la evaluacion: cuando una muestra no contiene `<answer>`, se usa el ultimo numero del texto (incluidas llamadas y respuestas de herramienta), y en gsm-hard los valores pequenos en notacion cientifica (por ejemplo 2e-06) no podian coincidir en la comparacion textual. Los numeros no se recalcularon con las reglas corregidas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 1,7B parametros en bf16 el peso ocupa aproximadamente 3,4 GB, y el repo ocupa 3,5 GB.
- GPU recomendadas: no especificadas; por tamano, cabe en GPU consumer de gama media-alta con suficiente VRAM para pesos y cache KV.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; la model card no detalla configuraciones de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento GRPO posterior se ejecuto en hardware Tenstorrent (Blackhole Galaxy), pero la inferencia de este checkpoint no tiene cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calc-gsm8k test | gsm-hard | Licencia |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B-Base` | 1,7B | no disponible | 31,9% | 13,9% | apache-2.0 |
| `Qwen/Qwen3-1.7B` (post-entrenado, sin herramientas) | 1,7B | no disponible | 72,9% | 27,9% | apache-2.0 |
| Este modelo (SFT 40) | 1,7B | no disponible | 39,6% | 22,5% | apache-2.0 |
| `qwen3-1.7b-calc-gsm8k-grpo300` | 1,7B | no disponible | 78,6% | 48,6% | apache-2.0 |

## Limitaciones y advertencias

- Es solo la etapa SFT: ensena el formato, no la precision. Su rendimiento (39,6%) es inferior al del `Qwen3-1.7B` post-entrenado sin herramientas (72,9%).
- Solo ingles declarado; no hay soporte multilingue documentado.
- La evaluacion publicada tiene defectos reconocidos (heuristica del ultimo numero y comparacion textual en gsm-hard); los numeros no se recalcularon.
- Riesgo de alucinacion en la respuesta final si el bucle de herramientas no se ejecuta correctamente o si el modelo omite la llamada a la calculadora.
- La salida depende de un formato estricto (`<answer>N</answer>`); clientes que no respeten la plantilla de chat o el token EOS `<|im_end|>` pueden degradar el comportamiento.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset `MU-NLPC/Calc-gsm8k`.
- El contexto maximo de entrenamiento fue 2048 tokens; no hay datos sobre el contexto efectivo en inferencia.
- No hay informacion sobre sesgos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo post-entrenado de referencia: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint GRPO posterior: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300
- Dataset: MU-NLPC/Calc-gsm8k (referenciado en la model card; no se proporciona URL directa)
