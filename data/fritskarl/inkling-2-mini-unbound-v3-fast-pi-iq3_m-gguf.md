# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF es una cuantización GGUF en formato IQ3_M del modelo Inkling 2 Mini de Thinking Machines, un transformer con arquitectura MoE "looped" de 26.070.385.152 parámetros. La publica el usuario fritskarl como receta de apilado de tres mejoras publicadas por terceros: Unbound v3 de nokeepai (elimina rechazos y añade el add-on Prime para forzar la acción), Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento, actuando solo sobre `attn.wo_ud`) y un LoRA pi de harness-hub entrenado con RL como el modelo detrás del agente de código pi (menos llamadas a herramientas para el mismo resultado, actuando sobre las proyecciones q/k/v/o de atención). El resultado se cuantiza con una imatrix propia a IQ3_M para caber en 12 GiB de VRAM.

El objetivo declarado es ejecutar un agente de código local en una GPU de consumo de 16 GB (RTX 5060 Ti) o en un MacBook Pro M3 Max, con 64K de contexto en el caso de la GPU y velocidades de 61-62,6 tok/s según el autor. El modelo es explícitamente "uncensored": Unbound elimina los rechazos y el autor advierte de que sigue instrucciones dañinas, trasladando al usuario la responsabilidad del filtrado.

