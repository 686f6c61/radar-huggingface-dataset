# konstantgr/Qwen3.5-4B-part2027-stage2

## Resumen

Qwen3.5-4B-part2027-stage2 es un checkpoint intermedio de ajuste fino sobre Qwen/Qwen3.5-4B (4.539.265.536 parametros) publicado por konstantgr (Konstantin Grotov, JetBrains Research). Forma parte de la participacion del equipo KG en la tarea compartida PART 2027 sobre razonamiento argumentativo parametrizado (ArgMining 2027 / EACL 2027). El modelo esta especializado en resolver puzles de semantica de argumentacion (grafos de ataque con testigos, "witnesses") mediante un formato de salida "code-then-trace": primero genera un bloque de codigo Python que codifica el diccionario de ataques y una funcion `believed(w)`, despues traza la semantica fundamentada en lenguaje natural y termina con una linea `Answer:` parseable.

La innovacion principal es el uso de RL con Group Relative Policy Optimization (GRPO) donde un sandbox de Python ejecuta el codigo generado *unicamente como recompensa de entrenamiento*. En inferencia no se ejecuta codigo: las predicciones se extraen de las lineas `Answer:` y se agregan por votacion de auto-consistencia (mayoria para la Tarea 1; mayoria `>50%` por testigo para la Tarea 2). El checkpoint corresponde a la etapa 2 de un linaje de dos etapas (Stage 1 con <=35 testigos, 120 pasos; Stage 2 con 21-50 testigos mas replay, 60 pasos) y es el padre compartido antes de ramificar en KG_1 y KG_2. Es relevante como ejemplo reproducible de RL code-scaffolded sobre un modelo abierto de 4.54B con licencia Apache 2.0 y sin APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de inferencia `max_model_len=32768`; `max_tokens=20480` por muestra) |
| Tipos de cuantizacion | no disponible en la model card (pesos en bfloat16 para la configuracion de referencia) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (las demos de `demos.json` usan datos de `michiel/argpart` bajo CC BY-SA 4.0) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 18,2 GB |
| Pipeline | text-generation |
| Fecha de publicacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con GRPO en dos etapas secuenciales. El linaje documentado es: base Qwen3.5-4B -> Stage 1 (hasta 35 testigos, 120 pasos) -> Stage 2 (21-50 testigos mas replay, 60 pasos). Los datos de entrenamiento son exclusivamente el split local de entrenamiento de PART (`<=50` testigos), con ponderacion 2:1 entre Tarea 2 y Tarea 1 y sin datos sinteticos.

La recompensa emplea un perfil `v2` con pesos `(0.25, 0.75, 1.5, 0.15, 0.15)` e incluye credito parcial `0.25 * F1` para la Tarea 2, ademas de presupuestos de longitud v2 (`400+50N` para codigo y `300+280N` para el trace). El sandbox de Python que ejecuta el codigo generado actua estrictamente como recompensa durante el entrenamiento; en inferencia no hay ejecucion de codigo. La configuracion de evaluacion usa `K=8` muestras con `temperature=1.0`, `top_p=0.95`, `top_k=20`, `max_tokens=20480` y modo de razonamiento desactivado (`enable_thinking=False`, es decir, sin etiquetas think activas).

## Capacidades

- Generacion de texto y razonamiento estructurado orientado a argumentacion: semantica fundamentada con grafos de ataque, calculo de `believed(w)` para conjuntos de testigos.
- Formato "code-then-trace": produce un bloque Python con diccionario de ataques y funcion memoizada, un trace en lenguaje natural y una linea final `Answer:` parseable.
- Autoconsistencia mediante muestreo multiple (`K=8`) y agregacion por mayoria; no requiere ejecucion de codigo en produccion.
- Razonamiento multi-paso sobre puzles con hasta 50 testigos (epochs de entrenamiento) y ventana de 32.768 tokens.
- Clasificacion binaria (Tarea 1) y etiquetado multi-etiqueta de testigos (Tarea 2).
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Evaluacion de sistemas de argumentacion: sirve como checkpoint de referencia para reproducir el pipeline de Stage 2 y comparar las ramas KG_1 y KG_2 en la tarea PART 2027, con las demos de 3 shots incluidas en `demos.json`.
- Investigacion en RL aplicado: util como punto de partida para reproducir GRPO con recompensas code-scaffolded y estudiar como el presupuesto de longitud afecta al formato de salida, dado el perfil de recompensa documentado.
- Analisis offline de debates y foros: el modelo puede extraer conjuntos de atacantes y testigos que derrotan un argumento (conjuntos de argumentos aceptados) a partir de un grafo codificado en texto, sin depender de solvers simbolicos en tiempo de inferencia.
- Sistemas de deteccion de falacias estructurales: la salida multi-etiqueta sobre testigos permite identificar que argumentos deben atacarse para revertir una posicion, util en herramientas de moderacion de discurso.
- Generacion de explicaciones auditables: el trace en lenguaje natural y el bloque Python intermedio sirven como justificacion legible por humanos de la decision final, algo necesario en revision de contenido o analisis legal.
- Benchmarking de razonamiento formal: integrarlo con vLLM para medir coste y precision en tareas de argumentacion respecto al Qwen3.5-4B base, con K=8 y votacion mayoritaria como protocolo estandar.
- Formacion y datasets: generar trazas etiquetadas en ingles para construir corpus de razonamiento argumentativo con codigos verificables.

