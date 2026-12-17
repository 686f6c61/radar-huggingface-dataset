# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi es una cuantizacion GGUF IQ3_M (con imatrix) de un checkpoint que apila tres adaptaciones sobre el modelo base Thinking Machines Inkling-2-Mini, un MoE de 26.070.385.152 parametros con arquitectura de tipo "looped". Las tres capas son: Unbound v3 de nokeepai (elimina rechazos y anade el complemento Prime para reducir deliberacion), Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y un LoRA de harness-hub entrenado con RL para actuar como agente de codigo pi. El resultado es un modelo orientado a agentes locales de programacion que cabe en 12 GiB de VRAM.

La cuantizacion la publica fritskarl y esta pensada para ejecutarse en llama.cpp, LM Studio y Splash con el layout `inkling2_loop`. Segun el autor, el modelo completo entra en una RTX 5060 Ti de 16 GB con 64K de contexto a 61 tok/s y obtiene 37/40 en un subconjunto de HumanEval; en un MacBook Pro M3 Max con Splash y DFlash2 alcanza 62,6 tok/s y 38/40. El repositorio (13,6 GB) incluye el GGUF, la matriz de importancia, un drafter oficial DSpark en `mtp.safetensors`, los scripts de construccion y el arnes de pruebas de bucle.

Es relevante porque demuestra que un MoE de 26B puede convertirse en un agente de codigo local funcional en 16 GB de VRAM sin bucles de llamadas a herramientas, un problema recurrente en finetunes de esta familia. El autor marca el repositorio como superseded por una version `final` con el adaptador pi definitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (layout `inkling2_loop`), base Inkling-2-Mini de Thinking Machines |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (probado en RTX 5060 Ti con llama.cpp) |
| Tipos de cuantizacion | IQ3_M con imatrix (este repo); el mismo checkpoint existe en oQ4e MLX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (12,0 GiB), `mtp.safetensors` (606 MiB), imatrix GGUF (87 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Thinking Machines Inkling-2-Mini, un MoE de 26B con arquitectura de bucle (`inkling2_loop`), y sobre el se aplican tres modificaciones publicadas de forma independiente. Unbound v3 (nokeepai) actua sobre atencion y expertos para eliminar rechazos y anadir el complemento Prime, que hace que el modelo deje de deliberar y pase a actuar. Fast (Lucebox) actua solo sobre `attn.wo_ud` y reduce aproximadamente a la mitad los tokens de pensamiento. El LoRA pi de harness-hub, entrenado con RL para el agente de codigo pi, actua sobre las proyecciones q/k/v/o de atencion y reduce el numero de llamadas a herramientas necesarias para completar una tarea.

La cuantizacion IQ3_M se genera con llama.cpp usando una matriz de importancia (`imatrix-v3-fast-pi.gguf`). El autor documenta que los finetunes previos de Inkling 2 Mini, incluida una variante Anti-Overthinking, podian quedarse atrapados repitiendo la misma llamada a herramienta; este build se valido con un test de bucle en pi dentro de Orca sobre un proyecto Python + Pillow a medio terminar, con pruebas originales y contabilizando llamadas identicas repetidas. El repositorio incluye `mtp.safetensors`, el drafter oficial DSpark para runtimes que lo aprovechen (decodificacion especulativa).

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento configurable (`off` y `high` en las pruebas del autor).
- Agente de codigo multi-paso: ejecuta sesiones completas de pi con llamadas a herramientas, edicion de archivos y uso de navegador.
- Razonamiento conciso gracias a la capa Fast (aproximadamente la mitad de tokens de pensamiento).
- Sin rechazos: Unbound v3 elimina las negativas del modelo base.
- Salida compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Solo texto: este build GGUF no incluye vision (la variante oQ4e MLX si la anade).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en un proyecto real: el modelo puede retomar un proyecto a medio terminar a partir de un `NOTES.md`, resolver tareas abiertas, ejecutar pruebas y usar el navegador para verificar el resultado, gracias a su adaptacion RL como agente pi y a la ausencia de bucles observada en 8 sesiones.
- Asistente de codigo en estacion de trabajo con 16 GB de VRAM: con IQ3_M ocupa 12 GiB y deja margen para 64K de contexto en una RTX 5060 Ti, lo que permite mantener el repositorio completo en el prompt.
- Automatizacion de tareas de mantenimiento de repositorios: corregir bugs concretos (rotacion EXIF, escapes HTML, miniaturas deformadas) en pipelines donde el modelo lee notas de estado y aplica parches con llamadas a herramientas acotadas.
- Prototipado rapido de agentes con pi: el LoRA pi reduce las llamadas a herramientas necesarias para la misma tarea (51 frente a 65 en las pruebas del autor), lo que abarata iteraciones en desarrollo.
- Ejecucion en Apple Silicon con oMLX o Splash: la misma receta existe en oQ4e MLX con vision, y en M3 Max con Splash + DFlash2 alcanza 62,6 tok/s, adecuado para desarrollo portatil.
- Investigacion sobre alineacion y seguridad: al ser un modelo sin rechazos con licencia Apache-2.0, sirve como caso de estudio de comportamiento de modelos uncensored y de los riesgos de desplegarlos sin filtrado.
- Evaluacion de cuantizaciones IQ3_M con imatrix: el repo incluye scripts de construccion y el arnes de pruebas, util para comparar recetas de cuantizacion sobre MoE de 26B.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (subconjunto de 40 problemas de HumanEval y test de bucle en pi/Orca):

| Metrica | Valor |
|---|---|
| HumanEval (RTX 5060 Ti, llama.cpp, 64K) | 37/40 |
| HumanEval (MacBook Pro M3 Max, Splash + DFlash2) | 38/40 |
| Throughput RTX 5060 Ti 16 GB | 61 tok/s |
| Throughput MacBook Pro M3 Max | 62,6 tok/s |
| Bucles de llamadas identicas (8 sesiones pi) | 0 |
| Llamadas a herramienta medias (Mac, Splash) | 39,5 |
| Llamadas a herramienta medias (RTX 5060 Ti) | 31 |
| Tiempo medio por sesion (Mac / RTX) | 4,5 min / 3,4 min |
| Resultado tras seguimiento | 10/10 en todas las ejecuciones IQ3_M |

El autor advierte que las pruebas son limitadas: una Mac, una RTX 5060 Ti, un proyecto de agente pequeno y un subconjunto de 40 problemas de HumanEval. No hay MMLU, GSM8K ni otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB para el GGUF IQ3_M, mas el contexto KV; el autor indica que el modelo completo cabe en 16 GB con 64K de contexto.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor), cualquier GPU con 16 GB o mas; en Apple Silicon, MacBook Pro M3 Max con Splash y DFlash2.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con IQ3_M; la variante oQ4e MLX esta pensada para Apple Silicon.
- Opciones de despliegue: llama.cpp, LM Studio, Splash (layout `inkling2_loop`), oMLX para la variante MLX; el repo incluye `mtp.safetensors` para runtimes que usen el drafter DSpark.
- Latencia y throughput: 61 tok/s en RTX 5060 Ti y 62,6 tok/s en M3 Max segun el autor; sesiones de agente de 3,4 a 4,5 minutos de media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (IQ3_M, Unbound v3 + Fast + pi preview) | 26,07B (MoE) | 64K | HumanEval 37-38/40; 61-62,6 tok/s | apache-2.0 | 12 GiB, solo texto, superseded por la version final |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M | 26,07B (MoE) | no disponible | 2,7 y 2,4 min en el test de bucle frente a 3,3 y 3,7 min | apache-2.0 | Misma receta con adaptador pi final, recomendado por el autor |
| Inkling-2-Mini-Unbound-v3-Fast-pi oQ4e (MLX) | 26,07B (MoE) | no disponible | 38 llamadas medias, 3,9 min en el test de bucle | apache-2.0 | Anade vision, para Apple Silicon con oMLX |
| Unbound v2.1 + Fast + Anti-Overthinking | 26,07B (MoE) | no disponible | 286 llamadas identicas repetidas, se detuvo a mitad de tarea | no disponible | Descartado por el autor por bucles |

## Limitaciones y advertencias

- Modelo sin censura: Unbound v3 elimina los rechazos y sigue instrucciones daninas; la responsabilidad de filtrado recae en la aplicacion.
- Repositorio superseded: el autor recomienda usar la version `final` con el adaptador pi definitivo; este build usa el adaptador preview.
- Pruebas muy limitadas: una sola Mac, una sola RTX 5060 Ti, un proyecto de agente pequeno y un subconjunto de 40 problemas de HumanEval.
- Sin datos de idiomas soportados ni de rendimiento multilingue.
- Solo texto en este build; la vision solo esta en la variante oQ4e MLX.
- Riesgo de alucinacion no cuantificado; en el test de bucle el modelo pregunto por una imagen inexistente en lugar de inventarla, pero no hay evaluacion general de alucinacion.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de rechazos exige controles propios en produccion.
- El rendimiento de 61 tok/s y 64K de contexto depende de la GPU y del runtime; no hay datos de latencia en otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Version final recomendada: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Variante oQ4e MLX con vision: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Unbound v3 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- pi LoRA (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Orca: https://github.com/stablyai/orca
