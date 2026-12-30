# k1000dai/act_openarm_make_a_cup_pyramid_20261230

## Resumen

`k1000dai/act_openarm_make_a_cup_pyramid_20261230` es una política de imitación basada en ACT (Action Chunking Transformer) entrenada con la librería LeRobot para el robot bimanual OpenArm v2.0, desarrollado por Enactic. La política resuelve una tarea concreta de manipulación: construir una pirámide de vasos ("make a cup pyramid") a partir de demostraciones teleoperadas. No es un modelo de lenguaje: es un modelo de robótica que consume observaciones conjuntas y tres cámaras RGB y emite comandos de posición articular.

El entrenamiento se realizó sobre 25 episodios teleoperados correctos (24.328 fotogramas a 30 fps, aproximadamente 13,5 minutos de datos) del conjunto `k1000dai/openarm_make_a_cup_pyramid_20261230_act`, con 120.000 pasos de optimización (157,8 épocas) en una NVIDIA GH200 120 GB. El checkpoint final alcanza una pérdida L1 de 0,031 y un error absoluto medio de 0,0061 rad en el brazo derecho a 10 pasos de horizonte en validación abierta sobre los propios datos de entrenamiento.

Su relevancia es acotada pero útil para la comunidad robótica: sirve como ejemplo reproducible de una política bimanual ACT 16-dimensional con tres cámaras y despliegue mediante servidor de políticas, aunque el autor indica explícitamente que aún no ha sido evaluada en el robot real. Los pesos ocupan unos 0,2 GB y suman 51.689.104 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con vision backbone ResNet18 (pesos ImageNet1K_V1), variante VAE (`use_vae=true`, `kl_weight=10.0`) |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica; ventana de observación de una sola imagen por cámara y chunk de acción de 100 pasos (`n_action_steps=100`) a 30 fps |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico; no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Entradas y salidas:

| Elemento | Detalle |
|---|---|
| `observation.state` | 16 dimensiones float32: brazo derecho (7 articulaciones + pinza) y brazo izquierdo (7 articulaciones + pinza), en radianes |
| `observation.images.head` | RGB 480x300 |
| `observation.images.wrist_left` | RGB 480x300 |
| `observation.images.wrist_right` | RGB 480x300 |
| `action` | 16 posiciones articulares comandadas con el mismo orden, en chunks de 100 pasos |

## Arquitectura y entrenamiento

ACT es un transformer de decodificación condicionada por un token de estilo latente (VAE) que predice bloques de acciones contiguas, en lugar de una sola acción por paso. La política usa ResNet18 preentrenada en ImageNet como backbone visual sobre las tres cámaras (cabeza y dos muñecas), fusiona las características con el estado articular de 16 dimensiones y genera 100 acciones futuras por inferencia. El componente VAE con `kl_weight=10.0` pretende modelar la variabilidad multimodal de las demostraciones de teleoperación.

El entrenamiento se ejecutó con LeRobot 0.6.1, `batch_size=32`, `optimizer_lr=1e-5` y `optimizer_lr_backbone=1e-5`, durante 120.000 pasos (3,84 millones de muestras, 157,8 épocas) sobre una NVIDIA GH200 120 GB con una tasa aproximada de 12,0 pasos/s y unas 2,8 h de tiempo de GPU. La pérdida total bajó de 0,107 en el paso 10.000 a 0,031 en el paso 120.000, con la componente KL en 0,000. No se especifica composición del dataset más allá de los 25 episodios de la tarea, ni se menciona RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de comandos de posición para 16 grados de libertad en configuración bimanual (OpenArm v2.0).
- Percepción visual multimodal con tres cámaras RGB de 480x300: vista de cabeza y dos vistas de muñeca.
- Predicción de chunks de 100 acciones a 30 fps, lo que permite un control a frecuencia efectiva de 30 Hz con replanificación.
- Ejecución de una única tarea especializada: construcción de una pirámide de vasos.
- No dispone de generación de texto, razonamiento simbólico, código ni matemáticas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidad multilingüe ni de procesamiento de lenguaje natural.

