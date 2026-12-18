# lx9182/nhung-1.0-s

## Resumen

Nhung-1.0-S es un backbone de Vision Transformer compacto de 21,89 millones de parametros, desarrollado por el usuario lx9182 y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de extraccion de caracteristicas visuales preentrenado desde cero mediante un objetivo de aprendizaje autosupervisado dual que combina I-JEPA (Joint-Embedding Predictive Architecture), MAE (Masked Autoencoding) con supervision en profundidad dividida y regularizacion anticolapso de varianza-covarianza.

El modelo se entrena exclusivamente con ImageNet-100 (126.000 imagenes sin etiquetas) en una unica GPU NVIDIA L4, lo que lo convierte en un caso de estudio interesante para entrenamiento autosupervisado de bajo coste. Su relevancia radica en que, con un presupuesto de datos y computo muy reducido (10 veces menos imagenes y 5 veces menos epocas que ConvNeXt V2 Tiny de Meta), logra una precision k-NN Top-1 del 59,12% frente al 30,44% de ConvNeXt V2 Tiny, y un 73,24% en fine-tuning con 10% de datos frente al 62,78% de ViT-Small DINO.

El modelo esta disenado para extraccion de caracteristicas de imagen y clasificacion, con soporte nativo de la API de `transformers` mediante `AutoImageProcessor` y `AutoModel.from_pretrained(..., trust_remote_code=True)`, pesos en `safetensors` y soporte de resolucion dinamica mediante RoPE 2D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small) con stem micro-convolucional intra-parche, RoPE 2D, QK-Norm, SwiGLU y LayerScale |
| Parametros totales | 21.893.424 (21,89 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada dinamica via RoPE 2D) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en` en metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Nhung-1.0-S es un Vision Transformer de 12 capas y dimension oculta 1024, disenado para ser isoparametrico con ViT-Small (21,89 M de parametros). Incorpora varias mejoras sobre el ViT estandar: un stem micro-convolucional de 3 capas aislado dentro de cada parche de 16x16 (lo que anade sesgo inductivo local sin fuga de informacion entre parches bajo enmascaramiento), codificacion posicional rotatoria 2D (RoPE 2D) que preserva la geometria relativa exacta y permite resoluciones dinamicas en evaluacion, cuatro tokens de registro aprendibles (ICLR 2024) para suprimir artefactos de fondo, Pre-RMSNorm con QK-Norm y atencion SDPA con FlashAttention, FFN SwiGLU con dimension oculta 1024 y LayerScale con inicializacion gamma de 1e-4 para estabilizar el entrenamiento desde cero sobre solo 126.000 imagenes.

El entrenamiento es completamente autosupervisado sobre ImageNet-100 (126.000 imagenes, 0 etiquetas) durante 300 epocas. El objetivo dual combina una perdida JEPA de prediccion latente en la capa final (L=12) sobre 4 bloques objetivo muestreados aleatoriamente, con una perdida MAE de reconstruccion de pixeles que solo supervisa la capa intermedia 8 (Split-Depth Supervision). De este modo, las capas semanticas superiores (bloques 9 a 12) reciben gradiente cero de la reconstruccion de pixeles, evitando el conflicto de gradientes entre ambos objetivos. Se anade una regularizacion anticolapso de varianza-covarianza sobre las representaciones medias del batch. El codificador objetivo se actualiza mediante EMA con momentum coseno de 0,996 a 1,000.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings visuales de alta calidad para tareas downstream.
- Clasificacion de imagenes mediante `AutoModelForImageClassification` y fine-tuning.
- Evaluacion con k-NN sobre caracteristicas congeladas.
- Fine-tuning con pocas muestras (low-shot) con AdamW, lr=1e-4 y 30 epocas.
- Soporte de resolucion dinamica en evaluacion gracias a RoPE 2D.
- Inferencia rapida en GPU L4: 930,7 imagenes por segundo, superior a Swin-Tiny (805,1) y ConvNeXt V2 Tiny (525,0).
- No dispone de capacidades de generacion de texto, tool calling, agentes, razonamiento linguistico, vision-lenguaje ni audio.

## Casos de uso

- Clasificacion de imagenes con pocas etiquetas: el modelo alcanza un 73,24% Top-1 con solo el 10% de datos de fine-tuning, por lo que es adecuado para dominios donde etiquetar es caro, como inspeccion industrial o diagnostico medico preliminar, usando el backbone congelado o con fine-tuning ligero.
- Recuperacion de imagenes por similitud (image retrieval): las caracteristicas extraidas con k-NN Top-1 del 59,12% sobre ImageNet-100 permiten construir indices vectoriales para busqueda visual en catalogos de producto o archivos fotograficos.
- Preentrenamiento de bajo coste como linea base de investigacion: al entrenarse en una sola L4 con 126.000 imagenes, sirve como referencia reproducible para estudiar objetivos autosupervisados duales (JEPA + MAE) sin grandes presupuestos de computo.
- Deteccion de duplicados y near-duplicates visuales: los embeddings del backbone permiten comparar imagenes mediante distancia coseno en pipelines de moderacion de contenido o deduplicacion de datasets.
- Extraccion de caracteristicas para modelos downstream ligeros: al ser isoparametrico con ViT-Small, se puede conectar a cabezas de clasificacion, segmentacion o deteccion con coste de adaptacion minimo.
- Prototipado rapido en entornos con GPU consumer: su tamano de 21,89 M de parametros y su rendimiento de 930,7 imgs/s en L4 lo hacen viable para iteracion rapida en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Nhung-1.0-S | Comparativa | Diferencia |
|---|---|---|---|
| Full k-NN Top-1 (ImageNet-100) | 59,12% | ConvNeXt V2 Tiny FCMAE: 30,44% | +28,68 pp |
| Low-Shot 10% Fine-Tune Top-1 | 73,24% | ViT-Small DINO: 62,78% | +10,46 pp |
| Throughput inferencia (L4) | 930,7 imgs/s | Swin-Tiny: 805,1 imgs/s; ConvNeXt V2 Tiny: 525,0 imgs/s | +125,6 y +405,7 imgs/s |

Las comparativas se realizaron con condiciones de entrenamiento distintas: Nhung-1.0-S uso 126.000 imagenes y 300 epocas, mientras que ConvNeXt V2 Tiny FCMAE uso 1,28 M de imagenes y 1.600 epocas, y ViT-Small DINO se evaluo con ajuste identico (AdamW, lr=1e-4, 30 epocas). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al no ser un modelo linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en precision completa (21,89 M de parametros x 4 bytes), mas activaciones; el repositorio ocupa 0,2 GB.
- GPU recomendadas: NVIDIA L4 (referencia del autor, 930,7 imgs/s), A100, H100 para lotes grandes; cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en precision completa.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con amplio margen.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, `AutoImageProcessor` y `AutoModelForImageClassification`; al usar codigo personalizado (`custom_code`), es necesario `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: 930,7 imgs/s en NVIDIA L4 segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nhung-1.0-S | 21,89 M | Resolucion dinamica via RoPE 2D | k-NN 59,12%; low-shot 73,24%; 930,7 imgs/s en L4 | MIT | Hugging Face (lx9182/nhung-1.0-s) |
| ViT-Small DINO | ~21,7 M | 224x224 fija | Low-shot 10%: 62,78% | No disponible | Hugging Face / repositorios Meta |
| ConvNeXt V2 Tiny FCMAE | ~28,6 M | 224x224 fija | k-NN 30,44%; 525,0 imgs/s en L4 | No disponible | Hugging Face / repositorios Meta |
| Swin-Tiny | ~28,3 M | 224x224 fija | 805,1 imgs/s en L4 | No disponible | Hugging Face / repositorios Microsoft |

