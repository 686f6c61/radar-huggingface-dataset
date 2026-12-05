# canvit/canvitb16-add-vpe-detect-g128px-s512px-coco-2026-08-01-nnx

## Resumen

CanViT-B COCO detector es un modelo de deteccion de objetos basado en CanViT (Canvas Vision Transformer), un modelo de vision activa que observa una escena mediante una secuencia de vistas parciales (glimpses) y acumula la informacion en un canvas de escena. Lo desarrolla el grupo de investigacion de Yohai-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. Este checkpoint concreto anade una cabeza CenterNet sobre el canvas y se ha entrenado de extremo a extremo para deteccion de objetos en COCO 2017, prediciendo cajas despues de cada glimpse.

El modelo resuelve el problema de la deteccion en regimen de vision activa: en lugar de procesar una imagen completa de alta resolucion de una sola pasada, recibe recortes de 128 px muestreados sobre escenas de 512 px y actualiza un canvas de 32 x 32. Esto permite un compromiso entre coste computacional por paso y precision acumulada, con la particularidad de que la calidad de deteccion mejora de forma monotona con el numero de glimpses (AP de 0,1931 en el paso 0 hasta 0,3242 en el paso 20 sobre COCO val2017).

Es relevante ahora porque representa una implementacion funcional y abierta (MIT) de un paradigma de vision activa aplicado a una tarea downstream clasica, con pesos en formato NNX para JAX/Flax, 97,5 millones de parametros y un pipeline de evaluacion reproducible incluido en el paquete `canvit-nnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con canvas de escena y cabeza CenterNet (CanViT-B) |
| Parametros totales | 97.545.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; canvas de 32 x 32, escenas de 512 px y glimpses de 128 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (backend JAX / Flax NNX), repositorio de 0,4 GB |

## Arquitectura y entrenamiento

CanViT-B es un transformer de vision con un mecanismo de memoria espacial denominado canvas. En cada paso, el modelo recibe un glimpse de 128 x 128 px muestreado en un viewpoint concreto sobre una escena de 512 x 512 px, lo codifica con un backbone ViT-B/16 y actualiza un canvas de 32 x 32 posiciones. Sobre ese canvas se aplica una cabeza CenterNet que produce mapas de calor, offsets y dimensiones de caja, decodificados a cajas normalizadas (ymin, xmin, ymax, xmax) con sus puntuaciones y las 80 clases de COCO. La politica de muestreo empleada en la evaluacion es `coarse_to_fine` (C2F), que genera 21 viewpoints por rollout.

El checkpoint parte del modelo preentrenado `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16` (preentrenado en ImageNet-21k por destilacion desde DINOv3) y se afina para deteccion durante 16.172 pasos completos, con 1.024 escenas de COCO train2017 por paso y 10 glimpses por rollout. La receta exacta esta en el fichero `provenance.json` del repositorio. La innovacion principal es el propio esquema de vision activa: el modelo no ve la imagen completa, sino una secuencia de recortes, y la prediccion se refina a medida que se acumulan observaciones en el canvas.

## Capacidades

- Deteccion de objetos en 80 clases de COCO sobre escenas de 512 px, con prediccion de cajas despues de cada glimpse.
- Refinamiento iterativo: la calidad de deteccion aumenta con el numero de glimpses (AP 0,1931 en el paso 0 frente a 0,3242 en el paso 20).
- Procesamiento de secuencias de vistas con estado persistente (canvas de 32 x 32) gestionado explicitamente mediante `init_state` y actualizaciones por paso.
- Decodificacion de salidas a cajas normalizadas con puntuaciones y clases COCO mediante la funcion `decode`.
- Integracion con el ecosistema JAX / Flax NNX y carga de pesos con `from_pretrained`.
- Evaluacion reproducible sobre COCO val2017 mediante `python -m canvit_nnx.detect.evaluate` (requiere el extra `canvit-nnx[train]`).
- No soporta tool calling, agentes, texto, audio ni capacidades multilingues: es un modelo puramente visual de deteccion.

## Casos de uso

- Deteccion en robots con presupuesto de percepcion limitado: el modelo puede procesar glimpses de 128 px en lugar de frames completos, lo que reduce el coste por paso y permite decidir dinamicamente cuantos glimpses dedicar a cada escena segun la confianza de las detecciones acumuladas.
- Analisis de imagenes de satelite o microscopia de gran tamano: la escena de 512 px con canvas de 32 x 32 permite recorrer regiones mediante la politica C2F y refinar detecciones de objetos pequenos a medida que se acumulan observaciones.
- Sistemas de videovigilancia con memoria de escena: el canvas actua como estado persistente entre pasos, de modo que el modelo puede actualizar detecciones a partir de recortes sucesivos sin reprocesar el frame completo.
- Investigacion en vision activa: el checkpoint sirve como linea base reproducible para comparar politicas de muestreo (C2F frente a otras) sobre una tarea estandar como COCO, con intervalos de confianza publicados sobre 5 sorteos independientes de viewpoints.
- Prototipado de pipelines de deteccion en JAX: al estar implementado en Flax NNX y con evaluacion incluida, es adecuado para experimentar con cabezas alternativas o funciones de perdida sobre el mismo backbone preentrenado.
- Docencia y divulgacion: el ejemplo de uso completo (carga, bucle de glimpses, decodificacion) permite ilustrar en pocas lineas el funcionamiento de un detector con estado y politica de muestreo.

## Benchmarks y rendimiento

Resultados sobre COCO val2017 (5.000 imagenes) con viewpoints C2F, media de 5 sorteos independientes e intervalos bootstrap del 95 %.

| Glimpse | AP | AP50 | AP75 |
|---|---|---|---|
| 0 | 0,1931 | 0,3517 | 0,1881 |
| 1 | 0,2208 [0,2204, 0,2212] | 0,3868 [0,3861, 0,3874] | 0,2185 [0,2172, 0,2201] |
| 2 | 0,2437 [0,2430, 0,2446] | 0,4197 [0,4183, 0,4210] | 0,2434 [0,2412, 0,2448] |
| 3 | 0,2643 [0,2637, 0,2648] | 0,4489 [0,4483, 0,4496] | 0,2653 [0,2633, 0,2672] |
| 4 | 0,2839 [0,2837, 0,2842] | 0,4753 [0,4747, 0,4759] | 0,2875 [0,2872, 0,2878] |
| 5 | 0,2870 [0,2866, 0,2873] | 0,4788 [0,4782, 0,4793] | 0,2914 [0,2910, 0,2917] |
| 6 | 0,2895 [0,2892, 0,2899] | 0,4822 [0,4814, 0,4830] | 0,2939 [0,2933, 0,2946] |
| 7 | 0,2929 [0,2924, 0,2934] | 0,4870 [0,4861, 0,4880] | 0,2974 [0,2964, 0,2987] |
| 8 | 0,2951 [0,2946, 0,2955] | 0,4901 [0,4894, 0,4907] | 0,2999 [0,2992, 0,3007] |
| 9 | 0,2978 [0,2974, 0,2982] | 0,4943 [0,4937, 0,4950] | 0,3027 [0,3015, 0,3038] |
| 10 | 0,3005 [0,3003, 0,3009] | 0,4979 [0,4968, 0,4991] | 0,3061 [0,3050, 0,3073] |
| 11 | 0,3029 [0,3024, 0,3034] | 0,5015 [0,5007, 0,5024] | 0,3087 [0,3072, 0,3105] |
| 12 | 0,3053 [0,3051, 0,3056] | 0,5058 [0,5050, 0,5071] | 0,3115 [0,3108, 0,3121] |
| 13 | 0,3076 [0,3073, 0,3080] | 0,5092 [0,5082, 0,5106] | 0,3145 [0,3136, 0,3154] |
| 14 | 0,3100 [0,3094, 0,3106] | 0,5128 [0,5115, 0,5144] | 0,3171 [0,3161, 0,3181] |
| 15 | 0,3126 [0,3117, 0,3135] | 0,5165 [0,5150, 0,5180] | 0,3200 [0,3183, 0,3217] |
| 16 | 0,3146 [0,3138, 0,3154] | 0,5198 [0,5181, 0,5215] | 0,3228 [0,3218, 0,3240] |
| 17 | 0,3170 [0,3163, 0,3175] | 0,5233 [0,5223, 0,5245] | 0,3254 [0,3247, 0,3262] |
| 18 | 0,3194 [0,3190, 0,3197] | 0,5263 [0,5250, 0,5276] | 0,3281 [0,3272, 0,3289] |
| 19 | 0,3216 [0,3213, 0,3219] | 0,5297 [0,5288, 0,5307] | 0,3304 [0,3297, 0,3310] |
| 20 | 0,3242 [0,3241, 0,3244] | 0,5334 [0,5329, 0,5339] | 0,3337 [0,3330, 0,3344] |

El paper imprime este AP, en porcentaje, en los glimpses 0, 1, 2, 3, 4, 9 y 20, en la fila "CanViT-B (flagship)" de su tabla "COCO val2017 AP by timestep, C2F policy" (apendice "COCO object detection").

## Requisitos de hardware

- VRAM estimada para inferencia: con 97,5 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,4 GB; en bf16/fp16 se reduce a unos 0,2 GB. El estado del canvas y los buffers intermedios anaden una cantidad pequena y dependiente del tamano de batch.
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA, incluidas RTX 3060, RTX 4090, A100 y H100. El modelo es lo bastante pequeno como para no requerir aceleradores de gama alta.
- Cabe en GPU de consumo: si, con amplio margen, en cualquier GPU consumer con al menos 2 GB de VRAM efectiva.
- Opciones de despliegue: el paquete oficial `canvit-nnx` sobre JAX/Flax NNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste por escena depende del numero de glimpses (hasta 21 en la configuracion C2F evaluada).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con detectores clasicos de una sola pasada sobre imagen completa (por ejemplo, familias YOLO o DETR), pero no se han facilitado cifras de estos modelos en la misma configuracion experimental, por lo que la comparacion cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto / entrada | AP COCO val2017 | Licencia |
|---|---|---|---|---|
| CanViT-B COCO detector | 97,5 M | escena 512 px, glimpses 128 px, canvas 32 x 32 | 0,3242 (glimpse 20, C2F) | MIT |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El AP absoluto es modesto (0,3242 como maximo en el paso 20), muy por debajo de detectores clasicos de imagen completa sobre COCO; el interes del modelo es el paradigma de vision activa, no el estado del arte en precision.
- La evaluacion depende de la politica de muestreo: los resultados publicados corresponden a C2F con 5 sorteos de viewpoints; otras politicas o un unico sorteo pueden dar valores distintos.
- El modelo solo detecta las 80 clases de COCO; no generaliza a categorias fuera de ese conjunto sin reentrenamiento.
- No procesa lenguaje, audio ni texto; no dispone de tool calling ni capacidades de agente.
- Riesgo de alucinacion en el sentido de detecciones falsas positivas en regiones poco observadas del canvas, especialmente con pocos glimpses.
- La licencia del checkpoint es MIT, pero el preentrenamiento se realizo por destilacion desde DINOv3, que se distribuye bajo la DINOv3 License; conviene revisar esa licencia antes de un uso comercial del modelo derivado.
- No se documentan sesgos especificos, pero al entrenarse sobre COCO hereda los sesgos de composicion y anotacion de ese dataset.
- Requiere el stack JAX/Flax NNX y el paquete `canvit-nnx`; no hay pesos en formatos alternativos (GGUF, ONNX, etc.) en la informacion disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/canvit/canvitb16-add-vpe-detect-g128px-s512px-coco-2026-08-01-nnx)
- [Checkpoint preentrenado base (NNX)](https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-nnx)
- [Paper en OpenReview (NeurIPS 2026)](https://openreview.net/forum?id=cnV9GA4pKU)
- [arXiv 2603.22570](https://arxiv.org/abs/2603.22570)
- [Codigo en GitHub](https://github.com/m2b3/CanViT)
- [Documentacion de canvit_nnx.detect](https://github.com/m2b3/CanViT/blob/main/canvit-nnx/canvit_nnx/detect/README.md)
- [Pagina del proyecto](https://m2b3.github.io/CanViT/)
- [Todos los checkpoints de CanViT](https://huggingface.co/canvit)
- [Licencia de DINOv3](https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md)
- [Repositorio de DINOv3](https://github.com/facebookresearch/dinov3)
