# aasivas/Parvulus

## Resumen

Parvulus es un modelo de accion para manipulacion robotica (World Action Model, WAM) de escala reducida, concretamente 9,97 millones de parametros, publicado por el usuario aasivas en Hugging Face bajo el identificador `aasivas/Parvulus`. Su proposito es predecir acciones continuas de control para un brazo robotico a partir de observaciones visuales (vista principal y vista de muneca) y una descripcion textual de la tarea, resolviendo el problema de la imitacion de politicas en entornos de manipulacion como el benchmark LIBERO.

El modelo se entrena desde cero, sin partir de un VLM preentrenado ni de un backbone de video, y emplea flow matching para generar trozos de accion (action chunking). La familia incluye tres checkpoints con exactamente la misma arquitectura de 9,97 M de parametros (aproximadamente 38 MB en FP32): la version base `Parvulus`, `Parvulus-Post` tras postentrenamiento con DAgger guiado, y `Parvulus-Post-SelfDistill` con autodestilacion y weight souping.

Su relevancia radica en la relacion entre rendimiento y coste: con tres ordenes de magnitud menos de parametros que las VLA basadas en Llama-2-7B o Qwen3-VL-4B, el checkpoint autodestilado reporta un 99,14 % en LIBERO-40 y un 821 Hz (9,75 ms por chunk) con un motor propio en C++/CUDA sobre una unica GPU de gama empresarial baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World Action Model (WAM) basada en flow matching con action chunking; transformer no especificado en detalle |
| Parametros totales | 9,97 M (~38 MB en FP32); el conteo de parametros del repo aparece marcado como no verificado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada conformada por imagenes de camara agentview y eye-in-hand, descripcion de tarea y posicion del efector final) |
| Tipos de cuantizacion | no disponible; el autor documenta ejecucion en FP32 |
| Idiomas soportados | ingles (`en`) para la descripcion textual de tareas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en PyTorch; exponible tambien como runtime propio C++/CUDA y con conversion opcional a ONNX en el script de preparacion |

## Arquitectura y entrenamiento

Parvulus es un World Action Model de 9,97 M de parametros entrenado integramente desde cero, sin VLM ni modelo de video preentrenado como base. Genera acciones continuas mediante flow matching, una formulacion de modelos generativos que integra un campo vectorial aprendido con pasos de Euler (la inferencia de ejemplo usa `num_ode_steps=10`). El control se realiza por chunking de acciones: cada llamada produce un bloque de acciones consecutivas en lugar de un unico vector, lo que amortiza la inferencia y reduce la latencia de control. La entrada combina la imagen de camara principal (`agentview_image`), la imagen de la camara de muneca (`robot0_eye_in_hand_image`), una descripcion textual de la tarea y, en la version autodestilada, la posicion del efector final (`eef_pos`) como senal propioceptiva.

El entrenamiento parte de datos de imitacion del benchmark LIBERO. Sobre el checkpoint base se aplica postentrenamiento mediante Frontier Guided DAgger, que produce `Parvulus-Post`. El checkpoint `Parvulus-Post-SelfDistill` anade autodestilacion filtrada por limpieza y weight souping, entrenando estrictamente con rollouts propios sobre LIBERO-130, sin datos de LIBERO-Plus ni LIBERO-PRO. Ademas incorpora decodificacion de prueba escalada sin oraculo (`km2_stall_ramp`): seleccion por mayoria de clusters 2-means con K=16 y ruido 1,20, junto con una rampa de estancamiento protegida por home-park que escala de 1,35 a 1,65 y 2,00. Esta estrategia se activa automaticamente al cargar `parvulus-post-selfdistill` y puede desactivarse con `use_km2_stall_ramp=False` para inferencia simple con K=1.

## Capacidades

- Generacion de acciones continuas para manipulacion robotica en tareas de recogida, colocacion y apilado sobre el benchmark LIBERO.
- Control por chunks de accion (action chunking) con flow matching y decodificacion ODE de 10 pasos.
- Condicionamiento multimodal: dos vistas de camara (principal y de muneca), descripcion textual de la tarea y posicion del efector final.
- Estrategia de inferencia `km2_stall_ramp` con K=16 y rampa de estancamiento sin oraculo, activada por defecto en el checkpoint autodestilado.
- Ejecucion en dos backends: PyTorch (`infer.py`, `parvulus.py`) y motor independiente C++/CUDA (`c_engine`, `parvulus_runtime.py`).
- Soporte de `use_kv_cache=True` durante la inferencia para acelerar la generacion del chunk.
- No dispone de capacidades de vision general, dialogo, generacion de codigo, tool calling ni razonamiento multi-paso fuera del dominio de control.

