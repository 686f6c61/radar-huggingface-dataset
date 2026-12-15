# dataclue-ai/smolvla-libero-object-equifuse

## Resumen

`smolvla-libero-object-equifuse` es un modelo de vision-lenguaje-accion (VLA) para robótica de manipulacion, desarrollado por dataclue-ai (Ada Mao) y afinado a partir de `lerobot/smolvla_base`. Resuelve una tarea concreta: controlar un brazo robotico en el benchmark LIBERO-Object (10 tareas de manipulacion de objetos) usando unicamente una camara fija `agentview`, sin camara fisica en la muneca, mediante un modulo software de "eye-in-hand" llamado EquiFuse (`CalibratedSoftWrist`) que proyecta por cinematica directa 3D y modelo pinhole un recorte virtual de muneca.

El modelo tiene 450 millones de parametros (450.046.176 segun metadatos del Hub) y se distribuye en formato safetensors con licencia Apache-2.0. Su relevancia radica en que iguala o supera ligeramente el rendimiento de la configuracion oficial de dos camaras (con camara fisica de muneca) sin hardware adicional: 90,0% de exito en 100 rollouts emparejados frente a 84,0% de la variante solo-camara-fija y 84,0% de la variante de dos camaras fisicas, con un suelo de peor tarea de 80% frente a 60% y 70%.