## Casos de uso

- Automatización de una celda de pick-and-place con OpenArm: la política recibe el estado articular y las tres cámaras y emite chunks de 100 acciones, lo que simplifica el bucle de control a una llamada de inferencia cada 100 ticks de 30 Hz.
- Punto de partida para fine-tuning en tareas bimanuales similares: el repo de 0,2 GB y los 51,7 millones de parámetros permiten reentrenar con nuevos episodios teleoperados en una sola GPU en menos de tres horas, según el coste declarado.
- Referencia para despliegue de políticas LeRobot: el código de servidor de políticas (`scripts/policy_server.py` en `xreal-robot-control`) permite integrar la política en un bucle de control remoto sin reescribir el pipeline.
- Validación de pipelines de datos robóticos: el modelo sirve para comprobar que los episodios de `openarm_make_a_cup_pyramid_20261230_lerobot` están correctamente sincronizados y normalizados, comparando el error en lazo abierto por horizonte.
- Estudio de chunking y ventanas de acción: la tabla de error por horizonte (+1 a +100 pasos) permite analizar la degradación de la predicción y elegir `n_action_steps` en función de la precisión requerida.
- Investigación en políticas bimanuales con VAE: la configuración `use_vae=true`, `kl_weight=10.0` y su evolución de pérdida KL (0,000) es un caso concreto para estudiar cuándo el latente colapsa en tareas con pocas demostraciones.

## Benchmarks y rendimiento

Los únicos datos publicados son de lazo abierto sobre los propios datos de entrenamiento (25 episodios, 300 fotogramas con `stride=80`, 19,1 ms por fotograma en GH200). Error absoluto medio `|predicted - recorded|` en radianes:

| Horizonte | Brazo derecho | Pinza derecha | Brazo izquierdo | Pinza izquierda | Peor articulación |
|---:|---:|---:|---:|---:|---|
| +1 paso | 0,0067 | 0,0055 | 0,0062 | 0,0047 | `openarm_left_joint4` (0,0102) |
| +10 pasos | 0,0061 | 0,0047 | 0,0053 | 0,0043 | `openarm_right_joint4` (0,0102) |
| +30 pasos | 0,0061 | 0,0044 | 0,0056 | 0,0053 | `openarm_right_joint4` (0,0100) |
| +60 pasos | 0,0061 | 0,0046 | 0,0053 | 0,0051 | `openarm_right_joint4` (0,0097) |
| +100 pasos | 0,0067 | 0,0057 | 0,0066 | 0,0052 | `openarm_right_joint4` (0,0105) |

Evolución del checkpoint a +10 pasos de horizonte (error en rad):

| Checkpoint | Brazo derecho | Pinza derecha | Brazo izquierdo | Pinza izquierda |
|---:|---:|---:|---:|---:|
| 40.000 | 0,0124 | 0,0095 | 0,0111 | 0,0105 |
| 60.000 | 0,0096 | 0,0074 | 0,0077 | 0,0058 |
| 80.000 | 0,0077 | 0,0067 | 0,0069 | 0,0061 |
| 100.000 | 0,0072 | 0,0047 | 0,0059 | 0,0057 |
| 120.000 | 0,0061 | 0,0047 | 0,0053 | 0,0043 |

No se han publicado resultados de benchmarks en la información disponible respecto a otras políticas, ni evaluación en lazo cerrado sobre el robot físico.

## Requisitos de hardware

