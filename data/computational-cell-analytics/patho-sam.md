# computational-cell-analytics/patho-sam

## Resumen

PathoSAM es una familia de modelos de segmentación de imágenes derivada de Segment Anything (SAM) de Meta, ajustada específicamente para segmentación de núcleos en imágenes de histopatología. La desarrolla el grupo computational-cell-analytics y se publica bajo el marco de trabajo micro-sam, con tres variantes según el backbone de SAM: ViT-Base (`vit_b_histopathology`), ViT-Large (`vit_l_histopathology`) y ViT-Huge (`vit_h_histopathology`).

El modelo resuelve la segmentación de núcleos celulares en tejido histopatológico, tanto en modo interactivo (con puntos de prompt, al estilo SAM) como en modo automático de instancia y en modo semántico de tipos de núcleo (este último solo disponible para la variante ViT-Base, con 6 clases de PanNuke). Cada variante se distribuye con dos ficheros: el modelo SAM para segmentación interactiva y un decodificador para segmentación automática de instancias.

Es relevante por su integración con micro-sam y con el repositorio patho-sam para procesamiento de imágenes de portaobjetos completas (whole-slide images), y porque ofrece una alternativa abierta (licencia MIT) y reproducible para segmentación celular en patología digital, un caso de uso con alta demanda en investigación biomédica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ViT (backbone de Segment Anything: ViT-Base, ViT-Large y ViT-Huge) con decodificador de máscaras tipo promptable |
| Parámetros totales | no disponible (tres variantes con backbone ViT-B, ViT-L y ViT-H) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; ventana de entrada de 1024×1024 píxeles propia de SAM, no confirmada en la información disponible) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (los pesos derivados de SAM, Apache 2.0) |
| Formato de pesos | `.pt` (PyTorch), con ficheros `<modelo>.pt`, `<modelo>_decoder.pt` y `vit_b_histopathology_semantic_segmentation_decoder.pt` |

Variantes disponibles:

| Variante | Backbone |
|---|---|
| `vit_b_histopathology` | ViT-Base |
| `vit_l_histopathology` | ViT-Large |
| `vit_h_histopathology` | ViT-Huge |

## Arquitectura y entrenamiento

PathoSAM parte de los checkpoints oficiales de Segment Anything de Meta (`facebook/sam-vit-base`, `facebook/sam-vit-large` y `facebook/sam-vit-huge`) y los ajusta mediante fine-tuning sobre imágenes de histopatología para segmentación de núcleos. La arquitectura mantiene el esquema de SAM: un codificador de imagen ViT, un codificador de prompt (puntos, cajas) y un decodificador de máscara que produce máscaras candidatas con puntuaciones.

Además del modelo SAM ajustado para segmentación interactiva, se publican decodificadores adicionales: uno de segmentación automática de instancias (uno por variante) y uno de segmentación semántica de tipos de núcleo para la variante ViT-Base, que produce 6 clases de PanNuke (0 fondo, 1 neoplásico, 2 inflamatorio, 3 conectivo, 4 muerto, 5 epitelial). El detalle de los datos de entrenamiento se remite a la publicación PathoSAM (MIDL 2025, Proceedings of Machine Learning Research vol. 301); no se especifican en la información disponible el número de tokens ni de imágenes, ni si se emplearon métodos de alineación adicionales.

## Capacidades

- Segmentación interactiva de núcleos mediante prompts por puntos (positivos/negativos) con `predict()`, al estilo SAM.
- Segmentación automática de instancias de núcleo mediante un decodificador específico (`automatic_instance_segmentation`).
- Segmentación semántica de tipos de núcleo con 6 clases PanNuke, solo con el decodificador de la variante ViT-Base.
- Procesamiento de imágenes RGB de 8 bits en 2D.
- Integración con el pipeline de micro-sam (obtención de modelos por nombre via `get_sam_model`).
- Soporte para imágenes de portaobjetos completas a través del repositorio patho-sam.
- No se reportan capacidades de generación de texto, visión general, tool calling ni agentes; el modelo es exclusivamente de segmentación de imagen.

## Casos de uso

