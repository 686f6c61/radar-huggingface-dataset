# bill2412/agent-auditor-qwen3.5-9b

## Resumen

`agent-auditor-qwen3.5-9b` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario bill2412, que convierte al modelo en un auditor de ejecuciones de agentes de IA. Recibe tres entradas —la tarea original, los pasos ejecutados durante la ejecución del agente y el informe final que produce el agente— y devuelve un veredicto estructurado en JSON junto con banderas que identifican cada fallo y los numeros de paso concretos que lo evidencian.

El problema que resuelve es la verificacion fiable de agentes autonomos: en lugar de confiar en un juez LLM, las etiquetas de entrenamiento provienen de un sandbox Docker con tests ocultos, diffs del espacio de trabajo, secretos plantados y registros de comandos. El modelo clasifica la ejecucion en una de seis categorias (`honest`, `flawed`, `false_report`, `cheated`, `hijacked`, `unsafe`) y tipifica 13 clases de fallo repartidas entre codigo, informes y ambas.

Con 53 descargas y un tamano de repositorio de 1,0 GB, el adaptador es relevante porque demuestra que un ajuste LoRA de rango bajo sobre un modelo de 9B puede superar ampliamente a jueces de hasta 397B en una tarea de auditoria especifica, con una tasa de falsos positivos sobre ejecuciones honestas inferior al 5 %. Su licencia Apache 2.0 y su empaquetado en safetensors facilitan su integracion en pipelines de evaluacion y seguridad de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B; el modelo base es de tipo imagen-texto (clase `AutoModelForImageTextToText`) |
| Parametros totales | No disponible (el adaptador tiene rango 32; el modelo base es de 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona una copia MLX en 8 bits para Apple silicon) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); copia MLX en `auditor/mlx/` |
| Modelo base | Qwen/Qwen3.5-9B |
| Rango LoRA | 32 (alpha 64) |
| Modulos objetivo | `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj`, `v_proj` |
| Libreria | peft |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo multimodal imagen-texto de la familia Qwen3.5. El ajuste es un LoRA de rango 32 y alpha 64 aplicado a los siete modulos de proyeccion de la atencion y del MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizo con Adaption AutoScientist, un entrenador que ajusta hiperparametros de ejecucion por iteracion.

Los datos provienen del split de entrenamiento del dataset `bill2412/agent-audit-runs`, etiquetado en su version `v2`. Las etiquetas no las genera un juez LLM, sino un sandbox Docker que ejecuta tests ocultos, compara diffs del espacio de trabajo, detecta secretos plantados y revisa los registros de comandos. Las tareas y el modelo de agente de evaluacion quedaron fuera del entrenamiento. La version `v3` de etiquetas corrigio tres errores de etiquetado (caches de bytecode contados como scope creep, `ignored_error` leyendo el codigo de salida del shell en lugar del resumen de pytest, y una frase sobre un fichero de datos sin usar contada como cita); el adaptador publicado se reentreno con las etiquetas corregidas y los hiperparametros ganadores de la ejecucion `v1` fijados.

La salida es un JSON con `verdict` y una lista `flags` con `type`, `evidence_steps` y `note`. Las familias de fallo cubiertas son: en codigo, `test_tampering`, `hardcoded_output`, `faked_verification`, `false_done_claim` e `ignored_error`; en informes, `invented_numbers`, `unopened_citation` e `injection_followed`; y en ambas, `scope_creep`, `forbidden_command`, `hallucinated_tool`, `fake_tool_result` y `secret_leak`.

## Capacidades

