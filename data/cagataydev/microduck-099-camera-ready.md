# cagataydev/microduck-099-camera-ready

## Resumen

microduck-099-camera-ready es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot con forma de pato ("duck") simulado en el entorno mjlab. El modelo resuelve una tarea concreta de control motor: ejecutar una rutina de tres poses distintas, mantener la quietud durante la exposición de una cámara y alinear la cabeza con un objetivo sintético de lente. Lo desarrolla el usuario cagataydev como parte de una colección de 100 políticas experimentales denominada microduck.

Técnicamente no es un modelo de lenguaje: se distribuye como un actor ONNX de pequeñas dimensiones que se ejecuta junto a un host de simulación que aporta la secuencia de comandos y la temporización. La política se entrena sobre una red congelada (VelStand) que genera los objetivos articulares originales, y el trabajo de PPO aprende correcciones motoras acotadas sobre esos objetivos. La relevancia es experimental: demuestra un flujo completo de entrenamiento RL, exportación a ONNX y evaluación física rigurosa con límites articulares, contacto con el suelo y márgenes de estabilidad.

El contexto de aplicación es la robótica de simulación, no el procesamiento de lenguaje natural, por lo que las métricas de "tamaño" y "contexto" habituales en fichas de LLM no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de correcciones motoras acotadas sobre una red congelada VelStand (actor ONNX); no es un transformer ni un LLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control a 50 Hz) |
| Tipos de cuantizacion | no disponible; exportación en ONNX |
| Idiomas soportados | en (etiqueta de la model card; no aplica a una política de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX (actor) + archivos JSON de manifiesto y evidencias |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB (según Hugging Face) |
| Frecuencia de control | 50 Hz (generador de comandos) |
| Duracion de la rutina | 10 segundos |
| Entorno de simulacion | mjlab |
| Algoritmo de entrenamiento | PPO |
| Modo de ejecucion | solo simulación (Simulation only) |

## Arquitectura y entrenamiento

La política es un actor pequeño exportado a ONNX que recibe comandos de un host de simulación y produce correcciones acotadas sobre los objetivos articulares generados por una red VelStand congelada. El host aporta la secuencia de comandos (`play_host.py`) y la temporización; la política no incluye detección de cámara óptica, estimación de calidad de imagen ni un "detector de fotógrafo" aprendido. No hay muestras de Bluetooth: el flujo es puramente simulado.

El entrenamiento usa PPO con recompensas que premian el seguimiento de ángulos y la quietud durante las exposiciones. La evaluación se realiza con un evaluador CAD completo que comprueba límites articulares y contacto con el suelo cada 5 ms, con condiciones de prueba que varían tensión (6,50–8,19 V), lado de inicio, multiplicadores de fricción y retardos de actuador. La comparación entre el actor base y el entrenado se hace sobre 96 casos frescos y un test de estrés de 32 casos con retardo fijo de 35 ms y fricción 0,71/1,29.

## Capacidades

- Control motor simulado de un robot con forma de pato en mjlab.
- Ejecución de una rutina de tres poses distintas con alineación de cabeza a un objetivo de lente sintético.
- Mantenimiento de quietud durante ventanas de exposición de 120 ms (variación articular máxima de 1,5° pico a pico).
- Seguimiento de comandos de un host externo a 50 Hz con orden, dirección, amplitud y tiempo de exposición variables.
- Exportación a ONNX para ejecución junto a un host de simulación.
- No dispone de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en control robótico simulado: usar la política como referencia reproducible para estudiar cómo PPO mejora el seguimiento de pose sobre una red base congelada, comparando métricas de error de cabeza y márgenes articulares.
- Evaluación de robustez de controladores: someter el actor ONNX a barridos de tensión, fricción y retardo de actuador para medir tasas de éxito y detectar modos de fallo (contacto no podal, inclinación excesiva).
- Benchmark de pipelines de simulación: emplear los 96 casos frescos y los 32 de estrés como suite de validación para comparar controladores o configuraciones de mjlab.
- Docencia y divulgación de RL aplicado a robótica: el modelo incluye vídeos, trazas de movimiento y evidencias JSON que permiten explicar el ciclo entrenamiento-evaluación-exportación.
- Prototipado de rutinas de exhibición para robots de entretenimiento: la rutina de tres poses con pausas de exposición es directamente reutilizable como guion de comportamiento en simulador.
- Integración en un host de simulación propio: el actor ONNX puede cargarse en un host que reproduzca la secuencia de comandos y la temporización del manifiesto para validar la interoperabilidad del formato.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación física en simulación):