- Segmentación interactiva de núcleos en investigación anatomo-patológica: un patólogo o investigador marca puntos sobre una imagen histológica y obtiene la máscara del núcleo seleccionado, útil para anotación asistida de datasets.
- Generación automática de máscaras de instancia: el decodificador automático permite obtener segmentaciones de todos los núcleos de una región sin interacción manual, adecuado para análisis morfométrico a gran escala.
- Clasificación semántica de núcleos por tipo (neoplásico, inflamatorio, conectivo, muerto, epitelial) usando el decodificador semántico de ViT-Base, aplicable a estudios de composición celular en tejido tumoral.
- Análisis de imágenes de portaobjetos completas (WSI) en pipelines de patología digital, mediante la integración con patho-sam para dividir y procesar el slide.
- Anotación asistida para entrenamiento de modelos posteriores: el modo interactivo reduce el coste de etiquetado en proyectos de segmentación celular.
- Reproducción de experimentos biomédicos en entornos abiertos: al estar bajo licencia MIT y publicarse pesos y código, permite reproducir y comparar resultados sin restricciones de licencia prohibitivas.
- Integración en flujos de investigación con micro-sam, reutilizando la API existente del ecosistema y los modelos descargables por nombre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita en la información; el tamaño del repositorio es de 4.4 GB, coherente con los tres backbones ViT-B, ViT-L y ViT-H y sus decodificadores. La variante ViT-Base es la más ligera y la ViT-Huge la que más memoria consume.
- GPU recomendadas: no disponibles en la información; por el tipo de modelo (SAM ViT-B/L/H) son razonables —aunque no confirmadas en los datos— GPU de datacenter como A100 o H100 para las variantes grandes, y GPU de consumo como RTX 4090 para la variante ViT-Base.
- ¿Cabe en GPU de consumo?: no confirmado en la información disponible; la variante ViT-Base es la candidata clara, pero no hay datos de VRAM explícitos.
- Opciones de despliegue: Python con `micro-sam` (librería oficial) y `huggingface_hub` para descarga de pesos; el modelo se usa como PyTorch (`torch.load`), no se mencionan integraciones con vLLM, llama.cpp u Ollama (no procede para un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone / tipo | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| PathoSAM (`vit_b/l/h_histopathology`) | ViT-B/L/H fine-tune de SAM | Histopatología (núcleos) | MIT | Hugging Face + micro-sam |
| Segment Anything (SAM) original (`facebook/sam-vit-*`) | ViT-B/L/H | Segmentación general | Apache 2.0 | Meta / Hugging Face |
| micro-sam (μSAM) modelos generales | ViT fine-tune de SAM | Microscopía general | MIT (según proyecto micro-sam) | Hugging Face / micro-sam |
| Otros modelos de segmentación de núcleos en histopatología | no disponible | Histopatología | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación o falsos positivos en máscaras: como modelo de segmentación, puede producir segmentaciones incorrectas ante imágenes fuera de distribución o artefactos histológicos; requiere validación en cada caso de uso.
- Dominio restringido: ajustado a histopatología para núcleos; no se garantiza su rendimiento en otros dominios de imagen.
- La segmentación semántica de tipos de núcleo solo está disponible para `vit_b_histopathology`; no se publica decodificador semántico para ViT-L ni ViT-H.
- Dependencia de la librería `micro-sam` y de la API de SAM; las actualizaciones de estas librerías pueden romper la compatibilidad de los scripts de ejemplo.
- Licencia MIT para los pesos de PathoSAM, pero los modelos base de SAM son Apache 2.0; conviene revisar `LICENSE-SAM.txt` del repositorio antes de redistribuir.
- No se dispone de datos de sesgo, cobertura geográfica del dataset de entrenamiento ni evaluación multilingüe o multirracial en la información proporcionada.
- No se han publicado benchmarks en la información disponible, por lo que no es posible comparar rendimiento numérico contra alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/computational-cell-analytics/patho-sam
- Repositorio patho-sam: https://github.com/computational-cell-analytics/patho-sam
- Documentación de micro-sam: https://computational-cell-analytics.github.io/micro-sam/
- Artículo PathoSAM (MIDL 2025, PMLR 301): https://proceedings.mlr.press/v301/griebel26a.html
- arXiv PathoSAM: https://arxiv.org/abs/2502.00408
- Artículo μSAM (Nature Methods): https://www.nature.com/articles/s41592-024-02580-4
- Artículo SAM (ICCV): https://doi.org/10.1109/ICCV51070.2023.00371
- Repositorio SAM original: https://github.com/facebookresearch/segment-anything
