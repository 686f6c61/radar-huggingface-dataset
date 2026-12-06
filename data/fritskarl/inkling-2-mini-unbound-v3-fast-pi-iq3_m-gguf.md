# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi IQ3_M es una cuantización GGUF del modelo Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) de 26.070 millones de parámetros desarrollado originalmente por Thinking Machines. Esta versión concreta, publicada por fritskarl, apila tres modificaciones sobre el modelo base: el ajuste Unbound v3 de nokeepai (elimina rechazos y añade el complemento Prime para forzar la acción), el ajuste Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y un LoRA pi de harness-hub entrenado con RL para funcionar como agente de programación. El resultado se cuantiza a IQ3_M con una imatrix, reduciendo el peso a 12,0 GiB.

El objetivo declarado es ejecutar un agente de programación local completo en una GPU de consumo de 16 GB de VRAM, con 64K de contexto y sin bucles de llamadas a herramientas. La model card reporta 61 tok/s en una RTX 5060 Ti 16 GB y 62,6 tok/s en un MacBook Pro M3 Max, con 37/40 y 38/40 en un subconjunto de 40 problemas de HumanEval respectivamente.

Es relevante ahora porque demuestra que un MoE de 26B puede caber y funcionar como agente autónomo en hardware de gama media, aunque la propia tarjeta advierte de que el modelo está sin censurar y de que las pruebas son limitadas (un Mac, una GPU, un proyecto de agente pequeño). Además, el autor marca este repositorio como superado por una versión final con el adaptador pi definitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (layout `inkling2_loop`) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (probado en RTX 5060 Ti con llama.cpp) |
| Tipos de cuantizacion | IQ3_M con imatrix (esta build); existen otras builds del mismo checkpoint (oQ4e MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12,0 GiB); incluye `mtp.safetensors` (DSpark drafter) e `imatrix-v3-fast-pi.gguf` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26B con arquitectura de bucle (`inkling2_loop`), un diseño en el que ciertas capas se reutilizan de forma iterativa. Sobre ese checkpoint se apilan tres intervenciones publicadas por separado: Unbound v3 actúa sobre atención y expertos para eliminar rechazos y añadir el complemento Prime, que empuja al modelo a dejar de deliberar y ejecutar; Fast actúa únicamente sobre `attn.wo_ud` para reducir a la mitad los tokens de razonamiento; y el LoRA pi, entrenado con RL, actúa sobre las proyecciones q/k/v/o de atención para que el modelo funcione como el motor detrás del agente de programación pi, con menos llamadas a herramientas para el mismo resultado. El checkpoint combinado se cuantiza después a IQ3_M usando una imatrix generada específicamente.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación del modelo base. La model card solo describe el proceso de combinación de adaptadores y la cuantización, e incluye los scripts de construcción en el repositorio. El autor indica que esta build usa el adaptador pi en versión *preview* y recomienda migrar a la versión final (entrenada con esfuerzo de razonamiento `high`), que en la misma prueba completó la tarea en 2,7 y 2,4 minutos frente a 3,3 y 3,7 de esta build, sin bucles.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento configurable (`off` y `high` probados).
- Programación y uso como agente de código: la prueba de la model card es una sesión real con el agente pi sobre un proyecto Python + Pillow.
- Llamadas a herramientas (tool calling) y uso de navegador dentro de un agente (probado con Orca).
- Razonamiento multi-paso: resolución de una lista de tareas abiertas en `NOTES.md` sin bucles de llamadas repetidas.
- Sin censura: Unbound v3 elimina los rechazos, incluidas instrucciones dañinas.
- Solo texto en esta build GGUF; la visión está disponible únicamente en la build oQ4e MLX para Apple Silicon.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación local en GPU de consumo: con 12 GiB de pesos y 64K de contexto cabe entero en una RTX 5060 Ti de 16 GB, lo que permite mantener una sesión de agente con acceso a ficheros y navegador sin depender de la nube.
- Refactorización y corrección de proyectos a medias: la prueba de la model card simula retomar un proyecto con una lista de tareas pendientes (rotación EXIF, crash de transparencia PNG, miniaturas deformadas, escape HTML roto), un escenario habitual en mantenimiento de código.
- Automatización de tareas con herramientas externas: el LoRA pi reduce el número medio de llamadas a herramientas (31-39,5 en las pruebas), lo que abarata y acelera pipelines de agentes que invocan APIs o shells.
- Generación de sitios estáticos y verificación en navegador: el modelo construyó y comprobó el sitio en el navegador dentro de la prueba, lo que sirve para tareas de build y QA automatizado.
- Escenarios de investigación que requieren un modelo sin rechazos: útil para estudiar comportamiento de modelos sin alineación, con la advertencia de que también obedece instrucciones dañinas.
- Prototipado en Apple Silicon: la build oQ4e MLX del mismo checkpoint, con visión, permite probar el mismo agente en un MacBook Pro M3 Max a 62,6 tok/s.
- Evaluación de cuantizaciones agresivas: IQ3_M con imatrix sobre un MoE de 26B sirve para medir la pérdida de calidad frente a cuantizaciones mayores en tareas de código (37/40 en HumanEval).

