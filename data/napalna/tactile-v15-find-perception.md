# napalna/tactile-v15-find-perception

## Resumen

`tactile-v15-find-perception` es un checkpoint de investigación publicado por el usuario napalna en Hugging Face. Se trata de una política de aprendizaje por refuerzo (PPO) para un brazo robótico simulado UR10e equipado con una mano Sharpa Wave, entrenada para tocar, agarrar y levantar objetos de una mesa sin utilizar visión, apoyándose únicamente en propiocepción y cinco almohadillas táctiles en las puntas de los dedos. No es un modelo de lenguaje ni un sistema multimodal generativo: es un artefacto de control robótico.

El objetivo declarado del autor es exclusivamente la recolección de datos táctiles para un entrenamiento posterior de percepción; la model card insiste en que no se trata de una política de manipulación terminada. El entrenamiento se realiza en MuJoCo Warp con contactos rígidos y 40 objetos del conjunto YCB, y el checkpoint disponible corresponde al paso 57,7 millones de pasos globales de entorno de un total planificado de 300 millones, ejecutado en 2 GPUs con 4096 mundos paralelos.

Por su naturaleza, es relevante para investigadores en manipulación táctil y simulación robótica que quieran reproducir o extender el pipeline de recolección ciega de datos, no para aplicaciones de NLP. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB según la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) con codificador CNN 1-D del historial táctil de 30 pasos; red `tacfind.networks.model.TacFind` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 30 pasos táctiles |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `latest.pt`, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`latest.pt`, `checkpoints/step_<N>M.pt`), cargable con `torch.load(path)["model"]` |
| Entorno de simulación | MuJoCo Warp, contactos rígidos, 40 objetos YCB |
| Robot | UR10e de 6 ejes + mano Sharpa Wave de 22 articulaciones |
| Frecuencia de control | 20 Hz |
| Espacio de acciones | 28 incrementos de objetivo articular (6 brazo, 22 mano) |
| Observación | Ángulos, velocidades y objetivos articulares; pose del TCP; wrench de brida; wrench táctil por almohadilla; flag de contacto; punto; normal; acción previa; codificación CNN 1-D de los últimos 30 pasos |
| Paso de entrenamiento | 57,7 M de pasos globales de entorno (de 300 M planificados) |
| Paralelización | 2 GPUs x 4096 mundos |

## Arquitectura y entrenamiento

La política se entrena con PPO sobre un entorno de simulación masiva en MuJoCo Warp con contactos rígidos. La observación combina señales propioceptivas (ángulos, velocidades y objetivos articulares), información cinemática del efector final (pose del TCP, wrench de brida), señales táctiles por almohadilla (wrench táctil, flag de contacto, punto y normal de contacto) y la acción previa. Sobre el historial de los últimos 30 pasos se aplica un codificador CNN 1-D que resume la secuencia táctil. La acción consiste en 28 incrementos de objetivo articular a 20 Hz.

La función de recompensa está diseñada para inducir comportamiento de recolección de datos táctiles: 0,05 por paso de sensado, 0,0 por agarre (condición binaria: pulgar más otra almohadilla sobre un mismo objeto durante 0,2 s y fuera de la mesa) y 5,0 x min(altura / 0,1 m, 1) por elevación. El entrenamiento se ejecuta en 2 GPUs con 4096 mundos paralelos y el checkpoint publicado corresponde al 19,2 % del presupuesto total de 300 M de pasos. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset más allá de los 40 objetos YCB.

## Capacidades

- Control de un brazo UR10e de 6 ejes y una mano Sharpa Wave de 22 articulaciones mediante incrementos de objetivo articular a 20 Hz.
- Manipulación táctil ciega: tocar, agarrar y levantar objetos sin entrada visual, usando solo propiocepción y cinco almohadillas táctiles.
- Codificación temporal del historial táctil de 30 pasos mediante CNN 1-D.
- Detección de contacto por almohadilla (flag de contacto, punto y normal).
- Condición de agarre verificable: pulgar más otra almohadilla sobre el mismo objeto durante 0,2 s y separado de la mesa.
- Recolección de datos táctiles para entrenamiento posterior de percepción.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Recolección de datos táctiles para percepción: el checkpoint se ejecuta en el simulador para generar episodios de contacto con los 40 objetos YCB, que después se usan como conjunto de entrenamiento de un modelo de clasificación táctil.
- Investigación en manipulación ciega: sirve como línea base reproducible para estudiar hasta qué punto la propiocepción y el tacto bastan para agarrar y levantar objetos sin visión.
- Currículo de agarre y elevación: la recompensa de elevación (5,0 x min(altura/0,1 m, 1)) permite analizar la transición entre contacto, agarre estable y levantamiento en un brazo UR10e simulado.
- Benchmark de simulación con contactos rígidos: útil para medir el coste y la estabilidad de MuJoCo Warp con 4096 mundos paralelos y contactos stiff en tareas de manipulación.
- Estudio de codificadores táctiles: el codificador CNN 1-D sobre 30 pasos puede evaluarse de forma aislada frente a alternativas (transformer, SSM) en la misma tarea.
- Reproducción de experimentos: al publicarse `config.yaml`, `metrics.jsonl` y `curves.png`, permite reproducir la curva de aprendizaje hasta el paso 57,7 M y comparar con versiones anteriores del mismo run (v15 frente a versiones previas).
- Docencia en robótica: ejemplo completo de pipeline PPO con observaciones multimodales (propiocepción, tacto, wrench) en un entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el paso de entrenamiento (57,7 M de 300 M) y las curvas en `curves.png` y `metrics.jsonl`, sin métricas de éxito de agarre o elevación comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint es una política pequeña (red `TacFind` con codificador CNN 1-D), pero la carga requiere `torch.load` y el tamaño exacto no se documenta.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 2 GPUs con 4096 mundos paralelos, lo que sugiere GPUs de datacenter, pero no se especifica el modelo.
- ¿Cabe en GPU de consumo? No disponible; por el tipo de red (política PPO con CNN 1-D) es plausible, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: inferencia vía PyTorch (`torch.load(path)["model"]`); el entorno de simulación requiere MuJoCo Warp. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. El control opera a 20 Hz en simulación, pero no se publican tiempos de inferencia por paso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de políticas táctiles comparables ni métricas que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor declara explícitamente que no es una política de manipulación terminada, sino un recolector de datos táctiles.
- Entrenamiento incompleto: solo 57,7 M de 300 M de pasos planificados (19,2 %), por lo que el rendimiento está lejos del objetivo final.
- Sin visión: el modelo no procesa imágenes; depende exclusivamente de propiocepción y tacto, lo que limita su generalización a escenarios con información visual disponible.
- Simulación a realidad: entrenado en MuJoCo Warp con contactos rígidos y 40 objetos YCB; no hay evidencia de transferencia a un robot físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Idiomas no disponibles: no aplica, al no ser un modelo de lenguaje.
- Riesgo de sobreajuste al conjunto de 40 objetos YCB y a la dinámica del simulador.
- Sin métricas de éxito publicadas: no se puede evaluar la tasa de agarre o elevación a partir de la información disponible.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v15-find-perception
- Código (rama `exp/blind-collector`): https://github.com/AhnJinYoung/tactile-object-classification
