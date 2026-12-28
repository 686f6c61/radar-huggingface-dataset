# kakusanjain/versal-9b-cafe-transfer

## Resumen

Versal-9B café transfer es un adaptador LoRA publicado por el usuario kakusanjain sobre el modelo base LatentVerseTech/versal9b, orientado a robótica y evaluación en simulación (MuJoCo, LIBERO). El repositorio no contiene pesos completos: según la model card, incluye únicamente el adaptador LoRA y los scripts del experimento, con un tamaño de repositorio de 0,0 GB. Su pipeline declarado en Hugging Face es "robotics" y las etiquetas incluyen robotics, mujoco, simulation y evaluation.

El propósito declarado es evaluar si un planificador externo (GPT-6.3 Astra) mejora la ejecución de tareas robóticas de manipulación (mover una tapa, un cajón, una botella de vino, una botella tapada y una taza) cuando se combina con Versal-9B o con π0.5-LIBERO. Los resultados publicados en la model card muestran 0/3 éxitos para Versal-9B, tanto en modo autónomo como con Astra, frente a 3/3 de π0.5-LIBERO en las tareas de cajón y botella de vino, y 3/3 de una rutina local programada en las tareas de café.

Es relevante ahora porque documenta de forma reproducible (73 registros en benchmarks.csv, vídeos comparativos y código) un resultado negativo: la adición del planificador Astra no cambió los resultados de finalización en 18 arranques emparejados, aunque sí alteró las trayectorias (por ejemplo, 24, 17 y 33 comandos adicionales en la tarea de la botella de vino). Para desarrolladores e investigadores, sirve como referencia metodológica sobre evaluación de políticas robóticas y sobre cómo separar el efecto de un planificador del de la política base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre el modelo base LatentVerseTech/versal9b; la arquitectura del base no se detalla en la información proporcionada) |
| Parametros totales | no disponible (el repositorio solo contiene el adaptador LoRA; 0,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en Hugging Face; la model card remite a la licencia upstream de Versal y a CC BY-NC 4.0 |
| Formato de pesos | no disponible (el repositorio contiene el adaptador LoRA y scripts, no los pesos base) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Versal-9B ni su proceso de entrenamiento. Lo que sí se documenta es que este repositorio es un adaptador LoRA que modifica las capas de acción ("action layers") de Versal-9B, según la sección de reutilización y atribución de la model card. El adaptador se ha entrenado para tareas concretas de manipulación en simulación: las filas "Versal-9B · café", "Versal-9B · bowl v1" y "Versal-9B · bowl v2" de la tabla de resultados indican adaptadores afinados distintos para cada conjunto de tareas.

El protocolo de evaluación descrito incluye 42 ensayos en vivo nuevos (24 en LIBERO Goal y 18 en café), 36 de ellos organizados en 18 pares solo-versus-Astra, más 6 ejecuciones de la rutina local, 6 repeticiones (replay) de comandos publicados de Inkling C1, 15 ensayos previos de la tarea del cuenco y 4 ensayos piloto de café con un arranque centrado por objeto. En total, 23 pares en vivo emparejados produjeron 6 éxitos compartidos y 17 fallos compartidos; la model card advierte que los pares reutilizan algunas escenas y no son 23 tareas independientes. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Control robótico de manipulación en simulación MuJoCo, evaluado en tareas de LIBERO Spatial (cuenco), LIBERO Goal (cajón, botella de vino) y tareas personalizadas de café (botella tapada, taza).
- Ejecución de políticas de acción en bucle cerrado con observaciones de cámara; en el protocolo descrito, los modelos reciben imágenes y emiten comandos de brazo y pinza.
- Operación en modo autónomo ("Solo") y en modo asistido por un planificador externo ("Astra"), que aporta instrucciones en vivo y guiado de la pinza.
- Integración con un planificador de lenguaje externo (GPT-6.3 Astra) mediante instrucciones en vivo; la model card no detalla el mecanismo de integración.
- Reproducción de secuencias de acción publicadas (replay de Inkling C1) para validar el entorno de evaluación.
- No se documentan capacidades de generación de texto general, visión, audio, tool calling, razonamiento multi-paso ni multilingüismo para este adaptador.

## Casos de uso

- Evaluación reproducible de políticas robóticas: el repositorio incluye benchmarks.csv con 73 registros y vídeos comparativos que permiten reproducir los resultados de Versal-9B frente a π0.5-LIBERO, Inkling C1 y una rutina local en tareas LIBERO y de café.
- Estudio del efecto de un planificador externo: los 18 pares emparejados solo-versus-Astra permiten medir si un planificador de lenguaje cambia la tasa de éxito o solo las trayectorias (en la botella de vino añadió 24, 17 y 33 comandos sin cambiar el resultado).
- Línea base negativa para nuevas políticas: los 0/3 de Versal-9B en las cinco tareas (cuenco, cajón, botella de vino, botella tapada y taza) sirven como referencia inferior contra la que comparar adaptadores o modelos nuevos.
- Investigación en adaptación LoRA para robótica: el adaptador modifica las capas de acción de Versal-9B y se acompaña de scripts, lo que permite estudiar cómo el ajuste fino de bajo rango afecta al control de manipulación.
- Validación de entornos de simulación: la reproducción de los comandos de Inkling C1 (3/3 en cuenco, cajón y botella de vino, con recuentos de pasos idénticos a los registrados) valida el pipeline LIBERO/robosuite/MuJoCo antes de probar políticas nuevas.
- Referencia metodológica para experimentos de planificación + control: la rutina local de café (regresión lineal sobre la posición inicial del píxel, 12 demostraciones por objeto, 6/6 arranques nuevos resueltos) muestra cómo separar la capacidad del brazo de la comprensión semántica del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (número de intentos exitosos sobre tres posiciones de inicio por celda; "—" indica combinación no ejecutada):

| Controlador | Modo | Cuenco | Cajón | Botella de vino | Botella tapada | Taza |
|---|---|---|---|---|---|---|
| Versal-9B | Solo | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| Versal-9B | Astra | — | 0/3 | 0/3 | — | — |
| π0.5-LIBERO | Solo | — | 3/3 | 3/3 | — | — |
| π0.5-LIBERO | Astra | — | 3/3 | 3/3 | — | — |
| Versal-9B · café | Solo | — | — | — | 0/3 | 0/3 |
| Versal-9B · café | Astra | — | — | — | 0/3 | — |
| Versal-9B · bowl v1 | Solo | 0/3 | — | — | — | — |
| Versal-9B · bowl v2 | Solo | 0/3 | — | — | — | — |
| Versal-9B · bowl v2 | Astra | 0/3 | — | — | — | — |
| Inkling C1 | Replay | 3/3 | 3/3 | 3/3 | — | — |
| Rutina de café | Rutina | — | — | — | 3/3 | 3/3 |
| π1 | No probado | — | — | — | — | — |
| Versal-16B | No probado | — | — | — | — | — |
| GPT-6.3 Astra solo | No probado | — | — | — | — | — |

Datos adicionales del protocolo: 23 pares en vivo emparejados con 6 éxitos compartidos y 17 fallos compartidos; en la tarea de la botella de vino, π0.5 con Astra necesitó 24, 17 y 33 comandos adicionales respecto a solo, sin cambio en la finalización. En el piloto de café con un arranque centrado por objeto, Versal-9B con y sin Astra obtuvieron 0/2. Solo se probaron seis de los 500 arranques de LIBERO Goal por configuración en vivo. Nota de la model card: π0.5-LIBERO ya había entrenado en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene pesos (0,0 GB) y la model card no publica requisitos de memoria; el adaptador LoRA modifica las capas de acción de Versal-9B, por lo que la inferencia requiere cargar los pesos base, cuyo tamaño y arquitectura no se detallan.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; no se puede estimar sin datos del modelo base.
- Opciones de despliegue: no se mencionan frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI). El experimento se ejecuta en simulación con LIBERO, robosuite y MuJoCo, y el repositorio incluye scripts y archivos de entrenamiento (skill.py, skill-check/fit.json, skill-check/test.json). Para π0.5 se cita OpenPI.
- Latencia y throughput: no disponibles. La model card informa de recuentos de comandos (por ejemplo, 24, 17 y 33 comandos adicionales con Astra en la botella de vino; 8 comandos por actualización en la versión stock y bowl v1, y 4 en bowl v2), pero no de tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas evaluadas | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Versal-9B café transfer (este adaptador) | Adaptación LoRA sobre Versal-9B | Cuenco, cajón, botella de vino, botella tapada, taza | 0/3 en todas las celdas probadas, con y sin Astra | No disponible en HF; remite a licencia upstream y CC BY-NC 4.0 | Repositorio HF solo con adaptador y scripts |
| Versal-9B (stock) | Modelo base | Mismas tareas | 0/3 en todas | Upstream de LatentVerseTech (no detallada) | Pesos en LatentVerseTech/versal9b |
| π0.5-LIBERO | Política robótica (OpenPI) | Cajón, botella de vino | 3/3 en ambas, con y sin Astra | No disponible en la información | Repositorio Physical-Intelligence/openpi |
| Inkling C1 | Política robótica (replay) | Cuenco, cajón, botella de vino | 3/3 en las tres (replay, sin decisiones nuevas) | No disponible en la información | Datasets kratikl/Inkling-MuJoCo |
| Rutina de café local | Control programado | Botella tapada, taza | 3/3 en ambas; 6/6 en arranques nuevos | No disponible (código en skill.py) | Incluida en el repositorio |

