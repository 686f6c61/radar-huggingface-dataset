# cagataydev/microduck-007-copycat

## Resumen

Microduck 007 Copycat es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) que reproduce gestos de cabeza (mirada, asentimiento e inclinación) en un robot tipo pato simulado. Lo desarrolla el usuario cagataydev dentro de la colección Microduck, una serie de 100 políticas experimentales de robótica simulada construidas sobre el entorno de simulación mjlab. El modelo no es un modelo de lenguaje: es un actor ONNX de pequeñas dimensiones que genera correcciones motoras acotadas sobre una red base congelada denominada VelStand.

El problema que resuelve es el seguimiento de secuencias de gestos comandadas por un host externo, manteniendo la postura (yaw, roll y pitch) y resistiendo derivas bajo condiciones físicas variables. Su relevancia es acotada: se trata de una pieza experimental y educativa dentro de un proyecto de simulación, no de un componente listo para producción. La ficha se redacta con la información disponible en la model card y los metadatos de Hugging Face; muchos datos propios de un modelo de lenguaje (parámetros, contexto, cuantización) no aplican o no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red base congelada (VelStand), entrenada con PPO en mjlab; actor exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; control a 50 Hz por secuencia de comandos) |
| Tipos de cuantizacion | no disponible (exportación en ONNX) |
| Idiomas soportados | en (etiqueta de idioma del repo; no aplica a un controlador robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (actor), con host Python acompañante (`stage_host.py`) y manifiesto `manifest.json` |

## Arquitectura y entrenamiento

El controlador es un actor ONNX que recibe tres identificadores de gesto con lateralidad (handedness) desde un host y programa objetivos reflejados. Sobre esa señal, la red aprende correcciones motoras acotadas que se suman a los objetivos articulares originales producidos por una red VelStand congelada. El entrenamiento se realizó con PPO en mjlab: 1.024 mundos paralelos, 128 actualizaciones de PPO, rollout de 32 y semilla 302298. Antes del entrenamiento definitivo se ejecutó una corrida de arranque de 64 mundos para validar la tarea y la exportación ONNX, y cuatro checkpoints compitieron sobre doce casos de desarrollo antes de seleccionar el actor final.

La innovación técnica es limitada y de carácter experimental: el sistema no incluye reconocimiento de imagen ni muestras de Bluetooth; la fuente de comandos aporta el tiempo y la intención, y el ONNX exportado requiere el host acompañante para reproducir la rutina. El evaluador CAD completo comprueba límites articulares y contacto con el suelo cada 5 ms, con fallo si hay contacto no podal, inclinación pico superior a 20° o violación de límite articular; en rutinas estacionarias se exige además una deriva planar máxima de 40 mm.

## Capacidades

- Generación de movimientos de cabeza coordinados: mirada (yaw), asentimiento (pitch) e inclinación (roll), con objetivos reflejados según lateralidad.
- Seguimiento temporal de secuencias de gestos comandadas por un host a 50 Hz.
- Estabilización postural: control de yaw, roll y pitch con resistencia a deriva.
- Robustez a variaciones físicas: tensión de alimentación entre 6,50 y 8,19 V, dos lados de arranque, tres multiplicadores de fricción y retardos de actuador distintos.
- Ejecución en simulación exclusivamente ("Simulation only"); no hay despliegue en hardware real documentado.
- No incluye reconocimiento visual de gestos ni rechazo de señuelos visuales (explícitamente abierto según la model card).
- No es un modelo de lenguaje: no hay generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de control en simulación: el actor ONNX se carga junto al host `stage_host.py` para reproducir la rutina de 9 segundos y comparar el comportamiento frente a la red base congelada en las mismas condiciones de física y tiempos.
- Investigación en aprendizaje por refuerzo aplicado a robótica: sirve como caso de estudio reproducible de PPO en mjlab con 1.024 mundos, incluyendo la comparación entre checkpoints sobre casos de desarrollo.
- Pruebas de robustez de controladores: los conjuntos de 96 ensayos frescos y 32 ensayos de estrés (retardo motor fijo de 35 ms con fricción 0,71 y 1,29) permiten validar estabilidad postural bajo perturbaciones.
- Docencia y divulgación de robótica simulada: la secuencia de gestos con vídeos comparativos (base frente a entrenado) y trazas de movimiento medidas facilita explicar conceptos de seguimiento de trayectoria y márgenes articulares.
- Validación de pipelines de exportación ONNX: el flujo mjlab a ONNX con host acompañante y manifiesto de entradas puede reutilizarse como plantilla para exportar otros controladores de la colección Microduck.
- Benchmarking interno de la colección: al formar parte de una serie de 100 políticas, permite comparar métricas de éxito (96/96 ensayos completos, 576/576 comprobaciones individuales) frente a otras políticas del mismo proyecto.

## Benchmarks y rendimiento

| Metrica | Base walker | Entrenado (007 Copycat) |
|---|---|---|
| Ensayos completos (96 casos frescos) | 96/96 | 96/96 |
| Comprobaciones individuales | 576/576 | 576/576 |
| Error de cabeza (RMS, mediana) | 6,37° | 6,07° |
| Inclinación alta o contacto no podal | 0 | 0 |
| Ensayos de estrés (32 casos, retardo 35 ms, fricción 0,71/1,29) | 31/32 | 32/32 |
| Margen articular mínimo en estrés | no disponible | 12,05° |

Datos adicionales de la model card: giro de cabeza pico de 48,3° (mediana sobre ensayos frescos), inclinación máxima de 6,1° y margen articular mínimo de 12,30° en los 96 ensayos frescos. La propia model card advierte que, en los mismos 96 casos, el entrenamiento ganó 0 pruebas y perdió 0 frente a la base, y que una sola semilla no establece una ventaja repetible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor es una red pequeña exportada a ONNX, por lo que la inferencia es ligera y cabe en CPU.
- GPU recomendadas: no disponible; no se documentan requisitos de GPU para el actor. El entrenamiento (1.024 mundos en mjlab) requiere aceleración, pero no se especifica hardware.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño reducido del actor ONNX; no hay cifras publicadas.
- Opciones de despliegue: runtime ONNX junto con el host Python (`stage_host.py`) y el manifiesto `manifest.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un controlador robótico).
- Latencia y throughput: no disponible; el generador de comandos opera a 50 Hz y el evaluador CAD comprueba cada 5 ms, pero no se publican latencias de inferencia del actor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck 007 Copycat | Política RL robótica (ONNX) | no disponible | no aplica | 96/96 frescos, 32/32 estrés | no disponible | Hugging Face |
| Microduck 006 Duck Bowling | Política RL robótica (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Microduck 008 Duck Royale | Política RL robótica (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Base walker (VelStand congelada) | Red base de objetivos articulares | no disponible | no aplica | 96/96 frescos, 31/32 estrés | no disponible | Incluida en el repo |

No se dispone de datos publicados de modelos comparables fuera de la colección Microduck; la comparativa se limita a las políticas hermanas y a la red base.

## Limitaciones y advertencias

- Modelo experimental y de simulación exclusivamente: no hay evidencia de transferencia a hardware físico ni de robustez fuera de las condiciones simuladas.
- Sin reconocimiento visual: el sistema depende de comandos del host; el reconocimiento de gestos reales y el rechazo de señuelos visuales quedan abiertos según la model card.
- Evidencia estadística débil: la mejora frente a la base es marginal (error de cabeza 6,07° frente a 6,37°, 0 ganancias y 0 pérdidas en 96 casos) y procede de una única semilla, por lo que no se puede afirmar una ventaja repetible.
- Licencia no disponible: no se especifican términos de uso comercial ni de redistribución; debe consultarse al autor antes de cualquier uso fuera de investigación.
- Dependencia del host: el ONNX exportado no funciona de forma autónoma; requiere `stage_host.py`, `manifest.json` y la secuencia de comandos para reproducir la rutina.
- Sesgos conocidos: no disponibles; al no ser un modelo de lenguaje, no aplican sesgos de texto, pero tampoco hay análisis de sesgos de control.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es el fallo de seguimiento bajo condiciones no cubiertas por los ensayos (tensiones, fricciones o retardos fuera de los rangos probados).
- Idiomas: la etiqueta "en" del repositorio no tiene relevancia funcional para un controlador robótico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-007-copycat
- Colección Microduck (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (006 Duck Bowling): https://huggingface.co/cagataydev/microduck-006-duck-bowling
- Política siguiente (008 Duck Royale): https://huggingface.co/cagataydev/microduck-008-duck-royale
- Job de entrenamiento PPO: https://huggingface.co/jobs/cagataydev/6b2587af1ba84414f284011f
- Vídeo de la rutina: https://huggingface.co/cagataydev/microduck-007-copycat/resolve/main/copy.mp4
- Vídeo comparativo base frente a entrenado: https://huggingface.co/cagataydev/microduck-007-copycat/resolve/main/paired.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-007-copycat/resolve/main/media/chapters.mp4
- Host de simulación: https://huggingface.co/cagataydev/microduck-007-copycat/blob/main/stage_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-007-copycat/blob/main/manifest.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-007-copycat/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-007-copycat/blob/main/evidence/fresh-copy-127.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-007-copycat/blob/main/evidence/stress-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-007-copycat/blob/main/evidence/stress-copy-127.json
