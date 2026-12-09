# Aignostics/RudolfV-2-B

## Resumen

RudolfV-2-B es un modelo de extracción de características visuales (image feature extraction) desarrollado por Aignostics, empresa alemana especializada en patología computacional e IA aplicada a diagnóstico médico. Se trata de un vision transformer de tipo foundation model entrenado mediante aprendizaje autosupervisado sobre imágenes de histopatología, es decir, cortes de tejido teñidos digitalizados. Su propósito no es generar texto ni conversar, sino producir representaciones vectoriales densas de parches o imágenes de tejido que sirvan como base para tareas downstream: clasificación de tejidos, detección de tumores, segmentación, búsqueda por similitud o entrenamiento de clasificadores con pocas etiquetas.

El modelo pertenece a la familia Rudolf, una línea de encoders de patología de Aignostics, y esta variante "B" corresponde presumiblemente al tamano base de la familia. Cuenta con 85.244.944 parámetros en pesos safetensors y un repositorio de 0,3 GB. Se distribuye a través de Hugging Face con la librería transformers y código personalizado (custom_code), lo que implica que requiere confiar en implementaciones remotas para cargarlo. El acceso está restringido: es un modelo gated que exige aceptar condiciones en la plataforma antes de la descarga.

Su relevancia actual radica en el auge de los foundation models específicos de dominio en medicina. Frente a encoders genéricos como CLIP o DINOv2, un modelo entrenado exclusivamente con imágenes H&E y otras tinciones captura morfología celular y arquitectura tisular con mayor fidelidad, lo que reduce la necesidad de anotaciones costosas en proyectos de patología digital. La ficha se basa únicamente en los metadatos disponibles; la model card completa no se ha podido consultar por el acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT), foundation model autosupervisado para patología |
| Parametros totales | 85.244.944 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | other (licencia personalizada; acceso gated con condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un vision transformer con entrenamiento autosupervisado (self-supervised), etiquetado como foundation model para patología digital e histopatología. El número de parámetros (85,2 M) es coherente con un ViT de tamano base, similar en escala a ViT-B/16 de CLIP o a los encoders base de DINOv2. No se dispone de detalles sobre el objetivo de entrenamiento concreto (DINO, DINOv2, iBOT, MAE u otro), la resolución de los parches de entrada, el número de tokens de contexto visual ni la composición exacta del corpus de imágenes utilizado.

Tampoco se documentan en los metadatos el volumen de imágenes de entrenamiento, las fuentes de datos (hospitales, biobancos, datasets públicos como TCGA o PAIP), las tinciones cubiertas ni si hubo fases de ajuste supervisado posteriores. La etiqueta custom_code sugiere que el modelo incluye una implementación propia de su arquitectura o de su pipeline de preprocesamiento, lo que obliga a cargarlo con `trust_remote_code=True`. Cualquier afirmación sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, destilación) sería especulativa y no se incluye.

## Capacidades

- Extracción de embeddings de imágenes de histopatología para tareas downstream de clasificación, recuperación y segmentación.
- Generación de representaciones densas de parches de tejido, utilizables como entrada de cabezales lineales o clasificadores ligeros.
- Búsqueda por similitud visual en colecciones de laminas digitalizadas (image retrieval).
- Aprendizaje con pocas etiquetas (few-shot) aprovechando la calidad de las representaciones autosupervisadas.
- Extracción de características compatible con el pipeline `image-feature-extraction` de transformers.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un encoder visual.
- No se documentan capacidades multimodales (visión-lenguaje), audio ni modo thinking.

## Casos de uso

