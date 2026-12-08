# learner1119/gr00t-n1.7-posco-tray-dart-mujoco-r2

## Resumen

gr00t-n1.7-posco-tray-dart-mujoco-r2 es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo base es un modelo vision-language-action (VLA) de 3.000 millones de parametros disenado para control de robots manipuladores; este ajuste lo especializa en una tarea concreta de manipulacion bimanual sobre una mesa: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda, en el contexto de tareas POSCO (acero).

El entrenamiento se realizo sobre un dataset propio de 100 episodios generados en MuJoCo a 10 fps, con datos DART A (2-3 empujes fuera de trayectoria por episodio) para aumentar la robustez frente a perturbaciones. Se trata de un experimento de investigacion reproducible (seed 43, 20.000 pasos, checkpoints cada 5.000) mas que de un modelo listo para produccion: no tiene descargas ni likes, no declara licencia y sus ficheros de configuracion apuntan a rutas de servidor internas.

La relevancia de esta ficha es doble: por un lado documenta el estado del arte en ajuste fino de VLA fundacionales para tareas industriales concretas; por otro, sirve de ejemplo practico de como adaptar GR00T N1.7 con un dataset pequeno de simulacion y un solo acelerador B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7; backbone VLM Cosmos-Reason2-2B congelado mas cabezas de accion |
| Parametros totales | 3.000 millones (modelo base GR00T N1.7-3B; el ajuste no modifica el tamano) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el backbone VLM es multimodal texto-imagen; el modelo final opera sobre instrucciones y observaciones visuales) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Horizonte de accion | 30 pasos |
| Estado y accion | 54 articulaciones (ambos brazos y ambas manos), valores absolutos |
| Camaras de entrada | cam_head, cam_wrist_left, cam_wrist_right |
| Frecuencia de datos | 10 fps |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GR00T N1.7: un backbone vision-language (en este caso Cosmos-Reason2-2B) que procesa imagenes de camaras e instrucciones en lenguaje natural, acoplado a un modulo de generacion de acciones que produce comandos de control a partir del estado del robot. En este ajuste se congelan tanto el VLM como el codificador visual, de modo que solo se entrenan las cabezas de accion y las capas de adaptacion; se usa una etiqueta de embodiment NEW_EMBODIMENT para indicar la configuracion fisica concreta (dos brazos, dos manos, 54 articulaciones).

El entrenamiento se realizo durante 20.000 pasos con seed 43, learning rate 1e-4, warmup 0.05, weight decay 1e-5 y batch global de 32, guardando checkpoints cada 5.000 pasos. El dataset es `learner1119/posco_square_cylinder_tray_mp_dart_mujoco`: 100 episodios renderizados en MuJoCo a 10 fps con datos DART A (2-3 empujes fuera de trayectoria por episodio) para mejorar la recuperacion ante perturbaciones. Todo el entrenamiento se ejecuto en una unica NVIDIA B200 compartida entre tres ejecuciones, usando el codigo de la rama n1.7-doyoung-h100 del repositorio KimDoYoung1997/Isaac-GR00T. Los checkpoints son solo del modelo (sin estado del optimizador).

## Capacidades

- Control bimanual de robot manipulador: genera acciones de 54 articulaciones (ambos brazos y ambas manos) en valores absolutos con horizonte de 30 pasos.
- Percepcion visual multi-camara: consume tres flujos de imagen simultaneos (camara de cabeza y dos camaras de muneca).
- Ejecucion de instrucciones en lenguaje natural para tareas de pick-and-place sobre bandejas.
- Recuperacion ante perturbaciones: el entrenamiento con datos DART A le permite corregir trayectorias tras empujes fuera de la ruta prevista.
- Generalizacion limitada a la tarea POSCO de bandejas (saggar cuadrado a la derecha, cilindro gris a la izquierda).
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, audio ni vision generalista mas alla del uso como backbone VLA.

## Casos de uso

- Investigacion en manipulacion bimanual: reproducir el experimento con el dataset y la configuracion publicados para estudiar el efecto de datos DART en la robustez de politicas VLA.
- Prototipado de tareas pick-and-place industriales: usar el modelo como punto de partida para clasificar piezas (saggar, cilindro) y depositarlas en bandejas designadas en un entorno simulado MuJoCo.
- Evaluacion de fine-tuning de VLA fundacionales: comparar este ajuste (backbone congelado, 20.000 pasos, un B200) con variantes entrenadas en H100 para medir sensibilidad al hardware.
- Generacion de datos sinteticos de robotica: emplear las trayectorias generadas como referencia para aumentar datasets de imitacion en simulacion.
- Benchmark de robustez ante perturbaciones: los datos DART permiten medir la tasa de recuperacion del modelo cuando un agente externo desplaza las piezas fuera de la ruta.
- Docencia y divulgacion: ejemplo completo y reproducible de pipeline GR00T N1.7 (modality config, modality.json, checkpoints) para cursos de robotica con aprendizaje profundo.
- Pruebas de sim-a-real: validar en MuJoCo la politica antes de transferirla a un manipulador fisico de dos brazos con pinzas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 12,6 GB en safetensors; en precision nativa (bf16/fp16) se requiere aproximadamente 12-13 GB de VRAM para los pesos, mas memoria para las activaciones del backbone VLM y los tres flujos de camara.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100 40/80 GB, H100; para inferencia en bf16 una RTX 4090 de 24 GB es suficiente para los pesos, aunque el margen para contexto y vision es ajustado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: el autor referencia el codigo de Isaac-GR00T (rama n1.7-doyoung-h100); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no estan pensados para modelos VLA con cabezas de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-dart-mujoco-r2 | 3.000 M (base) | no disponible | Manipulacion bimanual POSCO (simulacion MuJoCo) | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3.000 M | no disponible | VLA fundacional generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Otros VLA de tamano similar (p. ej. RT-2, OpenVLA) | 2.000-7.000 M | no disponible | Manipulacion robotica generalista | no disponible en la informacion | Repositorios publicos |

La comparacion cuantitativa de rendimiento no esta disponible: el autor no publica metricas de exito ni comparaciones con el modelo base.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion sin validacion externa: 0 descargas y 0 likes, sin resultados de benchmarks ni tasas de exito publicadas.
- Especializacion extrema: solo cubre la tarea POSCO de bandejas en MuJoCo; no generaliza a otras tareas, objetos o morfologias sin reentrenamiento.
- Dependencia de rutas internas: `config.json` y `processor_config.json` referencian el backbone por una ruta de servidor; es necesario sustituirla por `nvidia/Cosmos-Reason2-2B` o una copia local.
- Entrenado en simulacion: no hay evidencia de transferencia sim-a-real; el gap de dominio puede degradar el rendimiento en un robot fisico.
- Riesgo de alucinacion visual: como VLA basado en VLM, puede generar acciones incoherentes ante escenas fuera de distribucion (iluminacion, oclusiones, objetos distintos).
- Sesgos: no documentados; el dataset de 100 episodios es pequeno y puede sobrerrepresentar condiciones concretas de la simulacion.
- Checkpoints sin estado del optimizador: no permiten reanudar el entrenamiento exactamente desde el punto guardado.
- Fecha de creacion futura (2026-12-08) en los metadatos de Hugging Face: conviene verificar la integridad y procedencia de los ficheros antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-dart-mujoco-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_mujoco
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio de codigo (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
- Repositorio oficial Isaac-GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
