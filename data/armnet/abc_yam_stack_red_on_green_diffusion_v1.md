# armnet/abc_yam_stack_red_on_green_diffusion_v1

## Resumen

`abc_yam_stack_red_on_green_diffusion_v1` es un conjunto de pesos de política robótica para simulación, publicado por el usuario armnet bajo el ecosistema LeRobot. No se trata de un modelo de lenguaje, sino de una política de imitación (behavior cloning, BC) basada en difusión, entrenada para una tarea concreta de apilamiento de cubos en un entorno MuJoCo construido sobre ABC-Sim. El modelo controla dos brazos YAM: el derecho apila un cubo rojo sobre uno verde mientras el izquierdo reposiciona su muñeca para ofrecer una vista alternativa.

El repositorio contiene dos componentes diferenciados: por un lado, el modelo de difusión congelado en el paso 6.000 de entrenamiento (carpeta `bc/`), y por otro, un actor SAC (`actor.safetensors`) obtenido mediante DSRL (deep reinforcement learning sobre la política de difusión) tras 100 episodios de simulador. El actor no funciona de forma autónoma: requiere exactamente el modelo base de difusión y una permutación de ruido fija para generar comandos de robot.

La relevancia es acotada y experimental: demuestra un flujo de trabajo de BC más refinamiento por RL en un simulador, con mejoras medibles en la tasa de éxito (de 2/70 a 33/70 en el conjunto global de layouts). No hay validación en robot real, no se declara licencia y el modelo no está pensado como benchmark oficial ni como base generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión (diffusion policy) para control robótico, sobre LeRobot; actor SAC adicional para DSRL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 2 pasos a 20 Hz |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible (modelo de control, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo de difusión en `bc/` y `actor.safetensors`) |

## Arquitectura y entrenamiento

La política base es un modelo de difusión condicionado por observaciones. Cada observación combina tres imágenes RGB de 224 × 168 (vistas superior, izquierda y derecha) y 14 coordenadas medidas (brazo izquierdo primero). El muestreo de acciones usa 16 pasos de difusión con 10 pasos DDIM, y se ejecutan ocho comandos antes de replanificar. Los objetivos articulares son relativos a la pose medida más reciente, con escalado min/max por offset, mientras que las pinzas se expresan como fracciones absolutas.

El entrenamiento de BC empleó 50 demostraciones scriptadas del dataset `armnet/abc_yam_stack_red_on_green_sim_scripted_v1`. Posteriormente, DSRL entrenó únicamente el actor de ruido durante 100 episodios de simulador: sus 14 salidas se repiten 16 veces, se permutan sobre las 224 entradas y se proyectan a norma √224 para las salidas no nulas. La señal de recompensa fue −1 por decisión y 0 en éxito terminal, sin prefijo experto ni recompensas intermedias. Los pesos publicados son de inferencia, no un checkpoint reanudable de entrenamiento.

## Capacidades

- Control robótico bimanual en simulación para una tarea específica de apilamiento (cubo rojo sobre cubo verde).
- Generación de trayectorias articulares a partir de observaciones visuales multivista y coordenadas medidas.
- Ejecución de políticas de difusión con replanificación cada ocho comandos.
- Refinamiento mediante DSRL: el actor SAC modula el ruido de la política base para mejorar la tasa de éxito.
- No soporta tool calling, function calling, agentes conversacionales ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingües, de visión general o de audio: la visión se limita a las tres cámaras del simulador.
- No incluye modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en behavior cloning: servir como referencia reproducible de una política de difusión entrenada con 50 demostraciones scriptadas en ABC-Sim, útil para comparar variantes de arquitectura o de aumento de datos.
- Estudio de DSRL sobre políticas de difusión: el par `bc/` + `actor.safetensors` permite analizar cómo el refinamiento por RL modifica el comportamiento sin reentrenar la política base.
- Evaluación de robustez ante cambios de layout: los resultados publicados (1/10 → 5/10 en layouts nuevos, 0/10 en layouts desplazados −45 mm) sirven para estudiar generalización espacial en tareas de manipulación.
- Docencia y divulgación: ejemplo completo de pipeline LeRobot + MuJoCo con instrucciones de descarga y replay (`run.py --mode bc` y `--mode dsrl`).
- Desarrollo de plugins LeRobot: el modelo requiere un plugin de política personalizado, por lo que es útil como caso de prueba para extender la librería.
- Reproducción de experimentos de simulación: con semillas fijas (por ejemplo, seed 103) se pueden replicar las condiciones del run original y medir variaciones numéricas en los contactos.
- No es adecuado para despliegue en robot real ni para tareas distintas del apilamiento rojo-sobre-verde.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la evaluación original del autor, con rollouts completos de 12 segundos desde la pose home. Un apilamiento se considera exitoso si hay transporte y colocación estable sin contacto durante el último segundo continuo, con error horizontal máximo de 10 mm.