- Clasificación de subtipos tumorales: se extraen embeddings de parches de tejido con RudolfV-2-B y se entrena un clasificador lineal o una regresión logística sobre ellos; el coste de anotación se reduce drásticamente frente a entrenar una CNN desde cero.
- Detección de metástasis en ganglios linfáticos: los embeddings de parches alimentan un detector binario que marca regiones sospechosas en laminas completas (whole slide images), útil como triaje previo a la revisión del patólogo.
- Búsqueda de casos similares en archivos hospitalarios: indexando los embeddings de todas las laminas de un servicio de anatomía patológica se pueden recuperar casos morfológicamente parecidos para apoyo diagnóstico o docencia.
- Control de calidad de tinciones: comparando la distribución de embeddings de un lote de laminas con una referencia histórica se detectan desviaciones de coloración o artefactos de escaneo antes de que afecten al diagnóstico.
- Segmentación de regiones tisulares: los mapas de características del encoder sirven como backbone para cabezales de segmentación semántica (tumor, estroma, necrosis, tejido adiposo).
- Preentrenamiento de modelos internos: el encoder se congela y se usa como extractor fijo en pipelines de investigación donde no hay presupuesto para preentrenar un foundation model propio.
- Aumento de datasets escasos: los embeddings permiten seleccionar muestras representativas (active learning) y priorizar qué laminas anotar primero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los metadatos de Hugging Face no incluyen métricas de validación en tareas como clasificación de parches (p. ej. PCam, Camelyon16) ni comparaciones con otros encoders de patología. Cualquier cifra que se cite fuera de la model card oficial debe verificarse en la documentación del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 85,2 M de parámetros en fp32, los pesos ocupan aproximadamente 341 MB; en fp16, unos 170 MB. Sumando activaciones y el pipeline de preprocesamiento, una GPU con 4-6 GB de VRAM es suficiente para lotes pequenos de parches.
- GPU recomendadas: cualquier GPU moderna con al menos 6 GB; para procesar laminas completas a gran escala se recomiendan A100, H100, L40S o RTX 4090 por su ancho de banda y capacidad de paralelizar lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de portátil con 6-8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True`; exportación a ONNX o TorchScript para servir con Triton o FastAPI; no hay evidencia de soporte nativo en vLLM (orientado a LLM), llama.cpp u Ollama (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles. Al ser un ViT base, el coste por parche es bajo (del orden de milisegundos en GPU moderna), pero el cuello de botella real en patología suele ser el pipeline de tessellation de laminas completas y el almacenamiento de WSI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RudolfV-2-B (Aignostics) | 85,2 M | vision, resolución no disponible | other, gated | Hugging Face, acceso restringido |
| UNI (Mahmood Lab) | ~307 M (ViT-L) | parches 224x224 | licencia de investigación, gated | Hugging Face, acceso restringido |
| Virchow (Paige) | ~632 M (ViT-H) | parches 224x224 | licencia de investigación, gated | Hugging Face, acceso restringido |
| Prov-GigaPath | ~1,1 B (ViT-giant) | parches 256x256 | licencia de investigación, gated | Hugging Face, acceso restringido |
| DINOv2 ViT-B/14 (Meta) | 86 M | parches 224x224 | Apache 2.0 | Hugging Face, acceso abierto |

La comparación con UNI, Virchow y Prov-GigaPath es cualitativa: no se dispone de métricas de RudolfV-2-B para contrastar rendimiento. La ventaja de RudolfV-2-B frente a DINOv2 es la especialización en morfología de tejido; su desventaja es la licencia restrictiva y el acceso gated, mientras que DINOv2 es abierto y gratuito. Frente a los grandes encoders de patología, RudolfV-2-B ofrece un coste computacional mucho menor a cambio de una capacidad de representación presumiblemente inferior, aunque esto no está verificado con datos.

## Limitaciones y advertencias

- Modelo exclusivamente visual: no procesa texto, no genera lenguaje y no admite instrucciones en lenguaje natural.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; la licencia "other" puede imponer limitaciones al uso comercial, a la redistribución o a la publicación de resultados. Es imprescindible leer los términos antes de integrarlo en producto.
- Requiere `trust_remote_code=True` por el uso de custom_code; conviene auditar el código remoto antes de ejecutarlo en entornos clínicos o con datos sensibles.
- No hay información pública sobre sesgos: al entrenarse con imágenes de patología, puede heredar sesgos de los centros, escáneres y poblaciones representadas en el corpus (variaciones de tinción, fabricantes de escáner, demografía de los pacientes).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o negativos aguas abajo si el clasificador construido sobre los embeddings no se valida en datos externos.
- No debe usarse como dispositivo médico ni para diagnóstico autónomo sin validación regulatoria y supervisión de un patólogo.
- No se documentan los idiomas ni la cobertura de tinciones; la generalización a tinciones distintas de las usadas en entrenamiento (H&E frente a IHC, por ejemplo) es incierta.
- El repo pesa 0,3 GB y el modelo es pequeno, pero el procesamiento de laminas completas exige infraestructura de almacenamiento y cómputo considerable fuera del modelo.
- Sin benchmarks publicados en la información disponible, no es posible justificar su elección frente a alternativas consolidadas solo por rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Aignostics/RudolfV-2-B
- Página del autor (Aignostics): https://www.aignostics.com
- Repositorio de la familia Rudolf en Hugging Face: no disponible en la información proporcionada
- Paper o blog técnico de RudolfV-2: no disponible en la información proporcionada
- Demo o espacio de inferencia: no disponible en la información proporcionada