Es un modelo de nicho, orientado a investigacion en robotica y a pipelines de LeRobot, no a proposito general de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en SmolVLA; backbone transformer con codificador visual y cabeza de acciones; no disponible el detalle exacto de capas |
| Parametros totales | 450.046.176 (~450M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas documentadas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `lerobot/smolvla_base` (450M) sobre el dataset `lerobot/libero`, subconjunto `libero_object` con 454 episodios y 1,86 horas de datos de simulacion. La arquitectura es la de SmolVLA: un modelo de vision-lenguaje-accion que toma observaciones visuales e instrucciones y predice acciones de manipulacion, integrado en el ecosistema LeRobot.

La innovacion tecnica clave no esta en el backbone sino en el preprocesado de observacion: se usa solo la camara fija `agentview` y un modulo software `equifuse.CalibratedSoftWrist` (5 lineas de codigo) que, a partir de la cinematica directa 3D del robot y un modelo pinhole con los parametros de la camara MuJoCo (`cam_pos`, `cam_xmat`, `fovy`), genera un recorte virtual de 256x256 con radio de 0,16 m que se inyecta en el slot `camera2` de SmolVLA. Asi se simula una camara de muneca sin camara fisica, ni en entrenamiento ni en despliegue. No se documenta el uso de RLHF, DPO ni datos de texto adicionales.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales e instrucciones de tarea.
- Control de brazo robotico en 10 tareas de LIBERO-Object (manipulacion de objetos como zumo de naranja, mantequilla, sopa de letras, leche, etc.).
- Inferencia con una sola camara fija mediante el recorte virtual de EquiFuse, sin camara de muneca fisica.
- Integracion nativa con LeRobot (`lerobot` como libreria) y con el plugin open source `equifuse`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes multi-paso, vision general ni audio.

## Casos de uso

- Investigacion en manipulacion robotica simulada: evaluar politicas VLA en LIBERO-Object con un presupuesto de hardware minimo (una sola GPU T4) y sin camara de muneca, replicando el benchmark de 300 rollouts emparejados.
- Reduccion de coste de hardware en robots reales: desplegar un brazo con una unica camara fija y obtener observaciones equivalentes a eye-in-hand mediante `CalibratedSoftWrist`, evitando el coste y el cableado de una camara de muneca.
- Auditoria de datasets de robotica: usar `equifuse.score_episode_motion` para medir la proporcion de frames estaticos y de gran desplazamiento en datasets como `lerobot/libero` frente a video egocentrico humano, y decidir que datos merecen entrenamiento.
- Prototipado rapido en Colab: el notebook de 1 clic en T4 permite reproducir el fine-tune y la evaluacion sin infraestructura propia.
- Linea base para comparativas de metodos de observacion: el modelo sirve como referencia controlada (mismos pesos base, mismo presupuesto de entrenamiento, mismas semillas) para medir el efecto de anadir o quitar camaras.
- Integracion en pipelines LeRobot: cargar el checkpoint con `lerobot` y sustituir la camara de muneca por el recorte virtual en el bucle de control, manteniendo el resto del pipeline de inferencia.

## Benchmarks y rendimiento

Evaluacion controlada de 3 brazos, 300 rollouts emparejados en LIBERO-Object (10 tareas x 10 episodios = 100 rollouts por brazo, `n_action_steps=10`, semillas y estados iniciales identicos, mismos pesos base y presupuesto de entrenamiento, una GPU T4):

| Brazo (`lerobot/smolvla_base`, 450M) | Camara de muneca fisica | Rollouts emparejados | IC 95% Wilson | Peor tarea |
|---|---|---|---|---|
| Arm A: solo camara fija (`agentview`) | 0 | 84,0% (84/100) | 75,6% – 89,9% | 60% (`orange juice`) |
| Arm C: dos camaras oficiales con muneca fisica | 1 fisica | 84,0% (84/100) | 75,6% – 89,9% | 70% (`milk`) |
| Arm B (este modelo): fija + EquiFuse | 0 | 90,0% (90/100) | 82,6% – 94,5% | 80% (8/10 tareas >= 90%) |

- Estabilidad por tarea: gana o empata en 8/10 tareas (5W-3T-2L) frente a ambos brazos; +30 pp en `orange juice` (60% -> 90%) y +20 pp en `butter` y `alphabet soup` (70% -> 90%).
- Significacion estadistica: McNemar exacto p = 0,286 (B vs A, 14-8) y p = 0,263 (B vs C, 13-7); paridad sin hardware con ventaja direccional de +6,0 pp y suelo de peor tarea +20 pp mas alto.

Auditoria de movimiento Stage-0 (horizonte de 1,6 s):

| Dataset | Frames estaticos (<2 cm) | Frames de gran alcance (>=8 cm) | Desplazamiento medio |
|---|---|---|---|
| `lerobot/libero` (`libero_object`, 1,86 h) | 2,6% | 79,7% | 12,45 cm |
| Video egocentrico humano (`Gen-HumanEgo`, 7,50 h) | 47,4% (18x mayor) | 17,8% (4,5x menor) | 4,68 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros en safetensors (repo de 0,9 GB), la inferencia en fp16 cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: el autor evalua en una unica GPU T4; cualquier GPU con >=8 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia.
- Cabe en GPU consumer: si, incluida T4 en Colab.
- Opciones de despliegue: libreria `lerobot` (carga nativa del checkpoint) y plugin `equifuse` (`pip install "git+https://github.com/OpenFindings/equifuse.git"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO-Object | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smolvla-libero-object-equifuse` (este) | 450M | no disponible | 90,0% (100 rollouts, 0 camaras de muneca) | Apache-2.0 | Hugging Face + GitHub |
| `lerobot/smolvla_base` (base, Arm A solo camara fija) | 450M | no disponible | 84,0% (100 rollouts) | Apache-2.0 | Hugging Face |
| `lerobot/smolvla_base` + camara de muneca fisica (Arm C) | 450M | no disponible | 84,0% (100 rollouts) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento se mide en simulacion (LIBERO-Object, MuJoCo); no hay evidencia de transferencia a robot real.
- La mejora de +6,0 pp sobre los brazos de control no alcanza significacion estadistica con n=100 rollouts (p = 0,286 y 0,263); debe interpretarse como ventaja direccional, no como superioridad demostrada.
- El recorte virtual de EquiFuse depende de la calibracion exacta de la camara (`cam_pos`, `cam_xmat`, `fovy`) y de la cinematica directa del robot; errores de calibracion degradaran la observacion.
- El modelo esta especializado en 10 tareas de `libero_object`; no se documenta generalizacion a otras tareas, objetos o entornos.
- No se documentan sesgos, capacidades linguisticas ni comportamiento fuera de la tarea de manipulacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones; verificar antes de produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recien publicado y poco validado por terceros.
- El modulo `equifuse` se instala desde GitHub (no desde PyPI), lo que introduce riesgo de reproducibilidad si el repositorio cambia.

## Enlaces

- Hugging Face: https://huggingface.co/dataclue-ai/smolvla-libero-object-equifuse
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Plugin EquiFuse (GitHub): https://github.com/OpenFindings/equifuse
- Notebook Colab: https://colab.research.google.com/github/OpenFindings/equifuse/blob/main/examples/colab_smolvla_libero_equifuse.ipynb
- Monografia OpenFindings: https://openfindings.org/papers/or:2026:898944d5
- Sitio del autor: https://dataclue.app