La comparativa directa con ViT-Small DINO y ConvNeXt V2 Tiny FCMAE proviene de la propia model card; los datos de Swin-Tiny se limitan al throughput en L4. No se dispone de comparativas con otros backbones autosupervisados como DINOv2 o MAE estandar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento se realizo exclusivamente sobre ImageNet-100, un subconjunto de 100 clases de ImageNet; el modelo puede generalizar peor a dominios visuales alejados de esa distribucion (imagenes medicas, satelitales, etc.).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las caracteristicas extraidas pueden ser poco discriminativas en clases fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo procesa imagenes; la etiqueta de idioma `en` en metadatos no implica capacidades linguisticas. La resolucion de entrada es dinamica via RoPE 2D, pero el entrenamiento se realizo a 224x224, por lo que resoluciones muy superiores pueden degradar el rendimiento.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; no obstante, el modelo usa `custom_code`, por lo que es necesario revisar el codigo remoto antes de desplegarlo en produccion.
- Caveats para produccion: el modelo tiene solo 100 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; los benchmarks publicados provienen unicamente del autor y no han sido replicados de forma independiente. Ademas, las comparativas con ConvNeXt V2 Tiny y ViT-Small DINO no son estrictamente equivalentes en presupuesto de entrenamiento (salvo en el caso del low-shot, que si usa ajuste identico). No se documentan tipos de cuantizacion ni soporte para despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/lx9182/nhung-1.0-s
- Dataset de preentrenamiento: https://huggingface.co/datasets/clane9/imagenet-100
- Paper de tokens de registro (ICLR 2024): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible
- Demo: no disponible
