# 4rtemi5/sinter-ssl

## Resumen

Sinter-SSL es un método de aprendizaje autosupervisado (SSL) de representaciones visuales desarrollado por Raphael Pisoni (publicado bajo el usuario 4rtemi5). El repositorio distribuye pesos preentrenados de un Vision Transformer pequeño ViT-S/16 entrenado desde cero sobre ImageNet-1k durante 200 épocas, sin profesor EMA en el objetivo de entrenamiento, sin bancos de prototipos ni transporte óptimo de Sinkhorn, y sin blanqueado forzado de covarianza gaussiana. La propuesta entrena directamente en espacio euclídeo sin normalizar con weight decay estrictamente nulo.

El checkpoint está pensado para extracción de características de imagen (`image-feature-extraction`) y para tareas de descubrimiento de objetos y localización débil de primer plano. Su interés actual radica en que demuestra que un ViT-S/16 puede entrenarse de forma autosupervisada en una única GPU de 32 GB usando 24 recortes por imagen (4 de 224x224 y 20 de 96x96, lote N=1024) sin pasos de optimizador divergentes ni omitidos, y alcanza resultados competitivos en ImageNet-1k y transferencia congelada a CUB-200-2011 sin usar cajas delimitadoras.

La arquitectura es un ViT-S/16 estándar (384 dimensiones de embedding, parches de 16x16 sobre 224x224, rejilla de 14x14 = 196 tokens espaciales más el token `[CLS]`). El repo ocupa 0,3 GB e incluye dos ficheros `.safetensors` de 134,5 MiB cada uno en `float32`, con configuración embebida en la cabecera y sin ficheros pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-S/16 (transformer de visión, parches 16x16, embedding 384) |
| Parametros totales | no disponible (el repo indica ViT-S/16; el tamaño de pesos es 134,5 MiB por checkpoint en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224, rejilla de 196 parches) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | en (etiqueta declarada en la model card; el modelo procesa imágenes, no texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (self-contained, con metadatos de arquitectura en `__metadata__["sinter_meta"]`) |

## Arquitectura y entrenamiento

El modelo es un ViT-S/16 entrenado con el método Sinter-SSL, que se describe como aprendizaje autosupervisado sin profesor ("teacher-free") mediante compresión de grano euclídea. A diferencia de enfoques tipo DINO, BYOL o SwAV, el objetivo de entrenamiento no emplea un profesor EMA con momentum, no usa bancos de prototipos ni asignación de Sinkhorn, y no impone blanqueado de covarianza gaussiana. El entrenamiento se realiza directamente en espacio euclídeo sin normalizar con weight decay exactamente cero.

El entrenamiento se llevó a cabo durante 200 épocas sobre ImageNet-1k (`ILSVRC/imagenet-1k`) con 24 recortes por imagen (4 de 224x224 y 20 de 96x96) y tamaño de lote N=1024, en una única GPU de 32 GB, sin pasos de optimizador divergentes ni omitidos. El repo incluye dos variantes de pesos: los pesos EMA pasivos de la época 200, orientados a evaluación en ImageNet-1k, localización y transferencia con aumentos; y un "soup" proyectado en la variedad de las épocas {180, 190, 200} calculado en float64, orientado a vecinos más cercanos en espacio euclídeo y transferencia congelada a CUB-200-2011. Ambos ficheros almacenan todos los tensores `params/*` y `batch_stats/*` (backbone, normas espaciales y de CLS aisladas, cabezas de proyección SSL, predictor RoI y sonda de monitorización online) junto con metadatos de arquitectura saneados.

## Capacidades

- Extracción de características de imagen con representaciones de 384 dimensiones (salida espacial final), 768 dimensiones (CLS + espacial) y hasta 4608 dimensiones combinando los últimos 4 bloques con CLS, espacial y media.
- Localización débil de primer plano sin parámetros adicionales mediante una puerta radial espacial `z_t / (1 + z_t)` sobre la rejilla de 14x14 parches, con coste O(T).
- Segmentación no supervisada de objetos (Soft TokenCut radial-ponderado, coste O(T^3) por eigendescomposición) y descubrimiento de objetos.
- Evaluación lineal y congelada (frozen probe) sobre ImageNet-1k y transferencia congelada a CUB-200-2011 sin preentrenamiento en CUB.
- Aprendizaje con pocos ejemplos (low-shot 1% y 10% con distancia L2).
- Extracción de tokens espaciales y del token `[CLS]` mediante `encode_tokens`, y de los últimos N bloques mediante `extract_n_last_blocks`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de visión puro.

## Casos de uso

- Recuperación de imágenes por similitud: usar las representaciones de 768 o 4608 dimensiones como embedding para búsqueda por vecino más cercano en catálogos visuales, con la ventaja de que el modelo no requiere fine-tuning para obtener buena separación semántica (55,50% raw 20-NN y 62,01% con Power-ZCA en ImageNet-1k).
- Localización de objetos sin anotaciones: aplicar la puerta radial `z_t / (1 + z_t)` para obtener mapas de certeza de primer plano con CorLoc@0.5 del 85,33% en CUB-200-2011 sin usar cajas durante el entrenamiento, útil en pipelines de etiquetado asistido.
- Segmentación no supervisada en imágenes médicas o industriales: el método Soft TokenCut radial-ponderado alcanza 69,36% de Box mIoU y 51,65% de Mask mIoU en CUB-200-2011, adecuado para aislar regiones de interés antes de un clasificador supervisado.
- Clasificación con pocos ejemplos: con solo el 1% o 10% de etiquetas de ImageNet-1k y una sonda L2 congelada se obtienen 47,19% y 61,35% respectivamente, lo que permite prototipar clasificadores en dominios con escasez de anotaciones.
- Transferencia a dominios de grano fino: el checkpoint `soup_180_190_200` alcanza 61,22% congelado en CUB-200-2011 con imágenes recortadas y 58,44% sin recortar (95,5% de retención sin cajas), útil para clasificación de especies, productos o defectos.
- Extracción de características en pipelines de visión con JAX/Flax: el modelo se carga directamente desde URIs `hf://` con `load_checkpoint` y `build_model_from_config`, integrándose en servicios de inferencia escritos en JAX sin conversión a otros formatos.
- Investigación en SSL: como referencia reproducible de entrenamiento autosupervisado sin profesor EMA ni Sinkhorn, permite comparar objetivos de entrenamiento en un ViT-S/16 con configuración conocida (200 épocas, 24 recortes, lote 1024).

## Benchmarks y rendimiento

Calidad de representación en ImageNet-1k (`sinter_ssl_vits16_in1k_ep200_ema.safetensors`):

| Readout del backbone | Dim | Centroide online | Raw Euc. 20-NN | Power-ZCA 20-NN | Low-Shot 1% / 10% L2 | Frozen Probe (Val-Sel) | Online-Aug Probe (Top-1 / Top-5) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Espacial del último bloque (L=1) | 384 | 65,86% | 52,93% | 60,90% | 46,61% / 60,74% | 67,63% | no disponible |
| `[CLS]` + espacial último bloque (L=1) | 768 | 65,86% | 55,50% (55,56% Soup) | 62,01% | 47,19% / 61,35% | 68,72% | no disponible |
| `[CLS]` + espacial 4 bloques (L=4, Val-Sel) | 3072 | 65,86% | 51,42% | 64,25% | 44,87% / 60,58% | 70,13% | no disponible |
| `[CLS]` + espacial + media 4 bloques (L=4) | 4608 | 65,86% | 49,06% | 63,87% | 44,14% / 60,19% | 70,18% | 71,16% / 90,05% |
| Manifold Soup {180,190,200} (L=4 / mejor) | 4608 | 65,72% | 55,56% (L=1) | 64,17% (3072-D) | 47,10% / 61,35% (L=1) | 70,16% (70,09% 3072-D) | no disponible |

Localización zero-shot de primer plano y transferencia congelada en CUB-200-2011 (N = 5.794 imágenes de test sin recortar):

| Tap / checkpoint (backbone IN-1k congelado) | Complejidad | Box-Int. AUROC | Mask mIoU | Box mIoU | CorLoc@0.5 (tau train-sel) | CorLoc@0.5 (tau fijo 0,50 / Otsu) |
|---|---:|---:|---:|---:|---:|---:|
| Puerta radial espacial `z_t/(1+z_t)` (EMA) | O(T), 0 parámetros | 93,41% | 58,31% | 62,26% | 85,33% | 82,26% / 77,63% |
| Puerta radial espacial `z_t/(1+z_t)` (Soup {180,190,200}) | O(T), 0 parámetros | 93,39% | 58,27% | 62,21% | 85,02% | no disponible |
| Atención direccional `[CLS]`-parche | O(T), 0 parámetros | 91,70% | 40,81% | 59,00% | 73,32% | no disponible |
| Soft TokenCut radial-ponderado | O(T^3) eig. | 89,44% | 51,65% | 69,36% | 82,53% | 72,02% / 60,41% |

Transferencia congelada a CUB-200-2011 (sin preentrenamiento en CUB):
- `ep200_ema`: 61,10% congelado / 63,03% online-aug (recortadas); 57,97% congelado / 57,82% online-aug (sin recortar).
- `soup_180_190_200`: 61,22% congelado (recortadas); 58,44% congelado (sin recortar, 95,5% de retención sin cajas).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan 134,5 MiB; con activaciones para un lote pequeño a 224x224 (196 parches + CLS, embedding 384) la inferencia cabe holgadamente en GPUs de 8 GB. Para lotes grandes o extracción de los últimos 4 bloques con concatenación de 4608 dimensiones conviene reservar 4-8 GB adicionales.
- GPU recomendadas: el checkpoint se entrenó en una única GPU de 32 GB (no se especifica el modelo exacto). Para inferencia son suficientes GPUs consumer como RTX 3060/4070/4090; para entrenamiento desde cero con lote N=1024 y 24 recortes por imagen se necesita al menos una GPU de 32 GB (por ejemplo A100 40 GB, H100 o similares).
- Cabe en GPU consumer: sí, para inferencia y evaluación congelada en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria.
- Opciones de despliegue: el modelo se distribuye para JAX/Flax y se carga con el repositorio `sinter-ssl` (`uv sync`, `load_checkpoint`, `build_model_from_config`). No se documentan conversiones a GGUF, ONNX ni despliegues con vLLM, llama.cpp, Ollama o TGI (no disponibles).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamaño | Contexto / entrada | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sinter-SSL ViT-S/16 (este modelo) | ViT-S/16, embedding 384 | 224x224, 196 parches | 70,18% frozen probe IN-1k; 85,33% CorLoc@0.5 CUB-200 | AGPL-3.0 | Hugging Face (flax, safetensors) |
| DINO ViT-S/16 | ViT-S/16, embedding 384 | 224x224 | no disponible en esta ficha | no disponible | no disponible |
| I-JEPA ViT-S/16 | ViT-S/16 | 224x224 | no disponible en esta ficha | no disponible | no disponible |
| MAE ViT-S/16 | ViT-S/16 | 224x224 | no disponible en esta ficha | no disponible | no disponible |

Nota: la comparativa se limita a indicar alternativas de la misma categoría (ViT-S/16 autosupervisado); no se dispone de cifras verificadas de esos modelos en la información proporcionada, por lo que no se comparan números concretos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos propietarios requiere revisión legal y, en general, obligaciones de liberación de código derivado. No es apta para integración directa en software cerrado sin análisis jurídico.
- Sesgos conocidos: no se documentan análisis de sesgos en la información disponible. El entrenamiento se limita a ImageNet-1k, con la distribución y los sesgos de esa base de datos (clases de objetos cotidianos, predominancia de inglés en las etiquetas).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las representaciones y los mapas de localización pueden producir segmentaciones erróneas en dominios alejados de ImageNet-1k; los resultados de localización se han medido en CUB-200-2011 y no se garantizan en otros dominios.
- Limitaciones de contexto o idioma: el modelo procesa imágenes de 224x224; no es un modelo de lenguaje y la etiqueta de idioma "en" refleja únicamente el idioma de la documentación. No hay soporte multilingüe ni de texto.
- Restricciones de producción: el repo tiene 0 descargas y 0 likes, creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado. La API de carga depende del repositorio `sinter-ssl` y de JAX/Flax, lo que limita la portabilidad frente a formatos como GGUF u ONNX.
- Los pesos se distribuyen solo en float32 y sin cuantizaciones oficiales; el despliegue en entornos con restricciones de memoria requiere conversión manual no documentada.
- El checkpoint "soup" se calcula en float64 y se convierte a float32; no se documenta su comportamiento fuera de las tareas evaluadas (ImageNet-1k y CUB-200-2011).

## Enlaces

- Hugging Face: https://huggingface.co/4rtemi5/sinter-ssl
- Repositorio de código: https://github.com/4rtemi5/sinter-ssl
- Paper (PDF): https://pisoni.ai/Sinter-SSL.pdf
- DOI: https://doi.org/10.5281/zenodo.25292695
- Blog del autor: https://pisoni.ai/posts/sinter-ssl/
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
