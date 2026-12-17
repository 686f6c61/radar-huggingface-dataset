# DocXy/chirke-ziman-b16

## Resumen

Chirke Ziman B/16 es un modelo de embeddings de frases para kurdo (sorani, kurmanji y badini) desarrollado por DocXy, disenado para proyectar texto kurdo en el mismo espacio vectorial que el modelo multimodal SigLIP 2 de Google. Con 132,5 millones de parametros y una dimension de salida de 768, permite buscar imagenes y momentos de video usando consultas en kurdo sin necesidad de traducir ni reindexar: cualquier indice ya construido con SigLIP 2 funciona directamente con los vectores generados por este modelo.

El modelo se construye sobre `cis-lmu/glot500-base` como base textual y se alinea con `google/siglip2-base-patch16-224`. Soporta las tres variantes principales del kurdo (sorani y badini en alfabeto arabe, kurmanji en alfabeto latino) y normaliza automaticamente la ortografia del teclado arabe a caracteres kurdos. Es la pieza textual de Chirke, una aplicacion de busqueda de video offline.

Su relevancia radica en cubrir un hueco practico: SigLIP 2 no entiende kurdo, y este modelo resuelve la alineacion texto-imagen para un idioma de bajos recursos sin requerir traduccion intermedia ni reentrenamiento del codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: cis-lmu/glot500-base, derivado de XLM-RoBERTa) |
| Parametros totales | 132.509.184 (133 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (aproximadamente 35 palabras en kurdo) |
| Tipos de cuantizacion | FP32 (PyTorch, 530 MB), ONNX (222 MB) |
| Idiomas soportados | ckb (sorani), kmr (kurmanji), ku (badini) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `cis-lmu/glot500-base`, un transformer encoder multilingue basado en la familia XLM-RoBERTa, y se entrena para alinear representaciones de texto kurdo con las representaciones de texto ingles del espacio de SigLIP 2 (`google/siglip2-base-patch16-224`). El resultado es un encoder de frases que produce vectores normalizados de 768 dimensiones comparables mediante producto escalar.

El entrenamiento utiliza el dataset `DocXy/chirke-kurdish`, que el autor publica junto con el codigo de entrenamiento. El tokenizador incorpora normalizacion especifica para kurdo: convierte caracteres de teclado arabe (ك، ي، ه) a caracteres kurdos (ک، ی، ە), transforma digitos arabes a occidentales y une letras estiradas por enfasis. El modelo se distribuye tambien en formato ONNX con tokenizer SentencePiece y un script de normalizacion para inferencia sin PyTorch.

## Capacidades

- Generacion de embeddings de frases en kurdo (sorani, kurmanji y badini) con vectores normalizados de 768 dimensiones.
- Busqueda texto-imagen y texto-video: comparacion directa de vectores de texto kurdo con vectores de imagen generados por SigLIP 2.
- Busqueda de similitud textual en kurdo, tanto dentro del mismo dialecto como entre dialectos y contra ingles.
- Normalizacion ortografica automatica de texto kurdo en alfabeto arabe (sin preprocesamiento manual).
- Integracion con Sentence Transformers y con Text Embeddings Inference.
- Compatibilidad con pipelines RAG para recuperacion de parrafos en kurdo.
- Inferencia sin PyTorch mediante ONNX Runtime y SentencePiece.

## Casos de uso

- Busqueda de video offline en kurdo: el modelo permite consultar un archivo de video con una frase en kurdo ("bermili pirteqali u spi li tenisht riga") y localizar el segundo donde aparece el objeto descrito, comparando el vector de texto con vectores de fotogramas generados por SigLIP 2.
- Busqueda de imagenes en kurdo: cualquier indice de imagenes ya construido con SigLIP 2 se reutiliza sin reindexar; basta con codificar la consulta en kurdo con este modelo y hacer producto escalar contra los vectores de imagen existentes.
- RAG en kurdo combinado con busqueda lexica: el modelo recupera parrafos con el mismo significado expresado en otro dialecto o con vocabulario cotidiano; el autor recomienda combinarlo con busqueda por letras para preguntas concretas.
- Busqueda entre dialectos: una consulta en sorani puede recuperar documentos en kurmanji o badini, util para archivos y bases documentales con contenido mixto.
- Clasificacion y agrupacion de documentos kurdos: los embeddings permiten clustering de noticias o textos medicos en kurdo sin necesidad de modelos especificos por dialecto.
- Sistemas de atencion al ciudadano en kurdo: recuperacion de respuestas frecuentes o articulos de ayuda a partir de consultas en cualquiera de las tres variantes del idioma.
- Integracion en aplicaciones de escritorio o moviles sin GPU: la version ONNX (222 MB) procesa una consulta en aproximadamente 17 ms en un procesador de portatil (Ryzen 5 8645HS).

## Benchmarks y rendimiento

Evaluacion de recuperacion texto-texto: cada frase kurda busca su frase inglesa correspondiente entre todas las frases de su conjunto. Solo se cuentan frases cuya traduccion inglesa no aparece en ninguna tabla de entrenamiento.

| Tarea | Frases | Este modelo (Top-1 / Top-5) | SigLIP 2 solo (Top-1 / Top-5) | Este modelo en ambos lados (Top-1 / Top-5) |
|---|---|---|---|---|
| Sorani, frases medicas y de noticias | 290 | 81 % / 98 % | 3 % / 5 % | 93 % / 99 % |
| Kurmanji, frases medicas y de noticias | 295 | 80 % / 95 % | 5 % / 12 % | 93 % / 99 % |
| Badini (mismas frases, por regla) | 295 | 76 % / 97 % | 2 % / 5 % | 96 % / 99 % |
| Sorani, frases de busqueda | 279 | 89 % / 95 % | 1 % / 4 % | 72 % / 88 % |

Evaluacion de recuperacion de parrafos para RAG (40 preguntas, 30 documentos en sorani, 828 parrafos):

| Metodo | Top-1 | Top-3 | Top-5 |
|---|---|---|---|
| Solo significado (este modelo) | 6 | 14 | 18 |
| Solo letras | 14 | 21 | 22 |
| Ambos combinados | 13 | 21 | 24 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (530 MB de pesos); aproximadamente 250 MB en ONNX.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, aunque el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier GPU consumer y en portatiles sin GPU dedicada.
- Opciones de despliegue: Sentence Transformers (PyTorch), ONNX Runtime con SentencePiece, Text Embeddings Inference (TEI).
- Latencia: aproximadamente 17 ms por consulta en CPU de portatil (ONNX, Ryzen 5 8645HS).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Chirke Ziman B/16 | 133 M | 64 tokens | ckb, kmr, ku | Apache-2.0 | Alineacion texto kurdo con SigLIP 2 |
| chirke-ziman-b32 (modelo hermano) | no disponible | no disponible | ckb, kmr, ku | Apache-2.0 | Alineacion con SigLIP 2 base-patch32-256; 1,5 a 3 veces mas rapido en imagenes, algo menos preciso |
| cis-lmu/glot500-base | no disponible | no disponible | multilingue (500+ idiomas) | no disponible | Modelo base multilingue; no alineado con espacio SigLIP 2 |
| google/siglip2-base-patch16-224 | no disponible | no disponible | ingles (texto) | no disponible | Codificador multimodal texto-imagen; no entiende kurdo |

Los dos modelos Chirke no son intercambiables: cada uno solo es compatible con el modelo SigLIP 2 indicado en su tabla (b16 con patch16-224, b32 con patch32-256).

## Limitaciones y advertencias

- Ventana de contexto muy corta: 64 tokens (aproximadamente 35 palabras en kurdo); los textos mas largos se truncan.
- El modelo mide similitud semantica entre frases, no capacidad de responder preguntas: no distingue si un parrafo contiene la respuesta o no, y los cosenos con y sin respuesta se solapan.
- En recuperacion de parrafos para RAG, el rendimiento Top-1 es bajo (6 de 40) si se usa solo el modelo; el autor recomienda combinarlo con busqueda lexica.
- Los cosenos con vectores de imagen de SigLIP 2 son pequenos (alrededor de 0,1 ya indica buena coincidencia); deben usarse para ordenar, no como porcentaje.
- No es compatible con otros modelos SigLIP 2 distintos al indicado: mezclar espacios vectoriales produce resultados invalidos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica directamente (es un modelo de embeddings, no generativo), pero la recuperacion puede devolver fragmentos irrelevantes.
- Restricciones de licencia: Apache-2.0 permite uso comercial.
- El modelo esta orientado exclusivamente al kurdo; no se ha evaluado su comportamiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DocXy/chirke-ziman-b16
- Modelo hermano: https://huggingface.co/DocXy/chirke-ziman-b32
- Dataset de entrenamiento: https://huggingface.co/datasets/DocXy/chirke-kurdish
- Modelo base textual: https://huggingface.co/cis-lmu/glot500-base
- Modelo SigLIP 2 asociado: https://huggingface.co/google/siglip2-base-patch16-224
- Paper SigLIP 2 (arXiv:2502.14786): https://arxiv.org/abs/2502.14786
- Paper glot500 (arXiv:2305.12182): https://arxiv.org/abs/2305.12182
