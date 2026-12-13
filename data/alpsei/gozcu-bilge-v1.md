# alpsei/gozcu-bilge-v1

## Resumen

Gözcü-Bilge v1 es un adaptador ligero de proyección bidireccional (`DualResidualMLP`) que alinea un modelo de texto turco con un codificador visual SigLIP en un espacio vectorial común de 768 dimensiones. Lo desarrolla el usuario alpsei y se apoya en dos modelos base: `BILGEM-AI/Bilge-embedding-1B` (TÜBİTAK BİLGEM) para texto, con salida de 2048 dimensiones, y `google/siglip-so400m-patch14-384` para imagen, con salida de 1152 dimensiones. El adaptador resuelve la recuperación imagen-texto en turco, una tarea para la que los modelos CLIP multilingües rinden de forma desigual.

La relevancia del modelo es acotada pero concreta: con solo 6.015.232 parámetros entrenables, ofrece un puente entre un encoder de texto nativo turco y un encoder visual estándar, sin necesidad de reentrenar ninguno de los dos backbones. Está pensado para búsqueda semántica de imágenes a partir de descripciones en turco y viceversa.

No es un modelo generativo: no produce texto ni imágenes. Es un componente de recuperación (retrieval) que genera embeddings alineados en una única dimensión (768) para ambas modalidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador `DualResidualMLP` (1 bloque residual, dropout 0.4) sobre backbones congelados |
| Parametros totales | 6.015.232 (solo adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 (adaptador y código); modelos base con licencias propias |
| Formato de pesos | safetensors (`model.safetensors`) + código Python (`modeling_gozcu.py`) |

## Arquitectura y entrenamiento

El adaptador es un `DualResidualMLP` con un único bloque residual que proyecta las salidas de ambos backbones a un espacio común de 768 dimensiones. El backbone visual es `google/siglip-so400m-patch14-384` (1152 dim), y el de texto es `BILGEM-AI/Bilge-embedding-1B` (2048 dim). Ambos backbones permanecen congelados durante el entrenamiento; solo se optimizan los 6 millones de parámetros del adaptador.

El entrenamiento se realizó sobre el dataset `alpsei/coco-2017-turkish-35k` (30.000 muestras de entrenamiento y 5.000 de validación), derivado de las imágenes de MS COCO 2017 con descripciones en turco. La función de pérdida es InfoNCE simétrica (estilo CLIP) con `label_smoothing=0.1`. No se especifican en la información disponible el número de épocas, el optimizador ni la composición detallada del dataset más allá de su origen en COCO.

## Capacidades

- Recuperación texto-imagen (T2I): genera un embedding de una consulta en turco y lo compara con embeddings de imágenes.
- Recuperación imagen-texto (I2T): genera el embedding de una imagen y lo compara con descripciones en turco.
- Alineación multimodal en un espacio vectorial único de 768 dimensiones para ambas modalidades.
- Búsqueda semántica y ranking por similitud coseno sobre catálogos de imágenes.
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al turco (el backbone de texto es nativo turco).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Búsqueda de imágenes por descripción en turco: el adaptador permite indexar un catálogo de imágenes y recuperar las más relevantes para una consulta textual en turco, usando similitud coseno sobre los embeddings de 768 dimensiones.
- Etiquetado automático de imágenes en turco: dado un conjunto de descripciones candidatas, se puede asignar la más próxima a cada imagen mediante recuperación I2T, útil para enriquecer metadatos de archivos fotográficos.
- Moderación y filtrado de contenido visual: comparar imágenes entrantes contra descripciones de contenido no deseado en turco para priorizar revisiones humanas.
- Organización de archivos multimedia: agrupar y clasificar imágenes por temática a partir de consultas en lenguaje natural en turco, sin depender de metadatos manuales.
- Accesibilidad: generar descripciones alternativas aproximadas para imágenes en turco seleccionando la mejor coincidencia de un banco de textos predefinido.
- Sistemas de recomendación visual: recuperar imágenes similares a partir de una consulta textual o de una imagen de referencia para motores de recomendación en comercio electrónico.
- Investigación en visión-lenguaje para turco: servir como componente de evaluación y como base para experimentos de alineación multimodal en un idioma con pocos recursos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO-2017 Turkish Validation (5.000 imágenes):

| Direccion | R@1 | R@5 | R@10 |
|---|---|---|---|
| Texto a imagen (T2I) | 30,8 % | 60,0 % | 72,8 % |
| Imagen a texto (I2T) | 30,4 % | 59,3 % | 71,6 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa unos pocos megabytes (6 millones de parámetros en safetensors); el coste real está en los backbones congelados.
- El backbone visual `siglip-so400m-patch14-384` (aproximadamente 400 millones de parámetros) y el de texto `Bilge-embedding-1B` (aproximadamente 1.000 millones de parámetros) deben cargarse en memoria para la inferencia.
- VRAM estimada: en torno a 4-6 GB en FP16 para ambos backbones; en torno a 2-3 GB con cuantización de 8 bits. Cifra orientativa, no confirmada en la información disponible.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; también en A100 o H100 para despliegues de mayor throughput.
- Opciones de despliegue: carga directa con PyTorch y `safetensors` según el snippet de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Gözcü-Bilge v1 | 6 M (adaptador) | no disponible | turco | Apache 2.0 (adaptador) | Adaptador sobre SigLIP + Bilge; retrieval turco |
| CLIP (OpenAI) | ~150-430 M | 77 tokens | inglés | MIT | Referencia generalista, no nativo turco |
| SigLIP (Google) | ~400 M | no disponible | inglés | Apache 2.0 | Backbone visual usado por este modelo |
| Bilge-embedding-1B | ~1.000 M | no disponible | turco | Bilge Community License | Backbone de texto usado por este modelo |

No se dispone de comparaciones directas de rendimiento con alternativas de retrieval en turco en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta turco; las consultas en otros idiomas degradarán la recuperación.
- Rendimiento moderado: R@1 en torno al 30 % implica que la primera coincidencia falla en aproximadamente 7 de cada 10 consultas; conviene usar R@5 o R@10 en producción.
- Riesgo de sesgo heredado de MS COCO (composición demográfica y temática del dataset original) y de los backbones.
- El adaptador no incluye los pesos de los backbones; es obligatorio descargarlos por separado y cumplir sus licencias.
- El backbone de texto `BILGEM-AI/Bilge-embedding-1B` está bajo Bilge Community License (`bilge-community-1.0`), no Apache 2.0; el uso comercial debe revisarse en https://bilge.gov.tr/license.
- El dataset de entrenamiento está sujeto a las condiciones de uso de MS COCO.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario muy limitados.
- No es un modelo generativo: no debe emplearse para tareas de generación, razonamiento ni diálogo.
- No se documentan límites de longitud de entrada ni comportamiento con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/alpsei/gozcu-bilge-v1
- Modelo base de texto: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo base visual: https://huggingface.co/google/siglip-so400m-patch14-384
- Dataset de entrenamiento: https://huggingface.co/datasets/alpsei/coco-2017-turkish-35k
- Licencia Bilge: https://bilge.gov.tr/license
- MS COCO: https://cocodataset.org
