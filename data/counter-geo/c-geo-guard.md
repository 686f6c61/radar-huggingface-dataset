# counter-geo/c-geo-guard

## Resumen

c-geo-guard es un modelo de embeddings derivado de microsoft/deberta-v3-base, desarrollado por el proyecto counter-geo y publicado en Hugging Face bajo acceso restringido. Su proposito declarado es la deteccion de desinformacion en el contexto de la "generative engine optimization" (GEO), es decir, el conjunto de tecnicas por las que contenido generado o manipulado busca posicionarse en las respuestas de motores generativos y sistemas de recuperacion aumentada (RAG). El modelo se presenta como una herramienta de extraccion de caracteristicas (feature-extraction) para clasificar y filtrar ese tipo de contenido.

Tecnicamente es un encoder transformer de 183.831.552 parametros, construido sobre la arquitectura DeBERTa-v3-base y empaquetado con sentence-transformers, lo que permite obtener representaciones vectoriales de frases o documentos. Su orientacion a retrieval-augmented-generation sugiere que esta pensado para integrarse en pipelines de busqueda semantica y verificacion, no como modelo generativo.

Es relevante ahora porque la contaminacion de indices RAG y de resultados de busqueda generativa es un problema creciente, y las herramientas especificas para detectar contenido manipulado con fines de posicionamiento son escasas. La contrapartida es su baja adopcion actual (6 descargas, 1 like) y una licencia propia no estandar que exige revisar condiciones antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) |
| Parametros totales | 183.831.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16 segun repo) |
| Idiomas soportados | ingles (en) |
| Licencia | c-geo-guard-dual-license (licencia propia, acceso restringido) |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible |
| Funcion de similitud | no disponible |
| Tamano del repositorio | 0,7 GB |
| Modelo base | microsoft/deberta-v3-base |
| Pipeline | feature-extraction |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, preentrenado originalmente con ELECTRA-style replaced token detection. Sobre esa base, counter-geo ha realizado un fine-tuning orientado a similitud semantica y deteccion de contenido, empaquetado mediante sentence-transformers para producir embeddings de frase o pasaje. El numero de parametros reportado en safetensors (183.831.552) es coherente con la variante base de DeBERTa-v3.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de contraste (por ejemplo, MultipleNegativesRankingLoss), ni sobre si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del fine-tuning sobre el encoder base. Toda esta informacion debe considerarse no disponible hasta que el autor publique la model card completa.

## Capacidades

- Extraccion de embeddings de texto para busqueda semantica y clustering.
- Deteccion de contenido potencialmente manipulado con fines de posicionamiento en motores generativos (GEO).
- Soporte para pipelines de retrieval-augmented-generation: indexacion y recuperacion de pasajes.
- Clasificacion y filtrado de documentos en ingles dentro de un corpus.
- Integracion con text-embeddings-inference y endpoints compatibles de Hugging Face.
- Uso como componente de verificacion en sistemas de moderacion o curacion de fuentes.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Filtrado de fuentes en un pipeline RAG: antes de indexar documentos, el modelo genera embeddings que permiten agrupar y marcar contenido sospechoso de manipulacion GEO, evitando que contamine las respuestas del sistema.
- Auditoria de visibilidad en motores generativos: una agencia puede comparar embeddings de su contenido con el de competidores para detectar patrones de texto disenados para posicionarse artificialmente.
- Deteccion de granjas de contenido: agrupando embeddings de miles de articulos se identifican clusters de textos casi duplicados o generados en serie con intencion de posicionamiento.
- Curacion de datasets de entrenamiento: el modelo ayuda a eliminar ejemplos contaminados o promocionales de un corpus destinado a fine-tuning de otro modelo.
- Moderacion de contenido en plataformas: como senal adicional en un clasificador compuesto que revise articulos y notas de prensa en ingles.
- Investigacion academica sobre desinformacion: permite construir representaciones comparables de corpus antes y despues de campanas de manipulacion.
- Verificacion de citas en asistentes: al recuperar pasajes, el sistema puede puntuar la fiabilidad de la fuente mediante similitud con un conjunto de referencia de contenido verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en FP16 para los 183,8 millones de parametros, mas el overhead de activaciones y batch.
- Cabe en cualquier GPU consumer moderna: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas moderadas.
- GPU recomendadas para produccion: T4, L4, A10G o A100 si se necesita alto throughput con batches grandes.
- Despliegue mediante text-embeddings-inference, sentence-transformers, Hugging Face Inference Endpoints o integracion en pipelines propios con PyTorch.
- Latencia y throughput estimados: no disponibles; al ser un encoder base, se espera un throughput alto en GPU, pero no hay cifras publicadas.
- Al ser un modelo de embeddings, el coste por documento es bajo y permite indexar corpus de millones de pasajes con hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| counter-geo/c-geo-guard | 183,8 M | no disponible | en | c-geo-guard-dual-license (restringida) | gated en Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | en | MIT | publica |
| sentence-transformers/all-mpnet-base-v2 | 109 M | 384 tokens | en | Apache 2.0 | publica |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | en | MIT | publica |

La comparativa se limita a modelos de embeddings en ingles de tamano base. c-geo-guard no ofrece ventajas documentadas frente a alternativas abiertas en terminos de contexto, licencia o disponibilidad; su valor diferencial, si existe, esta en el fine-tuning especifico para deteccion de contenido GEO, extremo que no esta respaldado por benchmarks publicos.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que complica la automatizacion y la reproducibilidad.
- Licencia propia (c-geo-guard-dual-license) no estandar: es imprescindible revisar los terminos antes de cualquier uso comercial.
- Solo ingles: no apto para contenido en castellano u otros idiomas sin evaluacion adicional.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas abiertas.
- Riesgo de falsos positivos al marcar contenido legitimo como manipulacion GEO, especialmente en textos de marketing o SEO convencional.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de sesgo en los embeddings: puede reproducir sesgos del corpus de fine-tuning.
- Adopcion muy baja (6 descargas, 1 like): sin comunidad que valide su comportamiento en produccion.
- Longitud de contexto no documentada: no se puede asumir que soporte pasajes largos.
- Modelo base DeBERTa-v3-base con posibles limitaciones conocidas en tareas de recuperacion frente a encoders mas modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/counter-geo/c-geo-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
- Libreria sentence-transformers: https://www.sbert.net/
- Documentacion de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