## Casos de uso

- Investigacion en imitacion robotica sobre LIBERO: el modelo sirve como linea base ligera para comparar tecnicas de postentrenamiento (DAgger, autodestilacion) con un coste computacional minimo, gracias a sus 9,97 M de parametros.
- Control de robot real o simulado con requisitos de alta frecuencia: el motor C++/CUDA reporta 9,75 ms por chunk (821 Hz), suficiente para bucles de control de manipulado en robotica colaborativa.
- Despliegue en GPU de gama empresarial baja: al requerir aproximadamente 38 MB en FP32, cabe en GPUs de entrada o incluso en sistemas embebidos con aceleracion CUDA, lo que facilita prototipos sobre hardware barato.
- Evaluacion comparativa de politicas en LIBERO-40 y LIBERO-130: los scripts `eval_libero.py` y `eval_benchmark_parallel.py` permiten medir tasa de exito de forma paralela con backend PyTorch o CUDA puro.
- Caracterizacion de robustez y generalizacion fuera de distribucion: los resultados en LIBERO-Plus (50,00 %) y LIBERO-PRO (27,97 %) lo convierten en una referencia para estudiar la degradacion de politicas de imitacion en escenarios perturbados.
- Experimentos de destilacion y souping de pesos en modelos pequenos: la composicion del checkpoint autodestilado (filtrado por limpieza, weight souping) ofrece un procedimiento replicable para modelos de escala millonaria.
- Integracion en pipelines de investigacion en robotica con evaluacion automatizada: tareas descritas en ingles y observaciones de camara estructuradas permiten lanzar rollouts por lotes con `--num_trials` y semillas repetidas.

## Benchmarks y rendimiento

| Modelo | Parametros | Tipo | Base | Spatial | Object | Goal | Long (L10) | Avg |
|---|---|---|---|---|---|---|---|---|
| LaST-R1 (arXiv:2604.28192) | ~4 B+ | VLA + Latent WAM | Qwen3-VL-4B + pretentrenamiento robotico | 99,8 % | 100,0 % | 100,0 % | 99,8 % | 99,9 % |
| Online SRPO (arXiv:2511.15605) | 7,0 B | VLA | OpenVLA-OFT (Llama-2-7B) | 98,8 % | 100,0 % | 99,4 % | 98,6 % | 99,2 % |
| Parvulus-Post-SelfDistill (6 semillas) | 9,97 M | WAM (flow) | Desde cero, autodestilado | 99,44 % | 100,00 % | 99,06 % | 98,07 % | 99,14 % (3 semillas: 99,20 %) |
| SimpleVLA-RL (arXiv:2509.09674) | 7,0 B | VLA | OpenVLA-OFT (Llama-2-7B) | 99,4 % | 99,1 % | 99,2 % | 98,5 % | 99,1 % |
| pi-0.5 + MoH (arXiv:2511.19433) | 3,0 B | VLA (flow) | pi-0.5 (PaliGemma-3B + pretentrenamiento robotico) | 98,8 % | 100,0 % | 98,8 % | 98,4 % | 99,0 % |
| LaST 1.0 (arXiv:2611.23974) | >1,7 B (MoE) | WAM latente | Qwen3-1.7B + pretentrenamiento robotico | 98,5 % | 99,8 % | 99,1 % | 98,5 % | 99,0 % |
| SaiVLA-0 (arXiv:2603.08124) | ~3,0 B | VLA | GR00T-N1.5 / Eagle2.5 congelado | 99,8 % | 100,0 % | 98,2 % | 97,8 % | 99,0 % |
| DreamWAM (arXiv:2608.04996) | ~5 B+ | WAM (difusion de video) | Wan2.2-5B + RAFT/DA3/DINOv2 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resultados adicionales reportados por el autor:

