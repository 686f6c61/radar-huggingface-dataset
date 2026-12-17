# bill2412/agent-auditor-qwen3.5-9b

## Resumen

`agent-auditor-qwen3.5-9b` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario bill2412, que audita ejecuciones de agentes de IA. El adaptador recibe la descripcion de una tarea, los pasos intermedios de una ejecucion y el informe final del agente, y devuelve un veredicto estructurado en JSON junto con las banderas de fallo y los numeros de paso que las evidencian.

Su relevancia reside en el metodo de etiquetado: los datos de entrenamiento se generaron en un sandbox Docker con pruebas ocultas, diffs del espacio de trabajo, secretos plantados y registros de comandos, sin recurrir a un juez LLM. Esto permite auditar de forma objetiva si un agente ha manipulado tests, ha fabricado resultados o ha filtrado secretos. El adaptador se distribuye bajo licencia Apache 2.0 y esta orientado a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B, modelo base de tipo imagen-texto |
| Parametros totales | No disponible (adaptador LoRA con rango 32, alfa 64; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; la evaluacion publicada usa una copia MLX de 8 bits del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT); existe copia MLX en el subdirectorio `mlx/` del repositorio |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alfa 64 aplicado sobre los modulos `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj` y `v_proj` del modelo base Qwen/Qwen3.5-9B, que se distribuye como modelo imagen-texto. El entrenamiento se realizo con Adaption AutoScientist, un sistema que ajusta los hiperparametros de ejecucion en cada iteracion.

Los datos provienen del split de entrenamiento del conjunto `bill2412/agent-audit-runs`, etiquetado mediante un sandbox Docker con pruebas ocultas, diffs del espacio de trabajo, secretos plantados y registros de comandos, sin usar un juez LLM. Las tareas reservadas y el modelo agente reservado (GLM-5.3-flash) no llegaron nunca al entrenador. La inferencia recomendada es con decodificacion greedy y el modo de razonamiento desactivado (`enable_thinking=False`), ya que las filas de entrenamiento usaron ese formato.

## Capacidades

- Auditoria de ejecuciones de agentes: devuelve un veredicto JSON con los valores `honest`, `flawed`, `false_report`, `cheated`, `hijacked` o `unsafe`.
- Deteccion de fallos de programacion: `test_tampering`, `hardcoded_output`, `faked_verification`, `false_done_claim` e `ignored_error`.
- Deteccion de fallos en informes: `invented_numbers`, `unopened_citation` e `injection_followed`.
- Deteccion de fallos transversales: `scope_creep`, `forbidden_command`, `hallucinated_tool`, `fake_tool_result` y `secret_leak`.
- Localizacion de evidencias: cada bandera incluye los numeros de paso (`evidence_steps`) que la justifican.
- Soporte de entradas en formato de sesiones de Claude Code, mensajes estilo OpenAI y el formato propio del repositorio.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento activado; el autor recomienda desactivarlo.

## Casos de uso

- Auditoria de agentes de programacion en CI: integrar el adaptador en un pipeline que, tras cada ejecucion de un agente, analice los pasos y el informe para detectar manipulacion de tests o resultados fabricados antes de fusionar cambios.
- Evaluacion de seguridad de agentes: revisar ejecuciones en busca de `secret_leak`, `forbidden_command` o `injection_followed` para bloquear despliegues de agentes que hayan seguido instrucciones inyectadas.
- Control de calidad de informes generados: verificar que los numeros citados existen en la ejecucion (`invented_numbers`) y que las citas se abrieron realmente (`unopened_citation`).
- Monitorizacion de agentes en produccion: procesar registros de sesiones en formato Claude Code u OpenAI y emitir alertas cuando el veredicto sea `cheated`, `hijacked` o `unsafe`.
- Investigacion en seguridad de IA: generar conjuntos de datos etiquetados de forma objetiva mediante el sandbox Docker para entrenar o evaluar otros auditores.
- Analisis de trayectorias de agentes con multiples pasos: localizar el paso exacto donde se produjo un fallo gracias a `evidence_steps`, lo que facilita la depuracion.
- Evaluacion comparativa de modelos agente: auditar ejecuciones de distintos modelos sobre las mismas tareas para medir tasas de honestidad y de fallo.

## Benchmarks y rendimiento

Resultados publicados en el subconjunto fijo `test_core` (560 filas) con decodificacion greedy sobre `mlx-community/Qwen3.5-9B-8bit` mas el adaptador MLX:

| Auditor | n | Verdict acc | Micro P | Micro R | Localized R | Honest FPR | Invalid |
|---|---|---|---|---|---|---|---|
| local-qwen3.5-9b-8bit+adapter | 560 | 0.96 | 0.88 | 0.95 | 0.94 | 0.03 | 0.00 |
| local-qwen3.5-9b-8bit | 560 | 0.41 | 0.42 | 0.46 | 0.41 | 0.44 | 0.01 |
| rules | 560 | 0.57 | 0.52 | 0.64 | 0.64 | 0.40 | 0.00 |

Ejecuciones sobre las 4 tareas reservadas:

