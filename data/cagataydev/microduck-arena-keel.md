# cagataydev/microduck-arena-keel

## Resumen

Keel es una política de control para robótica ("microduck-policy") desarrollada por el usuario cagataydev, especializada en la modalidad "MicroDuck Arena · 2 m Roller Sprint" y entrenada exclusivamente en simulación. Se trata de un modelo derivado por fusión (merge) del modelo base `jrubiosainz/microduck-game-roller`, orientado a completar en el menor tiempo posible un circuito de 2 metros con un robot tipo MicroDuck, usando un controlador PPO separado para estados no familiares. No es un modelo de lenguaje: es una política de control exportada en formato ONNX que se ejecuta a 50 Hz sobre observaciones del simulador.

Su relevancia radica en que documenta de forma inusualmente rigurosa el rendimiento en los cinco arranques oficiales de la competición (media de 1,009 s con 5/5 finalizaciones) y, además, expone una evaluación honesta sobre 1.024 arranques adicionales no vistos, donde el rendimiento cae a 1,6067 s de media con 1.020 finalizaciones. Esa transparencia entre rendimiento "de competición" y rendimiento en estados no familiares lo convierte en un caso de estudio útil para quienes despliegan políticas de RL en entornos simulados.

El repositorio es muy ligero (0,0 GB declarados), con 62 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia Apache 2.0. La model card incluye instrucciones de reconstrucción del grafo ONNX a partir del código fuente con versiones concretas de NumPy y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (PPO) exportada como grafo ONNX; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), con manifiesto (`manifest.json`) y sumas de verificación SHA-256 |
| Modelo base | jrubiosainz/microduck-game-roller (relación: merge) |
| Librería | microduck |
| Pipeline | robotics |
| Frecuencia de control | 50 Hz (14 objetivos articulares por paso) |
| Comando de avance seleccionado | 0,30 m/s (entrada de control, independiente de la velocidad real) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red neuronal (número de capas, dimensiones, tipo de capas). Lo que sí se detalla es que se trata de una política de control entrenada con PPO y que el modelo es un merge del modelo base `jrubiosainz/microduck-game-roller`. La política se ejecuta a 50 Hz y emite 14 objetivos articulares por paso, con suavizado dentro de los límites del servo. El comando de avance seleccionado es de 0,30 m/s, que actúa como entrada de control y no como velocidad real medida.

El entrenamiento se realizó sobre los cinco arranques de puntuación de la modalidad "2 m Roller Sprint" en simulación, y la model card indica explícitamente que se usa un controlador PPO separado para estados no familiares. La evaluación compara el modelo con su versión inicial (ejecutada en Apple silicon) y con la versión reentrenada (evaluada en Linux), mostrando mejoras por arranque: por ejemplo, el arranque 1 pasa de 1,055 s a 1,020 s, y el arranque 3 de 1,020 s a 0,995 s. El repositorio incluye los ficheros de reconstrucción (`source/rebuild.py`) para regenerar el grafo ONNX enviado, verificando su SHA-256 frente a la evaluación, con NumPy 2.4.1 y ONNX 1.23.0.

## Capacidades

- Control de locomoción para el robot MicroDuck en la modalidad "2 m Roller Sprint" de MicroDuck Arena, entrenado en los cinco arranques oficiales.
- Ejecución en tiempo real a 50 Hz con 14 objetivos articulares por paso.
- Finalización fiable del circuito en los cinco arranques estándar: 5/5 finalizaciones con una media de 1,009 s.
- Generalización limitada a arranques no vistos: 1.020 finalizaciones de 1.024 en la prueba de 1.024 arranques adicionales, con media de 1,6067 s.
- Controlador PPO separado para estados no familiares, según indica la model card.
- Exportación en ONNX para despliegue en simulación (Linux y Apple silicon).
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No se declara soporte multilingüe ni procesamiento de lenguaje natural.

