# napalna/tactile-v20-find-memory-scene

## Resumen

`tactile-v20-find-memory-scene` es un checkpoint de investigación publicado por el usuario napalna (repositorio asociado al proyecto `AhnJinYoung/tactile-object-classification`, rama `exp/blind-collector`). Se trata de una política de aprendizaje por refuerzo (PPO) para un brazo robótico simulado UR10e equipado con una mano Sharpa Wave, entrenada para tocar, agarrar y levantar objetos sobre una mesa sin usar visión, apoyándose únicamente en propiocepción y cinco almohadillas táctiles en las puntas de los dedos.

El objetivo declarado no es una política de manipulación finalista, sino un recolector de datos táctiles: el modelo se entrena para generar episodios de contacto que sirvan después para entrenar sistemas de percepción. El entrenamiento se realiza en MuJoCo Warp con contactos rígidos y 40 objetos del conjunto YCB, ejecutando 2 GPUs con 4096 mundos en paralelo.

El checkpoint corresponde al paso 300,2 millones de pasos globales de entorno sobre un plan de 300 millones (prácticamente completado). La relevancia actual es acotada: es un artefacto de investigación de nicho en robótica táctil, con cero descargas y sin licencia declarada, útil para reproducir experimentos de recolección de datos táctiles, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO (red `tacfind.networks.model.TacFind`) con codificador CNN 1-D sobre los últimos 30 pasos de contacto táctil |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 30 pasos temporales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), cargable con `torch.load(path)["model"]` |
| Entorno de simulación | MuJoCo Warp, contactos rígidos, 40 objetos YCB |
| Robot | UR10e + mano Sharpa Wave (6 articulaciones de brazo, 22 de mano) |
| Espacio de acciones | 28 incrementos de objetivos articulares a 20 Hz |
| Pasos de entrenamiento | 300,2 M de pasos globales de entorno (plan de 300 M) |
| Paralelización | 2 GPUs x 4096 mundos |

## Arquitectura y entrenamiento

La política se entrena con PPO sobre una observación compuesta por ángulos, velocidades y objetivos articulares, pose del TCP, wrench de la brida, wrench táctil por almohadilla, indicador de contacto, punto, normal y acción previa, a la que se añade una codificación CNN 1-D de los últimos 30 pasos de contacto. La acción es un vector de 28 incrementos de objetivos articulares (6 del brazo y 22 de la mano) aplicados a 20 Hz. El entorno es MuJoCo Warp con contactos rígidos y 40 objetos YCB, ejecutado con 2 GPUs y 4096 mundos en paralelo.

La función de recompensa por paso combina tres términos: 0,05 por detectar contacto (sense), 0,0 por agarre (grab, definido como pulgar más otra almohadilla sobre un mismo objeto durante 0,2 s y separado de la mesa) y 5,0 x min(altura / 0,1 m, 1) por levantar. No se documentan en la información disponible detalles sobre composición del dataset más allá de los objetos YCB, ni sobre RLHF/DPO (no aplicables a una política de RL). El checkpoint guardado es `latest.pt`, con `optim` cuando lo genera una ejecución reanudable, además de `checkpoints/step_<N>M.pt`, `config.yaml`, `metrics.jsonl` y `curves.png`.

## Capacidades

- Control de brazo UR10e y mano Sharpa Wave mediante incrementos de objetivos articulares a 20 Hz.
- Percepción táctil sin visión: integra cinco almohadillas en las puntas de los dedos más propiocepción.
- Codificación temporal de contacto mediante CNN 1-D sobre los últimos 30 pasos.
- Ejecución de conductas de contacto, agarre y elevación de objetos sobre mesa.
- Recolección de datos táctiles para entrenamiento posterior de modelos de percepción.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües, de visión, de audio ni de modo de razonamiento.

## Casos de uso

- Recolección de datos táctiles para percepción: ejecutar la política en MuJoCo Warp para generar episodios de contacto, agarre y elevación que alimenten el entrenamiento de clasificadores de objetos por tacto.
- Estudio de control sin visión: analizar cómo se comporta una política PPO que solo dispone de propiocepción y señales táctiles, útil para investigar la contribución de cada modalidad sensorial.
- Reproducción de experimentos de RL robótico: cargar `latest.pt` en `tacfind.networks.model.TacFind` y comparar curvas de entrenamiento con las de `metrics.jsonl` y `curves.png`.
- Benchmark de simulación con contactos rígidos: usar el entorno MuJoCo Warp con 40 objetos YCB para medir estabilidad de agarre y elevación bajo distintos parámetros físicos.
- Generación de datasets para aprendizaje por imitación: los episodios recolectados pueden servir como datos de partida para políticas supervisadas de manipulación.
- Docencia e investigación en robótica táctil: material de partida para prácticas sobre PPO, simulación paralela y sensado táctil, dado que el código está disponible en la rama `exp/blind-collector`.
- No es adecuado para despliegue en robot real ni para tareas de manipulación de propósito general, ya que su objetivo es únicamente la recolección de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el progreso de entrenamiento (300,2 M de pasos globales de entorno) y la definición de la recompensa, sin métricas de éxito, tasas de agarre ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del checkpoint no se declara y el repositorio ocupa 0,0 GB.
- GPU recomendadas para entrenamiento: la model card indica 2 GPUs con 4096 mundos en paralelo, sin especificar modelo.
- GPU para inferencia: al ser una política pequeña de RL, previsiblemente cabe en GPUs de consumo, pero no se confirma en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(path)["model"]`) en `tacfind.networks.model.TacFind`; el entorno de simulación requiere MuJoCo Warp.
- Frameworks de servicio tipo vLLM, llama.cpp, Ollama o TGI: no aplicables, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; la política opera a 20 Hz en simulación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de recolección táctil ni políticas comparables con parámetros, contexto o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un checkpoint de investigación para recolección de datos, no una política de manipulación terminada; no debe usarse como controlador final.
- Entrenado exclusivamente en simulación (MuJoCo Warp) con contactos rígidos; la transferencia a robot real no está validada.
- Sin visión: depende por completo de propiocepción y señales táctiles, lo que limita tareas que requieran localización visual.
- Entrenado con 40 objetos YCB; el comportamiento fuera de esa distribución no está caracterizado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas de éxito, agarre o elevación; el rendimiento real es desconocido.
- Repositorio con 0 descargas y 0 likes; sin evidencia de validación externa.
- Riesgo de sobreajuste al entorno de simulación y a los parámetros físicos concretos usados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v20-find-memory-scene
- Código: https://github.com/AhnJinYoung/tactile-object-classification (rama `exp/blind-collector`)
- Ejecución de referencia: `20261207-021135_v20_find_memory_scene`