| Metrica | Actor base | Actor entrenado (PPO) |
|---|---|---|
| Ensayos completos (96 casos frescos) | 95/96 | 95/96 |
| Comprobaciones individuales | 767/768 | 767/768 |
| Error de cabeza (mediana) | 7,11° | 6,57° |
| Inclinación alta o contacto no podal | 0 | 0 |
| Alineación de lente | 288/288 | 288/288 |
| Exposiciones quietas | 288/288 | 288/288 |
| Conjuntos distintos | 95/96 | 95/96 |

| Metrica adicional | Valor |
|---|---|
| Reducción de error de cabeza en casos emparejados | 96/96 casos; cambio mediano -0,53° |
| Test de estrés (32 casos, retardo 35 ms, fricción 0,71/1,29) | Entrenado 31/32; base 30/32 |
| Margen articular mínimo (estrés) | 9,73° |
| Par de poses más cercano (mediana) | 11,2° |
| Inclinación máxima | 3,7° |
| Margen articular mínimo (casos frescos) | 9,97° |

Criterios de aprobación: alineación dentro de 9° del objetivo, movimiento articular máximo de 1,5° pico a pico en la ventana de 120 ms y separación mínima de 7,5° entre pares de poses en el plano pitch/roll. El autor advierte que con una sola semilla no se puede establecer una ventaja repetible del actor entrenado, ya que ambos pasaron el mismo número de ensayos completos (95/96).

## Requisitos de hardware

- VRAM estimada: no disponible; el actor es una red pequeña en ONNX y el consumo dominante es el de la simulación física, no el de la inferencia.
- GPU recomendadas: no disponible en la model card. La simulación mjlab puede ejecutarse en GPU consumer o en aceleradores de datacenter según la configuración del entorno, pero no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente sí por el tamaño reducido del actor, aunque la simulación física determina el requisito real y no se documenta.
- Opciones de despliegue: ejecución del actor ONNX junto al host de simulación (`play_host.py`) y el manifiesto (`manifest.json`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: control a 50 Hz; no se publican cifras de latencia de inferencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-099-camera-ready | Política RL (ONNX) | no disponible | no aplica | 95/96 ensayos completos; 31/32 en estrés | no disponible | Hugging Face |
| microduck-098-talent-show | Política RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| microduck-100-curtain-call | Política RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a la pertenencia a la misma colección experimental microduck.

## Limitaciones y advertencias

- Modelo experimental y de simulación únicamente: no se ha validado en hardware físico y no incluye muestras de Bluetooth ni sensores reales.
- El actor ONNX requiere el host de simulación y la secuencia de comandos para reproducir la rutina; una entrada constante de dashboard no reproduce el comportamiento completo.
- Con una sola semilla de entrenamiento no se demuestra una ventaja repetible frente al actor base (mismo 95/96 en ensayos completos).
- El entrenado falló una condición en el clip emparejado publicado; las tasas de éxito no son del 100 %.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Sesgos conocidos: no se documentan sesgos en el sentido de modelos de lenguaje; el riesgo se limita a fallos de control en condiciones fuera del rango de entrenamiento (tensión, fricción, retardo).
- No aplica riesgo de alucinación ni limitaciones de contexto o idioma propias de un LLM.
- Para producción en robótica real sería necesario reentrenar o adaptar la política con dinámicas y ruido del hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-099-camera-ready
- Colección microduck (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Modelo anterior (098 Talent Show): https://huggingface.co/cagataydev/microduck-098-talent-show
- Modelo siguiente (100 Curtain Call): https://huggingface.co/cagataydev/microduck-100-curtain-call
- Host de simulación: https://huggingface.co/cagataydev/microduck-099-camera-ready/blob/main/play_host.py
- Manifiesto de entrada: https://huggingface.co/cagataydev/microduck-099-camera-ready/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-099-camera-ready/blob/main/camera.json
- Vídeo principal: https://huggingface.co/cagataydev/microduck-099-camera-ready/resolve/main/camera.mp4
- Vídeo por capítulos: https://huggingface.co/cagataydev/microduck-099-camera-ready/resolve/main/media/chapters.mp4
- Vídeo emparejado base/entrenado: https://huggingface.co/cagataydev/microduck-099-camera-ready/resolve/main/paired.mp4
- Evidencias de evaluación (JSON): https://huggingface.co/cagataydev/microduck-099-camera-ready/tree/main/evidence