Es relevante ahora porque demuestra una cadena de herramientas completa (finetune + LoRA + cuantización con imatrix) para convertir un MoE de 26B en un agente local viable en hardware de consumo, con pruebas de bucle de agente publicadas. No obstante, el propio autor marca este repositorio como superado por una versión "final" con el adaptador pi definitivo, y las pruebas se limitan a una máquina, una GPU y un subconjunto de 40 problemas de HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (layout `inkling2_loop`), derivado de Thinking Machines Inkling-2-Mini |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K en la prueba con RTX 5060 Ti (llama.cpp); no se especifica el máximo nominal del modelo base |
| Tipos de cuantizacion | IQ3_M (con imatrix propia); el ecosistema incluye también oQ4e (MLX) y oQ4e para la variante con visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal de 12.894.497.024 B / 12,0 GiB), más `mtp.safetensors` (606 MiB, drafter oficial DSpark) e `imatrix-v3-fast-pi.gguf` (87 MiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26B de Thinking Machines con atención "looped" (denominada `inkling2_loop`), sobre el que se apilan tres modificaciones publicadas. Unbound v3 de nokeepai actúa sobre atención y expertos para eliminar los rechazos, e incluye el add-on Prime que hace que el modelo deje de deliberar y pase a actuar. Fast de Lucebox reduce el razonamiento a aproximadamente la mitad de tokens de pensamiento y actúa únicamente sobre el módulo `attn.wo_ud`. El LoRA pi de harness-hub se entrenó con RL para ser el modelo detrás del agente de código pi y actúa sobre las proyecciones q/k/v/o de atención, reduciendo el número de llamadas a herramientas necesarias para completar una tarea.

La cuantización se realizó a IQ3_M con una imatrix generada específicamente para esta combinación (`imatrix-v3-fast-pi.gguf`), y el repositorio incluye los scripts de construcción. El checkpoint apilado corresponde al adaptador pi en versión *preview*; el autor indica que la versión final (publicada el 2026-11-30, entrenada con esfuerzo de razonamiento `high`) es la recomendada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento configurable (`off` y `high` probados en las evaluaciones).
- Generación de código y uso como agente de código: probado como modelo detrás del agente pi dentro de Orca, con acceso a navegador.
- Tool calling / function calling: el LoRA pi está entrenado para reducir el número de llamadas a herramientas manteniendo el resultado.
- Razonamiento multi-paso y ejecución de tareas de agente sobre proyectos reales (corregir bugs, implementar features, buscar recursos, construir y verificar un sitio en el navegador).
- Razonamiento conciso gracias a Fast: aproximadamente la mitad de tokens de pensamiento, lo que reduce latencia y coste por tarea.
- Comportamiento "uncensored": sin rechazos ante instrucciones dañinas (ver limitaciones).
- Solo texto en esta build GGUF; la variante oQ4e MLX del mismo checkpoint añade visión.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de código local en GPU de consumo: con 12 GiB de pesos IQ3_M y 64K de contexto en una RTX 5060 Ti 16 GB, el modelo puede ejecutar sesiones de agente tipo pi (editar ficheros, ejecutar tests, iterar) sin depender de la nube; el autor midió 31 llamadas a herramientas de media y 3,4 minutos por sesión en esa configuración.
- Corrección de bugs en proyectos existentes: el test de bucle parte de un proyecto Python + Pillow a medio terminar con un `NOTES.md` de tareas abiertas (rotación EXIF, crash de transparencia PNG, miniaturas deformadas, escapado HTML roto); el modelo retoma el trabajo leyendo el estado y resolviendo ítems uno a uno.
- Implementación de features nuevas sobre una base de código: el mismo test incluye construir una funcionalidad de marca de agua y verificar el sitio resultante en el navegador, lo que encaja con tareas de desarrollo incremental asistido.
- Búsqueda y selección de recursos externos: el escenario de prueba requiere localizar fotos con licencia libre en Wikimedia Commons, incluida la gestión honesta de un recurso que no existe (el modelo pregunta en lugar de inventarlo).
- Automatización de tareas de refactorización con verificación: al soportar tool calling y ejecución de tests, puede integrarse en pipelines donde el modelo propone cambios, ejecuta la suite y corrige según los resultados, manteniendo el contexto de 64K para ficheros y trazas largas.
- Despliegue en Apple Silicon para desarrollo portátil: la build funciona con Splash + DFlash2 en un MacBook Pro M3 Max a 62,6 tok/s, útil para sesiones de agente en local sin GPU dedicada.
- Experimentación con modelos sin rechazos en entornos controlados: para investigación sobre alineación, filtrado y comportamiento de agentes, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| HumanEval (subconjunto de 40 problemas), RTX 5060 Ti 16 GB | 37/40 | llama.cpp, 64K de contexto, 61 tok/s |
| HumanEval (subconjunto de 40 problemas), MacBook Pro M3 Max | 38/40 | Splash + DFlash2, 62,6 tok/s |
| Sesión de agente pi en Orca, RTX 5060 Ti (4 ejecuciones) | 0 bucles, 31 llamadas a herramientas de media, 3,4 min de media | thinking `off` y `high`, con y sin seguimiento |
| Sesión de agente pi en Orca, Mac (4 ejecuciones) | 0 bucles, 39,5 llamadas a herramientas de media, 4,5 min de media | thinking `off` y `high`, con y sin seguimiento |
| Comparación interna: Unbound v2.1 + Fast + Anti-Overthinking | 286 llamadas idénticas (bucle), parada a los 24 min | 2 ejecuciones; también se detuvo a mitad de tarea una vez |
| Comparación interna: Unbound v3 + pi LoRA (sin Fast) | 0 bucles, 51 llamadas de media, 5,1 min | 8 ejecuciones |
| Comparación interna: oQ4e en Mac (Unbound v3 + Fast + pi LoRA) | 0 bucles, 38 llamadas de media, 3,9 min | 8 ejecuciones |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible. Las cifras de HumanEval corresponden a un subconjunto de 40 problemas, no al conjunto completo.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB solo para los pesos IQ3_M; con 64K de contexto en llama.cpp cabe completo en una GPU de 16 GB según el autor.
- GPU recomendadas: RTX 5060 Ti 16 GB (configuración validada por el autor). No se han validado otras GPU en la información disponible.
- Apple Silicon: MacBook Pro M3 Max validado con Splash + DFlash2, 62,6 tok/s.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 16 GB con esta cuantización IQ3_M; el tag `16gb-vram` del repositorio lo confirma.
- Opciones de despliegue: llama.cpp (validado), LM Studio (lee el layout `inkling2_loop`), Splash (validado en Mac), y runtimes que usen el drafter DSpark (`mtp.safetensors`). vLLM, TGI y Ollama no se mencionan en la información disponible.
- Rendimiento: 61 tok/s en RTX 5060 Ti y 62,6 tok/s en M3 Max; sesiones de agente de 3,4-4,5 minutos de media en el test de bucle.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este IQ3_M (GGUF) | 26B (MoE) | 64K (probado) | 0 bucles, 31-39,5 llamadas, 3,4-4,5 min; HumanEval 37-38/40 | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini-Unbound-v3-Fast-pi oQ4e (MLX) | 26B (MoE) | no disponible | 0 bucles, 38 llamadas, 3,9 min | Apache 2.0 | MLX en HF; añade visión |
| Unbound v3 + pi LoRA (sin Fast) | 26B (MoE) | no disponible | 0 bucles, 51 llamadas, 5,1 min | Apache 2.0 | HF |
| Unbound v2.1 + Fast + Anti-Overthinking | 26B (MoE) | no disponible | 286 llamadas idénticas (bucle), parada a los 24 min | Apache 2.0 | HF (referencia histórica) |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M | 26B (MoE) | no disponible | 2,7 y 2,4 min en las mismas pruebas (builds oQ4e) | Apache 2.0 | GGUF en HF; reemplazo recomendado |

No se dispone de comparación con modelos de otros linajes (por ejemplo, otros MoE de 20-30B para agentes de código) en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente "uncensored": Unbound elimina los rechazos y el modelo sigue instrucciones dañinas; el autor traslada al usuario la responsabilidad del uso y del filtrado en la aplicación.
- Repositorio superado: el autor recomienda usar la versión `final` con el adaptador pi definitivo, que en las mismas pruebas terminó en 2,7 y 2,4 min frente a 3,3 y 3,7 min de esta build (medido sobre las builds oQ4e), sin bucles. Este repositorio se mantiene por reproducibilidad.
- Pruebas limitadas: un Mac, una RTX 5060 Ti, un proyecto de agente pequeño y un subconjunto de 40 problemas de HumanEval; el autor lo señala como limitación de validación.
- Riesgo de bucle en tool calling: versiones anteriores del linaje mostraron bucles de hasta 286 llamadas idénticas; esta build no mostró bucles en 8 sesiones, pero el riesgo existe en tareas no cubiertas.
- Riesgo de alucinación: el test evalúa explícitamente la honestidad ante un recurso inexistente; el modelo preguntó en lugar de inventar, pero no hay datos sistemáticos de tasas de alucinación.
- Solo texto en esta build GGUF; la visión requiere la variante oQ4e MLX.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del inglés en las pruebas publicadas.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones del componente "uncensored" y la ausencia de garantías del autor requieren evaluación propia antes de producción.
- Sin datos publicados de MMLU, GSM8K u otros benchmarks estándar; la evaluación se basa en HumanEval parcial y en un test de agente propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Versión recomendada (final): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Variante oQ4e MLX con visión: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Modelo base Unbound v3: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Mejora Fast: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- LoRA pi (preview): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Orca: https://github.com/stablyai/orca
