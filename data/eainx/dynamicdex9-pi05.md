# eainx/dynamicdex9-pi05

## Resumen

DynamicDex-9 pi0.5 es una política de robótica (vision-language-action, VLA) desarrollada por el usuario eainx, consistente en un ajuste fino completo del modelo base pi0.5 de Physical Intelligence sobre el benchmark DynamicDex de manipulación diestra dinámica. El modelo se ha entrenado como una única política multitarea sobre 9 tareas de manipulación con un brazo Franka FR3 (o dos, en configuración bimanual) equipado con una mano diestra Inspire RH56DFX, simuladas en MuJoCo. La tarea excluida del conjunto es `bowling-ball-return`.

El interés del checkpoint reside en que aborda manipulación diestra dinámica —lanzar, atrapar, redirigir objetos en movimiento— con una sola política que comparte representación entre nueve tareas heterogéneas, en lugar de entrenar un modelo por tarea. El entrenamiento se ha realizado con el framework openpi (JAX) sobre 2.700 demostraciones scriptadas (300 por tarea), lo que supone 929.443 fotogramas a 50 Hz y aproximadamente 3 épocas de entrenamiento.

No se han publicado tasas de éxito ni resultados de evaluación en el benchmark; el autor indica explícitamente que el modelo aún no ha sido evaluado. El checkpoint publicado corresponde al paso 87.500. Se distribuye como derivado de Gemma bajo los términos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5, basada en PaliGemma; ajuste fino completo desde `pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por lenguaje; horizonte de acción de 50 pasos = 1 s a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento por lenguaje natural, idioma no especificado) |
| Licencia | Gemma Terms of Use (derivado de Gemma; uso sujeto a la Sección 3.2 y a la Política de Usos Prohibidos de Gemma) |
| Formato de pesos | no disponible (repo de 12,4 GB; librería openpi) |

## Arquitectura y entrenamiento

El modelo es una política pi0.5, una arquitectura VLA que combina un backbone vision-language derivado de PaliGemma con una cabeza de acciones. La observación incluye el estado articular (`observation.state`, 26 posiciones) y tres cámaras RGB a resolución 180x320 (`cam_ego`, `cam_wrist_left`, `cam_wrist_right`; `cam_third` no se utiliza). La acción es un vector de 26 objetivos absolutos de posición articular con un horizonte de 50 pasos (1 segundo a 50 Hz), rellenado hasta 32 dimensiones. El diseño articular es bimanual en todas las tareas: `[0:7]` FR3 izquierdo, `[7:14]` FR3 derecho, `[14:20]` mano Inspire izquierda y `[20:26]` mano Inspire derecha; en tareas de un solo brazo el izquierdo permanece quieto y su imagen de muñeca se enmascara.

El entrenamiento se realizó con openpi (JAX) en el commit `215abfb` más un parche propio, con ajuste fino completo desde el checkpoint `pi05_base`. Se usaron 2.700 demostraciones scriptadas (300 por tarea) que suman 929.443 fotogramas; con batch 32 y 87.500 pasos se procesaron 2.800.000 muestras, unas 3,0 épocas. El estado se introduce como tokens discretos (opción por defecto de pi0.5) y el modelo está condicionado por lenguaje. Las articulaciones del brazo (dims 0-13) se entrenan como deltas respecto al estado actual y las de la mano (dims 14-25) como posiciones absolutas, mediante `DeltaActions` de openpi. Se aplica normalización por cuantiles de openpi (estadísticas en `assets/`). El optimizador fue AdamW con schedule coseno, calentamiento de 1.000 pasos, learning rate máximo 2,5e-5 decayendo a 2,5e-6 en 87,5k pasos y EMA 0,999. El entrenamiento se ejecutó en una única GPU H200.

## Capacidades

- Manipulación robótica diestra multitarea: una sola política cubre 9 tareas (AMR tote pick, basketball bounce pass, conveyor pick, cricket catch, hockey redirect, hoist jig, lazy susan pick, sweep ball, tongs sausage).
- Control bimanual coordinado: dos brazos FR3 más dos manos Inspire RH56DFX con 26 grados de libertad en total.
- Manipulación dinámica: tareas de atrapar, redirigir y pasar objetos en movimiento, no solo pick-and-place estático.
- Condicionamiento por lenguaje: la política acepta instrucciones en lenguaje natural para seleccionar la tarea.
- Fusión multimodal visión-lenguaje-acción: tres vistas RGB más estado propioceptivo.
- Predicción de secuencias de acción con horizonte de 50 pasos (1 s), lo que permite ejecución en bucle cerrado a 50 Hz.
- No soporta tool calling, function calling, agentes de software ni generación de texto libre: es exclusivamente una política de control robótico.

## Casos de uso

- Investigación en manipulación diestra dinámica: sirve como línea base multitarea reproducible para comparar políticas VLA en el benchmark DynamicDex, con datos y parche de openpi publicados.
- Atrapado y lanzamiento de objetos en simulación: las tareas `cricket-catch` y `basketball-bounce-pass` permiten estudiar control reactivo a alta frecuencia (50 Hz) con horizonte de acción de 1 s.
- Redirección de objetos en movimiento: `hockey-redirect` es útil para evaluar políticas que deben anticipar trayectorias y aplicar impulsos precisos con la mano diestra.
- Pick-and-place sobre infraestructura móvil o industrial: `amr-tote-pick`, `conveyor-pick` y `lazy-susan-pick` modelan escenarios de logística y fabricación con objetos en movimiento o sobre superficies giratorias.
- Manipulación con herramientas: `tongs-sausage` y `sweep-ball` permiten estudiar el uso de utensilios con una mano antropomórfica de múltiples dedos.
- Tareas de ensamblaje con utillaje: `hoist-jig` reproduce operaciones de elevación y posicionamiento sobre plantillas, relevante para fabricación.
- Transferencia sim-to-real como línea de trabajo: al estar entrenado en MuJoCo con el mismo robot y mano que existen físicamente (FR3 + Inspire RH56DFX), es un punto de partida para experimentos de despliegue real, aunque no se han publicado resultados de transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo aún no ha sido evaluado y no reporta tasas de éxito en el benchmark DynamicDex.

## Requisitos de hardware

- Entrenamiento: 1 GPU H200 según la model card (batch 32, 87.500 pasos).
- VRAM para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior aproximada del peso de los checkpoints, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio y el uso de JAX/openpi, se requiere una GPU con memoria suficiente para cargar el checkpoint completo; no se confirma que quepa en GPU de consumo.
- Despliegue: el flujo documentado es openpi (JAX) con el parche `openpi/openpi_dynamicdex.patch` y el módulo `openpi/dynamicdex_policy.py` añadido a `src/openpi/policies/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos sobre el benchmark DynamicDex ni comparaciones con políticas VLA alternativas (por ejemplo, otras variantes de pi0.5 o políticas específicas por tarea).

