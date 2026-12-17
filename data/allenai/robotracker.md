# allenai/RoboTracker

## Resumen

RoboTracker es un modelo de seguimiento denso de puntos (dense point tracking) desarrollado por Ai2 (Allen Institute for AI) en colaboración con la University of Washington y la University of North Carolina at Chapel Hill. Dado un vídeo y un conjunto de puntos de consulta en la imagen, predice la posición de cada punto en todos los fotogramas y su probabilidad de visibilidad. Su dominio objetivo es el vídeo de manipulación robótica, donde obtiene un rendimiento superior al de su modelo base, AllTracker.

El modelo se obtiene mediante ajuste fino de AllTracker sobre el conjunto de datos RoboTrack-15M, también publicado por Ai2, y se evalúa con el benchmark RoboTrack-Bench. Está pensado para investigadores y desarrolladores de visión por computador y robótica que necesitan trayectorias de puntos precisas en vídeo de manipulación, por ejemplo como entrada para políticas visuomotoras o para análisis de vídeo.

La relevancia actual radica en que el seguimiento de puntos en vídeo robótico es una pieza clave para el aprendizaje de políticas y la correspondencia visual, y RoboTracker ofrece un modelo abierto (licencia Apache 2.0) con código de entrenamiento y evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense point tracker basado en AllTracker (transformer de seguimiento de puntos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa vídeo a resolución 384x512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch) |

## Arquitectura y entrenamiento

RoboTracker es un modelo de seguimiento denso de puntos derivado de AllTracker (aharley/alltracker), ajustado fino sobre el conjunto de datos RoboTrack-15M. La arquitectura subyacente es un tracker de puntos basado en transformer que, a partir de un vídeo y de puntos de consulta (coordenadas x, y y fotograma de inicio), predice para cada fotograma la posición de cada punto y una probabilidad de visibilidad. El modelo opera a una resolución de 384x512 píxeles.

El entrenamiento se realizó mediante ajuste fino supervisado sobre RoboTrack-15M, un conjunto de datos de vídeo de manipulación robótica. Según la model card, los datos de entrenamiento simulados muestran un brazo robótico Franka manipulando objetos en escenas domésticas. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión). La innovación principal es la especialización en vídeo de manipulación robótica, con mejoras sobre AllTracker en RoboTrack-Bench y RGB-Stacking y resultados comparables en RoboTAP, Kinetics y DAVIS.

## Capacidades

- Seguimiento denso de puntos en vídeo: dada una secuencia de vídeo y puntos de consulta, predice la trayectoria de cada punto en todos los fotogramas.
- Predicción de visibilidad: devuelve una probabilidad de visibilidad por punto y fotograma, lo que permite filtrar puntos ocluidos o fuera de plano.
- Especialización en vídeo de manipulación robótica (brazos robóticos, pinzas y objetos manipulados).
- Funciona también en vídeo general (evaluado en Kinetics y DAVIS).
- Soporte de consultas con múltiples puntos y fotogramas de inicio distintos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.

## Casos de uso

- Aprendizaje de políticas visuomotoras: RoboTracker puede actuar como módulo de percepción que proporciona trayectorias de puntos de objetos y del efector final, sirviendo como entrada a políticas de control robótico.
- Servo visual (visual servoing): el seguimiento de puntos en tiempo real permite al robot alinear su efector con objetos objetivo mediante correspondencias visuales.
- Análisis de vídeo de manipulación: investigadores pueden extraer trayectorias de puntos para estudiar patrones de agarre, movimiento de objetos y coordinación mano-objeto en datasets de robótica.
- Etiquetado y aumento de datos: las trayectorias predichas pueden usarse para generar anotaciones automáticas de correspondencia en vídeos de manipulación, reduciendo el coste de etiquetado manual.
- Evaluación de modelos de robótica: RoboTracker y RoboTrack-Bench permiten comparar la calidad de representaciones visuales de distintos sistemas robóticos en tareas de seguimiento.
- Seguimiento en vídeo general: aunque especializado en robótica, puede aplicarse a vídeo de escenas generales para tareas de correspondencia y seguimiento de puntos.
- Ajuste fino adicional: el repositorio incluye código de entrenamiento para adaptar RoboTracker a nuevos dominios o datasets de vídeo.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan Average Jaccard (AJ, mayor es mejor), con el mismo protocolo y una sola semilla.

