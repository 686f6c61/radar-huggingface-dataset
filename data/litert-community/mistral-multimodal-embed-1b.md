# litert-community/Mistral-Multimodal-Embed-1B

## Resumen

Mistral-Multimodal-Embed-1B es un modelo de extraccion de caracteristicas (embeddings) desarrollado por Mistral AI que proyecta texto, imagenes y videos en un unico espacio vectorial de 1.024 dimensiones. Este repositorio concreto, publicado por litert-community, contiene una conversion cuantizada del modelo original a tres grafos LiteRT (`.tflite`) optimizados para ejecucion en CPU de dispositivos, lo que permite obtener embeddings multimodales sin GPU ni conexion a la nube.

El modelo resuelve el problema de la busqueda y recuperacion multimodal: permite comparar directamente una descripcion textual con una imagen o un fotograma de video mediante similitud coseno, lo que habilita casos de uso como busqueda de imagenes por texto, clasificacion de contenido visual o sistemas de recuperacion aumentada (RAG) con material audiovisual. Al estar empaquetado para LiteRT, es relevante ahora para desarrolladores que quieren desplegar capacidades de embedding multimodal en Android, iOS, macOS o Linux con bajo consumo de recursos.

La arquitectura combina una torre de texto (transformer) con una torre de vision basada en parches y una torre temporal para mezclar fotogramas de video. El modelo tiene 1.000 millones de parametros (600 millones activos segun el repositorio) y la version LiteRT limita las leyendas a 144 tokens y los clips a 16 fotogramas, con pesos almacenados en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer (torre de texto + torre de vision por parches + torre temporal para video) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | 600 millones (segun repositorio) |
| Longitud de contexto | 144 tokens para leyendas en la version LiteRT (BOS y EOS incluidos); el modelo original no tiene limite fijo |
| Tipos de cuantizacion | FP16 con constantes FP32 auxiliares |
| Idiomas soportados | No disponible (no se detallan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT): `text-fp16.tflite` (1,57 GB), `vision-fp16.tflite` (0,82 GB), `temporal-fp16.tflite` (0,10 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que comparte un espacio de embedding de 1.024 dimensiones entre modalidades. La torre de texto procesa leyendas tokenizadas con BOS `<s>` (token 1) y EOS `</s>` (token 2), sin prefijos ni instrucciones. La torre de vision divide las imagenes en parches de 14x14 pixeles (imagenes de 448x448 producen 32x32 parches), los codifica en filas de 1.024 dimensiones y despues los agrupa en una unica representacion de imagen mediante pooling. Para video, una torre temporal mezcla las filas de hasta 16 fotogramas antes del pooling final.

La version LiteRT divide el modelo en tres grafos con firmas definidas: `text` (embebe una leyenda a partir de `input_ids` y `attention_mask` de forma [1, 144]), `score` (compara un embedding de medios con tres embeddings de leyenda mediante coseno escalado por `logit_scale`), `vision_rows` y `vision_pool` (procesan imagenes o fotogramas), y `temporal` (mezcla fotogramas antes del pooling). Los embeddings de salida estan normalizados en L2, de modo que el producto escalar equivale al coseno.

No se dispone de informacion detallada sobre el corpus de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en la documentacion proporcionada. Los pesos del repo LiteRT equivalen a los del modelo original de Mistral AI (revision `bfdaf7bd6fd65a1c3c5cbb3cecf884ce153751ff`), y se verificaron 23 embeddings con coseno de 0,9999 o superior frente al modelo original.

## Capacidades

- Extraccion de embeddings multimodal: texto, imagenes y videos en un mismo espacio vectorial de 1.024 dimensiones.
- Comparacion y ranking imagen-texto y video-texto mediante similitud coseno o logits escalados.
- Procesamiento de imagenes naturales (redimensionado por interpolacion de area, normalizacion con media y desviacion tipicas).
- Procesamiento de video con hasta 16 fotogramas equiespaciados; el orden de los fotogramas afecta al embedding.
- Capacidad de comparar un embedding de medios con hasta tres candidatos de texto simultaneamente (firma `score`).
- Ejecucion en CPU de dispositivos (on-device) con LiteRT en Android, macOS arm64 y entornos compatibles.
- No soportado o fuera de alcance: documentos, contenido con OCR intensivo, codigo fuente y captions de mas de 144 tokens.

## Casos de uso

- Busqueda de imagenes por descripcion textual: el modelo genera un embedding de la imagen y otro de la consulta en texto, y los ordena por coseno, lo que permite implementar motores de busqueda visual en dispositivos sin enviar imagenes a un servidor.
- Clasificacion y filtrado de contenido visual: usando la firma `score`, se comparan imagenes contra un conjunto de leyendas candidatas (por ejemplo, categorias o etiquetas) y se elige la de mayor similitud para moderacion o etiquetado automatico.
- Recuperacion aumentada (RAG) con material audiovisual: se indexan fotogramas de videos y subtitulos en el mismo espacio vectorial, permitiendo recuperar clips relevantes para una consulta textual en aplicaciones de formacion o archivo.
- Asistencia de accesibilidad: generar descripciones textuales alternativas de imagenes en apps moviles usando comparacion contra leyendas predefinidas o generadas, sin conexion y con bajo consumo energetico.
- Sistema de recomendacion visual: comparar el embedding de una imagen de usuario con un catalogo de imagenes para sugerir productos o contenidos similares, ejecutandose localmente en el dispositivo.
- Organizacion de fotos y clips: agrupar imagenes y videos por similitud de embedding para crear albumes automaticos o detectar duplicados, aprovechando que la ejecucion es local y no requiere GPU.
- Deteccion de contenido sospechoso en video: analizar fotogramas clave de clips y comparar contra leyendas de referencia para marcar contenido potencialmente inapropiado antes de subirlo a una plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion documentada es de comportamiento funcional: en un Pixel 11 Pro con LiteRT 2.2.0 y 4 hilos (5 de diciembre de 2026) el modelo embebio una leyenda y ejecuto la torre de vision sobre fotogramas de video. En un mac arm64 con macOS 27.0 y Python 3.14.6, el ejemplo imprimio `iconic windmill: 0.195330`, `a gothic cathedral: 0.127505` y `Best match: iconic windmill`, con un pico de memoria de 3,65 GiB.

## Requisitos de hardware

- VRAM/VRAM equivalente: los tres grafos suman 2,49 GB en disco; el pico de memoria RAM observado en macOS arm64 durante el ejemplo completo fue de 3,65 GiB.
- GPU: no es necesaria; el paquete esta optimizado para CPU. El acelerador GPU de LiteRT 2.2.0 fallo al compilar `text-fp16.tflite` y `vision-fp16.tflite` en un Pixel 11 Pro en precision FP32.
- Dispositivos probados: Pixel 11 Pro (Android, LiteRT 2.2.0 en app Android) y un mac arm64 con macOS 27.0.
- Compatibilidad con GPU de consumo: al ser una ejecucion en CPU de dispositivos moviles y portatiles, no requiere RTX 4090 ni aceleradores dedicados.
- Opciones de despliegue: LiteRT (ai-edge-litert 2.2.0) en Python, Android y entornos compatibles; el repositorio incluye `example.py` para ejecucion en Mac y Android.
- Throughput y latencia: no disponibles; la model card indica que la velocidad aun esta siendo ajustada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Mistral-Multimodal-Embed-1B | 1B (600M activos) | 144 tokens (LiteRT) | Texto, imagen, video | Apache 2.0 | Repo LiteRT (147 descargas) |
| mistralai/Mistral-Multimodal-Embed-1B | 1B | Sin limite fijo | Texto, imagen, video | Apache 2.0 | Repositorio original de Mistral AI |
| Otros modelos de embedding multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

El repositorio LiteRT es una conversion cuantizada del modelo original de Mistral AI; las diferencias principales son el formato de pesos (TFLite frente a pesos del repo original), la restriccion de 144 tokens en leyendas y la orientacion a ejecucion en CPU de dispositivos.

## Limitaciones y advertencias

- La version LiteRT limita las leyendas a 144 tokens (BOS y EOS incluidos); el modelo original no tiene ese limite.
- El acelerador GPU de LiteRT 2.2.0 fallo al compilar los grafos de texto y vision en precision FP32; la ejecucion en GPU no esta validada.
- El modelo no esta disenado para documentos, contenido con OCR intensivo ni codigo fuente; estos casos quedan fuera de su alcance.
- El vector de embedding debe L2-normalizarse antes de pasarlo a la firma `score`, que devuelve productos escalares sin normalizar.
- En video, el orden de los fotogramas cambia el embedding; con clips de menos de 16 fotogramas algunos se repiten.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones de justicia en la informacion disponible.
- Riesgo de alucinacion: no aplica directamente porque el modelo es de extraccion de caracteristicas y no genera texto libre, aunque las comparaciones coseno pueden producir rankings incorrectos en dominios fuera de su distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo, comoobra derivada, mantiene la licencia del original y no incluye garantias.
- La velocidad de ejecucion aun esta siendo ajustada y no hay cifras de throughput publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Mistral-Multimodal-Embed-1B
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Paper (arXiv): 2611.40240
- Imagen de ejemplo: https://raw.githubusercontent.com/mistralai/mistral-multimodal-embed/efb6abb3c548c395a31062c6f64a798ea57381aa/assets/images/image_00.jpg
- Repositorio LiteRT: https://github.com/google-ai-edge/LiteRT (referencia del ecosistema `ai-edge-litert`)