- `Parvulus-Post-SelfDistill`: 99,14 % ± 0,16 % en LIBERO-40 (6 semillas, N = 12.000 rollouts); 99,20 % con las 3 semillas originales; 98,35 % once / 95,98 % at-end en las 130 tareas de LIBERO; 50,00 % en LIBERO-Plus completo (+3,33 % frente a `Parvulus-Post`); 27,97 % en LIBERO-PRO completo (+1,40 %).
- `Parvulus` (base): 90,88 % ± 0,37 % en LIBERO-40 (N = 6.000 rollouts).
- `Parvulus-Post`: 98,85 % ± 0,25 % en LIBERO-40; 97,78 % en ALL-130.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 38 MB en FP32 para los pesos, segun el propio autor; el dato del recuento de parametros del repo aparece marcado como no verificado, por lo que la cifra debe tratarse como declarada por el autor.
- GPU recomendadas: el autor reporta ejecucion a 821 Hz (9,75 ms por chunk) sobre una unica GPU de gama empresarial baja en su motor C++/CUDA. No documenta modelos concretos de GPU.
- GPU de consumo: cabe con holgura en cualquier GPU NVIDIA con soporte CUDA, pero el autor no especifica modelos exactos como RTX 4090 o similares.
- Opciones de despliegue: PyTorch (`infer.py` con `ParvulusInference`, `parvulus.py`), motor independiente C++/CUDA (`c_engine`, `libparvulus.so`, wrapper Python `parvulus_runtime.py`), y exportacion opcional a ONNX mediante `prepare_runtime.py`.
- Latencia y throughput: 9,75 ms por chunk y 821 Hz con 10 pasos de Euler en el motor C++/CUDA; en PyTorch no se reportan cifras de latencia.

## Comparativa con modelos similares

| Aspecto | Parvulus-Post-SelfDistill | Online SRPO | pi-0.5 + MoH | LaST 1.0 |
|---|---|---|---|---|
| Parametros | 9,97 M | 7,0 B | 3,0 B | >1,7 B (MoE) |
| Contexto/entrada | Dos imagenes + texto + efector final | VLM de 7 B | PaliGemma-3B | Qwen3-1.7B |
| LIBERO-40 Avg | 99,14 % (6 semillas) | 99,2 % | 99,0 % | 99,0 % |
| Pretentrenamiento | Desde cero | OpenVLA-OFT (Llama-2-7B) | pi-0.5 | Qwen3-1.7B |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Disponibilidad | Checkpoints en Hugging Face | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

El modelo compite en tasa de exito con VLA de miles de millones de parametros a un coste dos a tres ordenes de magnitud menor, pero lo hace sobre un dominio acotado (LIBERO con remuestreo de tareas) y sin pretentrenamiento generalista.

## Limitaciones y advertencias

- Dominio restringido: el modelo es un controlador de manipulacion para el entorno LIBERO; no es un VLM y no mantiene conversaciones ni generacion abierta.
- Solo ingles: la unica lengua declarada es `en`, aplicado a la descripcion textual de tareas.
- Generalizacion fuera de distribucion limitada: aunque en LIBERO-Plus alcanza 50,00 % y en LIBERO-PRO 27,97 %, su rendimiento en escenarios perturbados cae frente al 99,14 % de LIBERO-40.
- Conteo de parametros no verificado: Hugging Face marca el recuento de parametros como sin verificar, por lo que el 9,97 M declarado en la model card debe validarse antes de sacar conclusiones sobre coste computacional.
- Resultados dependientes de la configuracion de inferencia: la tasa alta de LIBERO-40 depende de `km2_stall_ramp` con K=16, rampa de estancamiento y `eef_pos`; desactivarlo cambia el comportamiento por defecto a inferencia simple con K=1.
- Riesgo de sobreajuste al benchmark: los tres checkpoints reportan cifras altas solo en LIBERO y variantes; no hay evidencia publicada en dominios distintos.
- Licencia Apache 2.0 permite uso comercial, pero no se documenta soporte ni mantenimiento oficial, y el numero de descargas (139) y likes (0) sugiere un proyecto en etapas iniciales.
- Autor no institucional: el repositorio pertenece a un usuario individual (`aasivas`), sin afiliacion corporativa ni revisión por pares anunciada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aasivas/Parvulus
- Referencias arxiv citadas en el repo (todas marcadas como `arxiv:XXXX` en las etiquetas): 2611.37870, 2604.28192, 2511.15605, 2509.09674, 2511.19433, 2611.23974, 2603.08124, 2608.04996, 2610.07922, 2601.16163, 2601.21998, 2510.25889, 2510.10274, 2603.16666, 2509.09372, 2502.19645; no se incluyen URLs completas en la informacion proporcionada.
- No se proporcionan enlaces adicionales a demos, blogs o repositorios aparte del propio repositorio de Hugging Face.
