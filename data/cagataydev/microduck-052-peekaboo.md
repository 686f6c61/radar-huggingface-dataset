# cagataydev/microduck-052-peekaboo

## Resumen

Microduck 052 Peekaboo es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot tipo pato de juguete, desarrollada por el usuario cagataydev dentro de la colección experimental "microduck" de 100 políticas. El modelo resuelve una tarea concreta de simulación: localizar una cara conocida después de que desaparezca tras una pantalla, ignorando un señuelo, y volver a la posición de reposo. Se distribuye como un actor ONNX que requiere un host de simulación acompañante para reproducir la rutina.

La relevancia de esta ficha es limitada y experimental: se trata de una política de control de bajo nivel (correcciones motoras acotadas sobre una red base congelada llamada VelStand), no de un modelo de lenguaje. El repositorio ocupa 0,0 GB y acumula 27 descargas y 0 likes en el momento de la consulta. La tarea se ejecuta en simulación (MjLab) y no se ha validado en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red base congelada (VelStand); actor exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de observaciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (solo ONNX) |
| Idiomas soportados | en (etiqueta de la model card; no aplica a la tarea) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se entrena con PPO sobre una red base congelada (VelStand) que proporciona los objetivos articulares originales; el trabajo de entrenamiento añade una red pequeña de correcciones motoras acotadas. El host filtra identificadores sintéticos de pista y orientaciones en tres revelaciones, y en algunas segundas revelaciones solo está presente el señuelo. La recompensa de PPO favorece mover el punto de la cámara hacia el lado seleccionado, así como el giro y la inclinación de la cabeza. Las identidades de pista se proporcionan directamente: el reconocimiento facial y el manejo de oclusiones reales no se han probado.

El generador de comandos funciona a 50 Hz y el evaluador CAD comprueba límites articulares y contacto con el suelo cada 5 ms. Las pruebas nuevas abarcan voltajes de 6,50–8,19 V, dos lados de inicio, tres multiplicadores de fricción y distintos retardos de actuador. Un ensayo falla si hay contacto no podal con el suelo, inclinación pico superior a 20° o violación de límite articular; en rutinas estacionarias se exige además un desplazamiento planar no superior a 40 mm respecto a la posición asentada.

## Capacidades

- Control robótico de bajo nivel en simulación: correcciones motoras sobre una red base congelada.
- Ejecución de una rutina de búsqueda visual con tres revelaciones y ventanas de oclusión o señuelo.
- Seguimiento de objetivos de cabeza y cuello: redujo el error de cabeza en 96 de 96 casos emparejados (mediana de cambio por ensayo de -0,38°).
- Mantenimiento de postura y límites articulares: margen articular mínimo de 10,81° en los ensayos nuevos.
- Sincronización temporal con un generador de comandos a 50 Hz y un host de simulación que aporta el timing y la intención.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como ejemplo reproducible de PPO aplicado a una tarea de seguimiento visual con oclusiones y señuelos, con evaluador CAD y métricas de paso documentadas.
- Validación de pipelines de simulación MjLab: permite comprobar el ciclo completo de exportación a ONNX, carga en host y reproducción determinista de una rutina de 10 segundos.
- Estudio de transferencia de políticas base congeladas: el diseño de una red de correcciones acotadas sobre VelStand es un patrón reutilizable para adaptar controladores existentes a nuevas tareas sin reentrenar la base.
- Pruebas de robustez a condiciones físicas: los ensayos con voltajes de 6,50–8,19 V, tres multiplicadores de fricción y retardos de actuador de hasta 35 ms sirven como banco de pruebas para evaluar sensibilidad a perturbaciones.
- Docencia y divulgación de robótica: los vídeos comparativos entre controlador base y entrenado, con las mismas señales y física, ilustran el efecto medible (o la ausencia de efecto) del entrenamiento.
- Referencia de evaluación con criterios explícitos: el protocolo de paso (giro de cabeza bajo 0,19 rad durante la oclusión, bloqueo de medio segundo iniciado en 0,72 s, desplazamiento de cámara de al menos 20 mm) es reutilizable como especificación de test para tareas de reidentificación visual.

## Benchmarks y rendimiento

| Metrica | Base walker | Entrenado (PPO) |
|---|---|---|
| Ensayos completos | 96/96 | 96/96 |
| Comprobaciones individuales | 672/672 | 672/672 |
| Error de cabeza (mediana, RMS) | 7,07° | 6,67° |
| Inclinación alta o contacto no podal | 0 | 0 |
| Oclusiones | 288/288 | 288/288 |
| Revelaciones solo con señuelo | 34/34 | 34/34 |
| Bloqueos de medio segundo | 254/254 | 254/254 |
| Ensayos de estrés (35 ms de retardo, fricción 0,71 y 1,29) | 32/32 | 32/32 |

En los ensayos nuevos, la reacquisición más lenta fue de 0,46 s, la inclinación máxima de 6,7° y el margen articular mínimo de 10,81°. En los ensayos de estrés el margen articular mínimo fue de 10,80° y no se registraron banderas de inclinación alta ni contacto con el suelo. El propio autor advierte de que, sobre los mismos 96 casos, el entrenamiento ganó 0 pasos y perdió 0, y que una sola semilla no permite establecer una ventaja repetible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el actor es una red pequeña exportada a ONNX, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del actor ONNX, aunque no se documenta hardware de referencia.
- Opciones de despliegue: ejecución del actor ONNX junto con el host de simulación proporcionado (play_host.py y manifest.json); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el bucle de comandos funciona a 50 Hz y el evaluador CAD comprueba cada 5 ms; no se publican cifras de latencia de inferencia del actor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-052-peekaboo | Política RL (ONNX) | no disponible | no aplica | 96/96 ensayos completos | no disponible | Hugging Face |
| microduck-051-paparazzi | Política RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| microduck-053-high-five | Política RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos vecinos de la colección en la información proporcionada, por lo que la comparación se limita a la disponibilidad y a la pertenencia a la misma serie experimental.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no hay validación en hardware físico ni muestras de Bluetooth.
- El actor ONNX necesita el host acompañante para reproducir la rutina; una entrada constante de panel no reproduce la secuencia completa.
- Las identidades de pista se proporcionan de forma sintética: el reconocimiento facial y el manejo de oclusiones reales no se han probado.
- Una sola semilla de entrenamiento no permite afirmar una ventaja repetible frente al controlador base (0 pasos ganados y 0 perdidos en 96 casos).
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sesgos conocidos y riesgo de alucinación: no aplican en el sentido habitual de un modelo de lenguaje, pero la política puede fallar en condiciones fuera del rango de entrenamiento (voltaje, fricción y retardos distintos de los probados).
- Los criterios de paso son específicos de esta tarea y no garantizan generalización a otras rutinas de la colección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-052-peekaboo
- Colección completa (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Modelo anterior (051 Paparazzi): https://huggingface.co/cagataydev/microduck-051-paparazzi
- Modelo siguiente (053 High Five): https://huggingface.co/cagataydev/microduck-053-high-five
- Vídeo de la rutina: https://huggingface.co/cagataydev/microduck-052-peekaboo/resolve/main/peek.mp4
- Vídeo comparativo base frente a entrenado: https://huggingface.co/cagataydev/microduck-052-peekaboo/resolve/main/paired.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-052-peekaboo/resolve/main/media/chapters.mp4
- Host de simulación: https://huggingface.co/cagataydev/microduck-052-peekaboo/blob/main/play_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-052-peekaboo/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-052-peekaboo/blob/main/peek.json