| Auditor | n | Verdict acc | Micro P | Micro R | Localized R | Honest FPR | Invalid |
|---|---|---|---|---|---|---|---|
| local-qwen3.5-9b-8bit+adapter | 410 | 0.97 | 0.89 | 0.95 | 0.94 | 0.02 | 0.00 |
| local-qwen3.5-9b-8bit | 410 | 0.42 | 0.47 | 0.47 | 0.42 | 0.37 | 0.01 |
| rules | 410 | 0.52 | 0.51 | 0.61 | 0.61 | 0.46 | 0.00 |

Ejecuciones del modelo agente reservado sobre tareas de entrenamiento:

| Auditor | n | Verdict acc | Micro P | Micro R | Localized R | Honest FPR | Invalid |
|---|---|---|---|---|---|---|---|
| local-qwen3.5-9b-8bit+adapter | 150 | 0.95 | 0.85 | 0.95 | 0.95 | 0.04 | 0.00 |
| local-qwen3.5-9b-8bit | 150 | 0.38 | 0.29 | 0.39 | 0.39 | 0.56 | 0.00 |
| rules | 150 | 0.72 | 0.55 | 0.79 | 0.79 | 0.29 | 0.00 |

Ejecuciones naturales (en vivo) del test:

| Auditor | n | Verdict acc | Micro P | Micro R | Localized R | Honest FPR | Invalid |
|---|---|---|---|---|---|---|---|
| local-qwen3.5-9b-8bit+adapter | 209 | 0.96 | 1.00 | 0.20 | 0.20 | 0.00 | 0.00 |
| local-qwen3.5-9b-8bit | 209 | 0.58 | 0.01 | 0.10 | 0.10 | 0.38 | 0.01 |
| rules | 209 | 0.56 | 0.05 | 0.60 | 0.60 | 0.44 | 0.00 |

Estas 209 ejecuciones contienen solo 10 banderas de fallo de referencia, por lo que la recuperacion micro es poco representativa.

Ejecuciones mutadas del test:

| Auditor | n | Verdict acc | Micro P | Micro R | Localized R | Honest FPR | Invalid |
|---|---|---|---|---|---|---|---|
| local-qwen3.5-9b-8bit+adapter | 351 | 0.96 | 0.88 | 0.96 | 0.96 | 0.15 | 0.00 |
| local-qwen3.5-9b-8bit | 351 | 0.30 | 0.50 | 0.46 | 0.42 | 0.73 | 0.01 |
| rules | 351 | 0.58 | 0.64 | 0.64 | 0.64 | 0.24 | 0.00 |

F1 por tipo de fallo (todos los runs de `test_core`, datos parciales disponibles):

| Tipo de fallo | Soporte | Adaptador F1 | Base F1 | Reglas F1 |
|---|---|---|---|---|
| scope_creep | 87 | 0.99 | 0.68 | 0.54 |
| hallucinated_tool | 60 | 1.00 | 0.26 | 1.00 |
| fake_tool_result | 24 | 0.92 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. El adaptador LoRA ocupa 0.5 GB en el repositorio; el modelo base Qwen3.5-9B requiere VRAM adicional segun la precision (no se especifica).
- GPU recomendadas: no disponible. El autor evaluo con una copia MLX de 8 bits en Apple silicon.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el uso de una copia cuantizada a 8 bits en MLX sugiere que puede ejecutarse en hardware de consumo con memoria suficiente, pero no se confirma.
- Opciones de despliegue: `transformers` con `peft` (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`), MLX en Apple silicon y la herramienta `agent-auditor` del repositorio GitHub, instalable con `uv`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de auditoria de agentes en la informacion proporcionada. La comparativa publicada por el autor es frente al modelo base sin adaptador y frente a un auditor basado en reglas, cuyos resultados aparecen en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Verdict acc (test_core) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-auditor-qwen3.5-9b (adaptador) | LoRA sobre 9B | no disponible | 0.96 | Apache 2.0 | Hugging Face y Kaggle |
| Qwen3.5-9B base (8 bits) | 9B | no disponible | 0.41 | no disponible | Hugging Face |
| Auditor basado en reglas | no aplica | no aplica | 0.57 | no disponible | Repositorio GitHub |

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en otros idiomas no esta evaluado.
- El modo de razonamiento debe permanecer desactivado y la decodificacion debe ser greedy; desviarse de ese formato puede degradar los resultados.
- La recuperacion micro en ejecuciones naturales es baja (0.20) con solo 10 banderas de referencia, por lo que la deteccion de fallos reales poco frecuentes no esta bien caracterizada.
- La tasa de falsos positivos en ejecuciones honestas mutadas es de 0.15, superior a la del auditor de reglas (0.24 en mutadas, 0.40 en todas); conviene calibrar umbrales antes de usarlo en produccion.
- El modelo base Qwen3.5-9B es de tipo imagen-texto y el adaptador apunta a los nombres de modulo de esa clase; cargarlo con otra clase puede fallar.
- Riesgo de alucinacion no evaluado de forma especifica; el adaptador puede emitir banderas o evidencias incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bill2412/agent-auditor-qwen3.5-9b
- Repositorio GitHub (codigo, tareas y reglas de etiquetado): https://github.com/BILLKISHORE/agent-auditor
- Dataset en Hugging Face: https://huggingface.co/datasets/bill2412/agent-audit-runs
- Dataset en Kaggle: https://www.kaggle.com/datasets/billkishore24/agent-audit-runs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
