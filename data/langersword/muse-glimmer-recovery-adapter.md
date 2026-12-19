# langersword/muse-glimmer-recovery-adapter

## Resumen

`muse-glimmer-recovery-adapter` es un adaptador LoRA desarrollado por el usuario `langersword` sobre el modelo base `meta-models/Muse-Glimmer-30B`, un modelo multimodal de 30.000 millones de parametros. El adaptador ensena al modelo a recuperarse de fallos de herramientas en flujos agenticos: leer el error devuelto por una herramienta, cambiar la accion y completar la tarea en lugar de bloquearse o repetir la misma llamada fallida.

El problema que aborda es concreto y medible: los modelos base tienden a no recuperarse cuando una herramienta devuelve un error (escritura rechazada, timeout de ejecucion de tests). Segun la model card, el modelo base resuelve 0 de 42 episodios con fallo forzado, mientras que el adaptador resuelve 32 de 42 (76%). Es relevante ahora porque el uso agentico con tool calling es uno de los casos de produccion mas demandados y la robustez ante errores de herramientas es un cuello de botella habitual.

El adaptador se entrena solo sobre la torre de texto del modelo base; la torre de vision queda intacta. El repositorio ocupa 0,7 GB y contiene pesos en formato safetensors compatibles con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre modelo base multimodal Muse-Glimmer-30B; adaptador aplicado a las proyecciones `q k v o` y `gate up down` de la torre de texto |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 30.000 millones de parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible de forma independiente; la model card indica que rige la licencia del modelo base y que el adaptador no anade terminos propios |
| Formato de pesos | safetensors (compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a las matrices `q k v o` y `gate up down` de la torre de texto del modelo base Muse-Glimmer-30B. No se modifica la torre de vision. El entrenamiento se realizo con la herramienta Halo (`halo launch sft`), con 60 pasos, tasa de aprendizaje 5e-5, perdida solo sobre la completion (completion-only loss) y longitud maxima de 2048 tokens.

Los datos de entrenamiento consisten en 359 filas verificadas por replay sobre 42 tareas, generadas mediante politicas scriptadas en un entorno deterministico. El protocolo espera una accion JSON por turno, por ejemplo `{"tool": "write_file", "args": {"path": "x.py", "content": "..."}}` o `{"finish": true}`, con las observaciones de las herramientas realimentadas como turnos de usuario. No se reporta uso de RLHF ni DPO.

## Capacidades

- Recuperacion ante fallos de herramientas: lectura del error devuelto por la herramienta, cambio de accion y finalizacion de la tarea.
- Uso agentico con tool calling en formato JSON estructurado por turno.
- Razonamiento multi-paso dentro de un bucle de agente con realimentacion de observaciones.
- Generacion de codigo y edicion de ficheros (acciones `write_file` y similares).
- Hereda las capacidades multimodales del modelo base (torre de vision intacta), aunque el adaptador no las entrena ni las evalua.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de edicion de codigo en produccion: el adaptador permite que un agente que escribe ficheros se recupere cuando una escritura es rechazada por permisos o conflictos, cambiando de ruta o de accion en lugar de abortar. Es el escenario exacto evaluado en la model card.
- Pipelines de CI/CD con ejecucion de tests: cuando un test lanzado por el agente hace timeout, el adaptador ensena al modelo a reintentar con parametros distintos o a reformular la accion, reduciendo episodios bloqueados.
- Automatizacion de tareas de mantenimiento de repositorios: tareas acotadas con verificacion determinista de estado final, donde el agente debe iterar hasta dejar el repositorio en el estado esperado.
- Evaluacion de robustez agentica: uso como referencia en experimentos que miden tasas de recuperacion ante fallos inyectados, con protocolo reproducible (McNemar, bootstrap CI).
- Investigacion sobre SFT de bajo coste: el adaptador sirve como ejemplo de LoRA pequeno (0,7 GB) entrenado en 60 pasos sobre datos de replay verificados, replicable con Halo.
- Prototipado de agentes con modelo base multimodal: al no tocar la torre de vision, se puede combinar con entradas visuales del modelo base en flujos donde ademas se requiera recuperacion de errores de herramientas.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador | Notas |
|---|---|---|---|
| Repositorio held-out interno (14 tareas x 3 semillas, fallo forzado) | 0 / 42 | 32 / 42 (76%) | 11, 10 y 11 de 14 por semilla; McNemar exacto p < 0,001; test conservador por tarea 11/14 vs 0/14, p = 0,001 |
| Segundo repositorio held-out | no disponible | 62,5% | p < 0,001 en pares; p = 0,062 por tarea |
| QuixBugs (28 programas Python con fallo forzado) | 0 / 28 | 10 / 28 (36%) | IC 95% bootstrap [+17,9%, +53,6%]; McNemar p = 0,002 |
| Subconjunto de 8 programas de QuixBugs | no disponible | 50% | La model card lo senala como menos representativo |
| Tareas extraidas de un repositorio real | 0 / 2 | 0 / 2 | Sin ganancia |

## Requisitos de hardware

- El adaptador en si ocupa 0,7 GB en safetensors; el requisito real lo marca el modelo base de 30.000 millones de parametros.
- VRAM estimada para el modelo base en precision completa (bf16/fp16): aproximadamente 60 GB, lo que exige GPU de clase A100 80 GB o H100.
- Con cuantizacion de 8 bits: aproximadamente 30 GB (A100 40 GB, H100, o dos RTX 4090 de 24 GB).
- Con cuantizacion de 4 bits: aproximadamente 16-18 GB, lo que permite ejecucion en una RTX 4090 de 24 GB.
- El adaptador se carga con `peft.PeftModel.from_pretrained` sobre el modelo base cargado con `transformers` (`AutoModelForImageTextToText`).
- Opciones de despliegue: PEFT + transformers es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa relevante es interna: el adaptador frente al modelo base Muse-Glimmer-30B sin adaptar, con los resultados de la tabla de benchmarks (76% frente a 0% en el repositorio interno; 36% frente a 0% en QuixBugs).

## Limitaciones y advertencias

- Las tareas internas de evaluacion son repositorios pequenos y el grader es una comprobacion determinista de estado final, no una evaluacion humana.
- En tareas extraidas de un repositorio real el adaptador no mostro ganancia (0/2 frente a 0/2).
- El rendimiento en QuixBugs (36%) es sensiblemente menor que en el conjunto interno (76%), lo que sugiere sobreajuste a la distribucion de entrenamiento.
- El entrenamiento se limita a 359 filas y 60 pasos; la cobertura de tipos de fallo es acotada.
- El protocolo exige un formato estricto de accion JSON por turno; fuera de ese formato el comportamiento no esta documentado.
- La licencia del adaptador depende de la licencia del modelo base `meta-models/Muse-Glimmer-30B`, no disponible en la informacion proporcionada; conviene verificar las restricciones comerciales antes de usarlo en produccion.
- Sesgos conocidos y riesgo de alucinacion: no disponibles.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/langersword/muse-glimmer-recovery-adapter
- Repositorio de codigo, datos e informe (Apache-2.0): https://github.com/LangerSword/halo-muse-gate
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
- Modelo base: `meta-models/Muse-Glimmer-30B` (referenciado en la model card; sin URL directa en la informacion disponible)
