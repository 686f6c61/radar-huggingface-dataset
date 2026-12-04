# bhavika-chandru/dji-ticket-classifier

## Resumen

El modelo `bhavika-chandru/dji-ticket-classifier` es un clasificador de texto publicado en Hugging Face por el usuario bhavika-chandru. Segun los metadatos del repositorio, se trata de un modelo basado en la arquitectura DistilBERT (etiqueta `distilbert` y referencia al paper arXiv:1910.09700, correspondiente a DistilBERT) afinado para la tarea de clasificacion de texto (`text-classification`). Por su nombre, parece estar orientado a la clasificacion de tickets o incidencias, presumiblemente en el contexto de DJI (fabricante de drones), aunque la model card no lo confirma.

El modelo cuenta con 66.956.548 parametros totales segun el fichero de pesos en safetensors, lo que es coherente con la variante multilingue de DistilBERT (distilbert-base-multilingual-cased, con aproximadamente 134M de parametros en su version base; el recuento indicado no coincide exactamente con ninguna variante estandar conocida, por lo que no se puede confirmar la arquitectura exacta de partida). El repositorio ocupa 0,3 GB y se distribuye en formato safetensors, compatible con la libreria transformers y con Text Embeddings Inference.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes, la model card es la plantilla autogenerada por Hugging Face sin ningun dato rellenado, y no se dispone de informacion sobre datos de entrenamiento, licencia, idiomas o evaluacion. Se trata, por tanto, de un artefacto de uso privado o experimental sin documentacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado); variante exacta no disponible |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estandar admite 512 tokens, sin confirmar para este modelo) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en el formato original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `distilbert` y la referencia al paper arXiv:1910.09700 (Sanh et al., "DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter") indican que el modelo parte de una arquitectura transformer encoder de tipo BERT destilada, con aproximadamente la mitad de parametros que BERT-base. La tarea declarada es `text-classification`, por lo que se espera una cabeza de clasificacion sobre el token `[CLS]` con un numero de etiquetas no especificado.

No hay informacion disponible sobre el conjunto de datos de entrenamiento, el numero de tokens, el proceso de destilacion aplicado, el regimen de precision (fp32, fp16, bf16), hiperparametros, ni si se emplearon tecnicas de ajuste fino supervisado adicionales. La model card es la plantilla autogenerada y todos los campos aparecen como "[More Information Needed]". Tampoco se documenta ninguna innovacion tecnica especifica mas alla de la propia destilacion de DistilBERT.

## Capacidades

- Clasificacion de texto: tarea principal declarada en el pipeline de Hugging Face; el numero y la semantica de las etiquetas no estan documentados.
- Clasificacion de tickets o incidencias: inferido unicamente del nombre del modelo (`dji-ticket-classifier`), sin confirmacion en la model card.
- No se documenta soporte de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (la variante de partida podria ser multilingue, pero no se confirma).
- No se documenta ningun modo especial (thinking mode, vision, audio).

## Casos de uso

- Clasificacion automatica de tickets de soporte: si el modelo esta afinado para ello, podria asignar una categoria a cada ticket entrante (por ejemplo, hardware, software, garantia) para enrutarlo al equipo adecuado; la idoneidad no puede verificarse sin documentacion.
- Triaje de incidencias en un helpdesk: uso como primer filtro para separar consultas urgentes de las no urgentes, con un coste de inferencia bajo gracias al tamano reducido del modelo.
- Etiquetado de conversaciones historicas: procesamiento por lotes de grandes volumenes de tickets ya cerrados para construir un corpus etiquetado que alimente analitica o un modelo mayor.
- Enrutamiento en un pipeline de atencion al cliente: integracion como paso previo a un LLM generativo, de modo que el clasificador decida la categoria y el LLM redacte la respuesta.
- Clasificacion en el borde o en CPU: con unos 67M de parametros, el modelo es apto para desplegarse en entornos sin GPU, como funciones serverless o dispositivos de baja potencia, siempre que la latencia requerida sea moderada.
- Moderacion o filtrado de contenido: si las etiquetas incluyen categorias de abuso o spam, podria usarse como filtro previo; esta capacidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (67M de parametros x 4 bytes), alrededor de 0,15 GB en fp16 y menos de 0,1 GB en cuantizacion int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; tambien es viable en CPU. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), Text Embeddings Inference (etiqueta `text-embeddings-inference` presente), endpoints compatibles de Hugging Face (`endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ya que son formatos y motores orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una latencia de milisegundos por peticion en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bhavika-chandru/dji-ticket-classifier | 66.956.548 | no disponible | Clasificacion de texto | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased (Hugging Face) | ~66M | 512 tokens | Clasificacion / embeddings | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-multilingual-cased (Hugging Face) | ~134M | 512 tokens | Clasificacion / embeddings multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base (Hugging Face) | ~125M | 512 tokens | Clasificacion / embeddings | MIT | Hugging Face, ampliamente usado |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de datos de rendimiento del modelo evaluado. La diferencia principal frente a las alternativas es la ausencia de licencia y documentacion publicas, lo que dificulta su adopcion en produccion frente a los modelos base de Hugging Face, que cuentan con licencias permisivas y model cards completas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse los datos de entrenamiento, no puede evaluarse el sesgo.
- Riesgo de alucinacion: no aplica en sentido estricto (es un clasificador, no un generador), pero si existe riesgo de clasificaciones erroneas o poco calibradas sin datos de evaluacion.
- Limitaciones de contexto o idioma: no documentadas; si la variante de partida es `distilbert-base-uncased`, el modelo estaria limitado a ingles y a 512 tokens, pero no se confirma.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede asumirse permiso de uso comercial. Es un riesgo legal relevante para produccion.
- Ausencia total de documentacion: la model card es la plantilla autogenerada; no hay informacion sobre etiquetas, datos, metricas ni limitaciones.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-03): el repositorio parece un artefacto experimental o de prueba; conviene verificar su vigencia antes de cualquier uso.
- Para produccion: se recomienda no desplegar este modelo sin antes validar sus etiquetas, su rendimiento en un conjunto de test propio y su regimen de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhavika-chandru/dji-ticket-classifier
- Paper de DistilBERT (referenciado en las etiquetas): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
