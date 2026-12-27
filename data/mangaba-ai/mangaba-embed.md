# mangaba-ai/Mangaba-Embed

## Resumen
Mangaba Embed es un modelo de embeddings de texto desarrollado por Mangaba AI, orientado a busqueda semantica y RAG en portugues. Se distribuye como una publicacion de los pesos de intfloat/multilingual-e5-base sin alteracion, evaluados en portugues por el autor. Cuenta con 278.044.162 parametros, genera vectores de 768 dimensiones y se integra en la libreria sentence-transformers.

El modelo resuelve la recuperacion de fragmentos relevantes a partir de consultas en lenguaje natural en portugues, tarea critica para sistemas RAG y motores de busqueda empresariales. La relevancia actual reside en que su evaluacion publicada en SQuAD v1 en portugues (10.570 preguntas sobre 2.067 fragmentos de Wikipedia) iguala la calidad de BGE-M3 en recuperacion (70,3% en primer puesto, 94,5% en top-10, MRR@10 de 0,791) con menos de la mitad de parametros (278 M frente a 568 M).

Es un modelo basado en la arquitectura XLM-RoBERTa de tipo encoder, con 768 dimensiones de embedding y soporte multilingue, publicado con licencia MIT y disponible en formato safetensors. Su repo ocupa 1,1 GB y se etiqueta con capacidades multilingues y portugues, lo que lo hace adecuado para despliegues en infraestructura TI propia (text-embeddings-inference, endpoints compatible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 278.044.162 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 |
| Libreria | sentence-transformers |
| Modelo base | intfloat/multilingual-e5-base |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento
Mangaba Embed es un encoder de la familia XLM-RoBERTa con 278 M de parametros, derivado directamente de intfloat/multilingual-e5-base. El autor indica explicitamente que los pesos se publican sin alteracion respecto al modelo base; por tanto, no se ha realizado un ajuste adicional por parte de Mangaba AI en este repositorio, y las tecnicas de entrenamiento aplicadas (preentrenamiento, pares contrastivos, etc.) corresponden a las del modelo base intfloat/multilingual-e5-base.

El modelo base pertenece a los autores de intfloat/multilingual-e5-base y mantiene su licencia MIT. La contribucion de Mangaba AI consiste en la evaluacion publica del modelo base en un escenario portugués de busqueda pregunta-fragmento sobre SQuAD v1 en portugues (validacion), con 10.570 preguntas y 2.067 fragmentos de Wikipedia, y la comparacion con multilingual-e5-small y BGE-M3. No se reportan innovaciones arquitectonicas adicionales, decodificacion especulativa ni mecanismos de atencion linear en la informacion disponible.

## Capacidades
- Generacion de embeddings de texto para busqueda semantica y recuperacion (retrieval).
- Similitud semantica entre consultas y documentos (sentence-similarity).
- Soporte de RAG mediante el prefijo `query: ` para consultas y `passage: ` para fragmentos.
- Multilingue: etiquetado como pt y multilingual, con soporte teorico de multiples idiomas por su base XLM-RoBERTa.
- Funciona como backend de text-embeddings-inference y endpoints compatibles.
- Integracion directa con la libreria sentence-transformers.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso
- Busqueda semantica en portugues: indexar documentos de empresa (articulos, manuales, soporte) como vectores de 768 dimensiones y recuperar los fragmentos mas similares a una consulta con el prefijo `query: `; el modelo ofrece top-10 de 94,5% en la evaluacion SQuAD pt, adecuado para motores de busqueda internos.
- RAG sobre corpus empresarial brasileño: trocear documentacion, generar embeddings con prefijo `passage: ` y alimentar un LLM con los fragmentos recuperados; su calidad comparable a BGE-M3 con menos parametros reduce el coste de vectorizacion y almacenamiento a gran escala.
- Soporte al cliente automatizado: recuperar pasajes relevantes de manuales o bases de conocimiento en portugues para responder preguntas de usuarios finales, con la ventaja de que los vectores normalizados permiten similitud coseno directa.
- Duplicados y similares en catalogo documental: usar la similitud entre embeddings para detectar documentos casi duplicados, agrupar noticias o clasificar tickets de soporte por tematica en lotes masivos.
- Busqueda en bases regulatorias o juridicas en portugues: el modelo evaluado en preguntas respuesta de SQuAD pt (10.570 preguntas) es apto para localizar articulos de normativa a partir de consultas en lenguaje natural.
- Despliegue on-premises compatible con endpoints: integrar como servicio de embeddings mediante text-embeddings-inference o librerias compatibles con endpoints, apto para escenarios con requisitos de soberania de datos en Brasil.
- Filtrado semantico previo a LLM: reducir coste de inferencia pasando solo los top-k fragmentos recuperados (MRR@10 de 0,791) al modelo generativo en pipelines de preguntas y respuestas.

## Benchmarks y rendimiento
Evaluacion publicada por Mangaba AI de busqueda pregunta-fragmento en SQuAD v1 en portugues (validacion): 10.570 preguntas buscadas en 2.067 fragmentos de Wikipedia.

| Modelo | Trecho correcto en 1.er puesto | Entre los 10 primeros | MRR@10 | Parametros |
|---|---|---|---|---|
| multilingual-e5-small | 67,5% | 93,2% | 0,765 | 118 M |
| BGE-M3 | 70,3% | 94,5% | 0,790 | 568 M |
| Mangaba Embed | 70,3% | 94,5% | 0,791 | 278 M |

El autor concluye que Mangaba Embed iguala la calidad de BGE-M3 con aproximadamente la mitad de parametros. No hay otros benchmarks (MMLU, HumanEval, GSM8K ni evaluaciones multilingues de MTEB) en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los 278 M de parametros (mas overhead de activaciones y batch).
- VRAM estimada en fp16: aproximadamente 0,55 GB de pesos, con overhead adicional por batch.
- Cabe en GPU consumer: si, en RTX 3060, 4060, 4070, 4090 y similares, dado el reducido tamano de pesos.
- GPU recomendadas: no disponibles datos especificos de latencia/throughput; para cargas de produccion se puede usar A100, H100 o L4 segun volumen de embedding, aunque el modelo no requiere GPU de clase datacenter para funcionar.
- Opciones de despliegue: sentence-transformers en Python, text-embeddings-inference, y endpoints compatibles (tag `endpoints_compatible`); no se indica soporte explicito para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en SQuAD pt (MRR@10) | Licencia | Formato |
|---|---|---|---|---|---|
| Mangaba Embed | 278 M | no disponible | 0,791 | MIT | safetensors |
| multilingual-e5-small | 118 M | no disponible | 0,765 | MIT | safetensors |
| BGE-M3 | 568 M | no disponible | 0,790 | MIT (segun el autor; no verificado en la informacion) | safetensors |

Mangaba Embed presenta un compromiso entre multilingual-e5-small y BGE-M3: mejora ligeramente la calidad respecto a e5-small, iguala a BGE-M3 en top-1 y top-10, con menos de la mitad de parametros que este ultimo. En dimension de embedding, Mangaba Embed usa 768 dimensiones y BGE-M3 usa 1024, segun la informacion no verificada de la ficha original.

## Limitaciones y advertencias
- Los pesos no han sido ajustados por Mangaba AI: son los de intfloat/multilingual-e5-base sin alteracion; cualquier mejora o defecto del modelo base se hereda.
- Evaluacion limitada a un unico dataset en portugues (SQuAD v1 pt); no hay evidencia de rendimiento en otros dominios (juridico, medico, tecnico), otros idiomas ni tareas distintas a pregunta-fragmento.
- No se reporta la longitud maxima de contexto ni el comportamiento con documentos largos, por lo que hay que fragmentar los textos de forma conservadora.
- Requiere usar los prefijos `query: ` y `passage: ` de forma consistente; omitirlos puede degradar el rendimiento, tal como se indica en el ejemplo de uso.
- El modelo base puede presentar sesgos propios de los datos de preentrenamiento de XLM-RoBERTa; no se aporta informacion sobre sesgos evaluados.
- Licencia MIT: permite uso comercial y modificacion, pero debe mantenerse el aviso de copyright; no restringe uso en produccion.
- El modelo se distribuye como embeddings; no genera texto, no razona y no soporta tool calling, agentes ni vision.
- Reputacion y volumen metrico bajos: 87 descargas y 0 likes en el momento de la informacion, y repo de 1,1 GB de reciente creacion (noviembre 2026); recomendable validar en un conjunto propio antes de sustituir otros modelos en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed
- Modelo base intfloat/multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- Coleccion Modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Organizacion Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web: https://mangaba.ia.br y https://www.mangaba.ia.br
- Reporte de evaluacion: https://www.mangaba.ia.br/artigos/busca-semantica-portugues-embeddings
- Espacio README con faixa: https://huggingface.co/spaces/mangaba-ai/README
