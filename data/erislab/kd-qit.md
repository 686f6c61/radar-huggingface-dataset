# ERISLab/KD-QiT

## Resumen

KD-QiT es una coleccion de 115 checkpoints de estudiantes ViT y ViTFS para reconocimiento de imagenes de grano fino (fine-grained image recognition), entrenados desde cero y destilados mediante aumento de datos guiado por profesor (teacher-guided data augmentation, TGDA) a partir de un profesor ResNet-101 entrenado con aprendizaje de atencion contrafactual (CAL). El modelo lo desarrolla el laboratorio ERISLab y se publica bajo el pipeline de clasificacion de imagenes en Hugging Face, con pesos en formato PyTorch (`torch.save`) y una libreria de carga asociada (`fgir-zoo`).

La relevancia del artefacto reside en su enfoque: no es un unico modelo, sino un zoo de estudiantes con diferentes arquitecturas (EfficientViT, LeViT, MobileViT, MobileViTv2, NesT, PVT-v2, Swin-T, TinyViT, ViT-T y ViTFS) y resoluciones (128, 224 y 448 px), cada uno con su linea base entrenada solo con entropia cruzada. Esto permite comparar directamente el efecto de la destilacion TGDA frente al entrenamiento supervisado convencional en tres datasets de grano fino: FGVC-Aircraft, Stanford Cars y CUB-200-2011.

Los ViTFS son Vision Transformers con Batch Normalization pensados para inferencia en el borde (edge), lo que explica el interes practico: ofrecen precision competitiva con un coste computacional reducido. El repositorio ocupa 3,3 GB y cada checkpoint incluye la configuracion completa de entrenamiento, el state dict, la precision y la epoca, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformers (ViT, ViTFS) y ViTs eficientes (EfficientViT, LeViT, MobileViT, MobileViTv2, NesT, PVT-v2, Swin-T, TinyViT) |
| Parametros totales | no disponible (depende de la configuracion; el zoo incluye desde variantes nano/micro hasta tiny) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | `torch.save` (dict con `config`, `model`, `accuracy`, `epoch`) |
| Tamano del repo | 3,3 GB |
| Resoluciones de entrada | 128, 224 y 448 px segun configuracion |
| Datasets de evaluacion | FGVC-Aircraft, Stanford Cars, CUB-200-2011 |
| Numero de checkpoints | 115 |

## Arquitectura y entrenamiento

El zoo combina dos familias de estudiantes. Por un lado, ViT y ViTFS: los ViTFS son Vision Transformers que incorporan Batch Normalization para facilitar la inferencia en dispositivos de borde, con variantes tiny, micro y nano y parches de 16x16. Por otro, ViTs eficientes ya establecidos (EfficientViT m2/m3, LeViT 128s, MobileViT s, MobileViTv2 100/125, NesT tiny, PVT-v2 b0/b1, Swin-T y TinyViT 5m). Todos se entrenan desde cero sobre los tres datasets de grano fino.

El entrenamiento emplea destilacion con aumento de datos guiado por profesor (TGDA): un profesor ResNet-101 entrenado con aprendizaje de atencion contrafactual (CAL) guia la augmentacion de datos de los estudiantes. Cada configuracion dispone de una linea base entrenada solo con entropia cruzada (carpeta `vit_ce_448`, 35 ficheros) para aislar el efecto de la destilacion. Los checkpoints liberados corresponden a la ultima epoca de una semilla de entrenamiento, sin estado del optimizador. El codigo de entrenamiento esta en el repositorio `arkel23/TGDA` y la carga de pesos se realiza con `fgir-zoo`.

## Capacidades

- Clasificacion de imagenes de grano fino en tres dominios: aeronaves (FGVC-Aircraft), coches (Stanford Cars) y aves (CUB-200-2011).
- Extraccion de caracteristicas visuales mediante backbones ViT y ViTFS, reutilizables para otras tareas de vision.
- Inferencia en el borde gracias a las variantes ViTFS con Batch Normalization y a los ViTs eficientes (MobileViT, EfficientViT, LeViT, TinyViT).
- Evaluacion comparativa entre destilacion TGDA y entrenamiento con entropia cruzada, con checkpoints pareados por configuracion.
- Ajuste fino posterior sobre nuevos datasets: la carpeta `vitfs_transfer` contiene estudiantes ViT-T y ViTFS-T afinados con entropia cruzada sobre el resto de datasets.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente discriminativo de vision.

## Casos de uso

- Clasificacion de especies de aves en aplicaciones de observacion ciudadana: los checkpoints de CUB-200-2011 (por ejemplo, `tiny_vit_5m_224` con 88,45 % de top-1) permiten identificar 200 especies con un modelo ligero desplegable en movil.
- Reconocimiento de modelos de coche en flujos de tasacion o seguros: los estudiantes sobre Stanford Cars alcanzan hasta 94,63 % de top-1 (MobileViTv2 125), adecuados para clasificar variantes visualmente similares.
- Identificacion de aeronaves en entornos de vigilancia o catalogacion aeronautica: los checkpoints de FGVC-Aircraft llegan a 94,36 % de top-1 (MobileViTv2 100) con resolucion de 448 px.
- Despliegue en dispositivos de borde: las variantes ViTFS nano/micro a 128 px (por ejemplo, 81,10 % en Aircraft) reducen el coste computacional para camaras inteligentes o drones con recursos limitados.
- Investigacion en destilacion y aumento de datos: los checkpoints pareados TGDA frente a entropia cruzada permiten reproducir y comparar el efecto de la tecnica en un mismo backbone y dataset.
- Ajuste fino para nuevos dominios de grano fino: la carpeta `vitfs_transfer` sirve como punto de partida para transferir representaciones a taxonomias visuales distintas.
- Benchmarking de arquitecturas eficientes: el zoo permite comparar EfficientViT, MobileViT, LeViT o Swin-T bajo un protocolo de entrenamiento identico.

