# cagataydev/microduck-044-shell-game

## Resumen

microduck-044-shell-game es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para el robot bípedo MicroDuck, desarrollada por el usuario cagataydev dentro de una colección de 100 políticas experimentales. La política resuelve una tarea concreta de simulación: el robot debe seguir una pelota que se intercambia entre tres vasos durante cinco cambios y, antes de que se revele la posición final, señalar el vaso correcto con un gesto de cabeza (un "nod").

El modelo no es un modelo de lenguaje ni un modelo generativo de propósito general: es un actor pequeño exportado en formato ONNX que se ejecuta junto a un host que le proporciona la secuencia de comandos (slot inicial y cinco intercambios) y la física de la simulación. Se entrena sobre una red congelada denominada VelStand que aporta los objetivos articulares originales, y la política aprende correcciones motoras acotadas sobre esos objetivos.

Su relevancia es la de un caso de estudio reproducible de RL aplicado a control motor fino: demuestra cómo una política pequeña puede combinar seguimiento de trayectoria, razonamiento sobre estados discretos (qué vaso ocupa la pelota) y compromiso motor (señalar y asentir) en un entorno simulado con evaluación CAD a 5 ms. Es un artefacto experimental, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control motor (actor ONNX) entrenada con PPO sobre una red congelada VelStand; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible (la model card describe "una red pequeña de correcciones motoras acotadas", sin cifra) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; la tarea dura 12 segundos con comandos a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | en (etiqueta de idioma de la model card; no es una capacidad lingüística del modelo) |
| Licencia | no disponible |
| Formato de pesos | ONNX (actor exportado; requiere el host acompañante para ejecutar la rutina) |

## Arquitectura y entrenamiento

La política es un actor pequeño que se superpone a una red congelada llamada VelStand, encargada de generar los objetivos articulares originales del robot. El job de entrenamiento aprende únicamente correcciones motoras acotadas sobre esos objetivos, de modo que la política no reescribe la locomoción base sino que la modula. El entrenamiento se realiza con PPO (Proximal Policy Optimization) y las recompensas premian el seguimiento de los ángulos de cabeza, el cabeceo (pitching) y el mantenimiento de la pose; se añadió un "nod" más profundo a ambos actores para que el vaso central también exija una elección activa.

El host recibe el slot inicial y cinco intercambios, y sigue el slot ocupado; el evaluador reconstruye de forma independiente las tres identidades de los vasos. La fuente de comandos aporta el timing y la intención, y no hay muestras de Bluetooth ni imágenes de cámara ni vasos físicos que entren al controlador: todo es simulación. El generador de comandos corre a 50 Hz y el evaluador CAD completo comprueba límites articulares y contacto con el suelo cada 5 ms.

## Capacidades

- Seguimiento de una pelota a través de cinco intercambios entre tres vasos en simulación.
- Razonamiento sobre estado discreto: mantener la identidad del vaso ocupado tras cada intercambio.
- Control motor fino: seguimiento de ángulos de cabeza y cuello con error mediano de 4,78° en 96 ensayos nuevos.
- Compromiso motor: señalar el vaso correcto dentro de 13° y asentir al menos 0,245 radianes antes del reveal a los 10,50 s.
- Mantenimiento de postura: sin contacto no-pie con el suelo, sin inclinación superior a 20° y sin violación de límites articulares en los ensayos válidos.
- Ejecución determinista bajo una secuencia de comandos y condiciones físicas dadas (voltaje 6,50–8,19 V, dos lados de inicio, tres multiplicadores de fricción y distintos retardos de actuador).
- No soporta tool calling, agentes, razonamiento multi-paso genérico ni capacidades multilingües: es un controlador específico de tarea.

## Casos de uso

- Investigación en RL para control motor: reproducir el entrenamiento PPO sobre VelStand y estudiar cómo las correcciones acotadas mejoran el seguimiento de cabeza (reducción mediana de -0,13° por ensayo en 96/96 casos emparejados).
- Evaluación de robustez de políticas: usar el conjunto de 32 casos con retardo fijo de 35 ms y fricción 0,71/1,29 para medir si una política mantiene 32/32 aprobados bajo condiciones adversas.
- Benchmark de simulación a robot: el pipeline ONNX + host + evaluador CAD a 5 ms sirve como banco de pruebas para validar políticas antes de transferirlas a hardware.
- Estudio de compromiso motor (motor commitment): analizar cómo una política decide y ejecuta una señal antes de que se revele la información, útil en tareas de manipulación con incertidumbre.
- Docencia y divulgación de RL: el caso "shell game" es un ejemplo acotado y visual de seguimiento de estado, timing y control, con vídeos y métricas publicadas.
- Generación de datos sintéticos de movimiento: los replays y las trazas de movimiento (motion.png) pueden alimentar análisis de trayectorias o entrenamiento de evaluadores de pose.
- Comparación de actores base frente a entrenados: el par de vídeos con los mismos comandos y física permite estudiar diferencias de comportamiento sin confundir variables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Ensayos completos (96 casos nuevos) | 96/96 |
| Error de elección (mediana) | 4,78° |
| Inclinación máxima | 2,3° |
| Margen articular mínimo | 16,77° |
| Ensayos con retardo 35 ms y fricción 0,71/1,29 | 32/32 (trained) y 32/32 (base) |
| Banderas de alta inclinación o contacto no-pie (trained) | 0 |