| Modelo | RoboTrack-Bench | RGB-Stacking | RoboTAP | Kinetics | DAVIS |
|---|---|---|---|---|---|
| AllTracker | 62.56 | 81.44 | 68.48 | 56.27 | 64.26 |
| RoboTracker | 63.40 | 83.20 | 68.41 | 56.64 | 64.63 |

Desglose de AJ por fuente de vídeo en RoboTrack-Bench:

| Modelo | DROID Franka (167 clips) | MolmoAct2 YAM (24 clips) | MolmoAct2 SO-100 (24 clips) | EgoVerse EVA (25 clips) | EgoVerse human (25 clips) | Ego-Exo4D human (42 clips) | All (307 clips) |
|---|---|---|---|---|---|---|---|
| RoboTracker | 63.16 | 69.75 | 61.20 | 67.39 | 62.37 | 60.26 | 63.40 |
| RoboTracker-Warp | 66.82 | 71.25 | 64.20 | 69.37 | 62.41 | 60.75 | 65.98 |

RoboTracker-Warp es una variante adicional publicada por Ai2 con licencia no comercial, que obtiene mejores resultados en RoboTrack-Bench (65.98 frente a 63.40 en el total).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0.1 GB, lo que sugiere un modelo relativamente ligero, pero no se especifica el consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el código oficial está en el repositorio allenai/robotrack (instalación con pip install git+https://github.com/allenai/robotrack.git) y usa PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | RoboTrack-Bench (AJ) | RGB-Stacking (AJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTracker | Dense point tracker especializado en robótica | 63.40 | 83.20 | Apache 2.0 | Hugging Face y GitHub |
| AllTracker | Dense point tracker base | 62.56 | 81.44 | no disponible en la información | Hugging Face (aharley/alltracker) |
| RoboTracker-Warp | Variante de RoboTracker | 65.98 | no disponible | No comercial | Hugging Face |

## Limitaciones y advertencias

- Oclusiones largas: los puntos que permanecen ocluidos durante mucho tiempo a menudo no se recuperan cuando reaparecen.
- Objetos pequeños: los puntos sobre objetos pequeños (por ejemplo, la punta de un cuchillo) pueden confundirse con el fondo y predecirse como estáticos.
- Escenas de entrenamiento: los datos simulados de entrenamiento muestran un único robot (brazo Franka) manipulando objetos en escenas domésticas; las mejoras son mayores en vídeo de robot con cámara fija en tercera persona.
- Uso fuera de alcance: no está pensado como única señal de percepción para control robótico crítico para la seguridad, ni para operar robots sin supervisión humana, parada de emergencia y límites de movimiento.
- Solo predice trayectorias en espacio de imagen 2D; no se ha validado en otros dominios fuera de manipulación robótica y vídeo general.
- La variante RoboTracker-Warp tiene licencia no comercial, a diferencia de RoboTracker (Apache 2.0).
- No se dispone de información sobre sesgos, alucinación o limitaciones de idioma (no es un modelo de lenguaje).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/RoboTracker
- Variante RoboTracker-Warp: https://huggingface.co/allenai/RoboTracker-Warp
- Código: https://github.com/allenai/robotrack
- Dataset de evaluación RoboTrack-Bench: https://huggingface.co/datasets/allenai/RoboTrack-Bench
- Dataset de entrenamiento RoboTrack-15M: https://huggingface.co/datasets/allenai/RoboTrack-15M
- Página del proyecto: https://robotrack.allen.ai
- Paper: https://arxiv.org/abs/2611.35306
- Blog: https://allenai.org/blog/robotrack
- Modelo base AllTracker: https://huggingface.co/aharley/alltracker
