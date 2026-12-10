# learner1119/gr00t-n1.7-posco-round-dart-mujoco-v4-50k-s43

## Resumen

gr00t-n1.7-posco-round-dart-mujoco-v4-50k-s43 es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7 de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo base, `nvidia/GR00T-N1.7-3B`, es una politica visomotora (vision-language-action, VLA) de aproximadamente 3.000 millones de parametros que combina un backbone vision-language con un cabezal de difusion para generar acciones motoras. Este checkpoint concreto se ha entrenado sobre tareas industriales de manipulacion con dos brazos en un entorno simulado MuJoCo.

El ajuste se centra en dos tareas de la factoria POSCO: la mano derecha coloca el saggar cuadrado en la bandeja derecha y la mano izquierda coloca el saggar redondo (un cuenco pequeno) en la bandeja izquierda. El entrenamiento usa el dataset `learner1119/posco_square_round_tray_mp_dart_mujoco`, con 150 episodios (75 por tarea) de imagenes MuJoCo a 10 fps, y aplica aumentacion DART A (2-3 empujones fuera de la trayectoria por episodio) para mejorar la robustez frente a perturbaciones.

El modelo es relevante como ejemplo de adaptacion de un VLA fundacional a una celula de trabajo concreta mediante ajuste fino con backbone congelado, y como referencia practica para quienes trabajan con GR00T en simulacion. Es un artefacto de investigacion de un autor individual, sin licencia declarada ni resultados de benchmarks publicados, por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7; backbone vision-language Cosmos-Reason2-2B con cabezal de generacion de acciones (difusion) |
| Parametros totales | no disponible (el modelo base se denomina GR00T-N1.7-3B, ~3.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 pasos (action horizon 30) |
| Espacio de estado y accion | 54 articulaciones (ambos brazos y ambas manos, valores absolutos) |
| Camaras de entrada | cam_head, cam_wrist_left, cam_wrist_right |
| Tamano del repositorio | 12,6 GB |
| Checkpoints | 50.000 pasos, cada 10.000 (`checkpoint-<step>/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7, un modelo fundacional de robotica de tipo VLA que acopla un backbone vision-language con un modulo de generacion de acciones. En este ajuste, el backbone VLM y el codificador de vision permanecen congelados, y solo se entrena la parte correspondiente a la politica de acciones. La configuracion de modalidad se define en `gr00t_ffw_sh5_posco_h30_config.py` y el `modality.json` debe colocarse en `meta/` del dataset. Los ficheros `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor, que debe sustituirse por `nvidia/Cosmos-Reason2-2B` o una copia local.

El entrenamiento se realizo durante 50.000 pasos con semilla 43, learning rate 1e-4, warmup 0.05, weight decay 1e-5 y batch global de 32, sobre una unica NVIDIA B200, usando el codigo de la rama `n1.7-doyoung-h100` del repositorio `KimDoYoung1997/Isaac-GR00T` con los mismos ajustes que ejecuciones previas en H100. La etiqueta de embodiment es `NEW_EMBODIMENT`. El dataset contiene 150 episodios de imagenes MuJoCo a 10 fps, con objetos distribuidos sobre una rejilla de 5 x 5 de su area, y aumentacion DART A con 2-3 empujones fuera de trayectoria por episodio. Los checkpoints son solo del modelo (sin estado del optimizador).

## Capacidades

- Generacion de acciones motoras para control de dos brazos y dos manos (54 articulaciones) a partir de observaciones visuales de tres camaras.
- Manipulacion bimanual de objetos: colocacion de un saggar cuadrado en la bandeja derecha y de un saggar redondo en la bandeja izquierda.
- Percepcion visual multimodal con backbone Cosmos-Reason2-2B (imagenes de cabeza y de ambas munecas).
- Prediccion de secuencias de accion con horizonte de 30 pasos.
- Robustez ante perturbaciones gracias al entrenamiento con aumentacion DART A.
- Generalizacion limitada a variaciones de posicion de objetos dentro de la rejilla 5 x 5 del dataset.
- No se documenta soporte de tool calling, agentes multi-paso, thinking mode, audio ni capacidades multilingues de texto.

## Casos de uso

- Investigacion en manipulacion bimanual simulada: sirve como politica de referencia para reproducir tareas de colocacion de objetos en MuJoCo y comparar variantes de ajuste fino de GR00T N1.7.
- Generacion de datos sinteticos y evaluacion de politicas: el checkpoint puede desplegarse en el simulador para generar rollouts y medir tasas de exito antes de transferir a hardware real.
- Estudio de robustez ante perturbaciones: al haberse entrenado con DART A, permite analizar la recuperacion de la politica frente a empujones fuera de trayectoria.
- Prototipado de celulas industriales de clasificacion de piezas: la tarea de separar saggar cuadrado y redondo en bandejas distintas es representativa de operaciones de picking y sorting en linea de produccion.
- Base para nuevos ajustes finos: los checkpoints intermedios (cada 10.000 pasos) permiten estudiar la curva de aprendizaje y reutilizar el modelo como inicializacion en tareas similares.
- Docencia y formacion en VLA: ejemplo completo de pipeline de ajuste fino (dataset, configuracion de modalidad, hiperparametros) reproducible con el codigo de Isaac-GR00T.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors y el modelo base se denomina 3B, por lo que en precision completa (fp32) se situaria en torno a 12 GB de pesos y en bf16 en torno a 6 GB, a lo que hay que sumar el backbone Cosmos-Reason2-2B y las activaciones.
- GPU de entrenamiento documentada: una NVIDIA B200; las ejecuciones previas de referencia se hicieron en H100.
- GPU recomendadas para inferencia: A100, H100, B200; en consumer GPU el modelo podria intentarse en RTX 4090 (24 GB) en bf16, aunque no se documenta.
- Opciones de despliegue: el modelo esta pensado para ejecutarse con el codigo de Isaac-GR00T (repositorio `KimDoYoung1997/Isaac-GR00T`, rama `n1.7-doyoung-h100`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-round-dart-mujoco-v4-50k-s43 | no disponible (base ~3B) | no disponible | VLA bimanual en MuJoCo | no disponible | Hugging Face (autor individual) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3B | no disponible | VLA fundacional de robotica | no disponible en la informacion | Hugging Face (NVIDIA) |
| OpenVLA | ~7B | no disponible | VLA de proposito general | no disponible en la informacion | Hugging Face |
| pi0 (Physical Intelligence) | no disponible | no disponible | VLA de control robotico | no disponible en la informacion | no disponible |

La comparativa se limita a la categoria VLA; los datos de los modelos alternativos no estaban incluidos en la informacion proporcionada y deben verificarse en sus fichas respectivas.

## Limitaciones y advertencias

- Modelo de investigacion de un autor individual, sin licencia declarada: no se puede asumir permiso de uso comercial.
- Entrenado exclusivamente en simulacion MuJoCo; no hay evidencia de transferencia a hardware real ni de robustez ante condiciones de iluminacion, camaras o fisica distintas.
- El dataset es muy reducido (150 episodios, 75 por tarea) y los objetos solo se distribuyen sobre una rejilla 5 x 5, lo que limita la generalizacion espacial.
- Las rutas del backbone en `config.json` y `processor_config.json` apuntan a un servidor; es obligatorio reconfigurarlas antes de usar el modelo.
- Los checkpoints no incluyen estado del optimizador, por lo que no permiten reanudar el entrenamiento de forma exacta.
- Riesgo de sobreajuste a la tarea y al embodiment concreto (`NEW_EMBODIMENT`); no se documenta su comportamiento en otras tareas.
- No hay resultados de benchmarks ni evaluaciones cuantitativas publicadas que respalden el rendimiento.
- Riesgo de alucinacion de acciones no aplicable en el sentido textual, pero si de generar trayectorias invalidas fuera de la distribucion de entrenamiento.
- Idiomas y sesgos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-round-dart-mujoco-v4-50k-s43
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_dart_mujoco
- Repositorio de codigo (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
- Backbone vision-language: https://huggingface.co/nvidia/Cosmos-Reason2-2B