Comparativa base frente a entrenado en los mismos 96 casos:

| Actor | Completos | Chequeos individuales | Error de cabeza | Alta inclinación o contacto no-pie |
|---|---:|---:|---:|---:|
| Base walker | 96/96 | 864/864 | 5,09° | 0 |
| Entrenado (PPO) | 96/96 | 864/864 | 4,96° | 0 |

Chequeos individuales:

| Chequeo | Base | PPO |
|---|---:|---:|
| Intercambios seguidos | 480/480 | 480/480 |
| Dirección final correcta | 96/96 | 96/96 |
| Nods | 96/96 | 96/96 |

El autor indica explícitamente que, con una sola semilla, no se puede establecer una ventaja repetible: en los mismos 96 casos el entrenamiento ganó 0 aprobados y perdió 0. El PPO redujo el error de cabeza en 96/96 casos emparejados, con un cambio mediano de -0,13° por ensayo.

## Requisitos de hardware

- VRAM estimada: no disponible; el actor es una red pequeña en ONNX y el cuello de botella es la simulación física, no la inferencia.
- GPU recomendadas: no disponible; no se documentan requisitos de GPU para el actor ni para el simulador.
- Cabe en GPU de consumo: no disponible; por el tamaño descrito ("red pequeña") es plausible, pero no hay datos publicados.
- Opciones de despliegue: ejecución del actor ONNX junto al host acompañante (play_host.py) y el manifest.json; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: comandos a 50 Hz y evaluación CAD cada 5 ms; no se publican cifras de latencia de inferencia del actor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-044-shell-game | Política RL para robot MicroDuck | no disponible | no aplica | 96/96 ensayos, error de cabeza 4,96° | no disponible | Hugging Face (28 descargas) |
| microduck-043-simon-says | Política RL de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| microduck-045-hot-and-cold | Política RL de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de las políticas vecinas en la información proporcionada; la comparación relevante es interna (base walker frente a PPO entrenado), recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Es un artefacto experimental y de simulación únicamente: no hay validación en hardware físico ni muestras de Bluetooth.
- El actor ONNX no funciona de forma aislada: necesita el host acompañante y la secuencia de comandos; una entrada constante de dashboard no reproduce la rutina completa.
- Una sola semilla de entrenamiento no permite afirmar una ventaja repetible del PPO frente al actor base (0 aprobados ganados, 0 perdidos en 96 casos).
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El alcance es una tarea concreta de 12 segundos; no generaliza a otras tareas de control, manipulación o percepción.
- No hay percepción visual: el controlador no recibe imágenes de cámara ni ve vasos físicos; el estado se reconstruye desde los comandos.
- Los umbrales de aprobado son específicos del evaluador (0,205 rad de seguimiento, 0,26 rad de pitch, 13° de apuntado, 0,245 rad de nod, 40 mm de deriva planar en rutinas estacionarias) y no son comparables con métricas estándar de otros dominios.
- El idioma declarado (en) es una etiqueta de la model card, no una capacidad lingüística del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-044-shell-game
- Colección completa de 100 políticas: https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (043 Simon Says): https://huggingface.co/cagataydev/microduck-043-simon-says
- Política siguiente (045 Hot and Cold): https://huggingface.co/cagataydev/microduck-045-hot-and-cold
- Vídeo principal: https://huggingface.co/cagataydev/microduck-044-shell-game/resolve/main/shell.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-044-shell-game/resolve/main/media/chapters.mp4
- Replay emparejado base/entrenado: https://huggingface.co/cagataydev/microduck-044-shell-game/resolve/main/paired.mp4
- Host de reproducción: https://huggingface.co/cagataydev/microduck-044-shell-game/blob/main/play_host.py
- Manifest de entradas: https://huggingface.co/cagataydev/microduck-044-shell-game/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-044-shell-game/blob/main/shell.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-044-shell-game/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-044-shell-game/blob/main/evidence/fresh-shell-159.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-044-shell-game/blob/main/evidence/stress-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-044-shell-game/blob/main/evidence/stress-shell-159.json
