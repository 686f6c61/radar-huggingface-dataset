# litert-community/Mistral-Multimodal-Embed-1B

## Resumen

Mistral-Multimodal-Embed-1B es un modelo de embeddings multimodales desarrollado por Mistral AI que proyecta texto, imagenes y video en un unico espacio vectorial de 1.024 dimensiones. La version aqui descrita es la conversion a LiteRT (TFLite) publicada por la comunidad litert-community, pensada para ejecucion en dispositivo (on-device) sobre CPU. El modelo original se distribuye bajo licencia Apache 2.0 y esta disenado para tareas de recuperacion y comparacion cross-modal, no para generacion de texto.

La relevancia de esta conversion radica en que permite ejecutar un modelo de embeddings multimodales de 1B parametros en hardware movil sin GPU, con tres grafos LiteRT que suman 2,49 GB en pesos FP16. Segun la model card, en un Pixel 11 Pro con LiteRT 2.2.0 y 4 hilos, una caption tarda 1,09 s en embeberse y el vision tower 9,59 s por fotograma de video, con margenes de mejora en velocidad declarados por el autor.

La ficha se centra en la version LiteRT, pero incluye los datos disponibles del modelo base cuando la informacion lo permite. Aquellos parametros no documentados en la model card se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con text tower y vision tower; pesos FP16 en grafos LiteRT (constantes FP32 auxiliares como `logit_scale`) |
| Parametros totales | 1B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 144 tokens por caption en la version LiteRT (BOS y EOS incluidos); el text tower del publisher no tiene limite fijo declarado |
| Tipos de cuantizacion | FP16 en los tres grafos TFLite; no se documentan otras cuantizaciones en esta version |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`text-fp16.tflite`, `vision-fp16.tflite`, `temporal-fp16.tflite`) |
| Dimension del embedding | 1.024 (L2-normalizado) |
| Resolucion de imagen | 448 px lado largo, multiplos de 28; parches 14x14 |
| Fotogramas de video | hasta 16 por clip |
| Tamano del repo | 2,5 GB |
| Libreria | LiteRT (`ai-edge-litert==2.2.0`) |

## Arquitectura y entrenamiento

El modelo base es un encoder multimodal de Mistral AI que empareja un text tower y un vision tower en un espacio comun de 1.024 dimensiones, con una cabeza de similitud tipo CLIP (producto escalar escalado por `logit_scale`). La conversion a LiteRT divide el modelo en tres grafos: `text-fp16.tflite` (1,57 GB) para codificar captions y puntuar similitudes, `vision-fp16.tflite` (0,82 GB) para procesar imagenes y fotogramas, y `temporal-fp16.tflite` (0,10 GB) para mezclar las filas de hasta 16 fotogramas antes del pooling. Los pesos estan en FP16 salvo constantes FP32 pequenas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El modelo esta orientado a imagenes y video naturales; documentos, contenido con mucho OCR y codigo quedan fuera de su alcance segun la model card. La tokenizacion usa `tokenizer.json` del publisher (revision `bfdaf7bd6fd65a1c3c5bb3cecf884ce153751ff`) con BOS `<s>` (1) y EOS `</s>` (2), sin prefijos ni instrucciones.

## Capacidades

