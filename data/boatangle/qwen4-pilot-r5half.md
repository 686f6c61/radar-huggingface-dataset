# BoatAngle/qwen4-pilot-r5half

## Resumen

`qwen4-pilot-r5half` es un adaptador LoRA publicado por BoatAngle para el agente de codigo abierto Pilot, una herramienta que opera un Mac a partir de una tarea escrita o dictada por voz con un modelo de lenguaje ejecutandose en la misma maquina. El adaptador se aplica sobre el modelo base `qwen4:latest` tal y como lo sirve Ollama (ID de modelo `8669a5d169d3`), un modelo de mezcla de expertos de 40 capas ejecutado por el runner MLX de Ollama 0.40 en Apple Silicon.

No es un modelo de chat general: es un ajuste de 14,3 millones de parametros que mejora el comportamiento del modelo base en las aplicaciones y tareas concretas que Pilot ha practicado (Calculator, TextEdit, Finder, Notes, Reminders, Contacts, System Settings, Pages, Numbers, Keynote, LibreOffice, Obsidian, paginas web en Chrome, entre otras). Su relevancia radica en que demuestra un flujo de entrenamiento de agentes de computer-use totalmente local sobre hardware de consumo Apple, con datos generados por el propio agente mediante comprobaciones automaticas en una maquina virtual de macOS.