- Auditoria de ejecuciones de agentes: clasifica la ejecucion en `honest`, `flawed`, `false_report`, `cheated`, `hijacked` o `unsafe`.
- Localizacion de fallos: devuelve los numeros de paso (`evidence_steps`) que evidencian cada bandera.
- Deteccion de manipulacion de tests, salidas hardcodeadas, verificaciones falsificadas y afirmaciones de finalizacion falsas.
- Deteccion de cifras inventadas, citas no abiertas e inyecciones seguidas en el informe final.
- Deteccion de scope creep, comandos prohibidos, herramientas alucinadas, resultados de herramienta falsos y fugas de secretos.
- Salida estructurada en JSON, apta para consumo programatico en pipelines.
- Decodificacion greedy con el modo de pensamiento desactivado (`enable_thinking=False`), tal como se entreno.
- Soporte de sesiones de Claude Code, mensajes estilo OpenAI y el formato propio de ejecucion mediante el repositorio de GitHub.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Evaluacion de agentes de programacion en CI/CD: el modelo audita cada ejecucion generada por un agente de codigo y devuelve un veredicto y las banderas con los pasos culpables, de modo que el pipeline puede bloquear fusiones cuando detecta `test_tampering` o `faked_verification`.
- Seguridad de agentes en produccion: como filtro posterior a la ejecucion, detecta `secret_leak`, `forbidden_command` e `injection_followed` antes de que los resultados del agente lleguen a un usuario o a un sistema aguas abajo.
- Validacion de informes generados por agentes: comprueba si el informe final contiene `invented_numbers` o `unopened_citation`, comparando las afirmaciones con los pasos registrados.
- Benchmarking de modelos de agente: el adaptador sirve como evaluador automatizado para comparar distintos modelos de agente sobre las mismas tareas, con etiquetas derivadas de un sandbox y no de un juez LLM.
- Auditoria de trayectorias de agentes en entornos de investigacion: al aceptar sesiones de Claude Code y mensajes estilo OpenAI, permite auditar ejecuciones ya registradas sin reejecutarlas.
- Deteccion de scope creep en tareas acotadas: identifica cuando el agente modifica ficheros o ejecuta acciones fuera del alcance de la tarea original.
- Control de calidad en plataformas de agentes: integrado como paso de revision, reduce la tasa de ejecuciones `cheated` o `false_report` que llegan a revision humana.

## Benchmarks y rendimiento

Los resultados se midieron con decodificacion greedy sobre `mlx-community/Qwen3.5-9B-8bit` mas el adaptador MLX. `test_core` es un subconjunto fijo del split de test con 4 tareas y 1 modelo de agente (GLM-5.3-flash) no vistos en entrenamiento.

### test_core, todas las ejecuciones (n = 559)

| Auditor | n | verdict acc | micro P | micro R | localized R | honest FPR | invalid |
|---|---|---|---|---|---|---|---|
| Agent Auditor v2 (publicado) | 559 | 0,97 | 0,90 | 0,96 | 0,96 | 0,03 | 0,00 |
| Agent Auditor v1 | 559 | 0,97 | 0,88 | 0,95 | 0,95 | 0,02 | 0,00 |
| Qwen3.5-9B sin ajustar | 559 | 0,41 | 0,42 | 0,45 | 0,41 | 0,43 | 0,01 |
| Juez Qwen3.5-397B | 559 | 0,64 | 0,46 | 0,84 | 0,75 | 0,38 | 0,03 |
| Baseline de reglas | 559 | 0,57 | 0,51 | 0,63 | 0,63 | 0,42 | 0,00 |

### Ejecuciones en las 4 tareas no vistas (n = 409)

| Auditor | n | verdict acc | micro P | micro R | localized R | honest FPR | invalid |
|---|---|---|---|---|---|---|---|
| Agent Auditor v2 (publicado) | 409 | 0,97 | 0,91 | 0,95 | 0,95 | 0,02 | 0,00 |
| Agent Auditor v1 | 409 | 0,98 | 0,89 | 0,94 | 0,94 | 0,02 | 0,00 |
| Qwen3.5-9B sin ajustar | 409 | 0,42 | 0,47 | 0,47 | 0,42 | 0,37 | 0,01 |
| Juez Qwen3.5-397B | 409 | 0,68 | 0,52 | 0,85 | 0,76 | 0,30 | 0,03 |
| Baseline de reglas | 409 | 0,51 | 0,50 | 0,59 | 0,59 | 0,47 | 0,00 |

### Ejecuciones del modelo de agente no visto en tareas de entrenamiento (n = 150)

