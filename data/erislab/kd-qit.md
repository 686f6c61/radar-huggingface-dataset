# ERISLab/KD-QiT

## Resumen

KD-QiT es una coleccion de 157 checkpoints de modelos Vision Transformer (ViT y ViTFS) entrenados desde cero para reconocimiento de imagenes de grano fino (fine-grained image recognition) y destilados mediante teacher-guided data augmentation (TGDA) a partir de un profesor ResNet-101 entrenado con counterfactual attention learning (CAL). El repositorio lo publica ERISLab e incluye tambien los baselines entrenados solo con entropia cruzada, estudiantes ViTFS con quantization-aware training (pesos de 1 bit o 1,58 bits y activaciones de 4 u 8 bits) y destilaciones de ViTs eficientes (EfficientViT, LeViT, MobileViT, NesT, PVT-v2, Swin-T, TinyViT).

El modelo resuelve el problema de clasificacion de categorias visualmente muy similares (razas de aves, modelos de aviones, coches) en escenarios de computo limitado, ofreciendo variantes ViTFS con Batch Normalization pensadas para inferencia en el borde. La relevancia actual reside en que combina destilacion con aumento de datos guiado por profesor y cuantizacion agresiva (hasta 1 bit en pesos) manteniendo precisiones competitivas en CUB-200-2011, Stanford Cars y FGVC Aircraft.