## Benchmarks y rendimiento

Resultados oficiales de PART 2027 (Tests 1, 2 y 3, 1.000 puzles cada uno). Claim = macro-F1 de Tarea 1, Exact = exactitud estricta de Tarea 2, Witness = F1 medio por puzle de testigos en Tarea 2.

| Sistema | T1 Claim F1 | T1 Exact | T1 Witness F1 | T2 Claim F1 | T2 Exact | T2 Witness F1 | T3 Claim F1 | T3 Exact | T3 Witness F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B base (1 muestra greedy) | .748 | .258 | .652 | .643 | .034 | .170 | .351 | .001 | .015 |
| Stage 2 intermedio (K=8) | no disponible | .951 | .996 | no disponible | .254 | .755 | no disponible | no disponible | no disponible |

Nota: el checkpoint publicado es intermedio; la model card indica explicitamente que es el padre compartido antes de ramificar en KG_1 y KG_2, y no presenta resultados completos para la Tarea 3 ni para Claim F1 en Tarea 1 y 2.

## Requisitos de hardware

- VRAM estimada: ~9-10 GB en bfloat16 para 4.539B parametros (pesos), mas KV cache para 32.768 tokens; en cuantizacion de 8 bits rondaria los 5 GB y en 4 bits los 3 GB (estimacion a partir del numero de parametros; la model card no lista cuantizaciones soportadas).
- GPU recomendadas para la configuracion de referencia (bfloat16, K=8, `max_tokens=20480`): A100 40/80 GB, H100 80 GB; en una RTX 4090 de 24 GB cabe en bfloat16 con `max_model_len` reducido y menos muestras en paralelo.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y configuraciones de 16 GB con cuantizacion 8 bits; los 32.768 tokens completos en 8 bits requieren gestionar el KV cache.
- Despliegue: vLLM con `dtype="bfloat16"` y `max_model_len=32768` (configuracion usada en la model card); llama.cpp, Ollama o TGI son opciones plausibles pero no documentadas por el autor.
- Latencia y throughput: no disponibles. El coste practico es alto porque el protocolo exige K=8 muestras con `max_tokens=20480` y `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso en PART 2027 | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3.5-4B-part2027-stage2 | 4,54B | 32.768 | Apache 2.0 | Stage 2 intermedio (T1 Exact .951, T2 Exact .254) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (base) | ~4,54B | no disponible en la informacion | Apache 2.0 | 1 muestra greedy (T1 Claim .748, T2 Exact .034) | Hugging Face |
| Ramas KG_1 / KG_2 de Team KG | 4,54B | 32.768 | no disponible en la informacion | Sistemas derivados del checkpoint compartido | no disponible en la informacion |

## Limitaciones y advertencias

- Es un checkpoint intermedio: no es la submission final y no tiene resultados completos en las tres tareas (faltan Claim F1 de T1/T2 y toda la Tarea 3).
- Entrenado solo en ingles y en el dominio muy estrecho de puzles PART (`<=50` testigos); no generaliza a otros idiomas ni tareas fuera de argumentacion.
- Riesgo de alucinacion en el bloque de codigo y en el trace; aunque el sandbox garantiza la validez del codigo en entrenamiento, en inferencia no se ejecuta codigo, por lo que el modelo puede escribir codigo sintacticamente incorrecto sin que sea detectado.
- Requiere el protocolo de autoconsistencia (K=8) para replicar los resultados; una sola muestra greedy empeora drasticamente la exactitud.
- Debe usarse `enable_thinking=False`; la model card no documenta comportamiento con el modo de razonamiento activado.
- Dependencia de las 3 demos de `demos.json`, que usan datos de `michiel/argpart` bajo CC BY-SA 4.0, licencia distinta de la del modelo (Apache 2.0).
- Uso comercial permitido por Apache 2.0 para los pesos, pero con la advertencia de que las demos incorporadas heredan las obligaciones de atribucion de CC BY-SA 4.0.
- Modelo con 16 dias de vida, 0 descargas y 0 likes: sin comunidad validadora ni issues reportados; evaluar independientemente antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/konstantgr/Qwen3.5-4B-part2027-stage2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de demos: https://huggingface.co/datasets/michiel/argpart
- Referencia de la tarea: PART 2027 Shared Task on Parameterized Argumentative Reasoning (ArgMining 2027 / EACL 2027), paper citado como "KG at PART 2027: Code-Scaffolded Reinforcement Learning for Argumentative Reasoning" (Grotov, Konstantin, JetBrains Research); enlace directo no disponible.
