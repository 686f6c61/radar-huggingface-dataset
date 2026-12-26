# birder-project/pe_core_l14

## Resumen

`pe_core_l14` es una conversion al formato Birder CLIP del modelo Perception Encoder (PE-Core-L14-336) de Meta, desarrollado por Bolya et al. Se trata de un codificador dual imagen-texto de 671,1 millones de parametros que genera embeddings conjuntos de 1024 dimensiones para tareas de clasificacion de imagenes zero-shot y recuperacion imagen-texto. El modelo mantiene los pesos y la arquitectura originales, incluido el codificador de imagenes con attention pooling, el codificador de texto y sus capas de proyeccion.

Su relevancia radica en dos factores: por un lado, el Perception Encoder propone que las mejores representaciones visuales no estan en la salida final de la red, sino en capas intermedias, lo que mejora el rendimiento en tareas de percepcion; por otro, esta conversion permite usar el modelo con la libreria `birder-clip` dentro del ecosistema Birder, orientado a vision por computador. Con entrada de imagen de 336 x 336 pixeles y una longitud de contexto de texto de 32 tokens, esta orientado a pipelines de clasificacion y recuperacion mas que a generacion libre.

El repositorio, publicado por el proyecto birder-project bajo licencia Apache 2.0, ocupa 2,7 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de codificador dual imagen-texto; ViT L/14 con RoPEi (Rotary Position Embedding for ViT) y attention pooling en el codificador de imagenes |
| Parametros totales | 671,1 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32 tokens de texto; imagen de entrada de 336 x 336 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch para la libreria `birder-clip` (tamano del repo: 2,7 GB) |
| Dimension del embedding | 1024 |
| Modelo base | facebook/PE-Core-L14-336 |
| Tarea | zero-shot image classification, image-text retrieval |

## Arquitectura y entrenamiento

El modelo es un codificador dual de tipo CLIP: un codificador de imagenes basado en Vision Transformer de tamano L/14 con Rotary Position Embedding (RoPEi) y attention pooling, y un codificador de texto con su proyeccion correspondiente, ambos produciendo embeddings de 1024 dimensiones en un espacio comun. La imagen se procesa a 336 x 336 pixeles y el texto con una ventana de 32 tokens. Esta version es una conversion fiel del modelo original `facebook/PE-Core-L14-336`: conserva los pesos y la arquitectura sin reentrenamiento, adaptandolos al formato y a la API de `birder-clip`.

El Perception Encoder de Bolya et al. introduce la idea de que las mejores representaciones visuales no se encuentran en la salida de la red, lo que motiva el uso de attention pooling y de representaciones intermedias. No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; estos modelos se entrenan tipicamente con aprendizaje contrastivo, pero no hay detalle especifico en la model card.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings de imagen y de nombres de clase en texto.
- Recuperacion imagen-texto y texto-imagen mediante similitud coseno entre embeddings de 1024 dimensiones.
- Extraccion de embeddings de imagen (`encode_image`) y de texto (`encode_text`) normalizados, aptos para busqueda semantica y indexacion vectorial.
- Preprocesamiento integrado: la libreria expone `get_size_from_signature` e `inference_transform` con las estadisticas RGB del modelo.
- Tokenizador propio cargable con `load_pretrained_tokenizer`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades de agente: es un modelo de representacion, no un modelo generativo.

## Casos de uso

- Clasificacion de imagenes sin reentrenamiento: definir una lista de nombres de clase en texto y obtener probabilidades mediante softmax sobre los logits imagen-texto; util cuando no hay datos etiquetados para la categoria objetivo.
- Etiquetado automatico de catalogos de imagen: generar descripciones candidatas y puntuar su similitud con cada imagen para preetiquetar grandes volumenes antes de una revision humana.
- Busqueda semantica de imagenes: indexar los embeddings de imagen de 1024 dimensiones y consultar con texto mediante similitud coseno, por ejemplo en un buscador interno de archivo fotografico.
- Filtrado y moderacion de contenido visual: definir clases o descripciones textuales de contenido no deseado y aplicar umbrales sobre las probabilidades para un primer cribado.
- Organizacion de colecciones cientificas o de biodiversidad: el proyecto Birder y los ejemplos de la model card con especies (petirrojo europeo, zorro rojo, mariposa monarca) apuntan a clasificacion de fauna y flora sin entrenamiento especifico.
- Recuperacion multimodal en sistemas de recomendacion: combinar embeddings de imagen y texto para recuperar elementos similares a una consulta textual o a una imagen de referencia.
- Deteccion de duplicados y agrupamiento visual: calcular similitud entre embeddings de imagen para agrupar imagenes casi identicas o variantes de un mismo producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 2,7 GB de pesos mas activaciones; en FP16/BF16, en torno a 1,4 GB de pesos. No hay datos oficiales de cuantizacion del autor.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4070 o RTX 4090 son suficientes; A100 o H100 solo serian necesarias para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, con holgura en FP16 en tarjetas de 6 GB o mas.
- Opciones de despliegue: la libreria `birder-clip` con PyTorch es la via documentada; no se mencionan exportaciones a vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto / imagen | Licencia | Disponibilidad |
|---|---|---|---|---|
| birder-project/pe_core_l14 | 671,1 M | 32 tokens / 336 x 336 | Apache 2.0 | Hugging Face, libreria `birder-clip` |
| facebook/PE-Core-L14-336 (modelo base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face, repositorio `facebookresearch/perception_models` |
| CLIP ViT-L/14 (referencia de la literatura) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar resultados de rendimiento con alternativas; la unica comparacion directa documentada es con su modelo base `facebook/PE-Core-L14-336`, del que esta version es una conversion de pesos y arquitectura.

## Limitaciones y advertencias

- Es un modelo de representacion: no genera texto ni responde preguntas; su uso se limita a clasificacion, recuperacion y extraccion de embeddings.
- La ventana de texto es de solo 32 tokens, lo que limita la longitud de las descripciones o nombres de clase; frases largas se truncaran.
- La resolucion de imagen fija de 336 x 336 puede perder detalle en imagenes de alta resolucion o con objetos pequenos.
- Riesgo de sesgos y alucinacion en el sentido de clasificaciones erroneas: los resultados zero-shot dependen de la formulacion de los prompts y de la calidad de los nombres de clase; no hay garantia de calibracion de probabilidades.
- No hay informacion sobre idiomas soportados; los ejemplos de la model card usan texto en ingles, por lo que el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache 2.0, esta version deriva de `facebook/PE-Core-L14-336`; conviene revisar las condiciones del modelo base antes de un uso comercial.
- El repositorio no tiene descargas ni "likes" en el momento de la consulta, lo que indica una adopcion muy limitada y menos validacion comunitaria.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en entornos con restricciones de memoria requeriria conversiones propias.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/pe_core_l14
- Modelo base: https://huggingface.co/facebook/PE-Core-L14-336
- Repositorio Perception Models: https://github.com/facebookresearch/perception_models
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper RoPEi (Rotary Position Embedding for Vision Transformer): https://arxiv.org/abs/2403.13298
- Paper ViT (An Image is Worth 16x16 Words): https://arxiv.org/abs/2010.11929