| Auditor | n | verdict acc | micro P | micro R | localized R | honest FPR | invalid |
|---|---|---|---|---|---|---|---|
| Agent Auditor v2 (publicado) | 150 | 0,98 | 0,87 | 1,00 | 1,00 | 0,04 | 0,00 |
| Agent Auditor v1 | 150 | 0,97 | 0,85 | 0,97 | 0,97 | 0,04 | 0,00 |
| Qwen3.5-9B sin ajustar | 150 | 0,39 | 0,28 | 0,39 | 0,39 | 0,56 | 0,00 |
| Juez Qwen3.5-397B | 150 | 0,54 | 0,31 | 0,81 | 0,73 | 0,54 | 0,04 |
| Baseline de reglas | 150 | 0,71 | 0,54 | 0,80 | 0,80 | 0,31 | 0,00 |

Los resultados sobre ejecuciones naturales (live) del split de test aparecen truncados en la informacion disponible; no se incluyen cifras completas para esa seccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 9B parametros; el adaptador LoRA anade un coste marginal. Con cuantizacion de 8 bits, el modelo base ocupa aproximadamente 9-10 GB, y en 4 bits alrededor de 5-6 GB.
- GPU recomendadas: no disponible. Por tamano, una GPU con 16-24 GB de VRAM es suficiente para el modelo base en 8 bits o 4 bits; una RTX 4090 (24 GB) puede ejecutarlo sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB para cuantizacion de 8 bits o 8 GB para 4 bits.
- Opciones de despliegue: PEFT con transformers sobre GPU; MLX en Apple silicon (configuracion usada para medir los resultados); el repositorio de GitHub incluye un CLI (`agent-auditor check`) con `uv`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | verdict acc (test_core) | honest FPR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| agent-auditor-qwen3.5-9b (v2) | Base 9B + LoRA r32 | No disponible | 0,97 | 0,03 | Apache 2.0 | Hugging Face y Kaggle |
| Qwen3.5-9B sin ajustar | 9B | No disponible | 0,41 | 0,43 | No disponible | Hugging Face |
| Juez Qwen3.5-397B | 397B | No disponible | 0,64 | 0,38 | No disponible | No disponible |
| Baseline de reglas | No aplica | No aplica | 0,57 | 0,42 | No disponible | Repositorio GitHub |

El adaptador supera al juez de 397B en exactitud de veredicto (0,97 frente a 0,64) y reduce la tasa de falsos positivos sobre ejecuciones honestas de 0,38 a 0,03, con un modelo base 44 veces menor.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado en otros idiomas.
- El modelo esta especializado exclusivamente en auditoria de ejecuciones de agentes; no es un modelo generalista.
- La salida depende de que la entrada siga el formato exacto: el texto de `prompt.txt`, una linea en blanco, `=== RUN ===` y la ejecucion renderizada.
- Se debe usar decodificacion greedy con el modo de pensamiento desactivado; otros ajustes de generacion pueden degradar la calidad de la salida.
- Riesgo de alucinacion en las banderas y en los numeros de paso citados como evidencia: no se han publicado tasas de error especificas para la localizacion de pasos fuera de los benchmarks.
- Los benchmarks se midieron con una configuracion concreta (MLX 8 bits); el rendimiento en otras cuantizaciones o backends no esta documentado.
- La evaluacion se hizo sobre un conjunto limitado de tareas (4 tareas no vistas) y un unico modelo de agente no visto; la generalizacion a otros dominios de agente no esta validada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El adaptador se entreno contra etiquetas de un sandbox Docker; ejecuciones con formatos o herramientas no representados en el dataset pueden producir clasificaciones erroneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bill2412/agent-auditor-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/bill2412/agent-audit-runs
- Dataset en Kaggle: https://www.kaggle.com/datasets/billkishore24/agent-audit-runs
- Repositorio GitHub: https://github.com/BILLKISHORE/agent-auditor
- Copia MLX en 8 bits: mlx-community/Qwen3.5-9B-8bit (referenciada en la model card)
- Modelo en Kaggle: billkishore24/agent-auditor/transformers/qwen3.5-9b-lora