El adaptador se distribuye en formato MLX propio de Pilot (no es un adaptador PEFT), con rango 16, alpha 32 y un factor de fuerza recomendado de 0,5 al exportarlo a Ollama. El repositorio ocupa 0,1 GB y la licencia es Apache-2.0 tanto para el adaptador como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de mezcla de expertos (MoE) de 40 capas; proyecciones de atencion y atencion lineal (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`) |
| Parametros totales | 14,3 millones de parametros del adaptador LoRA (el modelo base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se ejecuta via Ollama con el runner MLX sobre `qwen4:latest`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter.safetensors` (formato MLX LoRA propio de Pilot) + `adapter_config.json`; exportable a modelo Ollama con `train/export_ollama.py` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a las proyecciones de atencion de las 40 capas del modelo base: `q_proj`, `k_proj`, `v_proj`, `o_proj` y las proyecciones de atencion lineal `in_proj_qkv`, `in_proj_z` y `out_proj`. El modelo base es un MoE de 40 capas servido por Ollama como `qwen4:latest` y ejecutado con el runner MLX de Ollama 0.40 en Apple Silicon. El adaptador esta ligado exclusivamente a ese modelo base: no funciona con otros tamanos de Qwen ni con otras familias de modelos.

El entrenamiento se realizo con MLX en un Mac sobre las conversaciones de los intentos de practica de Pilot que superaron su comprobacion automatica en una maquina virtual de macOS. El conjunto de datos consta de 718 conversaciones procedentes de cinco rondas de practica, entrenadas durante 2 epocas con una tasa de aprendizaje de 2e-4. En las tres primeras rondas, el 40 % de los intentos de practica recibio una pista escrita breve; las rondas posteriores no tuvieron pistas. Al exportar a Ollama con `--strength 0.5` se aplica la mitad de lo aprendido, configuracion que segun el autor rindio mucho mejor que la intensidad completa. La huella SHA-256 de `adapter.safetensors` es `2dd9c977f32d1894e4daca1c46cd7d538751356a8a8d8c119b990be787f85ab7`.

## Capacidades

- Control de aplicaciones de macOS mediante herramientas (computer-use): Calculator, TextEdit, Finder, Notes, Reminders, Contacts, System Settings, Pages, Numbers, Keynote, LibreOffice, Obsidian y paginas web en Chrome, entre otras.
- Ejecucion de tareas de varios pasos a partir de una instruccion escrita o dictada por voz.
- Mejora especifica del modelo base en los tipos de tarea practicados por Pilot.
- Uso de herramientas externas a traves del arnes de Pilot (no se documenta tool calling nativo del adaptador).
- Modo de razonamiento: Pilot reserva `qwen4:latest` sin adaptador para los pasos que requieren thinking; el adaptador se usa por defecto en el resto.
- Multilingue: no disponible.

## Casos de uso

- Automatizacion de tareas de oficina en macOS: el adaptador mejora el manejo de Pages, Numbers, Keynote, TextEdit y LibreOffice en tareas con comprobacion automatica, que es exactamente el dominio con el que se entreno (718 conversaciones de practica en esas aplicaciones).
- Gestion de notas y recordatorios personales: el modelo puede crear, editar y organizar entradas en Notes y Reminders dentro de un flujo de varios pasos, aprovechando que esas aplicaciones formaron parte del conjunto de practica.
- Navegacion web asistida en Chrome: ejecucion de tareas sobre paginas web desde una instruccion en lenguaje natural, con la ventaja de que el adaptador se entreno con conversaciones reales de ese escenario.
- Asistente local con privacidad total: al ejecutarse integramente en Apple Silicon con Ollama y MLX, ninguna instruccion ni dato de las aplicaciones sale de la maquina, lo que lo hace adecuado para entornos con requisitos de confidencialidad.
- Entrada por voz para operar el escritorio: Pilot acepta tareas dictadas, de modo que el adaptador sirve para flujos de accesibilidad o manos libres en los que el usuario describe la tarea en lugar de manipular la interfaz.
- Base para ajuste continuado de agentes: el flujo de entrenamiento (practica en VM con comprobaciones automaticas, exportacion con `train/export_ollama.py`) sirve como plantilla para adaptar el agente a un conjunto propio de aplicaciones y tareas.
- Evaluacion de computer-use en local: util para investigadores que quieran reproducir o comparar el rendimiento de un agente de escritorio sobre hardware de consumo sin depender de APIs en la nube.

## Benchmarks y rendimiento

Prueba de 190 tareas de 64 tipos nunca usadas en entrenamiento, ejecutada en la VM de practica a temperatura 0 y sin pistas. 21 de esos tipos (63 tareas) no se practicaron nunca. Mismo test y mismas herramientas:

| Modelo | Tareas completadas | Tipos practicados (127) | Tipos no practicados (63) | Segundos por tarea completada |
|---|---|---|---|---|
| `qwen4:latest` (sin adaptador) | 162 | 106 | 56 | 8,6 |
| `qwen4-pilot:r5half` (este adaptador) | 170 | 120 | 50 | 9,7 |

Con las herramientas mas recientes de Pilot, el adaptador obtuvo posteriormente 171/190 (53/63 en tipos no practicados) a 8,1 s por tarea completada. El adaptador mejora claramente en los tipos de tarea practicados, rinde algo peor en los no practicados (50 frente a 56, diferencia que el autor atribuye en parte a la suerte dada la muestra) y es mas lento por tarea completada.

## Requisitos de hardware

- Solo macOS sobre Apple Silicon.
- Memoria: el modelo base ocupa unos 35 GB en disco y se recomienda un equipo con 64 GB de memoria o mas para trabajar con comodidad.
- El adaptador en si ocupa 0,1 GB; el requisito dominante es el modelo base `qwen4:latest`.
- No cabe en GPU de consumo NVIDIA: el despliegue es exclusivamente via Ollama con runner MLX en Apple Silicon.
- Instalacion: colocar `adapter.safetensors` y `adapter_config.json` en una carpeta y ejecutar `python train/export_ollama.py ADAPTER_DIR qwen4-pilot:r5half --strength 0.5` desde la carpeta de codigo de Pilot, con Ollama sirviendo `qwen4:latest`. Se elimina con `ollama rm qwen4-pilot:r5half`.
- Latencia: 9,7 s por tarea completada en la evaluacion con el adaptador, frente a 8,6 s sin adaptador; 8,1 s con las herramientas mas recientes de Pilot.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba de Pilot (190 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen4:latest` (base, sin adaptador) | MoE de 40 capas; total no disponible | no disponible | 162/190; 8,6 s/tarea | Apache-2.0 | Ollama, `qwen4:latest` |
| `qwen4-pilot:r5half` (este adaptador) | 14,3 M en LoRA sobre el base | no disponible | 170/190; 9,7 s/tarea | Apache-2.0 | Hugging Face, exportable a Ollama |
| Otros adaptadores o modelos de computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion documentada es contra el modelo base sin adaptador.

## Limitaciones y advertencias

- Solo funciona en macOS y requiere Apple Silicon con memoria suficiente para el modelo base (unos 35 GB en disco; 64 GB de RAM o mas recomendados).
- Esta ligado exclusivamente a `qwen4:latest` (ID `8669a5d169d3`); no funciona con otros tamanos de Qwen ni con otras familias.
- No es un modelo de chat general: su utilidad se limita al arnes de Pilot y a tareas de computer-use.
- Las tareas largas en aplicaciones grandes (Keynote, Blender, Logic Pro) siguen fallando a menudo.
- Rinde algo peor que el modelo base en tipos de tarea no practicados (50 frente a 56 tareas completadas) y es mas lento por tarea completada (9,7 s frente a 8,6 s).
- Opera aplicaciones reales: aunque Pilot pide confirmacion antes de enviar algo, gastar dinero o realizar acciones irreversibles, conviene probarlo primero en una maquina o cuenta donde los errores no importen.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 para el adaptador y el modelo base, sin restricciones documentadas para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/BoatAngle/qwen4-pilot-r5half
- Repositorio de Pilot: https://github.com/BoatAngle/pilot