## Benchmarks y rendimiento

Resultados de top-1 (%) almacenados en cada checkpoint sobre el split de test al final del entrenamiento. Cada valor corresponde a una semilla.

| Modelo | Serial | Aircraft | Cars | CUB |
|---|---|---|---|---|
| efficientvit_m2 <- resnet101 | 51101 | 92,50 | 94,11 | 85,42 |
| efficientvit_m3 <- resnet101 | 51101 | 92,80 | 94,50 | 85,48 |
| levit_128s <- resnet101 | 51101 | 88,66 | 91,98 | 81,24 |
| mobilevit_s <- resnet101 | 51101 | 92,68 | 93,79 | 83,48 |
| mobilevitv2_100 <- resnet101 | 51101 | 94,36 | 94,57 | 87,59 |
| mobilevitv2_125 <- resnet101 | 51101 | 93,64 | 94,63 | 87,35 |
| nest_tiny <- resnet101 | 51101 | 89,89 | 93,25 | 85,48 |
| pvt_v2_b0 <- resnet101 | 51101 | no disponible | 93,79 | 86,93 |
| pvt_v2_b1 <- resnet101 | 51101 | 92,53 | 94,29 | 86,85 |
| swin_tiny_patch4_window7_224 <- resnet101 | 51101 | 89,62 | 93,35 | 82,40 |
| tiny_vit_5m_224 <- resnet101 | 51101 | 93,37 | 94,43 | 88,45 |
| vit_t16 <- resnet101 | 51101 | 61,00 | no disponible | 58,70 |
| vitfs_tiny_patch16_gap_224 <- resnet101 | 51101 | 85,30 | no disponible | 82,72 |
| vitfs_tiny_patch16_gap_reg4_dinov2_bn_init <- resnet101 | 51101 | 92,20 | 94,48 | 86,26 |
| vitfs_tiny_patch16_gap_reg4_dinov2_init <- resnet101 | 51101 | 89,32 | 93,07 | 83,72 |

Comparativa TGDA frente a entropia cruzada (serial 51111) en el mismo backbone:

| Modelo | Aircraft (TGDA / CE) | Cars (TGDA / CE) | CUB (TGDA / CE) |
|---|---|---|---|
| efficientvit_m2 | 92,50 / 87,49 | 94,11 / 83,75 | 85,42 / 73,25 |
| mobilevitv2_100 | 94,36 / 89,11 | 94,57 / 90,57 | 87,59 / 78,60 |
| tiny_vit_5m_224 | 93,37 / no disponible | 94,43 / no disponible | 88,45 / no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de estudiantes tiny/micro/nano y ViTs eficientes, el consumo es reducido; un ViT-T o ViTFS-T a 224 px cabe holgadamente en GPUs de consumo de 8-12 GB.
- GPU recomendadas: RTX 4090, RTX 3090 o A100/H100 para lotes grandes y entrenamiento; para inferencia en el borde, CPU o aceleradores de baja potencia son viables con las variantes nano/micro.
- Cabe en GPU de consumo: si, las variantes ViTFS nano/micro/tiny y los ViTs eficientes estan disenados para ello.
- Opciones de despliegue: PyTorch nativo con la libreria `fgir-zoo`; exportacion a ONNX/TensorRT no documentada en la informacion disponible. No se menciona soporte de vLLM, llama.cpp ni Ollama (no aplican a vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CUB top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KD-QiT (mobilevitv2_100) | no disponible | no aplica | 87,59 | no disponible | Hugging Face |
| KD-QiT (tiny_vit_5m_224) | no disponible | no aplica | 88,45 | no disponible | Hugging Face |
| KD-QiT (efficientvit_m3) | no disponible | no aplica | 85,48 | no disponible | Hugging Face |
| Linea base CE (efficientvit_m2) | no disponible | no aplica | 73,25 | no disponible | Hugging Face |

No se dispone de datos de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio zoo y sus lineas base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre tres datasets academicos de grano fino, las clases y distribuciones estan acotadas a esos dominios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede ser erronea ante imagenes fuera de distribucion o clases no vistas.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni multiples idiomas; su alcance es exclusivamente visual.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para produccion: cada checkpoint es una unica semilla y la ultima epoca; no se reportan intervalos de confianza. El formato `torch.save` requiere la libreria `fgir-zoo` para cargar correctamente la configuracion.
- Algunas celdas de precision estan vacias en la model card (por ejemplo, pvt_v2_b0 en Aircraft o vit_t16 en Cars), lo que limita la comparacion completa.

## Enlaces

- Hugging Face: https://huggingface.co/ERISLab/KD-QiT
- Codigo de entrenamiento (TGDA): https://github.com/arkel23/TGDA
- Libreria de carga (fgir-zoo): https://github.com/arkel23/fgir-zoo
- Paper referenciado: arXiv:2507.12157