| Conjunto de layouts | BC solo | BC → DSRL determinista |
|---|---|---|
| Layouts usados en BC | 1/50 | 28/50 |
| Layouts nuevos en el mismo rango | 1/10 | 5/10 |
| Mismos layouts nuevos desplazados −45 mm en Y | 0/10 | 0/10 |
| Global | 2/70 | 33/70 |

Advertencias del autor: un solo seed de learner, una secuencia de ruido gaussiano sembrada por layout en BC, resets separados en DSRL, y resultados del run original que no constituyen un benchmark oficial de ABC. Pequeñas diferencias numéricas pueden alterar el resultado de los contactos. Los layouts desplazados siguen sin resolverse.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA suficiente para el entorno MuJoCo y el plugin LeRobot; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, a tenor del tamaño del repositorio, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: LeRobot con el plugin de política personalizado, MuJoCo y el fork de ABC indicado por el autor (`armnet/` en el repositorio de GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el control opera a 20 Hz con replanificación cada ocho comandos y 10 pasos DDIM por muestra.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abc_yam_stack_red_on_green_diffusion_v1 | Diffusion policy + actor SAC (DSRL) | no disponible | ventana de 2 observaciones a 20 Hz | 33/70 global en simulación | no disponible | Hugging Face (armnet) |
| Políticas BC estándar en LeRobot | Behavior cloning (ACT, diffusion) | variable | variable | no disponible | según modelo | Hugging Face (lerobot) |
| Otros checkpoints de ABC-Sim | Políticas de manipulación en simulación | no disponible | no disponible | no disponible | no disponible | repositorios de ABC-Sim |

No se dispone de una comparativa cuantitativa con alternativas equivalentes en la información proporcionada; los datos de rendimiento solo son comparables dentro del propio run del autor.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: no hay pruebas en robot real ni transferencia sim-to-real declarada.
- Tarea única: apilamiento de un cubo rojo sobre uno verde con los brazos YAM; no generaliza a otras tareas ni objetos.
- El actor `actor.safetensors` no genera comandos por sí solo: exige el modelo base de difusión exacto y la permutación de ruido fija.
- Los pesos son de inferencia, no un checkpoint reanudable; no se puede continuar el entrenamiento desde ellos.
- Generalización espacial limitada: 0/10 en layouts desplazados −45 mm en Y, incluso tras DSRL.
- Resultados con un solo seed de learner y evaluación sensible a diferencias numéricas en los contactos.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no aplicables; sesgos y alucinación no son categorías relevantes para este tipo de política, pero sí lo es el riesgo de fallo silencioso en contactos.
- Requiere un plugin LeRobot personalizado y un entorno CUDA concreto; la reproducibilidad depende de esas dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armnet/abc_yam_stack_red_on_green_diffusion_v1
- Dataset de demostraciones: https://huggingface.co/datasets/armnet/abc_yam_stack_red_on_green_sim_scripted_v1
- Repositorio ABC-Sim: https://github.com/amazon-far/abc
- Fork con instrucciones de setup y replay: https://github.com/armnet-dev/abc/tree/main/armnet
