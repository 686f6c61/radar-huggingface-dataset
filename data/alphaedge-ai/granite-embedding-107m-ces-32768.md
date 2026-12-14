# alphaedge-ai/granite-embedding-107m-ces-32768

## Resumen

`granite-embedding-107m-ces-32768` es un modelo de embeddings de frases (sentence-similarity) derivado de `ibm-granite/granite-embedding-107m-multilingual` de IBM, publicado por el usuario `alphaedge-ai`. Se trata de una version "trimmed" (podada) del modelo original, optimizada especificamente para checo (cs) mediante la reduccion del vocabulario del tokenizador de 250.002 a 32.768 tokens, lo que reduce el numero de parametros de 106.994.304 a 23.576.448 (un 77,96% menos).

El modelo resuelve el problema del sobredimensionamiento de vocabularios multilingues cuando solo se necesita un idioma: al eliminar los tokens poco frecuentes en checo, el modelo resultante ocupa mucho menos espacio (repo de 0,1 GB) y mantiene un rendimiento esperado similar al original para ese idioma. La tecnica de trimming se documento en el blog de Hugging Face y se aplico usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

Es relevante para equipos que despliegan busqueda semantica o RAG en checo y necesitan un encoder pequeno, con licencia Apache 2.0 y compatible con `sentence-transformers` y `text-embeddings-inference`. La arquitectura subyacente es XLM-RoBERTa (tag `xlm-roberta`) y la ventana de contexto declarada en el nombre del modelo es de 32.768 tokens, aunque este dato no se detalla en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo XLM-RoBERTa (tag `xlm-roberta`) |
| Parametros totales | 23.576.448 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers, no documentada) |
| Idiomas soportados | Checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, el mismo backbone que el modelo original de IBM. No se ha reentrenado desde cero: la operacion aplicada es un trimming del vocabulario, es decir, se conservan los 32.768 tokens mas relevantes para el checo (seleccionados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`) y se eliminan el resto, junto con las filas correspondientes de la matriz de embeddings. Esto reduce el tamano del modelo un 77,96% y el vocabulario un 86,89%.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus original de IBM ni si hubo etapas de RLHF/DPO (no aplica en un modelo de embeddings). La innovacion tecnica destacable es precisamente el metodo de trimming documentado por Bourdois et al., que permite especializar un modelo multilingue a un solo idioma con una perdida de rendimiento esperada baja. No se mencionan tecnicas como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion en checo.
- Codificacion separada de consultas y documentos (`encode_query` / `encode_document`), pensada para pipelines de retrieval.
- Busqueda semantica y ranking de fragmentos mediante similitud coseno.
- Soporte de contexto largo (hasta 32.768 tokens segun el nombre del modelo), adecuado para documentos extensos.
- Compatible con `text-embeddings-inference` y con endpoints del Hub.
- Capacidad multilingue limitada: solo checo; el resto de idiomas del modelo original pierden tokens y no se garantiza su rendimiento.
- No soporta tool calling, agentes, vision ni audio: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica en checo: indexar un corpus de documentos checos y recuperar los fragmentos mas relevantes para una consulta, usando `encode_document` para el indice y `encode_query` para la consulta.
- RAG sobre documentacion interna: integrar el modelo como retriever en un pipeline de generacion aumentada, aprovechando su contexto de 32.768 tokens para fragmentos largos.
- Deduplicacion y clustering de textos: calcular embeddings de un lote de articulos o tickets y agrupar por similitud para detectar duplicados o temas recurrentes.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para categorizar sin entrenamiento supervisado.
- Moderacion o filtrado de contenido: medir la similitud entre mensajes y una lista de patrones problematicos en checo.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB, puede ejecutarse en CPU o en GPUs de gama baja para servicios de embeddings de bajo coste.
- Motor de busqueda para e-commerce checo: emparejar consultas de usuarios con descripciones de productos y mejorar el recall frente a busqueda por palabras clave.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,5M de parametros); en fp16 aproximadamente 50 MB de pesos, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; A100/H100 no son necesarias. Una RTX 4090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag `endpoints_compatible`), y frameworks compatibles con safetensors. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 23,5M de parametros se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/granite-embedding-107m-ces-32768` | 23,6M | 32.768 (segun nombre) | Checo | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-embedding-107m-multilingual` | 107M | No disponible en esta ficha | Multilingue | Apache 2.0 | Hugging Face |
| Modelos de embeddings checos especializados (p. ej. variantes de Sentence-BERT para cs) | No disponible | No disponible | Checo | Variable | Hugging Face |

La ventaja principal frente al modelo original de IBM es el menor tamano (77,96% menos parametros) y la especializacion en checo; la desventaja es la perdida de capacidades multilingues y la ausencia de benchmarks publicados que confirmen la paridad de rendimiento.

## Limitaciones y advertencias

- Solo soporta checo de forma fiable; otros idiomas del modelo original pueden degradarse por la eliminacion de tokens.
- No hay benchmarks publicados que validen la calidad del trimming; el rendimiento "similar al original" es una expectativa del autor, no un dato medido.
- Sesgos: al derivar de un modelo multilingue entrenado con datos web, puede heredar sesgos de genero, etnicos o culturales presentes en el corpus original; no se documenta mitigacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la similitud semantica puede producir recuperaciones erroneas en dominios muy especializados.
- La longitud de contexto de 32.768 tokens solo figura en el nombre del modelo; conviene verificarla empiricamente antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM y del dataset de minado.
- Modelo con muy pocas descargas (29) y sin likes: no hay evidencia de uso en produccion ni validacion de la comunidad.
- No se documentan formatos GGUF ni cuantizaciones especificas, lo que limita el despliegue en entornos tipo llama.cpp/Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-ces-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