## Benchmarks y rendimiento

Datos publicados en la model card (subconjunto de 40 problemas de HumanEval y prueba de agente en pi dentro de Orca):

| Metrica | RTX 5060 Ti 16 GB (llama.cpp, 64K) | MacBook Pro M3 Max (Splash + DFlash2) |
|---|---|---|
| Throughput | 61 tok/s | 62,6 tok/s |
| HumanEval (subconjunto 40) | 37/40 | 38/40 |
| Sesiones de agente sin bucles | 4 de 4 | 4 de 4 |
| Llamadas a herramientas (media) | 31 | 39,5 |
| Tiempo medio por sesión | 3,4 min | 4,5 min |

Comparativa de builds en la misma prueba de bucle (Orca + pi):

| Build | Ejecuciones | Bucles (racha identica mas larga) | Llamadas medias | Tiempo medio |
|---|---:|---|---:|---:|
| Unbound v2.1 + Fast + Anti-Overthinking | 2 | 286 llamadas identicas | no disponible | no disponible |
| Unbound v3 | 4 | ninguno | 65 | 6,4 min |
| Unbound v3 + pi LoRA | 8 | ninguno | 51 | 5,1 min |
| Unbound v3 + Fast + pi LoRA, oQ4e (Mac) | 8 | ninguno | 38 | 3,9 min |
| Esta IQ3_M, Mac | 4 | ninguno | 39,5 | 4,5 min |
| Esta IQ3_M, RTX 5060 Ti | 4 | ninguno | 31 | 3,4 min |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos más overhead de contexto; el autor confirma que cabe entero en 16 GB con 64K de contexto.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), cualquier GPU con 16 GB o más (RTX 4080/4090, A100, H100). Por debajo de 16 GB habría que reducir contexto o descargar capas a CPU.
- Cabe en GPU de consumo: sí, en modelos de 16 GB; el tag `16gb-vram` lo confirma.
- Opciones de despliegue: llama.cpp, LM Studio y Splash (lectores del layout `inkling2_loop`); en Apple Silicon, oMLX con la build oQ4e. Incluye `mtp.safetensors` para runtimes que usen el drafter DSpark.
- Latencia y throughput: 61 tok/s en RTX 5060 Ti y 62,6 tok/s en M3 Max; sesiones de agente de 3,4 a 4,5 minutos de media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Esta build (Inkling-2-Mini-Unbound-v3-Fast-pi IQ3_M) | 26,07B MoE | 64K | Apache 2.0 | GGUF IQ3_M | Sin censura, agente pi, 37-38/40 HumanEval |
| Inkling-2-Mini-Unbound-v3-Fast-pi oQ4e (fritskarl) | 26,07B MoE | no disponible | Apache 2.0 | MLX oQ4e | Mismo checkpoint con visión, para Apple Silicon |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final IQ3_M (fritskarl) | 26,07B MoE | no disponible | Apache 2.0 | GGUF IQ3_M | Adaptador pi final, 2,4-2,7 min en la prueba de bucle |
| Inkling-2-Mini base (thinkingmachines) | 26B MoE | no disponible | no disponible | no disponible | Modelo original sin los ajustes Unbound/Fast/pi |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: Unbound v3 elimina los rechazos y sigue instrucciones dañinas; la responsabilidad de filtrar recae en la aplicación.
- Pruebas limitadas: un Mac, una RTX 5060 Ti, un proyecto de agente pequeño y un subconjunto de 40 problemas de HumanEval; no hay evidencia de generalización.
- Repositorio superado: el autor recomienda usar la build `final` con el adaptador pi definitivo, más rápida y sin bucles en la misma prueba.
- Esta build usa el adaptador pi en versión *preview*, no el final entrenado con esfuerzo `high`.
- Solo texto en GGUF; sin visión (disponible solo en la build MLX oQ4e).
- Idiomas soportados no documentados.
- Riesgo de alucinación no cuantificado; en la prueba el modelo preguntó por una imagen inexistente en lugar de inventarla, pero no hay datos sistemáticos.
- Cuantización IQ3_M agresiva: puede degradar tareas sensibles frente a cuantizaciones mayores; el 37/40 de HumanEval es sobre un subconjunto reducido.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o normativa según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Build final recomendada: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build oQ4e MLX (con visión): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Unbound v3 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- LoRA pi (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Orca: https://github.com/stablyai/orca
