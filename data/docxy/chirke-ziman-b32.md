# DocXy/chirke-ziman-b32

## Resumen

Chirke Ziman B/32 es un modelo de embeddings de frases para kurdo (sorani, kurmanji y badini) desarrollado por DocXy. Su funcion principal es proyectar texto kurdo al mismo espacio vectorial que utiliza SigLIP 2 (de Google), de forma que una consulta escrita en kurdo pueda compararse directamente con vectores de imagen y video generados por SigLIP 2 sin necesidad de traduccion intermedia. Deriva del modelo base `cis-lmu/glot500-base` (un XLM-RoBERTa adaptado a lenguas de bajos recursos) y se ha alineado con el espacio de `google/siglip2-base-patch32-256`.

El modelo resuelve un problema concreto: SigLIP 2 no comprende kurdo, por lo que la busqueda multimodal en ese idioma requiere un puente entre ambos espacios. Con 132,5 millones de parametros y una ventana de 64 tokens (aproximadamente 35 palabras kurdas), esta pensado para busqueda de imagenes, busqueda de momentos en video y RAG textual en kurdo. Es relevante porque permite reutilizar indices ya creados con SigLIP 2 sin reindexar ni traducir, y porque cubre tres variantes del kurdo con normalizacion automatica de ortografia.

