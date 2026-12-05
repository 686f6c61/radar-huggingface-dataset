# 1aurent/beitv2_base_patch16_224.beph

## Resumen

BEPH (beitv2_base_patch16_224.beph) es un modelo de visión fundacional para histopatología desarrollado por el equipo de Yang et al. y adaptado al ecosistema timm por el usuario de Hugging Face 1aurent. Se trata de un Vision Transformer (ViT-Base/16) preentrenado con BEiT v2 (masked image modeling con tokenización semántica) sobre parches extraídos de láminas completas (whole-slide images) del dataset TCGA. Su propósito es servir como extractor de embeddings (backbone de features) para tareas de diagnóstico de cáncer y predicción de supervivencia a partir de imágenes histológicas.

El modelo se publica como un foundation model de histopatología auto-supervisado, lo que permite transferir sus representaciones a múltiples tareas downstream (clasificación de subtipos tumorales, detección de metástasis, análisis de supervivencia) sin requerir etiquetado masivo. Su relevancia radica en la creciente demanda de modelos generalizables en patología digital, donde los datos etiquetados son escasos y costosos de obtener. El trabajo asociado fue publicado en Nature Communications en 2025, lo que respalda su rigor científico.

Con 85,8 millones de parámetros, entradas de 224 x 224 píxeles y pesos en safetensors compatibles con timm, es suficientemente ligero para ejecutarse en hardware modesto y para integrarse en pipelines de análisis multi-instances (por ejemplo, MIL sobre miles de parches por lámina).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base/16) preentrenado con BEiT v2, con relative position bias y layer scale 0.1 |
| Parametros totales | 85.761.984 (85,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224 x 224, parches 16 x 16, 196 tokens espaciales) |
| Tipos de cuantizacion | no disponible (pesos en precisión original, probablemente FP32) |
| Idiomas soportados | no disponible (modelo de visión, no procesa texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (también disponible el checkpoint original BEPH_backbone.pth en el repo de GitHub) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño Base con parches de 16 x 16 píxeles y resolución de entrada de 224 x 224 x 3, lo que genera 196 tokens espaciales. Incorpora sesgo de posición relativa (relative position bias) y layer scale con factor 0.1, detalles característicos de las implementaciones BEiT en timm. El preentrenamiento utiliza BEiT v2, una variante de masked image modeling que emplea un tokenizador semántico (vector-quantized) para predecir tokens visuales discretos, produciendo representaciones más semánticas que el MIM clásico sobre píxeles o parches.

Los datos de preentrenamiento son parches extraídos de láminas histopatológicas completas de TCGA (The Cancer Genome Atlas). El artículo asociado describe BEPH como base para diagnóstico de cáncer generalizable y predicción de supervivencia, con evaluaciones multi-centro. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de imagen vistos, la composición completa del corpus ni sobre fases de RLHF/DPO (no aplicables a un modelo de visión auto-supervisado). Como innovación destacable, la combinación de BEiT v2 con datos oncológicos de gran escala busca representaciones transferibles entre órganos y centros hospitalarios.

## Capacidades

- Extracción de embeddings de imágenes histopatológicas (pipeline feature-extraction): salida de tensor (batch_size, num_features) a partir de parches de 224 x 224.
- Backbone transferible para clasificación de tumores y subtipos cancerosos mediante fine-tuning o heads lineares.
- Predicción de supervivencia a partir de representaciones histológicas, según el artículo original.
- Compatibilidad total con timm (carga vía hf-hub, transforms automáticos con resolve_model_data_config).
- Auto-supervisión: no requiere etiquetas para el preentrenamiento, lo que facilita el reuso en dominios con poca anotación.
- Integrable en frameworks de multiple instance learning (MIL) para procesar láminas completas como conjuntos de parches.
- No incluye capacidades de generación de texto, tool calling ni razonamiento: es un backbone de visión puro.

## Casos de uso

- Diagnóstico automatizado de cáncer: se usa como extractor de embeddings sobre parches de biopsias, entrenando después un clasificador ligero (head linear o MLP) para detectar presencia o tipo tumoral; es adecuado porque sus representaciones BEiT v2 sobre TCGA capturan morfología relevante sin necesidad de etiquetas masivas.
- Predicción de supervivencia oncológica: los embeddings por parche se agregan con un modelo MIL (por ejemplo, attention-based MIL) para producir un score de riesgo por paciente, aprovechando la generalidad del backbone demostrada en el artículo de Nature Communications.
- Clasificación de subtipos histológicos: fine-tuning del backbone sobre datasets como TCGA o cohortes privadas para distinguir subtipos tumorales con pocas imágenes etiquetadas.
- Detección de metástasis ganglionares: generación de embeddings por parche y agregación por lámina en pipelines tipo Camelyon, donde el modelo sirve como encoder congelado para acelerar el entrenamiento.
- Análisis de biobancos a gran escala: su tamaño contenido (85,8M parámetros) permite procesar millones de parches en GPU de gama media, generando embeddings reutilizables para múltiples estudios retrospectivos.
- Transferencia a dominios con poca anotación (por ejemplo, tinciones especiales o tejidos poco representados): el preentrenado auto-supervisado permite fine-tuning eficiente con cientos o miles de ejemplos en lugar de decenas de miles.
- Investigación en patología digital: uso como baseline reproducible en estudios comparativos de foundation models de histopatología, gracias a su disponibilidad en Hugging Face y GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artículo original (Nature Communications 16:2366, 2025) reporta evaluaciones de diagnóstico y supervivencia, pero los datos concretos no están incluidos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 400-800 MB para el modelo en FP32 (85,8M parámetros), más el overhead de activaciones; un batch de 32-64 parches de 224 x 224 cabe cómodamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna de consumo (RTX 3060, RTX 4090) es suficiente para inferencia; para procesar láminas completas a escala, se recomiendan RTX 4090 o A100 para maximizar throughput de batches grandes.
- Consumer GPU: sí, cabe sin problemas en GPUs de consumo desde 4 GB de VRAM, dado el tamaño reducido del modelo.
- Opciones de despliegue: carga nativa con timm (hf-hub:1aurent/beitv2_base_patch16_224.beph) sobre PyTorch; no requiere vLLM, llama.cpp ni TGI al ser un modelo de visión para feature extraction. Puede integrarse en pipelines de MONAI o frameworks MIL.
- Latencia: no disponible; al ser un ViT-Base de 224 x 224, la inferencia por parche es del orden de milisegundos en GPU moderna (estimación no confirmada por datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEPH (este modelo) | 85,8M | 224 x 224 | BEiT v2 sobre TCGA (histopatología) | GPL-3.0 | Hugging Face (timm) y GitHub |
| UNI (MahmoodLab) | ~86M (ViT-B/16) | 224 x 224 | DINOv2 sobre >100M parches histológicos | Licencia propia no comercial | Hugging Face (gated) |
| CONCH (MahmoodLab) | ~86M (visión) | 224 x 224 | Vision-language contrastivo histológico | Licencia propia no comercial | Hugging Face (gated) |
| Phikon (owkin) | ~86M (ViT-B/16) | 224 x 224 | iBOT sobre TCGA | GPL-3.0 | Hugging Face (timm) |

BEPH es comparable en tamaño a UNI, CONCH y Phikon, todos basados en ViT-Base/16. A diferencia de UNI y CONCH, cuya licencia restringe el uso comercial, BEPH se distribuye bajo GPL-3.0, lo que permite uso comercial con condiciones de copyleft. Frente a Phikon (iBOT), BEPH emplea BEiT v2 y está respaldado por la publicación en Nature Communications.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier producto derivado que distribuya el modelo (o código vinculado) debe publicarse bajo la misma licencia; esto puede ser un impedimento para productos cerrados de uso comercial.
- Resolución de entrada limitada a 224 x 224 con parches de 16 x 16: puede perder detalle fino en estructuras histológicas de alta resolución; para análisis subcelular pueden necesitarse backbones de mayor resolución.
- Generalidad no garantizada fuera del dominio oncológico: el preentrenamiento está centrado en TCGA, por lo que el rendimiento en tinciones no H&E, otras especies o tejidos no oncológicos no está documentado en la información disponible.
- Posible sesgo de población: TCGA refleja cohorts y protocolos de tinción específicos; puede existir variación de rendimiento entre centros, tinciones y escáneres distintos (domain shift), un riesgo clásico en patología digital.
- Riesgo de uso clínico indebido: es un modelo de investigación; no debe usarse para decisiones clínicas sin validación regulatoria independiente.
- No es un modelo de lenguaje ni multimodal: no genera texto, no soporta tool calling ni razonamiento; se limita a extracción de features visuales.
- Descargas aún muy bajas (119 en el momento de la ficha): comunidad y ecosistema de terceros limitados en comparación con alternativas más populares.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/1aurent/beitv2_base_patch16_224.beph
- Artículo original (Nature Communications 16:2366, 2025): https://doi.org/10.1038/s41467-025-57587-y
- Repositorio original BEPH (GitHub): https://github.com/Zhcyoung/BEPH
- Licencia GPL-3.0 del repositorio original: https://github.com/Zhcyoung/BEPH/blob/main/LICENSE
