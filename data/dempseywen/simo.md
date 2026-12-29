# DempseyWen/SiMO

## Resumen

SiMO (Single-Modal-Operable Multimodal Collaborative Perception) es un framework de deteccion 3D colaborativa multimodal para conduccion autonoma, desarrollado por DempseyWen y Yifan Lu, entre otros, y presentado en ICLR 2026. El repositorio de Hugging Face distribuye checkpoints preentrenados (no un modelo de lenguaje) para tareas de deteccion de objetos 3D que fusionan LiDAR y camara entre multiples vehiculos o infraestructuras (V2X).

Su aportacion principal es la operabilidad monomodal: el modelo mantiene un rendimiento funcional cuando una de las dos modalidades falla en tiempo de inferencia, gracias al modulo de fusion LAMMA (Length-Adaptive Multi-Modal Fusion) y a la estrategia de entrenamiento PAFR (Pretrain-Align-Fuse-Random Drop). Sobre el dataset OPV2V-H con eliminacion aleatoria de modalidades, SiMO alcanza 98,30 AP@30 con LiDAR+camara, 97,32 AP@30 con solo LiDAR y 80,81 AP@30 con solo camara.

Es relevante ahora porque aborda un problema practico de produccion en sistemas cooperativos: los sensores fallan, los canales de comunicacion se degradan y los nodos colaboradores no siempre aportan las mismas modalidades. El repositorio ocupa 0,5 GB e incluye los ficheros de pesos en formato `.pth`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion 3D colaborativa multimodal con modulo de fusion LAMMA; dos variantes: Pyramid Fusion + LAMMA (SiMO-PF) y AttFusion + LAMMA (SiMO-AttFuse) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio; el modelo procesa datos de sensores, no texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

SiMO es un framework de percepcion colaborativa que combina dos modalidades, LiDAR y camara, procedentes de multiples agentes (vehiculos o infraestructura) para la deteccion de objetos 3D. Se publican dos variantes arquitectonicas: SiMO-PF, que emplea Pyramid Fusion junto con el modulo LAMMA, y SiMO-AttFuse, que emplea AttFusion junto con LAMMA. El modulo LAMMA (Length-Adaptive Multi-Modal Fusion) adapta la fusion a la longitud de la secuencia de características de cada modalidad.

El entrenamiento sigue la estrategia PAFR (Pretrain-Align-Fuse-Random Drop), que incluye una fase de preentrenamiento, alineacion entre modalidades, fusion y eliminacion aleatoria de modalidades para que el modelo aprenda a operar con una sola entrada. Los checkpoints publicados son `SiMO_PF/net_epoch27.pth` (entrenado 27 epocas) y `SiMO_AF/net_epoch21.pth` (entrenado 21 epocas), ambos sobre el dataset OPV2V-H. El trabajo se apoya en los codebases OpenCOOD y HEAL.

## Capacidades

- Deteccion de objetos 3D en entornos de conduccion autonoma a partir de LiDAR, camara o ambas modalidades.
- Percepcion colaborativa multimodal: fusiona observaciones de multiples agentes (vehiculo-vehiculo e infraestructura-vehiculo).
- Operabilidad monomodal: mantiene detecciones utiles cuando falla el LiDAR o la camara.
- Degradacion controlada: con solo camara alcanza mas de 80 AP@30 sobre OPV2V-H.
- Compatibilidad con los pipelines de datos de OPV2V, V2XSet y DAIR-V2X (etiquetas del repositorio).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Percepcion cooperativa vehiculo-vehiculo: fusionar nubes LiDAR e imagenes de varios vehiculos cercanos para ampliar el campo de vision mas alla de los ocultamientos, usando SiMO-PF o SiMO-AttFuse sobre datos OPV2V.
- Percepcion vehiculo-infraestructura (V2I): integrar sensores de camaras y LiDAR instalados en semaforos o postes con los del vehiculo para detectar peatones y vehiculos en intersecciones con vision limitada.
- Tolerancia a fallos de sensores: si el LiDAR de un vehiculo se averia o queda obstruido, el modelo sigue operando en modo camara con una caida de rendimiento acotada (80,81 AP@30 frente a 98,30 AP@30 con ambas modalidades).
- Robustez ante degradacion de comunicacion V2X: cuando un nodo colaborador solo puede enviar una modalidad por ancho de banda limitado, el entrenamiento con eliminacion aleatoria permite seguir fusionando sin reentrenar.
- Investigacion en fusion multimodal: usar los checkpoints como linea base reproducible para comparar tecnicas de fusion (Pyramid Fusion frente a AttFusion) con el modulo LAMMA sobre OPV2V-H.
- Validacion en simulacion y datasets publicos: evaluar el modelo sobre OPV2V, V2XSet y DAIR-V2X antes de trasladar el pipeline a datos reales de flota.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre OPV2V-H con eliminacion aleatoria de modalidades (Random Drop):