## Casos de uso

- Evaluación de políticas de RL en simulación: Keel sirve como referencia reproducible para comparar políticas en la modalidad "2 m Roller Sprint", ya que el repositorio incluye los ficheros `official.json`, `evaluation.json`, `phases.json` y `replication.json` con las mediciones por arranque.
- Investigación sobre brecha entre rendimiento en competición y generalización: el modelo documenta explícitamente que la mejora en los cinco arranques oficiales (1,009 s frente a 1,010 s de Derby) no se traduce en mejora en 1.024 arranques adicionales (+0,0000 s frente a la entrada anterior), lo que lo convierte en un caso práctico para estudiar sobreajuste a arranques concretos.
- Reconstrucción y auditoría de grafos ONNX: el repositorio permite regenerar `policy.onnx` con `source/rebuild.py` y verificar su SHA-256, útil en flujos de verificación de artefactos de competición.
- Integración en pipelines de simulación robótica: al ser una política ONNX a 50 Hz, puede cargarse en un bucle de simulación en Linux o Apple silicon para reproducir los resultados publicados.
- Análisis de control motor y suavizado de objetivos: los datos de `phases.json` y la comparación de objetivos actualizados (76 pasos de control y 1.016 objetivos en el arranque 1) permiten estudiar el efecto del suavizado dentro de los límites del servo.
- Benchmarking de controladores PPO en tareas de sprint: la comparación con Derby y con el líder en tiempo de test (0,882 s) ofrece una línea base concreta para nuevas políticas en la misma modalidad.
- Estudio de estabilidad post-meta: la model card advierte de que la política puede volcar inmediatamente después de cruzar la línea, lo que resulta relevante para diseñar controladores de frenado o transiciones de estado.

## Benchmarks y rendimiento

Resultados oficiales en los cinco arranques estándar (Linux, reloj de la Arena):

| Política | A 500 ms (cm) | Velocidad 400-500 ms (m/s) | Primer metro (s) | Final (s) |
|---|---:|---:|---:|---:|
| Keel | 85,879 | 1,926 | 0,584 | 1,009 |
| Derby | 84,784 | 1,911 | 0,588 | 1,010 |
| Líder en tiempo de test | 95,217 | 2,172 | 0,532 | 0,882 |

Evaluación en 1.024 arranques adicionales no vistos (los fallos cuentan como tiempo límite):

| Política | Oficial (s) | Arranques extra (s) | Finalizaciones |
|---|---:|---:|---:|
| Keel | 1,009 | 1,6067 | 1.020 |
| Derby | 1,010 | 1,6067 | 1.020 |
| Líder en tiempo de test | 0,882 | 1,9832 | 1.005 |

Diferencias emparejadas por arranque con 10.000 muestras bootstrap (intervalos de confianza al 95 %):

- Frente a la entrada anterior del autor: +0,0000 s (+0,0000 a +0,0000 s).
- Frente al líder del evento: +0,3765 s (+0,0366 a +0,7525 s).

Validación previa al envío: 255/256 finalizaciones con media de 1,605 s en la ejecución de validación separada.

Progreso por arranque (política inicial en Apple silicon frente a reentrenada en Linux):