Se distribuye bajo licencia Apache-2.0 con uso comercial permitido, en formatos PyTorch (safetensors, FP32, 530 MB) y ONNX (222 MB), con un tiempo de inferencia de unos 17 ms por consulta en CPU de portatil (Ryzen 5 8645HS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (XLM-RoBERTa, base `cis-lmu/glot500-base`), alineado con SigLIP 2 |
| Parametros totales | 132.509.184 (133 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (aproximadamente 35 palabras kurdas; el texto mas largo se trunca) |
| Tipos de cuantizacion | FP32 (PyTorch); ONNX (222 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | ckb (sorani), kmr (kurmanji), ku (kurdo); badini en letras arabes |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sentence-transformers), ONNX |

## Arquitectura y entrenamiento

El modelo parte de `cis-lmu/glot500-base`, un transformer tipo XLM-RoBERTa orientado a lenguas de bajos recursos, y se entrena para alinear sus embeddings de texto kurdo con el espacio vectorial de `google/siglip2-base-patch32-256`. El vector resultante tiene 768 dimensiones y norma 1, de modo que la similitud se calcula con producto escalar. El tokenizador incorpora normalizacion propia: convierte grafias de teclado arabe a letras kurdas (ك ي ه a ک ی ە), digitos arabes a occidentales y une letras estiradas por enfasis.

El entrenamiento utiliza el dataset `DocXy/chirke-kurdish`, publicado por el autor, y el modelo se distribuye en formato sentence-transformers con codigo de entrenamiento y los textos de entrenamiento accesibles. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la alineacion cross-modal y cross-lingue: permite comparar texto kurdo con vectores de imagen de SigLIP 2 y con texto en ingles dentro del mismo espacio, sin traduccion.

## Capacidades

- Generacion de embeddings de frases en kurdo (sorani, kurmanji y badini) con vectores de 768 dimensiones normalizados.
- Busqueda de imagenes y momentos de video: comparacion directa entre consultas en kurdo y vectores de imagen de SigLIP 2.
- Busqueda textual y RAG en kurdo, incluyendo comparacion entre dialectos y con texto en ingles.
- Normalizacion automatica de ortografia kurda en el tokenizador (grafias arabes, digitos, letras estiradas).
- Compatibilidad con indices ya creados con `google/siglip2-base-patch32-256` sin reindexar.
- Ejecucion sin PyTorch mediante ONNX Runtime y SentencePiece.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de modo de pensamiento ni capacidades de vision o audio propias; la vision la aporta SigLIP 2.

## Casos de uso

- Busqueda de imagenes en kurdo: el usuario escribe una consulta en sorani, kurmanji o badini y el modelo la proyecta al espacio de SigLIP 2 para recuperar imagenes de un indice existente sin reindexar ni traducir.
- Busqueda de momentos en video: se extraen fotogramas con FFmpeg, se codifican con SigLIP 2 y se comparan con la consulta kurda para localizar el segundo exacto de un evento; el ejemplo oficial procesa los primeros 120 fotogramas (2 minutos) a 1 fps.
- RAG textual en kurdo: el modelo permite recuperar parrafos por similitud semantica entre dialectos; el autor recomienda combinarlo con busqueda por letras para preguntas y respuestas, ya que la recuperacion semantica sola acierta el parrafo correcto en primer lugar en 6 de 40 preguntas.
- Busqueda cross-lingue kurdo-ingles: comparar una consulta en kurdo con documentos o frases en ingles dentro del mismo espacio vectorial, util en corpus bilingues.
- Clasificacion y agrupamiento de textos kurdos: los embeddings normalizados permiten clustering, deduplicacion y deteccion de similitud entre frases de distintos dialectos.
- Aplicaciones offline en dispositivo: con el modelo ONNX (222 MB) y unos 17 ms por consulta en CPU, es viable integrarlo en aplicaciones de escritorio o moviles sin GPU, como hace la app Chirke.
- Deteccion de equivalencias entre dialectos: el ejemplo oficial muestra similitud 0,9739 entre la misma frase en sorani y kurmanji, util para normalizar o unificar contenidos multidiectales.

## Benchmarks y rendimiento

Resultados de recuperacion de texto: cada frase kurda busca su propia frase en ingles entre todas las frases de su conjunto; solo se cuentan frases cuyo ingles no aparece en ninguna tabla de entrenamiento, en ningun dialecto.

| Tarea (primero / en los 5 primeros) | Frases | Este modelo | SigLIP 2 solo | Este modelo en ambos lados |
|---|---|---|---|---|
| Sorani, frases medicas y de noticias | 290 | 77 % / 97 % | 2 % / 4 % | 93 % / 99 % |
| Kurmanji, frases medicas y de noticias | 295 | 74 % / 94 % | 5 % / 12 % | 90 % / 99 % |
| Las mismas en letras badini (por regla) | 295 | 66 % / 90 % | 1 % / 5 % | 85 % / 97 % |
| Sorani, frases de busqueda | 279 | no disponible (dato truncado en la model card) | no disponible | no disponible |

Resultados de RAG textual (40 preguntas, 30 documentos en sorani, 828 parrafos; medido con el modelo B/16):

| Metodo | Primero | En los 3 primeros | En los 5 primeros |
|---|---|---|---|
| Solo significado (este modelo) | 6 | 14 | 18 |
| Solo letras | 14 | 21 | 22 |
| Ambos combinados | 13 | 21 | 24 |

## Requisitos de hardware

- VRAM estimada: el modelo FP32 ocupa 530 MB; en ONNX, 222 MB. Cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes, cualquier GPU con 2 GB o mas de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluida CPU integrada.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime con SentencePiece, text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`), y despliegue en endpoints de Hugging Face.
- Latencia y throughput: aproximadamente 17 ms por consulta en CPU de portatil (ONNX, Ryzen 5 8645HS) segun el autor. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chirke Ziman B/32 (este) | 133 M | 64 tokens | Texto kurdo a espacio SigLIP 2 (patch 32, 256x256) | Apache-2.0 | Hugging Face, ONNX |
| Chirke Ziman B/16 | no disponible | no disponible | Texto kurdo a espacio SigLIP 2 (patch 16, 224x224); mas lento en imagenes pero encuentra mas | Apache-2.0 | Hugging Face |
| SigLIP 2 base patch32-256 | no disponible | no disponible | Vision-lenguaje (imagen-texto en ingles); no entiende kurdo | no disponible | Hugging Face (Google) |
| glot500-base | no disponible | no disponible | Modelo base multilingue de bajos recursos (XLM-RoBERTa) | no disponible | Hugging Face (cis-lmu) |

Nota: los dos modelos Chirke no son intercambiables; cada uno solo encaja con el modelo SigLIP 2 indicado en su tabla. Para la mayoria de usos, el autor recomienda B/16 por su mayor recall en imagenes.

## Limitaciones y advertencias

- El modelo sabe que frases dicen lo mismo, pero no fue entrenado para saber que parrafo responde a una pregunta; en RAG conviene combinarlo con busqueda por letras.
- No puede indicar que la respuesta no esta en los documentos: los cosenos con y sin respuesta se solapan.
- Ventana de contexto de solo 64 tokens (aproximadamente 35 palabras kurdas); los textos mas largos se truncan.
- Los cosenos de SigLIP 2 son bajos (aproximadamente 0,1 ya es una buena coincidencia); deben usarse para ordenar, no como porcentaje.
- Los dos modelos Chirke (B/32 y B/16) no se mezclan: cada uno solo es compatible con su modelo SigLIP 2 correspondiente.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo de embeddings, no genera texto y el riesgo de alucinacion se traslada al LLM que consuma los resultados.
- Licencia Apache-2.0: uso comercial permitido, sin restricciones adicionales documentadas.
- Los benchmarks de RAG se midieron con el modelo B/16, no con B/32; los resultados de frases de busqueda en sorani estan truncados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DocXy/chirke-ziman-b32
- Modelo hermano B/16: https://huggingface.co/DocXy/chirke-ziman-b16
- Dataset de entrenamiento: https://huggingface.co/datasets/DocXy/chirke-kurdish
- Modelo base de texto: https://huggingface.co/cis-lmu/glot500-base
- Modelo base de vision: https://huggingface.co/google/siglip2-base-patch32-256
- Paper SigLIP 2 (arXiv 2502.14786): https://arxiv.org/abs/2502.14786
- Paper glot500 (arXiv 2305.12182): https://arxiv.org/abs/2305.12182
- Ejemplos incluidos en el repo: `examples/video_search.py`, `examples/text_rag.py`, `examples/onnx_only.py`, `examples/eval_text.py`
