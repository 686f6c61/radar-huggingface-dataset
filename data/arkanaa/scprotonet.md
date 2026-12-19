# Arkanaa/SCProtoNet

## Resumen

SCProtoNet es un framework de segmentacion de instancias en tiempo real de una sola etapa, publicado en IEEE IJCNN 2025 por investigadores de la Beijing University of Posts and Telecommunications (Zhou Fang, Hai Huang, Hong Chen, Shan Yue y Zhenqi Tang). El modelo combina un backbone Swin Transformer Tiny con dos modulos propios: una fusion de caracteristicas bidireccional simplificada (Sim-BFF) y un generador de prototipos con reconstruccion espacial y de canales (SCRPG) basado en SCConv y muestreo dinamico DySample.

La propuesta aborda el compromiso entre precision y eficiencia en segmentacion de instancias: alcanza 32,3 Mask AP en COCO con 35,2 FPS en una RTX 3090 segun la tabla del paper, y los checkpoints publicados en este repositorio mejoran esas cifras hasta 35,04 Mask AP a 43,9 FPS (variante 704x704) y 31,86 Mask AP a 65,3 FPS (variante 544x544). Con 40,1 millones de parametros y un repositorio de 0,5 GB, esta pensado para despliegue en entornos con restricciones de latencia, incluidas plataformas embebidas como Jetson AGX Xavier (16,5 FPS).

Es relevante ahora porque ofrece una alternativa de codigo abierto (licencia MIT) a detectores de instancia de dos etapas o basados en queries, con pesos en safetensors, configuracion de inferencia y evaluacion reproducible con pycocotools sobre COCO val2017.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer Tiny (backbone) + Sim-BFF + SCRPG (prototype network de una etapa) |
| Parametros totales | 40,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 704x704 o 544x544) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors y .pth |
| Tarea (pipeline) | image-segmentation (segmentacion de instancias) |
| Dataset de entrenamiento | detection-datasets/coco |
| Metrica | mean_average_precision (Mask AP, Box AP) |
| Framework | PyTorch |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

SCProtoNet es una red de segmentacion de instancias de una sola etapa construida sobre tres componentes ligeros. El backbone es un Swin Transformer Tiny, que aplica self-attention con ventanas desplazadas de forma jerarquica para capturar geometria local y contexto global con complejidad lineal. Sobre el se aplica Sim-BFF (Simplified Bi-directional Feature Fusion), que equilibra la propagacion semantica de arriba abajo (P6 a P2) y la mejora de detalle espacial de abajo arriba (N2 a N6) mediante pesos aprendibles por nivel (lambda_i). El tercer componente es SCRPG (Spatial & Channel Reconstruction Prototype Generation), que reduce la redundancia espacial y de canales con SCConv (SRU + CRU) y un skip residual de identidad, seguido de un muestreo dinamico consciente del contenido (DySample) para obtener bordes de instancia nitidos. El modulo genera 32 mapas de prototipos por canal.

El entrenamiento se realiza sobre COCO. La variante SCProtoNet-704 incorpora perdida de refinamiento morfologico de bordes (Morphological Boundary Refinement Loss), aumentacion multi-escala zoom-out, EMA del modelo y batched_nms en GPU, lo que segun la model card le permite superar al baseline del paper en todas las metricas (+2,74 Mask AP, +3,39 AP50, +1,79 AP75 y +8,7 FPS). No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF/DPO (no aplica a un modelo de vision). Tampoco se especifica la funcion de perdida completa ni el cronograma de entrenamiento.

## Capacidades