- Generacion de embeddings de texto en 1.024 dimensiones, L2-normalizados, aptos para similitud coseno.
- Embeddings de imagen en el mismo espacio vectorial que el texto, permitiendo recuperacion cross-modal.
- Embeddings de video a partir de hasta 16 fotogramas equiespaciados, con sensibilidad al orden de los fotogramas.
- Puntuacion directa de similitud entre un embedding de imagen o clip y hasta tres embeddings de caption mediante la firma `score`, que devuelve cosenos y logits escalados.
- Procesamiento on-device en CPU sin necesidad de GPU (la aceleracion GPU fallo al compilar los grafos FP16 en el dispositivo probado).
- Soporte de imagenes de resolucion variable mediante enmascaramiento de parches (`patch_valid`) y pooling selectivo (`row_valid`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas, no generativo.
- No se documentan capacidades multilingues especificas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Busqueda visual en galerias locales: indexar un catalogo de imagenes generando embeddings con `vision-fp16.tflite` y recuperar por similitud coseno frente a consultas de texto embebidas con `text-fp16.tflite`, todo en el dispositivo sin subir datos a la nube.
- Etiquetado automatico de fotos en apps moviles: comparar el embedding de una imagen con un conjunto de captions candidatas mediante la firma `score` y elegir la de mayor coseno, aprovechando la latencia de 1,09 s por caption en Pixel 11 Pro.
- Deteccion de duplicados y near-duplicates en bibliotecas de imagenes: agrupar imagenes por similitud de embedding con umbral de coseno, adecuado porque los vectores estan L2-normalizados y el producto escalar equivale a coseno.
- Moderacion o filtrado de contenido visual en el borde: clasificar imagenes contra captions de referencia de categorias prohibidas, con inferencia local que evita enviar contenido sensible a servidores externos.
- Recuperacion de momentos en video: muestrear 16 fotogramas por clip, generar un embedding temporal con `temporal-fp16.tflite` y buscar clips por descripcion textual, util para resumenes o indices de video personales.
- Accesibilidad en dispositivos: describir o emparejar imagenes con frases predefinidas para lectores de pantalla, usando el ranking de captions ya validado en la model card (mismo orden que el modelo del publisher en las pruebas).
- Preprocesado en pipelines de RAG multimodal: generar embeddings de imagenes y captions en el dispositivo antes de subirlos a un indice vectorial, reduciendo ancho de banda y exposicion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card aporta datos de rendimiento medidos:

| Medicion | Valor |
|---|---|
| Embedding de una caption (Pixel 11 Pro CPU, LiteRT 2.2.0, 4 hilos) | 1,09 s (mediana) |
| Vision tower por fotograma de video (mismo dispositivo) | 9,59 s (mediana) |
| Memoria pico en ejecucion de ejemplo en Mac arm64 | 3,65 GiB |
| Similitud coseno con embeddings del publisher (23 embeddings) | >= 0,9999 |
| Orden de ranking de captions en imagenes y clips de ejemplo | identico al del modelo del publisher |

Las medianas excluyen las primeras cinco llamadas de cada ejecucion. El autor indica que la velocidad sigue en optimizacion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el conjunto de grafos ocupa 2,49 GB en disco; la ejecucion de ejemplo en Mac registro un pico de 3,65 GiB de memoria.
- GPU recomendadas: no aplica en esta version; la aceleracion GPU de LiteRT 2.2.0 fallo al compilar `text-fp16.tflite` y `vision-fp16.tflite` en FP32 en el Pixel 11 Pro probado, y `temporal-fp16.tflite` no se probo en GPU.
- CPU: validado en Pixel 11 Pro (Android) y en Mac arm64 con macOS 27.0 y Python 3.14.6, ambos con LiteRT 2.2.0.
- Cabe en hardware movil de gama alta y en equipos de escritorio con al menos ~4 GiB de RAM disponible para el proceso.
- Opciones de despliegue: `ai-edge-litert==2.2.0` con dependencias `numpy==2.5.4`, `Pillow==13.0.0` y `tokenizers==0.22.2`; el ejemplo se ejecuta con `python example.py /path/to/image_00.jpg`. No se documentan otras rutas de despliegue (vLLM, llama.cpp, Ollama, TGI) para esta conversion.
- Latencia: 1,09 s por caption y 9,59 s por fotograma en Pixel 11 Pro; el throughput agregado no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato on-device |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B (LiteRT) | 1B | 144 tokens por caption en LiteRT | texto, imagen, video | Apache 2.0 | TFLite |
| mistralai/Mistral-Multimodal-Embed-1B (original) | 1B | sin limite fijo declarado en el text tower | texto, imagen, video | Apache 2.0 | safetensors (formato del publisher) |
| Otros modelos de embeddings multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye resultados comparativos de rendimiento frente a alternativas; la comparativa se limita a parametros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- La ventana de texto en la version LiteRT esta limitada a 144 tokens por caption (BOS y EOS incluidos); captions mas largas no se procesan correctamente.
- El modelo esta orientado a imagenes y video naturales; documentos, contenido con mucho OCR y codigo quedan explicitamente fuera de su alcance.
- La aceleracion GPU fallo al compilar los grafos FP16 en el dispositivo probado; el despliegue practico es solo CPU.
- El orden de los fotogramas altera el embedding de video; hay que muestrear 16 fotogramas equiespaciados incluyendo primero y ultimo.
- Riesgo de alucinacion no aplica como tal (no es generativo), pero la similitud coseno puede producir falsos positivos en contenido visualmente parecido pero semanticamente distinto.
- No se documentan sesgos conocidos ni evaluaciones de equidad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base del publisher y de los ficheros de tokenizer y preprocesado reutilizados sin cambios.
- La velocidad aun esta en optimizacion segun el autor; las latencias publicadas pueden variar entre dispositivos y versiones de LiteRT.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopcion temprana y poca validacion externa.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/Mistral-Multimodal-Embed-1B
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Imagen de ejemplo del publisher: https://raw.githubusercontent.com/mistralai/mistral-multimodal-embed/efb6abb3c548c395a31062c6f64a798ea57381aa/assets/images/image_00.jpg
- Referencia arXiv citada en tags: arxiv:2611.40240 (no verificada en la informacion disponible)
