# fastforks/sapiens2-pose

## Resumen

Sapiens2 Pose es un modelo de estimacion de pose humana 2D en top-down desarrollado por Meta (2026) y empaquetado por `fastforks` como repo de model card sin pesos. Predice 308 keypoints por persona: cuerpo, pies, 2 x 21 articulaciones de mano y 238 puntos faciales (incluidos ojos, labios y dientes). Se basa en un ViT con RoPE, grouped-query attention y SwiGLU, preentrenado sobre 1.000 millones de imagenes humanas (Humans-1B) y ajustado con una cabeza de heatmaps por deconvolucion sobre Shutterstock y Goliath.

El modelo esta disponible en dos variantes (`sapiens2-pose-0.4b` y `sapiens2-pose-1b`), opera con recortes de persona de 1024 x 768 y genera heatmaps de 256 x 192 decodificados mediante DARK-UDP. El repo `fastforks/sapiens2-pose` actua como capa de integracion: descarga los pesos originales de Meta, verifica su SHA-256 y ofrece backends `portable` y `kernels` (con soporte CUDA, PyTorch y `torch.compile`) que aceleran la inferencia entre 2x y 4,9x respecto a la implementacion original.

Su relevancia radica en la granularidad de la representacion (incluye manos y cara en un unico modelo, algo que suele requerir pipelines separados) y en las restricciones de licencia: uso comercial permitido con prohibiciones explicitas (vigilancia, identificacion biometrica, deepfakes, uso militar), lo que condiciona los despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con RoPE, grouped-query attention y SwiGLU; cabeza de heatmaps por deconvolucion |
| Parametros totales | 0,4 B (`sapiens2-pose-0.4b`) y 1 B (`sapiens2-pose-1b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada H x W >= 32, multiple de 32; recorte de persona de 1024 x 768 |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y TensorRT); `kernels` opera en fp16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | `other`: Sapiens2 License (custom, Meta) — uso comercial permitido con restricciones; redistribucion debe incluir la licencia |
| Formato de pesos | safetensors (`sapiens2_0.4b_pose.safetensors`, `sapiens2_1b_pose.safetensors`), alojados en los repos de Meta |
| Pipeline | `keypoint-detection` |
| Entrada | Imagen RGB + un bounding box por persona (top-down) |
| Salida | `keypoints`, `keypoint_scores`, `boxes`, `scores` |
| Backends | `portable`, `kernels` |
| Libreria | `fastforks` |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con rotary position embeddings (RoPE), grouped-query attention y activaciones SwiGLU. Para la cabeza de pose se emplea una deconvolucion que produce heatmaps de resolucion 256 x 192 sobre recortes de persona de 1024 x 768, que luego se decodifican con DARK-UDP para obtener coordenadas sub-pixel y confianza por cada uno de los 308 keypoints.

El preentrenamiento se realizo sobre Humans-1B (1.000 millones de imagenes humanas, dataset interno de Meta no liberado). El ajuste fino de pose usa datos de Shutterstock, Goliath y anotaciones de keypoints 3PO (tambien de Meta y no publicadas). No hay datos sobre fases de RLHF o DPO (procedimiento no aplicable en un modelo de vision), ni sobre composicion detallada del dataset de ajuste. El empaquetado de `fastforks` añade optimizaciones de inferencia: kernels CUDA propios, `torch.compile` y exportacion a TensorRT, con mejoras medidas de hasta 4,9x respecto a la implementacion original en fp32.

## Capacidades

- Estimacion de pose humana 2D top-down con 308 keypoints: cuerpo, pies, 2 x 21 articulaciones de mano y 238 puntos faciales (incluidos ojos, labios y dientes).
- Deteccion de multiples personas por imagen: acepta un bounding box por persona y devuelve keypoints y confianza por instancia.
- Integracion con modelos de cuerpo 3D (`sam-3d-body-dinov3-h`, `gem-x-body`) para situar personas en una camara con parametros intrinsecos (matriz K de 3x3).
- Entrada de imagen de cualquier tamano H x W >= 32 (padding a multiple de 32).
- Ejecucion acelerada: backend `kernels` (CUDA), `portable` (PyTorch), compatibilidad con `torch.compile` y TensorRT (fp16).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Analisis de movimiento deportivo: captura de keypoints corporales y de pies para medir angulos articulares en videos de entrenamiento; la granularidad de 308 puntos (incluida mano completa) es adecuada para evaluar tecnica de tiro o carrera.
- Animacion y motion capture sin marcadores: extraccion de esqueletos 2D por frame en material de video para retargeting a rigs 3D, aprovechando la integracion con `sam-3d-body-dinov3-h` para obtener pose en camara.
- Reconstruccion 3D de cuerpo completo: combinando el modelo de pose con el modelo de malla corporal y la matriz intrinseca K, se pueden generar avatares o estimar volumen corporal a partir de una foto.
- Analisis de gestos y expresion facial: los 238 puntos faciales y 2 x 21 articulaciones de mano permiten tareas de reconocimiento de lengua de signos y analisis de emociones (evitando cualquier uso de identificacion biometrica, prohibido por licencia).
- Control de calidad en retail de moda: deteccion de posturas y puntos anatomicos en fotos de catalogo para validar encuadres y colocacion de productos, en lotes sobre imagenes de hasta 12 MP (0,4b procesa 3000x4000 en 2,6 GiB pico con backend portable fp16).
- Investigacion en vision por computador: evaluacion comparativa de tecnicas de pose en top-down sobre COCO val2017 y dataset propios; el soporte de `torch.compile` y TensorRT permite experimentar con variantes de precision y latencia.
- Seguridad industrial: verificacion de posturas ergonomicas en puestos de trabajo mediante camaras fijas, siempre que no se emplee para vigilancia de personas (restriccion de licencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, etc.) en la informacion disponible. Si hay datos de latencia y memoria medidos por `fastforks` en RTX 5060 Ti 16 GB (imagen COCO val2017 000000013291.jpg, 335x500):

| Modelo | Backend | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|
| sapiens2-pose-0.4b | original fp32 | 690 | 2754 / 2930 |
| sapiens2-pose-0.4b | original (fp16) | 294 | no disponible |
| sapiens2-pose-0.4b | portable | 126 | 1095 / 1160 |
| sapiens2-pose-0.4b | kernels | 59,9 | 957 / 1060 |
| sapiens2-pose-1b | original fp32 | 1749 | 9093 / 9696 |
| sapiens2-pose-1b | original (fp16) | 556 | no disponible |
| sapiens2-pose-1b | portable | 351 | 3229 / 3326 |
| sapiens2-pose-1b | kernels | 177 | 3094 / 3226 |

Respecto a `torch.compile` y TensorRT (fp16, red sobre recortes de persona, 335x500): 0.4b obtiene 103 ms con compile y 61,5 ms con TensorRT; 1b obtiene 300 ms y 184 ms respectivamente. En entradas mayores, 0.4b con backend `kernels`: 289,2 ms en 480x640 y 867,1 ms en 1080x1920.

## Requisitos de hardware

- VRAM estimada: 0,4b con backend portable fp16: 1095 MiB asignados / 1160 MiB reservados en 335x500; 1b: 3229 / 3326 MiB. En 12 MP (3000x4000) con backend portable: 2,6 GiB pico asignado (4,5 reservado) para 0.4b; 5,2 GiB (7,3 reservado) para 1b.
- GPU probada: RTX 5060 Ti 16 GB (todos los resultados de latencia y memoria).
- Cabe en GPU consumer: si, tanto 0.4b como 1b en fp16, incluso con imagenes de 12 MP (1b requiere ~5,2 GiB pico).
- Opciones de despliegue: libreria `fastforks` con backends `portable` (PyTorch) y `kernels` (CUDA); `torch.compile`; exportacion a ONNX + TensorRT (fp16). No se menciona soporte de vLLM, llama.cpp ni Ollama (no aplica a un modelo de vision de este tipo).
- Latencia y throughput: 0.4b con kernels: 59,9 ms por imagen 335x500 y 0,51 s de primera llamada portable (0,25 s kernels); 1b: 177 ms por imagen y 0,68 s primera llamada portable (0,32 s kernels). Tiempo de carga: 0,43 s (0.4b) y 1,71 s portable / 1,22 s kernels (1b). Preparacion TensorRT: 58,9 s (0.4b) y 123 s (1b).
- Memoria total con TensorRT: 2005 MiB (0.4b) y 6246 MiB (1b) entre motor y PyTorch.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de precision de modelos comparables en la informacion proporcionada. A nivel de especificaciones conocidas por el usuario, se puede situar el modelo frente a otras soluciones de estimacion de pose 2D top-down:

| Modelo | Parametros | Keypoints | Licencia | Disponibilidad |
|---|---|---|---|---|
| sapiens2-pose-0.4b / 1b (este) | 0,4 B / 1 B | 308 (cuerpo, pies, manos, cara) | Sapiens2 License (comercial con restricciones) | Pesos en HF de Meta via `fastforks` |
| MediaPipe Pose | no disponible | 33 | Apache 2.0 | Si |
| OpenPose | no disponible | 18/25 cuerpo + 21 mano + 70 cara | Apache 2.0 / licencia no comercial segun variante | Si |
| MMPose (RTMPose) | no disponible | variable segun configuracion | Apache 2.0 | Si |

La comparacion de rendimiento cuantitativo con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: uso comercial permitido pero con prohibiciones explicitas (vigilancia, identificacion biometrica, deepfakes, inferencia de atributos sensibles, uso militar). El propio repo `fastforks` califica el uso comercial como "unclear (treat as no)" para ambas variantes, por lo que recomienda tratarlo como no permitido hasta revision legal.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede proponer keypoints con baja confianza en oclusiones o recortes parciales; los `keypoint_scores` deben filtrarse en produccion.
- Dependencia de detector externo: el pipeline es top-down y requiere bounding boxes de persona (por ejemplo, de `fastforks.detection`); errores en la deteccion se propagan a la pose.
- Restriccion de entrada: tamano minimo 32 x 32 y pad a multiple de 32; imagenes muy pequenas o deformadas pueden degradar la precision.
- Datos de entrenamiento no publicados (Humans-1B, Shutterstock, Goliath, 3PO), lo que impide auditar sesgos de origen; cabe esperar sesgos de genero, etnia, edad y condicion fisica similares a los de datasets de imagenes humanas.
- El repo `fastforks/sapiens2-pose` no contiene los pesos; requiere descargar los safetensors de los repos de Meta (0,4b y 1b) y verificar SHA-256, por lo que el despliegue necesita acceso a Hugging Face.
- Tier experimental segun la propia documentacion; el rendimiento reportado se midio solo en una RTX 5060 Ti 16 GB, sin datos de otras GPU.
- No incluye idiomas ni texto: no es un modelo de lenguaje, por lo que no debe evaluarse con benchmarks de LLM.

## Enlaces

- Repo del modelo (model card, sin pesos): https://huggingface.co/fastforks/sapiens2-pose
- Pesos originales 0,4b: https://huggingface.co/facebook/sapiens2-pose-0.4b
- Pesos originales 1b: https://huggingface.co/facebook/sapiens2-pose-1b
- Licencia Sapiens2: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Codigo original de Meta: https://github.com/facebookresearch/sapiens2 (commit `7e5bae88456a`)
- Codigo de `fastforks`: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Model card de la licencia (0.4b): https://huggingface.co/facebook/sapiens2-pose-0.4b/blob/73572e121602e8a6eb40eb841732e88f386d250b/README.md