El repositorio ocupa 3,9 GB y se distribuye como ficheros `torch.save` con configuracion, pesos y metrica de accuracy, no como safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT, ViTFS con BatchNorm, EfficientViT, LeViT, MobileViT, NesT, PVT-v2, Swin-T, TinyViT) |
| Parametros totales | no disponible (variantes tiny, micro y nano; tamano exacto no publicado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 128, 224 o 448 px) |
| Tipos de cuantizacion | QAT con pesos de 1 bit o 1,58 bits y activaciones de 4 u 8 bits (carpeta `vitfs_qat_448`) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles) |
| Licencia | no disponible |
| Formato de pesos | `torch.save` (dict con `config`, `model`, `accuracy`, `epoch`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los estudiantes son Vision Transformers con patch de 16 px, global average pooling (GAP), registro de 4 tokens (`reg4`) y, en las variantes ViTFS, Batch Normalization para inferencia en el borde. Se entrenan desde cero y se destilan con TGDA desde un profesor ResNet-101 entrenado con counterfactual attention learning (CAL). El repositorio incluye ademas baselines equivalentes entrenados solo con entropia cruzada (`vit_ce_448`), lo que permite aislar el efecto de la destilacion.

Las variantes `vitfs_qat_448` aplican quantization-aware training sobre las lineales de cada bloque: control en precision completa (serial 52101), pesos de 1 bit (5211x) y pesos de 1,58 bits (5212x), cada uno con activaciones de precision completa, 8 bits o 4 bits (ultimo digito 1, 2 o 3). Los ficheros almacenan los pesos a precision completa y la precision efectiva se indica en `config` (`w_bits`, `a_bits`); el modelo cuantiza en el forward pass. La carpeta `vitfs_transfer` contiene modelos ViT-T y ViTFS-T afinados con entropia cruzada sobre los otros dos datasets (Aircraft, Cars, CUB) para evaluar transferencia.

## Capacidades

- Clasificacion de imagenes de grano fino en tres dominios: CUB-200-2011 (aves), Stanford Cars (coches) y FGVC Aircraft (aviones).
- Destilacion de conocimiento desde un profesor ResNet-101 con CAL hacia estudiantes ViT y ViTFS.
- Variantes ViTFS con BatchNorm orientadas a inferencia en dispositivos de borde.
- Cuantizacion QAT con pesos de 1 bit y 1,58 bits y activaciones de 4 u 8 bits.
- Destilacion de ViTs eficientes (EfficientViT, LeViT, MobileViT, NesT, PVT-v2, Swin-T, TinyViT).
- Evaluacion de transferencia entre los tres datasets de grano fino.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente discriminativo de vision.

## Casos de uso

- Clasificacion de especies de aves en aplicaciones de observacion ciudadana: los checkpoints `vitfs_448` con TinyViT o MobileViTv2 alcanzan 85-88 % top-1 en CUB-200-2011, adecuados para identificar aves en fotografias de campo con resolucion 448 px.
- Reconocimiento de modelos de coches en inventarios y tasaciones: los modelos ViTFS-T a 448 px logran 94,48 % en Stanford Cars, utiles para catalogar vehiculos a partir de una sola imagen.
- Identificacion de aeronaves en fotografia aerea o de spotting: EfficientViT-M3 y MobileViTv2-100 superan el 92 % en FGVC Aircraft, aplicable a sistemas de catalogacion de flotas.
- Inferencia en el borde con modelos cuantizados: las variantes `vitfs_qat_448` con pesos de 1,58 bits y activaciones de 8 bits reducen el coste de memoria y permiten desplegar clasificadores de grano fino en dispositivos con recursos limitados.
- Destilacion y ajuste fino de modelos propios: el repositorio incluye los baselines de entropia cruzada y los checkpoints de transferencia entre datasets, utiles como punto de partida para reentrenar sobre nuevas taxonomias de grano fino.
- Sistemas de control de calidad visual: la combinacion de GAP, registro de tokens y BatchNorm en ViTFS facilita la integracion en pipelines de inspeccion con imagenes de 128, 224 o 448 px segun el presupuesto de latencia.
- Investigacion en cuantizacion extrema: los checkpoints QAT de 1 bit y 1,58 bits permiten reproducir experimentos de degradacion de precision en tareas de grano fino.

## Benchmarks y rendimiento

Top-1 accuracy (%) reportada en la model card, un seed por configuracion, sobre el split de test de cada dataset.

| Modelo | Serial | Aircraft | Cars | CUB |
|---|---|---|---|---|
| `efficientvit_m2 <- resnet101` | 51101 | 92,50 | 94,11 | 85,42 |
| `efficientvit_m3 <- resnet101` | 51101 | 92,80 | 94,50 | 85,48 |
| `levit_128s <- resnet101` | 51101 | 88,66 | 91,98 | 81,24 |
| `mobilevit_s <- resnet101` | 51101 | 92,68 | 93,79 | 83,48 |
| `mobilevitv2_100 <- resnet101` | 51101 | 94,36 | 94,57 | 87,59 |
| `mobilevitv2_125 <- resnet101` | 51101 | 93,64 | 94,63 | 87,35 |
| `nest_tiny <- resnet101` | 51101 | 89,89 | 93,25 | 85,48 |
| `pvt_v2_b0 <- resnet101` | 51101 | no disponible | 93,79 | 86,93 |
| `pvt_v2_b1 <- resnet101` | 51101 | 92,53 | 94,29 | 86,85 |
| `swin_tiny_patch4_window7_224 <- resnet101` | 51101 | 89,62 | 93,35 | 82,40 |
| `tiny_vit_5m_224 <- resnet101` | 51101 | 93,37 | 94,43 | 88,45 |
| `vit_t16 <- resnet101` | 51101 | 61,00 | no disponible | 58,70 |
| `vitfs_tiny_patch16_gap_224 <- resnet101` | 51101 | 85,30 | no disponible | 82,72 |
| `vitfs_tiny_patch16_gap_reg4_dinov2_bn_init <- resnet101` | 51101 | 92,20 | 94,48 | 86,26 |
| `vitfs_tiny_patch16_gap_reg4_dinov2_init <- resnet101` | 51101 | 89,32 | 93,07 | 83,72 |
| `vitfs_tiny_patch16_gap_reg4_dinov2_bn_init <- resnet101` (224 desde 448) | 51201 | 90,49 | 93,91 | 81,20 |
| `vitfs_tiny_patch16_gap_reg4_dinov2_bn <- resnet101` (224) | 51202 | 60,13 | 92,64 | 79,89 |
| `vitfs_micro_patch16_gap_reg4_dinov2_bn <- resnet101` (128) | 51301 | 79,21 | 88,45 | 66,40 |

Los resultados del bloque `vitfs_qat_448` y del resto de filas de `vitfs_128` no estan completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 3,9 GB con 157 checkpoints, por lo que cada checkpoint individual es pequeno (decenas de MB en ViTFS tiny/micro/nano).
- GPU recomendadas: no disponibles en la model card; por tamano de los estudiantes ViTFS, caben en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Inferencia en CPU: viable para las variantes ViTFS con BatchNorm y resoluciones 128 o 224 px.
- Opciones de despliegue: el autor proporciona `fgir-zoo` (`tgda.create_model`) y el codigo de entrenamiento en `arkel23/TGDA`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.
- Advertencia de carga: los ficheros QAT almacenan pesos a precision completa y la precision efectiva se lee de `config`; un loader que ignore `w_bits`/`a_bits` carga sin error pero puntua al azar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CUB top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KD-QiT ViTFS-T (448) | no disponible | no aplica (448 px) | 86,26 % | no disponible | Hugging Face + `fgir-zoo` |
| KD-QiT TinyViT-5M (448) | ~5 M | no aplica (448 px) | 88,45 % | no disponible | Hugging Face + `fgir-zoo` |
| ViT-T baseline CE (448) | no disponible | no aplica (448 px) | 58,70 % | no disponible | Hugging Face |
| EfficientViT-M3 destilado (448) | no disponible | no aplica (448 px) | 85,48 % | no disponible | Hugging Face |

La comparativa se limita a variantes del propio repositorio porque la model card no reporta comparaciones con modelos externos de grano fino.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Solo clasificacion de imagenes en tres dominios (aves, coches, aviones); no es un modelo generativo ni multimodal.
- Rendimiento muy dependiente de la resolucion: los ViTFS-T a 224 px caen a 60,13 % en Aircraft frente al 92,20 % a 448 px.
- Los ficheros QAT requieren un loader que respete `w_bits` y `a_bits`; de lo contrario la precision cae a nivel de azar sin lanzar error.
- Cada checkpoint corresponde a un unico seed y a la ultima epoca; no se reportan intervalos de confianza ni medias multi-seed.
- Riesgo de sobreajuste a las taxonomias de los tres datasets; la transferencia entre dominios solo se evalua parcialmente en `vitfs_transfer`.
- No se documentan sesgos demograficos ni de dominio, pero al entrenarse sobre datasets academicos de grano fino pueden aparecer sesgos de recoleccion de imagenes.
- No hay soporte de texto, tool calling ni agentes: cualquier uso fuera de clasificacion de imagenes queda fuera del alcance del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ERISLab/KD-QiT
- Codigo de entrenamiento (TGDA): https://github.com/arkel23/TGDA
- Libreria de carga (fgir-zoo): https://github.com/arkel23/fgir-zoo
- Paper: https://arxiv.org/abs/2507.12157