## Limitaciones y advertencias

- Modelo no evaluado: no hay tasas de éxito publicadas; no debe asumirse un rendimiento concreto en ninguna de las 9 tareas.
- Entrenado únicamente en simulación (MuJoCo): no se ha validado la transferencia a hardware real, pese a que el robot y la mano existen físicamente.
- Excluye la tarea `bowling-ball-return`, por lo que no cubre las 10 tareas del benchmark DynamicDex.
- Dependencia estricta de la configuración: requiere openpi en el commit `215abfb` más un parche concreto; cambios de versión pueden romper la carga del checkpoint.
- Resolución de imagen baja (180x320) y tres cámaras fijas; el rendimiento puede degradarse con otras cámaras, calibraciones o resoluciones.
- Condicionamiento por lenguaje sin idiomas declarados; no se garantiza el comportamiento con instrucciones fuera del conjunto de entrenamiento.
- Licencia Gemma: uso comercial sujeto a los Términos de Uso de Gemma y a la Política de Usos Prohibidos; es un derivado de Gemma y debe cumplirse la Sección 3.2, incluida la atribución y las restricciones de uso.
- Riesgo de sobreajuste a las demostraciones scriptadas: 300 episodios por tarea y ~3 épocas pueden limitar la generalización a variaciones de objetos, iluminación o dinámica no vistas.
- Sin información sobre sesgos, robustez ante fallos o comportamiento seguro en entornos físicos; en despliegue real deben añadirse capas de seguridad externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eainx/dynamicdex9-pi05
- Dataset AMR tote pick: https://huggingface.co/datasets/eainx/dynamicdex-amr-tote-pick
- Dataset basketball bounce pass: https://huggingface.co/datasets/eainx/dynamicdex-basketball-bounce-pass
- Dataset conveyor pick: https://huggingface.co/datasets/eainx/dynamicdex-conveyor-pick
- Dataset cricket catch: https://huggingface.co/datasets/eainx/dynamicdex-cricket-catch
- Dataset hockey redirect: https://huggingface.co/datasets/eainx/dynamicdex-hockey-redirect
- Dataset hoist jig: https://huggingface.co/datasets/eainx/dynamicdex-hoist-jig
- Dataset lazy susan pick: https://huggingface.co/datasets/eainx/dynamicdex-lazy-susan-pick
- Dataset sweep ball: https://huggingface.co/datasets/eainx/dynamicdex-sweep-ball
- Dataset tongs sausage: https://huggingface.co/datasets/eainx/dynamicdex-tongs-sausage
- Framework openpi: https://github.com/Physical-Intelligence/openpi
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
