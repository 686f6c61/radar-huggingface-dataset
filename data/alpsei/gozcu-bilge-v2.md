# alpsei/gozcu-bilge-v2

## Resumen

Gözcü-Bilge v2 es un adaptador multimodal de recuperación imagen-texto en turco desarrollado por el usuario alpsei sobre dos modelos base: el codificador de texto `BILGEM-AI/Bilge-embedding-1B` (TÜBİTAK BİLGEM) y el codificador de visión `google/siglip-so400m-patch14-384`. El adaptador proyecta las representaciones de ambos codificadores a un espacio común de 768 dimensiones mediante una arquitectura `DualResidualMLP`, permitiendo búsqueda cruzada entre imágenes y consultas textuales en turco.

La versión v2 añade el conjunto ChartQA-TR (5.000 ejemplos de gráficos traducidos al turco) al entrenamiento original sobre COCO-2017 Turkish (35.000 pares), lo que mejora la recuperación de gráficos de barras y otros elementos visuales con contenido numérico. El modelo está pensado para sistemas de búsqueda híbrida que combinen recuperación vectorial con OCR (RapidOCR) y búsqueda léxica (SQLite FTS5), especialmente en escenarios donde las consultas incluyen valores numéricos o etiquetas exactas.

Es relevante porque cubre un nicho poco atendido: recuperación multimodal en turco con soporte específico para gráficos, un caso frecuente en documentos financieros, informes y facturas. El adaptador se distribuye bajo Apache 2.0, aunque los modelos base tienen licencias propias que condicionan el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador `DualResidualMLP` (1 bloque residual, dropout 0.4) sobre codificadores SigLIP-so400m y Bilge-embedding-1B |
| Parametros totales | No disponible (tamaño del repo: 0.0 GB; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Adaptador: Apache 2.0. Modelos base: Bilge Community License (bilge-community-1.0) y condiciones de Gemma/Bilge; ChartQA fuente con nota GPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors`) más `modeling_gozcu.py` |
| Dimension de imagen de entrada | 1152 (proyección desde SigLIP) |
| Dimension de texto de entrada | 2048 (proyección desde Bilge-embedding-1B) |
| Dimension del espacio comun | 768 |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El adaptador `DualResidualMLP` recibe embeddings de imagen de 1152 dimensiones (procedentes de `google/siglip-so400m-patch14-384`) y embeddings de texto de 2048 dimensiones (de `BILGEM-AI/Bilge-embedding-1B`), y los proyecta a un espacio latente compartido de 768 dimensiones. La arquitectura consta de un único bloque residual con dropout de 0.4, lo que sugiere un diseño ligero pensado para alinear dos espacios preentrenados sin reentrenar los codificadores.

El entrenamiento combina dos conjuntos: `alpsei/coco-2017-turkish-35k` (30.000 ejemplos de entrenamiento, con 5.000 de validación) y `alpsei/chartqa-turkish-5k` (5.000 ejemplos de gráficos en turco). No se especifica en la información disponible el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal de v2 respecto a v1 es la incorporación de datos de gráficos, que mejora la recuperación de imágenes con contenido numérico y estructural.

## Capacidades

- Recuperación imagen-texto (text-to-image retrieval) en turco, con métricas publicadas sobre validación COCO-2017 Turkish.
- Recuperación de gráficos y elementos visuales con contenido numérico (columnas, etiquetas, valores) gracias al entrenamiento con ChartQA-TR.
- Búsqueda híbrida: el adaptador está diseñado para combinarse con OCR (RapidOCR) y búsqueda léxica (SQLite FTS5) en consultas con números o etiquetas exactas.
- Generación de embeddings en un espacio común de 768 dimensiones para indexación vectorial.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de generación de texto: es un modelo de embeddings, no un modelo generativo.
- Capacidad multilingüe limitada al turco según la metadata (idioma: tr).

## Casos de uso

- Búsqueda de facturas y documentos financieros: indexar imágenes de facturas con el adaptador y recuperarlas mediante consultas en turco; para valores numéricos exactos (por ejemplo, "45.2"), combinar con SQLite FTS5 como recomienda el autor.
- Recuperación de gráficos en informes: localizar gráficos de barras o líneas dentro de un corpus documental a partir de descripciones textuales en turco, aprovechando el entrenamiento con ChartQA-TR.
- Motor de búsqueda visual para archivos corporativos: construir un índice vectorial de imágenes y permitir consultas en lenguaje natural en turco, con re-ranking híbrido sobre OCR.
- Sistemas de gestión documental (DMS): enlazar automáticamente capturas, diagramas y figuras con sus descripciones o pies de foto en turco para facilitar la navegación.
- Asistencia a la accesibilidad: generar o validar descripciones textuales en turco asociadas a imágenes mediante recuperación cruzada en el espacio compartido.
- Moderación o clasificación de contenido visual: usar los embeddings de imagen del adaptador como features para tareas downstream de clasificación en turco.
- Búsqueda en catálogos de productos: recuperar imágenes de producto a partir de consultas textuales en turco cuando el catálogo está descrito en ese idioma.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre COCO-2017 Turkish Validation (5.000 imágenes):

| Metrica | v2 |
|---|---|
| T2I R@1 | 30.66% |
| T2I R@5 | 59.84% |
| T2I R@10 | 71.9% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con v1 u otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es 0.0 GB y el recuento de parámetros no está verificado; no se puede inferir el consumo de VRAM a partir de los datos proporcionados.
- GPU recomendadas: no disponible. Al depender de `siglip-so400m-patch14-384` y `BILGEM-AI/Bilge-embedding-1B` como codificadores, el coste de inferencia vendrá dominado por esos modelos base, cuyos requisitos no se detallan en la información disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el autor proporciona un script de carga manual con `huggingface_hub`, `safetensors` e `importlib` para instanciar `DualResidualMLP` y cargar `model.safetensors`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gözcü-Bilge v2 | Adaptador de recuperación imagen-texto | Turco | No disponible | Apache 2.0 (adaptador) + Bilge Community License (base) | Hugging Face |
| Gözcü-Bilge v1 | Adaptador de recuperación imagen-texto | Turco | No disponible | No disponible en la información proporcionada | Hugging Face (referenciado por el autor) |
| CLIP / SigLIP originales | Modelos de recuperación imagen-texto | Multilingüe (inglés principalmente) | No disponible | MIT / Apache 2.0 según variante | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre COCO-2017 Turkish y ChartQA-TR, hereda los sesgos de esas fuentes.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no produce texto; el riesgo se traslada a los sistemas que lo consumen (por ejemplo, respuestas construidas a partir de recuperaciones erróneas).
- Limitaciones de contexto e idioma: el modelo está orientado exclusivamente al turco; no se documenta rendimiento en otros idiomas.
- Restricciones de licencia: el adaptador es Apache 2.0, pero los modelos base (`BILGEM-AI/Bilge-embedding-1B` con Bilge Community License y condiciones de Gemma/Bilge) imponen restricciones adicionales para uso comercial. La fuente ChartQA tiene nota GPL-3.0. Es necesario revisar ambas licencias antes de desplegar en producción.
- Caveat de producción: el autor recomienda usar búsqueda híbrida con FTS5 para coincidencias exactas de números o etiquetas, ya que la recuperación puramente vectorial puede fallar en esos casos.
- El recuento de parámetros no está verificado y el tamaño del repo es 0.0 GB, por lo que no se pueden inferir requisitos de recursos a partir de la metadata.
- El modelo tiene 42 descargas y 0 likes en el momento de la consulta: es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alpsei/gozcu-bilge-v2
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo base de texto: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo base de visión: https://huggingface.co/google/siglip-so400m-patch14-384
- Dataset COCO-2017 Turkish: https://huggingface.co/datasets/alpsei/coco-2017-turkish-35k
- Dataset ChartQA Turkish: https://huggingface.co/datasets/alpsei/chartqa-turkish-5k
- Paper ChartQA (ACL 2022): https://aclanthology.org/2022.findings-acl.179/
