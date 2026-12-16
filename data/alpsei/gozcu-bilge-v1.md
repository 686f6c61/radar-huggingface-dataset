# alpsei/gozcu-bilge-v1

## Resumen

Gözcü-Bilge v1 es un adaptador de proyección bidireccional (arquitectura `DualResidualMLP`) que alinea en un espacio vectorial común de 768 dimensiones el modelo de texto turco `BILGEM-AI/Bilge-embedding-1B` (2048 dim) y el modelo de visión `google/siglip-so400m-patch14-384` (1152 dim). Lo publica el usuario alpsei como contribución comunitaria independiente, sin relación con TÜBİTAK ni TÜBİTAK BİLGEM, y su propósito es habilitar recuperación imagen-texto (image-text retrieval) en turco sobre backbones congelados.

El adaptador se entrena sobre el dataset `alpsei/coco-2017-turkish-35k` (30.000 ejemplos de entrenamiento y 5.000 de validación, derivados de MS COCO 2017 con descripciones en turco) con pérdida InfoNCE simétrica (CLIP Loss) y `label_smoothing=0.1`. No es un modelo generativo: es un componente de embedding multimodal que produce vectores comparables entre imágenes y texto turco.

Su relevancia radica en que permite construir sistemas de búsqueda multimodal en turco reutilizando dos backbones ya existentes y congelados, entrenando únicamente un adaptador ligero, lo que reduce drásticamente el coste de entrenamiento frente a un modelo multimodal completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador `DualResidualMLP` (proyección bidireccional) sobre backbones congelados SigLIP + Bilge |
| Parametros totales | No disponible (el tamaño del repo es 0.0 GB; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador es ligero) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 para el adaptador y el código; los backbones tienen licencias propias (Bilge Community License para Bilge; la de SigLIP según su repo) |
| Formato de pesos | safetensors (`model.safetensors`) + código Python (`modeling_gozcu.py`) |
| Dimension de proyeccion | 768 |
| Backbone de imagen | `google/siglip-so400m-patch14-384` (1152 dim, congelado) |
| Backbone de texto | `BILGEM-AI/Bilge-embedding-1B` (2048 dim, congelado) |
| Dataset de entrenamiento | `alpsei/coco-2017-turkish-35k` (30.000 train, 5.000 validation) |
| Funcion de perdida | InfoNCE simétrica (CLIP Loss), `label_smoothing=0.1` |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador de proyección bidireccional denominado `DualResidualMLP`, con `img_dim=1152`, `txt_dim=2048`, `proj_dim=768`, `num_blocks=1` y `dropout=0.4`. Proyecta las representaciones del backbone visual SigLIP (1152 dim) y del backbone textual Bilge (2048 dim) a un espacio común de 768 dimensiones, de modo que imagen y texto puedan compararse mediante similitud coseno o producto escalar.

Ambos backbones permanecen congelados durante el entrenamiento; solo se optimizan los pesos del adaptador. El entrenamiento emplea pérdida InfoNCE simétrica (CLIP Loss) con `label_smoothing=0.1` sobre `alpsei/coco-2017-turkish-35k`, compuesto por 30.000 pares de entrenamiento y 5.000 de validación extraídos de MS COCO 2017 con descripciones en turco. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Recuperación imagen-texto y texto-imagen en turco (image-text retrieval bidireccional).
- Generación de embeddings multimodales en un espacio común de 768 dimensiones.
- Búsqueda semántica de imágenes a partir de consultas en lenguaje natural en turco.
- Indexación de colecciones de imágenes para búsqueda por similitud vectorial.
- No es un modelo generativo: no produce texto ni imágenes.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al turco según la información disponible.

## Casos de uso

- Búsqueda de imágenes por descripción en turco: indexar un catálogo de imágenes con el backbone SigLIP, proyectar las consultas de texto con Bilge y recuperar las imágenes más similares por similitud en el espacio de 768 dimensiones.
- Etiquetado automático de imágenes en turco: dado un conjunto de descripciones candidatas, recuperar la más afín a cada imagen mediante la dirección imagen-texto del adaptador.
- Moderación o filtrado de contenido visual: comparar imágenes contra listas de descripciones textuales en turco para detectar coincidencias semánticas.
- Organización de archivos multimedia: agrupar imágenes por similitud vectorial a partir de consultas textuales en turco, útil en gestores documentales o DAM.
- Sistemas de recomendación visual: usar embeddings de imagen y de texto en un espacio común para recomendar imágenes relacionadas con preferencias expresadas en turco.
- Accesibilidad y descripción asistida: recuperar descripciones en turco relevantes para una imagen como paso previo a la generación de alt-text.
- Búsqueda dentro de colecciones de productos o patrimonio cultural: consultas en turco sobre catálogos de imágenes con recuperación semántica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO-2017 Turkish Validation (5.000 imágenes):

| Direccion | R@1 | R@5 | R@10 |
|---|---|---|---|
| Metinden Görsele (T2I) | 30.8% | 60.0% | 72.8% |
| Görselden Metne (I2T) | 30.4% | 59.3% | 71.6% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: no disponible (el tamaño del repo es 0.0 GB y el recuento de parámetros no está verificado; el adaptador es ligero por diseño).
- La VRAM real depende de los backbones: `BILGEM-AI/Bilge-embedding-1B` (modelo de texto de ~1B parámetros según su nombre) y `google/siglip-so400m-patch14-384` (backbone visual SigLIP So400m), que deben cargarse por separado.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño de los backbones, se requiere una GPU con VRAM suficiente para cargar ambos modelos (no se proporcionan cifras concretas).
- Opciones de despliegue: carga manual con `huggingface_hub` y `safetensors` según el snippet de la model card (`modeling_gozcu.py` + `model.safetensors`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia estructural, el adaptador se apoya en `google/siglip-so400m-patch14-384` y `BILGEM-AI/Bilge-embedding-1B`, pero no se ofrecen datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El adaptador no incluye los pesos de los backbones: es obligatorio descargar y respetar las licencias de `google/siglip-so400m-patch14-384` y `BILGEM-AI/Bilge-embedding-1B`.
- `BILGEM-AI/Bilge-embedding-1B` está bajo Bilge Community License (`bilge-community-1.0`), con condiciones distintas a Apache 2.0; el uso comercial debe revisarse en https://bilge.gov.tr/license.
- El dataset `alpsei/coco-2017-turkish-35k` deriva de MS COCO 2017 y está sujeto a las condiciones de uso de MS COCO.
- Modelo comunitario independiente: no está creado, respaldado ni patrocinado por TÜBİTAK ni TÜBİTAK BİLGEM.
- Cobertura lingüística limitada al turco; no se documenta soporte para otros idiomas.
- No es un modelo generativo: no debe usarse para generar texto, imágenes ni respuestas conversacionales.
- Riesgo de sesgos heredados de los backbones y del dataset COCO (sesgos de representación de personas, objetos y escenas).
- El rendimiento de recuperación (R@1 ~30%) es moderado; para producción conviene validar sobre el dominio concreto y considerar reentrenamiento o ajuste del adaptador.
- No se documentan límites de longitud de contexto ni comportamiento con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/alpsei/gozcu-bilge-v1
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo base de texto: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo base visual: https://huggingface.co/google/siglip-so400m-patch14-384
- Dataset: https://huggingface.co/datasets/alpsei/coco-2017-turkish-35k
