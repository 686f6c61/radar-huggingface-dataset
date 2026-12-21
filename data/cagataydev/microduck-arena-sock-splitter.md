# cagataydev/microduck-arena-sock-splitter

## Resumen

MicroDuck Arena Sock Splitter es una política de control entrenada por el usuario cagataydev para el reto "Sock Heist 6m" de la competición MicroDuck Arena, impulsada por Pollen Robotics. El modelo resuelve una tarea de locomoción y control en simulación: un robot bípedo (MicroDuck) debe completar una carrera de 6 metros con paradas sorpresa, deteniéndose cuando el comando de velocidad cae a cero y reanudando la marcha sin perder el equilibrio.

Se trata de una política de robótica exportada en formato ONNX, con 61 valores de entrada y 14 objetivos articulares de salida a 50 Hz. Fue entrenada con PPO en mjlab usando 4.096 mundos paralelos y el checkpoint exportado corresponde al paso 300. Su relevancia es acotada: es una entrada de competición con resultado oficial de 16,932 s y 5/5 finalizaciones, pensada exclusivamente para evaluación en simulación y no validada para robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO (mjlab); red neuronal no especificada en detalle |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 61 valores, salida de 14 objetivos articulares a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

El modelo es una política de control para robótica entrenada mediante PPO (Proximal Policy Optimization) con la librería mjlab, ejecutada en Hugging Face Jobs. El entrenamiento utilizó 4.096 mundos paralelos en la tarea Mjlab-SockHeist6m-MicroDuck de Pollen Robotics, con semilla 1. La exportación corresponde al checkpoint 300, seleccionado tras evaluar cada checkpoint con el evaluador de la Arena en Linux; además se probaron diez arranques adicionales que también se usaron para la selección del modelo.

La política recibe un vector de 61 valores y produce 14 objetivos articulares a 50 Hz. El comando forward seleccionado es de 1,20 m/s, que es una entrada de control independiente de la velocidad real. La evaluación se realizó con Python 3.12 y la versión 5 del runner de la Arena.

## Capacidades

- Control de locomoción bípeda en simulación para el robot MicroDuck.
- Ejecución de una carrera de 6 metros con paradas sorpresa: detención cuando el comando de velocidad cae a cero y reanudación sin perder el equilibrio.
- Generación de objetivos articulares a 50 Hz a partir de un vector de observación de 61 valores.
- Evaluación reproducible mediante el evaluador oficial de la Arena (comando `arena score`).
- No dispone de capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación en la competición MicroDuck Arena: la política puede puntuarse directamente con el evaluador oficial para el evento `sock-heist-6m`, obteniendo una métrica comparable con otras entradas.
- Investigación en control con aprendizaje por refuerzo: sirve como referencia de una política PPO entrenada con 4.096 mundos paralelos en mjlab para estudiar escalado de entornos paralelos.
- Estudio de arranque y parada en locomoción bípeda: el escenario de paradas sorpresa permite analizar estabilidad al detener y reanudar la marcha.
- Reproducción de experimentos: el repositorio incluye manifiesto, datos de evaluación y sumas de comprobación que permiten reproducir la evaluación en Linux.
- Línea base para comparativas de políticas: su resultado oficial de 16,932 s y 5/5 finalizaciones puede usarse como referencia frente a nuevas políticas en la misma tarea.
- Desarrollo de pipelines de evaluación en simulación: la integración con el runner de la Arena y el formato ONNX facilita automatizar pruebas de políticas en CI.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Resultado oficial (Arena) | 16,932 s · 5/5 finalizaciones |
| Ensayo independiente (Linux) | 16,932 s sobre los cinco arranques estándar, 5/5 finalizaciones |
| Validación separada | 10/10 finalizaciones, media de 16,927 s |
| Comando forward seleccionado | 1,20 m/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un archivo ONNX de tamaño no especificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante el runner de la Arena con Python 3.12 y la versión 5 del runner (`uv run arena score policy.onnx --event sock-heist-6m`); también puede cargarse como modelo ONNX en un runtime compatible.
- Latencia y throughput estimados: no disponible; la política genera salidas a 50 Hz por diseño.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas de la competición MicroDuck Arena ni de modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-arena-sock-splitter | no disponible | no aplica | 16,932 s · 5/5 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para simulación; no ha sido validado para robots físicos.
- La licencia no está disponible, por lo que no se puede confirmar si se permite uso comercial.
- El resultado oficial solo lo determina la Arena; las evaluaciones independientes son orientativas.
- El comando forward de 1,20 m/s es una entrada de control y no equivale a la velocidad real alcanzada.
- La CLI de la Arena busca velocidades de comando en carreras, por lo que puede seleccionar un ajuste distinto al indicado.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje natural.
- El repositorio tiene un tamaño de 0,0 GB y cero descargas, lo que sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-sock-splitter
- Arena (vídeo del resultado): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB7AV3A93PRZGKD6TA5
- Evaluador de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Reto MicroDuck (repositorio): https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-sock-splitter/tree/a3b2cd173f221ac33e246050ba6c216323615d55
