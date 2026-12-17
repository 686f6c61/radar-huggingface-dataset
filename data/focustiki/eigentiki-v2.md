# focustiki/eigentiki-v2

## Resumen

eigentiki-v2 es un adaptador LoRA publicado por el usuario focustiki sobre el modelo base google/gemma-2-9b-it, orientado a tareas de agente de programacion, uso de herramientas (tool-use) y reparacion de errores en codigo. El autor lo describe como un modelo de "Stage 2.5 Execution Verified Coding Agent", entrenado mediante destilacion de trayectorias de reparacion de bugs multi-turno verificadas con pytest, generadas a partir de Qwen2.5-Coder-14B-Instruct e incorporadas a un adaptador previo llamado eigentiki.

El modelo se distribuye en formato safetensors, con un tamano de repositorio de 2,2 GB, y hereda la arquitectura y la ventana de contexto del modelo base Gemma 2 9B. Su relevancia radica en que ejemplifica una tecnica de destilacion aplicada a agentes de codigo con verificacion ejecutiva (ejecucion real de tests) y recuperacion de errores on-policy, un enfoque que busca mejorar la fiabilidad en bucles de agente en lugar de solo la generacion de codigo aislada.

La ficha se elabora a partir de la informacion publicada en Hugging Face; los datos no presentes en esa fuente se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2 9B) con adaptador LoRA |
| Parametros totales | 9B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base Gemma 2 9B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre google/gemma-2-9b-it, un transformer decoder-only de 9.000 millones de parametros. El entrenamiento se basa en destilacion de trayectorias de reparacion de bugs multi-turno verificadas con pytest, generadas por Qwen2.5-Coder-14B-Instruct, e incorporadas sobre el adaptador previo focustiki/eigentiki. El dataset asociado es focustiki/distill-coding-agent-mix.

La model card documenta dos ejecuciones de la fase Stage 2.5 con distintas mezclas on-policy: r2_1_verified_bugfix (mezcla on-policy 0,25; 8/10 repos de bugs en dev; 10/10 en HumanEval sanity; eval loss 0,0427) y r2_2_onpolicy_recovery (mezcla on-policy 0,6; 7/10 repos de bugs en dev; 10/10 en HumanEval sanity; eval loss 0,0605). La innovacion tecnica destacable es el uso de verificacion ejecutiva con pytest y pasos de recuperacion de errores on-policy como senal de entrenamiento para el agente.

## Capacidades

- Generacion de codigo y reparacion de bugs en trayectorias multi-turno.
- Uso de herramientas (tool-use) y comportamiento de agente de programacion.
- Recuperacion de errores on-policy en bucles de ejecucion y test.
- Verificacion de parches mediante ejecucion de tests (pytest) segun el proceso de entrenamiento descrito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el modelo puede recibir un fallo de test y una traza de error, proponer un parche y reejecutar la suite para validar la correccion, aprovechando las trayectorias verificadas con pytest usadas en su entrenamiento.
- Agentes de CI/CD para correccion de fallos: integrado en un pipeline que ejecuta tests y, ante un fallo, invoca al modelo para generar y aplicar un parche candidato antes de volver a ejecutar la suite.
- Asistentes de programacion con uso de herramientas: el soporte de tool-use permite conectar el modelo a editores, terminales y APIs de control de versiones para tareas de modificacion de codigo guiadas.
- Recuperacion de errores en bucles de agente: su entrenamiento con pasos on-policy de recuperacion lo hace adecuado para escenarios donde el agente debe reaccionar a salidas erroneas de herramientas y reintentar con correcciones.
- Generacion de tests y casos de prueba: el modelo puede proponer tests unitarios que luego se ejecutan para validar cambios de codigo.
- Migracion y refactorizacion asistida: en tareas de modificacion de codigo existente con validacion por tests, el modelo puede iterar sobre cambios hasta que la suite pase.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de la fase Stage 2.5, medidos sobre 10 repositorios de bugs en dev y 10 tareas de HumanEval sanity:

| Run | Mezcla on-policy | Repos de bugs en dev | HumanEval sanity | Eval loss |
|---|---|---|---|---|
| r2_1_verified_bugfix | 0,25 | 8/10 | 10/10 | 0,0427 |
| r2_2_onpolicy_recovery | 0,6 | 7/10 | 10/10 | 0,0605 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval completo, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre Gemma 2 9B, los requisitos son los del modelo base (no cuantificado, en torno a 18-20 GB en fp16/bf16 segun estimacion habitual, aunque el dato no figura en la fuente).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponibles en la informacion proporcionada (al ser un adaptador LoRA, requiere cargarse junto al modelo base Gemma 2 9B en un framework compatible con LoRA).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigentiki-v2 | 9B (base) + LoRA | no disponible | 8/10 repos dev, 10/10 HumanEval sanity (run r2_1) | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct (profesor) | 14B | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | Hugging Face |
| google/gemma-2-9b-it (base) | 9B | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la fuente; como modelo generativo de codigo, puede producir parches incorrectos que requieren validacion con tests.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no figuran en la ficha.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero el modelo base google/gemma-2-9b-it tiene su propia licencia (Gemma Terms of Use), cuyos terminos pueden aplicar al uso combinado; conviene revisarlos antes de uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks estandar; el adaptador debe cargarse junto al modelo base, lo que anade complejidad de despliegue.
- No se han publicado especificaciones de cuantizacion ni requisitos de hardware, lo que dificulta la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/focustiki/eigentiki-v2
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset de destilacion: focustiki/distill-coding-agent-mix (referenciado en la model card)
- Adaptador previo: focustiki/eigentiki (referenciado en la model card)
- Articulos arXiv referenciados en la model card: 2412.21139, 2504.21798, 2306.13649, 2402.03300