- Segmentacion de instancias en tiempo real: genera mascaras por instancia y cajas delimitadoras a partir de una imagen.
- Deteccion de objetos acoplada: produce Box AP ademas de Mask AP.
- Inferencia a dos resoluciones configurables: 704x704 (mayor precision) y 544x544 (mayor velocidad).
- Visualizacion de prototipos: el CLI permite guardar los mapas de prototipos de 32 canales generados por SCRPG.
- Generalizacion entre dominios: evaluado en Cityscapes, LVIS y ADE20K (ver benchmarks).
- Despliegue en edge: soporta inferencia en Jetson AGX Xavier a 16,5 FPS.
- API Python y CLI de inferencia (`SCProtoNet.from_pretrained`, `predict.py`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Conduccion autonoma: segmentacion de vehiculos, peatones y senalizacion en tiempo real a 35-44 FPS en una RTX 3090, adecuada para percepcion a bordo con presupuesto de latencia ajustado.
- Robotica de manipulacion: segmentacion de objetos en la escena para planificacion de agarre, usando la variante 544 a 65 FPS cuando la latencia importa mas que la precision fina.
- Realidad aumentada y VR: gestion de oclusion de objetos virtuales por objetos reales, donde los bordes de mascara nitidos que aporta DySample reducen artefactos visuales.
- Despliegue en edge: inferencia en Jetson AGX Xavier a 16,5 FPS para vigilancia, drones o dispositivos industriales con recursos limitados.
- Analisis de imagenes medicas o industriales: segmentacion de instancias en imagenes de microscopia o inspeccion de fabricacion, con la posibilidad de reentrenar sobre datos propios gracias a la licencia MIT.
- Segmentacion de escenas urbanas: evaluado en Cityscapes (36,8 AP), util para mapas de ocupacion y analisis de trafico.
- Prototipado de investigacion: la visualizacion de los 32 mapas de prototipos y la arquitectura modular facilitan experimentos academicos sobre diseno de prototipos y fusion de caracteristicas.

## Benchmarks y rendimiento

Resultados en COCO val2017 (5.000 imagenes), evaluados con pycocotools en una RTX 3090:

| Checkpoint | Backbone | Resolucion | Parametros | Mask AP | AP50 | AP75 | Box AP | FPS (RTX 3090) |
|---|---|---|---|---|---|---|---|---|
| scprotonet_swin_t_704_coco | Swin-Tiny | 704x704 | 40,1 M | 35,04 | 56,79 | 36,49 | 39,85 | 43,9 |
| scprotonet_swin_t_544_coco | Swin-Tiny | 544x544 | 40,1 M | 31,86 | 53,19 | 32,62 | 36,84 | 65,3 |
| Baseline IJCNN 2025 (Tabla I) | Swin-Tiny | 800x1333 | 40,1 M | 32,3 | 53,4 | 34,7 | no disponible | 35,2 |

Comparativa del paper en COCO val2017 (Tabla I):

| Modelo | Mask AP | AP50 | AP75 | FPS (RTX 3090) |
|---|---|---|---|---|
| YOLACT | 29,8 | 49,2 | 31,0 | 33,5 |
| CondInst | 31,6 | 51,1 | 33,9 | 27,8 |
| BlendMask | 31,6 | 52,3 | 34,1 | 18,6 |
| MaskFormer | 37,5 | 58,9 | 41,0 | 11,4 |
| Max-DeepLab | 40,3 | 62,5 | 44,1 | 10,5 |
| SCProtoNet (Ours) | 32,3 | 53,4 | 34,7 | 35,2 |

Generalizacion entre dominios (Tabla II):

| Modelo | Cityscapes (AP) | LVIS (AP) | ADE20K (AP) | FPS |
|---|---|---|---|---|
| Mask R-CNN | 33,1 | 26,5 | 37,2 | 14,8 |
| DETR | 35,0 | 28,1 | 39,8 | 15,3 |
| Swin-T Mask | 38,5 | 30,2 | 41,2 | 15,3 |
| SCProtoNet (Ours) | 36,8 | 29,4 | 39,1 | 35,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 40,1 M de parametros y resolucion de entrada de 704x704, el modelo cabe holgadamente en GPUs consumer de 8-12 GB.
- GPU recomendadas: NVIDIA RTX 3090 (referencia de los benchmarks, 43,9 FPS a 704 y 65,3 FPS a 544); Jetson AGX Xavier (16,5 FPS).
- Cabe en GPU consumer: si, por el tamano de parametros (40,1 M) y el formato safetensors; no se especifica el minimo exacto de VRAM.
- Opciones de despliegue: PyTorch nativo mediante la API Python del repositorio y CLI `predict.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: 43,9 FPS (704x704) y 65,3 FPS (544x544) en RTX 3090; 16,5 FPS en Jetson AGX Xavier (segun la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Mask AP (COCO) | FPS (RTX 3090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SCProtoNet-704 | 40,1 M | 704x704 | 35,04 | 43,9 | MIT | Hugging Face + GitHub |
| SCProtoNet-544 | 40,1 M | 544x544 | 31,86 | 65,3 | MIT | Hugging Face + GitHub |
| YOLACT | no disponible | no disponible | 29,8 | 33,5 | no disponible | no disponible |
| CondInst | no disponible | no disponible | 31,6 | 27,8 | no disponible | no disponible |
| BlendMask | no disponible | no disponible | 31,6 | 18,6 | no disponible | no disponible |
| MaskFormer | no disponible | no disponible | 37,5 | 11,4 | no disponible | no disponible |

SCProtoNet se situa en la frontera velocidad-precision: supera a YOLACT, CondInst y BlendMask en Mask AP y FPS, mientras que MaskFormer y Max-DeepLab obtienen mayor precision a costa de una velocidad mucho menor (10-11 FPS). La licencia MIT y la disponibilidad de pesos en safetensors diferencian a SCProtoNet en facilidad de uso comercial.

## Limitaciones y advertencias

- En oclusiones muy severas o bordes de bajo contraste, las mascaras de prototipo de una sola etapa pueden mostrar artefactos menores en los bordes frente a transformers basados en queries mas pesados (segun la model card).
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si puede producir mascaras espurias o falsos positivos en escenas ambiguas; no se cuantifica la tasa de error.
- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse en COCO, hereda los sesgos de dicha distribucion (categorias y contextos predominantes).
- Limitaciones de idioma: no aplica (modelo de vision).
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: no se especifican requisitos minimos de VRAM ni latencias en otras GPUs; los FPS dependen del hardware y de la resolucion. El repositorio tiene solo 34 descargas y 0 likes, por lo que la validacion comunitaria es limitada. El arXiv 2612.24633 y la fecha de creacion (2026) deben verificarse antes de citar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Arkanaa/SCProtoNet
- arXiv preprint: https://arxiv.org/abs/2612.24633
- Hugging Face Paper Page: https://huggingface.co/papers/2612.24633
- Paper IEEE IJCNN 2025 (DOI): https://doi.org/10.1109/IJCNN64981.2025.11228872
- GitHub: https://github.com/Panda-F/SCProtoNet
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
