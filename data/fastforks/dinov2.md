# fastforks/dinov2

## Resumen
`fastforks/dinov2` es una ficha de modelo (no un repositorio de pesos) que empaqueta los backbones ViT self-supervised DINOv2 publicados por Meta (Oquab et al., 2023) para la extraccion de caracteristicas de imagen. El repositorio, mantenido por el usuario `fastforks`, no aloja pesos: describe las ocho variantes (S/B/L/G con parche 14 y, opcionalmente, con 4 register tokens) y enlaza los ficheros `.pth` originales de Meta verificados mediante SHA-256.

El modelo resuelve el problema de obtener representaciones visuales densas (features por parche) y una representacion global agrupada (`pooler_output`) sin necesidad de etiquetas ni de cabeceras especificas de tarea, lo que permite reutilizar el backbone en clasificacion, recuperacion, segmentacion o deteccion con pocos ejemplos. Su relevancia actual reside en que el wrapper de `fastforks` baja los tiempos de inferencia entre 2,5x y 4,9x frente a la implementacion original en fp32 y reduce el pico de memoria hasta un 40 %, manteniendo licencia Apache-2.0 en codigo y pesos.

La entrada admitida es una unica imagen RGB con resolucion arbitraria (H x W >= 1) que el propio modelo redimensiona o rellena internamente; el contexto en el sentido de tokens es variable y depende del tamano de imagen, con 14 px por parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) self-supervised tipo DINOv2, parche 14x14, con variantes con 4 register tokens |
| Parametros totales | No disponible en la informacion proporcionada (variantes S, B, L y G; cifra exacta por variante no publicada en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; entrada de imagen de H x W >= 1, parche de 14 px (probado hasta 3000x4000) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y TensorRT), kernels optimizados; no se listan formatos int8/int4 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 en codigo y pesos; la ficha registra literalmente la nota de uso de investigacion del paquete original |
| Formato de pesos | `.pth` (PyTorch) de los autores, enlazados externamente; el repo no aloja pesos |

## Arquitectura y entrenamiento
DINOv2 es un Vision Transformer entrenado de forma self-supervised (sin etiquetas) sobre LVD-142M, un conjunto de 142 millones de imagenes recuperadas de rastreos web por similitud con datasets curados (ImageNet-22k/1k train, Google Landmarks y conjuntos de grano fino), segun el paper original; este dataset no se ha publicado. Las variantes `-reg` anaden 4 register tokens para mitigar artefactos en los mapas de atencion.

La ficha de `fastforks` no documenta el esquema de optimizacion, los objetivos de entrenamiento ni el uso de RLHF/DPO (no aplica a un backbone de vision). Como innovacion tecnica relevante del wrapper, se ofrecen dos backends de ejecucion (`portable` y `kernels`, este ultimo con librerias en `fastforks/kernel-libs`) y soporte de `torch.compile` y TensorRT en fp16, con salidas `last_hidden_state`, `pooler_output` y `hidden_states`.

## Capacidades
- Extraccion de caracteristicas visuales densas por parche (`last_hidden_state`) y vector global agrupado (`pooler_output`).
- Procesamiento de imagenes RGB de resolucion arbitraria (H x W >= 1), redimensionadas o rellenadas internamente; probado hasta 3000x4000.
- Representaciones autosupervisadas aptas para tareas aguas abajo con ajuste fino ligero: clasificacion, recuperacion por similitud, segmentacion y deteccion.
- Variantes con register tokens (`-reg`) que reducen artefactos en los mapas de atencion.
- Ejecucion en CUDA con PyTorch; backends `portable` y `kernels`; compatibilidad declarada con `torch.compile` y TensorRT.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o de audio.

## Casos de uso
- Recuperacion de imagenes por similitud: usar `pooler_output` como embedding de 384 a 1536 dimensiones (segun variante) en un indice vectorial para busqueda visual en catalogos de producto.
- Clasificacion con pocas etiquetas: congelar el backbone y entrenar una regresion logistica o cabecera lineal sobre las features; el modelo self-supervised evita depender de anotaciones masivas.
- Segmentacion semantica y de instancias: emplear `last_hidden_state` (mapa de parches 14x14) como entrada a cabeceras ligeras tipo ViT-Adapter o DPT.
- Control de calidad industrial: detectar anomalias comparando distancias entre features de imagenes de referencia y de produccion a resolucion alta (hasta 3000x4000 validado).
- Analisis de imagenes de teledeteccion o documentales de gran formato: la entrada arbitraria y el bajo pico de memoria (0,8 GiB en `vits14` a 3000x4000) permiten procesar escaneos grandes en GPU consumer.
- Indexado de bibliotecas de imagenes para banca o seguros: generar embeddings por lotes con `kernels` para acelerar la ingesta (hasta 4,9x frente a la implementacion original).
- Base para sistemas multimodales: reutilizar el encoder visual congelado en pipelines de VLM o captioning.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay metricas de MMLU, ImageNet, segmentation mIoU ni similares en la ficha). Los unicos datos numericos son de rendimiento de ejecucion:

| Variante | Tiempo features 224x224 (ms): original fp32 / portable / kernels | Aceleracion kernels vs original | Memoria pico (MiB alloc/reserved): original / portable / kernels |
|---|---|---|---|
| `dinov2-vits14` | 3,30 / 1,33 / 0,847 | 3,9x | 160/166 / 111/140 / 48/80 |
| `dinov2-vits14-reg` | 4,11 / 1,37 / 0,845 | 4,9x | 160/168 / 111/140 / 49/80 |
| `dinov2-vitb14` | 6,90 / 2,27 / 1,45 | 3,1x | 530/548 / 237/268 / 175/228 |
| `dinov2-vitb14-reg` | 7,00 / 2,34 / 1,46 | 2,9x | 530/548 / 237/268 / 178/228 |
| `dinov2-vitl14` | 22,8 / 6,24 / 3,88 | 2,5x | 1777/1784 / 654/688 / 594/628 |
| `dinov2-vitl14-reg` | 22,5 / 6,31 / 3,89 | 2,8x | 1777/1786 / 655/688 / 597/628 |
| `dinov2-vitg14` | 86,4 / 18,9 / 12,3 | 2,8x | 6542/6548 / 2248/2288 / 2186/2250 |
| `dinov2-vitg14-reg` | 86,6 / 18,9 / 12,3 | 2,8x | 6542/6568 / 2217/2228 / 2191/2250 |

## Requisitos de hardware
- Inferencia a 224x224 en fp16 (datos medidos en una RTX 5060 Ti de 16 GB): `vits14` 48 MiB allocados con `kernels`; `vitb14` 175 MiB; `vitl14` 594 MiB; `vitg14` 2186 MiB.
- Imagenes de 3000x4000 en fp16: `vits14` 0,8 GiB pico (1,2 reservado); `vitb14` 1,4 GiB (2,2); `vitl14` 2,2 GiB (3,1); `vitg14` 4,8 GiB (5,9).
- Cabe en GPU consumer: todas las variantes en cuantizacion fp16 con hasta 8 GB de VRAM para resoluciones moderadas; `vitg14` a resolucion muy alta exige al menos 6-8 GB libres.
- Temporizacion de carga: entre 0,41 s (`vits14`, original) y 19,29 s (`vitg14`, original); los backends `portable` y `kernels` reducen la carga de `vitg14` a 1,28 s y 1,52 s respectivamente.
- Opciones de despliegue: PyTorch con CUDA (backend `portable` o `kernels`), `torch.compile` y exportacion a ONNX con construccion de engine TensorRT (fp16 por defecto, segun la ficha).
- Throughput y latencia: no se publican cifras de imagenes por segundo agregadas; la referencia por imagen es la tabla de tiempos anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/dinov2` (ViT-S/B/L/G, parche 14) | No disponible en la ficha | Imagen H x W >= 1, parche 14 px | No hay metricas de calidad en la ficha; 0,845-12,3 ms por imagen 224x224 con `kernels` | Apache-2.0 | Repo de ficha en HF; pesos enlazados desde `dl.fbaipublicfiles.com` |
| DINOv2 original (facebookresearch/dinov2) | Identicos a las variantes anteriores | Igual | Tiempos originales fp32: 3,30-86,6 ms por imagen 224x224 | Apache-2.0 | Repo GitHub y pesos de Meta |
| CLIP ViT | No disponible en la informacion proporcionada | Imagen + texto | No disponible | No disponible | No disponible |
| SigLIP / EVA-CLIP | No disponible en la informacion proporcionada | Imagen + texto | No disponible | No disponible | No disponible |

Nota: no se dispone de datos de benchmarks ni de especificaciones de los modelos alternativos en la informacion proporcionada; la comparativa de calidad queda, por tanto, sin cifras.

## Limitaciones y advertencias
- El repositorio no contiene pesos: cualquier despliegue depende de la descarga desde los enlaces de Meta y de la verificacion SHA-256 descrita en `card.toml`.
- La ficha incluye literalmente la nota del paquete original sobre uso de investigacion: conviene revisar la evidencia de licencia (README de `facebookresearch/dinov2` en el commit `7764ea0`, donde se declara Apache-2.0 para codigo y pesos) antes de un uso comercial.
- No hay evaluacion de sesgos, robustez ni alucinacion en la informacion disponible; al ser un backbone sin cabecera generativa, no produce texto.
- La resolucion de entrada arbitraria puede degradar la calidad si se redimensiona de forma agresiva; la ficha solo garantiza el soporte de H x W >= 1, no la precision en cada tamano.
- El dataset de entrenamiento (LVD-142M) no es publico, lo que impide auditar su composicion y posibles sesgos de dominio.
- No hay soporte de texto, audio ni tool calling: no debe plantearse como sustituto de un VLM.
- Los datos de velocidad corresponden a una unica GPU (RTX 5060 Ti 16 GB); el rendimiento en otras arquitecturas no esta verificado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/fastforks/dinov2
- Codigo del wrapper: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Card con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/dinov2/card.toml
- Codigo original de Meta: https://github.com/facebookresearch/dinov2 (commit `7764ea0`)
- Evidencia de licencia: https://github.com/facebookresearch/dinov2/blob/7764ea0/README.md
- Pesos `dinov2_vitb14`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_pretrain.pth
- Pesos `dinov2_vitb14_reg`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_reg4_pretrain.pth
- Pesos `dinov2_vitg14`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitg14/dinov2_vitg14_pretrain.pth
- Pesos `dinov2_vitg14_reg`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitg14/dinov2_vitg14_reg4_pretrain.pth
- Pesos `dinov2_vitl14`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Pesos `dinov2_vitl14_reg`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_reg4_pretrain.pth
- Pesos `dinov2_vits14`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_pretrain.pth
- Pesos `dinov2_vits14_reg`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_reg4_pretrain.pth
- Paper DINOv2 (Oquab et al., 2023): no disponible como enlace en la informacion proporcionada