| Modalidad | AP@30 | AP@50 | AP@70 |
|---|---|---|---|
| LiDAR + Camara | 98,30 | 97,94 | 94,64 |
| Solo LiDAR | 97,32 | 97,07 | 94,06 |
| Solo Camara | 80,81 | 69,63 | 44,82 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni metricas de los datasets V2XSet o DAIR-V2X.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 0,5 GB, lo que da una cota superior aproximada del tamano de los checkpoints, pero no se detalla el consumo en memoria.
- GPU recomendadas: no disponible. El codigo se basa en PyTorch y OpenCOOD, por lo que se espera soporte en GPU NVIDIA con CUDA, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia con PyTorch a traves del repositorio GitHub (https://github.com/dempsey-wen/SiMO); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision 3D.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de percepcion colaborativa comparables (por ejemplo, variantes de Pyramid Fusion, AttFusion o HEAL). Los unicos datos comparativos internos son las dos variantes publicadas:

| Modelo | Dataset | Arquitectura | Checkpoint |
|---|---|---|---|
| SiMO-PF | OPV2V-H | Pyramid Fusion + LAMMA | `SiMO_PF/net_epoch27.pth` |
| SiMO-AttFuse | OPV2V-H | AttFusion + LAMMA | `SiMO_AF/net_epoch21.pth` |

No se proporcionan metricas separadas por variante en la model card.

## Limitaciones y advertencias

- Los resultados publicados corresponden exclusivamente a OPV2V-H en simulacion; no hay evidencia de rendimiento en datos reales de flota.
- El rendimiento en modo solo camara cae de forma marcada en umbrales estrictos: AP@70 baja a 44,82 frente a 94,64 con ambas modalidades.
- No se detallan sesgos del dataset ni sesgos demograficos o de escena.
- Riesgo de alucinacion en deteccion: no aplica el termino de LLM, pero existen falsos positivos y falsos negativos propios de cualquier detector 3D; no se publican tasas de error detalladas.
- La licencia MIT permite uso comercial, pero los datasets subyacentes (OPV2V, V2XSet, DAIR-V2X) tienen sus propias condiciones que deben revisarse antes de uso comercial.
- El repositorio no incluye scripts de cuantizacion ni pesos en formatos alternativos (ONNX, TensorRT, GGUF); el despliegue en produccion requeriria conversion adicional.
- Solo se etiqueta el idioma ingles; el modelo no procesa texto.
- Los checkpoints estan entrenados con un numero de epocas concreto (27 y 21) y no se documenta si son los mejores por validacion.

## Enlaces

- Hugging Face: https://huggingface.co/DempseyWen/SiMO
- Repositorio GitHub: https://github.com/dempsey-wen/SiMO
- Paper en OpenReview: https://openreview.net/forum?id=h0iRgjTmVs
- Paper en arXiv: https://arxiv.org/abs/2603.08240
- OpenCOOD: https://github.com/DerrickXuNu/OpenCOOD
- HEAL: https://github.com/yifanlu0227/HEAL