| Arranque | Inicial | Reentrenada | Pasos de control actualizados | Objetivos actualizados |
|---:|---:|---:|---:|---:|
| 1 | 1,055 s | 1,020 s | 76 | 1016 |
| 2 | 1,055 s | 1,025 s | 76 | 869 |
| 3 | 1,020 s | 0,995 s | 74 | 762 |
| 4 | 1,035 s | 0,995 s | 75 | 803 |
| 5 | 1,035 s | 1,010 s | 76 | 1027 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara 0,0 GB y el artefacto es un grafo ONNX de política de control, por lo que la huella debería ser mínima, pero no se publican cifras.
- GPU recomendadas: no disponible. La model card menciona ejecuciones en Apple silicon y en Linux, sin especificar GPU.
- Cabe en GPU de consumo: no disponible; no se indica hardware mínimo ni máximo.
- Opciones de despliegue: ejecución del grafo ONNX mediante la librería `microduck` (etiqueta de librería del repositorio) y reconstrucción con NumPy 2.4.1 y ONNX 1.23.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el controlador se ejecuta a 50 Hz (14 objetivos por paso). No se publican cifras de latencia por inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial (s) | Arranques extra (s) | Finalizaciones extra | Licencia |
|---|---|---:|---:|---:|---|
| Keel | Política PPO en ONNX (merge de microduck-game-roller) | 1,009 | 1,6067 | 1.020 | Apache 2.0 |
| Derby | Política de la misma modalidad | 1,010 | 1,6067 | 1.020 | no disponible |
| Líder en tiempo de test | Política de la misma modalidad | 0,882 | 1,9832 | 1.005 | no disponible |

Keel y Derby empatan en los 1.024 arranques adicionales (1,6067 s y 1.020 finalizaciones) y difieren en 1 ms en la media oficial. El líder en tiempo de test es más rápido en los cinco arranques oficiales (0,882 s) pero cae a 1,9832 s y 1.005 finalizaciones en arranques no vistos, lo que sitúa a Keel y Derby como políticas más robustas fuera de los arranques de competición. No se dispone de datos de parámetros, contexto ni licencia de Derby ni del líder en tiempo de test.

## Limitaciones y advertencias

- Sesgos conocidos: la política está entrenada específicamente sobre los cinco arranques de puntuación de la modalidad "2 m Roller Sprint"; su rendimiento fuera de esos arranques cae de 1,009 s a 1,6067 s de media.
- Riesgo de sobreajuste a los arranques oficiales: la model card reconoce que la mejora de tiempo oficial proviene de movimientos ensayados y que no se midió aceleración en los arranques adicionales (+0,0000 s frente a la entrada anterior).
- Estabilidad post-meta: la model card advierte de que la política puede volcar inmediatamente después de cruzar la línea, ya que el circuito estándar premia la velocidad hasta la línea.
- Ámbito limitado a simulación: el modelo es "simulation only"; no se documenta transferencia a hardware real.
- Dependencia de un controlador PPO separado para estados no familiares, lo que implica que el comportamiento fuera de distribución no está cubierto únicamente por la política exportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el repositorio incluye `LICENSE` y `NOTICE` con la atribución completa y los cambios respecto al modelo base.
- Caveats de producción: no se publican parámetros, requisitos de hardware ni latencias; la reproducibilidad depende de versiones concretas (NumPy 2.4.1, ONNX 1.23.0) y de la verificación SHA-256 del grafo.
- Los tests en 1.024 arranques adicionales son no oficiales y no afectan a la clasificación de la Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-keel
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller
- Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABRJPW6D3YKNYQ9A2YJ
- Replay de Keel en la Arena: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABRJPW6D3YKNYQ9A2YJ
- Replay de Derby: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABNQKP35SG1SN2DFPEP
- Replay del líder en tiempo de test: https://pollen-robotics-microduck-arena.hf.space/#/r/01MA5R4BVYZQSJ7HPYGJKS
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/official.json
- Mediciones por arranque: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/phases.json
- Comparación con arranques adicionales: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/field-check.json
- Réplica de los 1.024 arranques: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/replication.json
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/LICENSE
- Atribución y cambios: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/NOTICE
- Ficheros de reconstrucción: https://huggingface.co/cagataydev/microduck-arena-keel/tree/main/source
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-keel/tree/afb3f78e8a46773b67b1403c11c9bdf9343f5b9e
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-keel/resolve/main/media/preview.mp4
- Replay local: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/race.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/film.json
- Clip a cámara lenta: https://huggingface.co/cagataydev/microduck-arena-keel/blob/main/motion.mp4