- Inferencia muy ligera: 51,69 millones de parámetros y pesos en formato safetensors de 0,2 GB en fp32; en fp16/bf16 cabe en menos de 0,15 GB de VRAM.
- Latencia declarada: 19,1 ms por fotograma en una NVIDIA GH200 120 GB durante la evaluación en lazo abierto; en una GPU de consumo se espera un valor del mismo orden, aunque no se han publicado mediciones.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM; el autor usó una GH200 120 GB también para el entrenamiento (3,84 millones de muestras en ~2,8 h a 12 pasos/s).
- Cabe holgadamente en tarjetas de consumo tipo RTX 3060, RTX 4060, RTX 4090, siempre que el sistema tenga las tres cámaras RGB conectadas con la latencia necesaria para 30 fps (el cuello de botella es la captura de vídeo, no la GPU).
- Opciones de despliegue: integración nativa con LeRobot 0.6.1 (`lerobot` también soporta la exportación e inferencia con PyTorch); el autor proporciona `xreal-robot-control` con `scripts/policy_server.py` y el bucle de control. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Backends de vídeo: `video_backend=pyav` en entrenamiento.

## Comparativa con modelos similares

No se han encontrado políticas ACT bimanuales publicadas en la información disponible para comparar directamente. Como referencia arquitectónica general:

| Modelo | Enfoque | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `act_openarm_make_a_cup_pyramid_20261230` | ACT con VAE y ResNet18 para OpenArm v2.0 | 51.689.104 | 100 acciones por chunk a 30 fps | no disponible | Hugging Face (repo 0,2 GB) |
| ACT original (Zhao et al., 2023) | Action Chunking Transformer con VAE | no disponible | chunks de acción similares | MIT (según paper) | Repositorio de investigación |
| Diffusion Policy (Chi et al., 2023) | Política de difusión para manipulación | no disponible | chunks de acción | MIT (según paper) | Repositorio de investigación |
| Otras políticas LeRobot ACT | ACT configurado con `lerobot` | depende del dataset | depende del dataset | no disponible | Hugging Face |

La comparativa queda limitada a la configuración del propio repo; no hay datos de rendimiento de terceros publicados en esta ficha.

## Limitaciones y advertencias

- No evaluada en el robot real: el autor indica explícitamente "Not yet evaluated on the real robot"; todos los errores mostrados son en lazo abierto sobre datos de entrenamiento.
- Sobreajuste probable: 25 episodios y 157,8 épocas sobre el mismo conjunto; los errores de 0,006 rad en lazo abierto no son indicativos de generalización a condiciones nuevas.
- Tarea única: solo "make a cup pyramid"; no es reutilizable como política general sin fine-tuning.
- Licencia no disponible en los metadatos ni en la model card: no se puede asumir uso comercial ni redistribución sin contactar con el autor.
- Sesgos y robustez: no se documenta variabilidad de iluminación, posición inicial de los vasos, materiales o cámaras; el modelo depende de las tres vistas RGB fijas y de la resolución 480x300.
- Riesgo de alucinación en el sentido robótico: el chunking de 100 pasos puede generar trayectorias plausibles pero incorrectas si la observación se sale de la distribución de entrenamiento; no hay componente de detección de fallo ni mecanismo de recuperación.
- Restricciones de hardware/software: requiere LeRobot 0.6.1 y un sistema con tres cámaras sincronizadas a 30 fps; la latencia de captura no está evaluada.
- Dependencia de `openarm_left_joint4` y `openarm_right_joint4` como peores articulaciones (hasta 0,0105 rad de error), lo que puede ser relevante en tareas de precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k1000dai/act_openarm_make_a_cup_pyramid_20261230
- Dataset (versión ACT): https://huggingface.co/datasets/k1000dai/openarm_make_a_cup_pyramid_20261230_act
- Dataset (versión LeRobot original): https://huggingface.co/datasets/k1000dai/openarm_make_a_cup_pyramid_20261230_lerobot
- Código de despliegue (servidor de políticas): https://github.com/k1000dai/xreal-robot-control
- Librería LeRobot: https://github.com/huggingface/lerobot
- Robot OpenArm v2.0: https://github.com/enactic/openarm