Advertencias de comparabilidad: π0.5-LIBERO ya había entrenado en LIBERO; los replays de Inkling C1 no implican decisiones en vivo; las filas de café y cuenco usan adaptadores afinados distintos; π1, Versal-16B y GPT-6.3 Astra en solitario no se probaron.

## Limitaciones y advertencias

- Resultado principal negativo: Versal-9B y este adaptador obtuvieron 0/3 en todas las tareas probadas, tanto en modo autónomo como con el planificador Astra.
- El repositorio no contiene la política base: solo el adaptador LoRA y los scripts; es necesario descargar y aceptar los términos de LatentVerseTech/versal9b por separado.
- Licencia: no disponible en la ficha de Hugging Face; la model card indica que el adaptador se rige por los términos CC BY-NC 4.0 y que los pesos base quedan sujetos a la licencia upstream, lo que en la práctica restringe el uso comercial salvo comprobación de la licencia de Versal.
- Alcance de la evaluación muy limitado: solo 6 de los 500 arranques de LIBERO Goal por configuración en vivo, y los 23 pares emparejados reutilizan escenas, por lo que no son 23 tareas independientes.
- Comparaciones no equivalentes: π0.5-LIBERO entrenó previamente en LIBERO; los replays de Inkling C1 no incluyen decisiones nuevas; las rutinas de café usan reglas programadas sin comprensión semántica.
- La rutina local de café no tiene recuperación de deslizamientos, estimación de peso ni nueva observación del objeto; si el objeto se mueve tras la primera imagen, falla.
- Sesgos, riesgo de alucinación y multilingüismo: no evaluados ni documentados para este adaptador.
- Proyecto educativo e independiente según la model card; sin código de producción, pruebas de robustez ni métricas de latencia publicadas.

## Enlaces

- https://huggingface.co/kakusanjain/versal-9b-cafe-transfer
- https://huggingface.co/LatentVerseTech/versal9b/tree/ddce17e3543c4ed3877619afc312e7bdc8b34474
- https://github.com/LatentVerseTech/Versal/blob/44f5aa877339f0c2ee2d52819af3cdaae50f8e04/LICENSE
- https://creativecommons.org/licenses/by-nc/4.0/
- https://github.com/kaku-san/physical-ai-field-guide
- https://github.com/kaku-san/physical-ai-field-guide/blob/main/lessons/bowl-lab.md
- https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- https://github.com/Lifelong-Robot-Learning/LIBERO
- https://github.com/ARISE-Initiative/robosuite
- https://github.com/google-deepmind/mujoco
- https://huggingface.co/datasets/kratikl/Inkling-MuJoCo
- https://huggingface.co/datasets/kratikl/Inkling-MuJoCo/tree/26348aa682bbb4405d0c9ea7b0a214d162774ceb/evaluation/official
- Recursos locales citados en la model card: libero-results/five-way.mp4, series/comparison.mp4, benchmarks.csv, skill.py, skill-check/fit.json, skill-check/test.json
