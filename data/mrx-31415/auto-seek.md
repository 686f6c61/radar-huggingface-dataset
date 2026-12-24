# mrx-31415/auto-seek

## Resumen

Auto Seek es un conjunto de modelos de clasificación de imagen en formato ONNX publicados bajo el identificador `mrx-31415/auto-seek` y desarrollado por el usuario mrx-31415. No es un modelo generativo ni un LLM: es el motor de visión por computador que impulsa el plugin [Auto Seek](https://github.com/mrx-31415/stash-auto-seek) para el servidor de medios autoalojado [Stash](https://stashapp.cc), cuyo objetivo es detectar el fotograma en el que empieza el contenido principal de un vídeo para poder saltar la introducción durante la reproducción.

El repositorio, de 3,3 GB, contiene únicamente pesos: tres variantes de backbone (CLIP ViT-B/32, PE-Core ViT-B/16 y PE-Core ViT-L/14) junto con cabezales auxiliares para etiquetar escenas completas a partir de 16 fotogramas y para marcar la aparición de prendas u objetos en fotogramas individuales. Cada variante se reconstruye a partir de modelos base públicos (laion/CLIP-ViT-B-32, laion/CLIP-ViT-B-16, google/siglip2-so400m-patch14-224, facebook/PE-Core-B16-224 y facebook/PE-Core-L14-336) mediante ajuste fino de los últimos bloques transformer y una capa de salida reducida.

Es relevante porque demuestra un caso de uso muy concreto: clasificación de contenido sensible sobre vídeo doméstico, con cuantización int8 selectiva para mantener precisión, y métricas de acierto publicadas (77-78 % de acierto en la detección del inicio con el prompt por defecto). El modelo está marcado con la etiqueta `not-for-all-audiences`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoders de imagen tipo transformer (CLIP ViT-B/32, PE-Core ViT-B/16 y PE-Core ViT-L/14) con cabezal de clasificación de 28 actos en el modelo de backbone y cabezales adicionales de escena y de prenda; todo exportado a ONNX |
| Parámetros totales | No disponible (el repositorio declara tamaños de fichero: 113 MB, 148 MB y 412 MB por variante de backbone) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el modelo evalúa fotograma a fotograma sobre entradas fijas de 224 × 224 × 3 píxeles RGB. El cabezal de escena agrupa 16 fotogramas por llamada |
| Tipos de cuantización | Int8 dinámica en los pesos, con excepción de las capas que la cuantización distorsiona más (bloque MLP 6 y capas de salida), que permanecen en float32 |
| Idiomas soportados | No disponible (clasificación visual, sin compuerta de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`), con ficheros JSON auxiliares para listas de clases y umbrales |

## Arquitectura y entrenamiento

El modelo parte de encoders de imagen CLIP y SigLIP2 preentrenados: CLIP ViT-B/32 y ViT-B/16 con pesos LAION-2B, google/siglip2-so400m-patch14-224 y facebook/PE-Core-B16-224 y PE-Core-L14-336. Sobre esa base se ajustan los últimos bloques transformer (tres en la versión v1, seis en v2) y una pequeña capa de salida. Las entradas son píxeles RGB en uint8 (recorte cuadrado central del fotograma, escalado para que el lado corto mida 224) y un vector `q` de tres componentes con la posición temporal del fotograma (fracción de la duración, minutos desde el inicio y duración en horas). Las salidas son `acts` (28 scores en el rango 0-1, uno por cada acto), `started` (declarada sin entrenar y no utilizable) y `emb` (embedding de 512 o 1024 dimensiones según backbone). La normalización específica de cada modelo está embebida en el grafo, de modo que los bytes crudos de `ffmpeg -f rawvideo -pix_fmt rgb24` entran directamente. Al ser una cuantización dinámica, el autor recomienda puntuar un fotograma por llamada para que los resultados no dependan del tamaño de lote.

El entrenamiento se realizó con fotogramas de una biblioteca privada etiquetados a partir de marcadores de capítulo, con coincidencia automática de fotogramas y etiquetas suaves generadas por un modelo profesor. La versión v2 incorpora además fotogramas verificados manualmente, tanto en entrenamiento como en test. La versión conjunta (jtf/jt2/jtl) puntúa simultáneamente los actos y 68 etiquetas de escena, con etiquetas de escena minadas de tags, etiquetado automático y descripciones de visión-lenguaje, verificadas a mano, equilibrando estudios en entrenamiento y reservando estudios completos para test. Los materiales de entrenamiento no se distribuyen.

## Capacidades

- Clasificación de 28 actos por fotograma con probabilidad independiente (varios actos pueden puntuar alto a la vez): categorías explícitamente listadas en la model card, de contacto inicial a posiciones sexuales y finalizaciones.
- Scoring temporal: el vector `q` introduce la posición en el vídeo, lo que permite que el propio modelo module la probabilidad según el momento de la reproducción.
- Embeddings de fotograma de 512 dimensiones (backbone B/32) o 1024 dimensiones (backbones B/16 y L/14), reutilizables por cabezales posteriores.
- Cabezal de escena: etiquetado de 68 etiquetas a partir de 16 fotogramas de la escena concatenados en orden, con bandas superiores e inferiores enmascaradas y umbrales por etiqueta en el JSON.
- Capa de prenda/objeto: detección por fotograma individual de etiquetas de la misma lista de 68, con umbral por etiqueta.
- Biselado temporal: no es una capacidad del modelo en sí, pero el plugin usa los scores de acto con umbral y comprobación con un fotograma diez segundos después para localizar el inicio.
- Idiomas: no disponible; el modelo no procesa texto.
- No dispone de tool calling, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Saltar la introducción en Stash: el plugin muestrea la escena, escanea el tramo donde el score de acto cambia y bisecta hasta el primer fotograma por encima del umbral, comprobándolo con otro diez segundos después. Es el caso de uso principal y el que da sentido al modelo.
- Clasificación de contenido en catálogos de medios autoalojados: puntuando cada fotograma se pueden filtrar, ordenar o etiquetar automáticamente escenas de una biblioteca grande sin exponer contenido a servicios externos, toda vez que la inferencia es local en ONNX.
- Control de acceso y moderación previa a reproducción: el umbral de acto permite decidir si una escena debe mostrar aviso o pedir confirmación antes de reproducirse, especialmente en escenarios compartidos.
- Etiquetado de escena para búsqueda y organización: el cabezal de escena puntúa 68 etiquetas de lugar, ropa y punto de vista a partir de 16 fotogramas, lo que da metadatos directamente utilizables para índices de búsqueda.
- Detección de prendas y cambios de vestuario en la línea de tiempo: la capa de prenda marca por fotograma cuándo aparece un objeto o punto de vista concreto, útil para construir capítulos o resaltados.
- Investigación sobre clasificación de contenido sensible: la ficha y el repositorio ofrecen una referencia replicable de ajuste fino parcial de CLIP/PE-Core y de cuantización int8 selectiva con correlación medida frente al modelo en float32 (0,86 sin protección de capas, 0,994 protegiendo el MLP 6 y la salida).

## Benchmarks y rendimiento

El autor publica el acierto de la búsqueda del plugin (umbral 0,8, comprobación con un fotograma a diez segundos), medido sobre 210 vídeos reservados con inicios verificados a mano, como porcentaje de vídeos cuyo inicio hallado cae a menos de 60 segundos del inicio elegido a mano:

| Etapa | b32 v1 | b16 v1 | b16 v2 |
|---|---|---|---|
| oral, manos o sexo (por defecto) | 77 % | 77 % | 78 % |
| besos o posterior | 76 % | 76 % | 76 % |
| posiciones sexuales | 38 % | 42 % | 65 % |

Los números de v1 se recalcularon tras revisar manualmente las respuestas. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros de backbone pesan 113 MB (B/32), 148 MB (B/16) y 412 MB (L/14), de modo que la huella de inferencia cabe con holgura en cualquier GPU con unos pocos GB de VRAM, incluso con el cabezal de escena que procesa 16 fotogramas por lote.
- GPU recomendadas: no se especifican en la información disponible; por tamaño y formato ONNX int8, un modelo B/32 o B/16 puede ejecutarse en CPU con razonable latencia y en GPU consumer de gama media o entrada sin problema. El L/14 es el más exigente y el más lento.
- Cabe en GPU consumer: sí, las tres variantes por tamaño de fichero.
- Opciones de despliegue: los pesos son ONNX, por lo que se ejecutan vía ONNX Runtime (CPU o GPU); el plugin de Stash es el cliente de referencia. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica, es un modelo de visión y clasificación).
- Latencia y throughput estimados: no hay cifras absolutas, solo relativas: el b16 es aproximadamente cuatro veces más lento que el b32, y el L/14 es el más lento. El autor recomienda lotes de un fotograma para evitar dependencia del tamaño de lote en la cuantización dinámica.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auto Seek (mrx-31415) | Clasificación de actos y escenas sobre CLIP/PE-Core | 1 fotograma 224×224; escena de 16 fotogramas | 78 % de inicio correcto (±60 s) en escena, 210 vídeos | MIT | Hugging Face, ONNX |
| CLIP ViT-B/32 LAION-2B (base) | Embedding imagen-texto genérico | 1 imagen, 224×224 | No aplica; es modelo base | No disponible en la ficha | Hugging Face |
| SigLIP2 so400m (base) | Embedding imagen-texto genérico | 1 imagen, 224×224 | No aplica; es modelo base | No disponible en la ficha | Hugging Face |
| PE-Core B16/L14 (base) | Embedding imagen-texto | 1 imagen, 224×224 o 336×336 | No aplica; es modelo base | No disponible en la ficha | Hugging Face |

No se identifican en la información disponible modelos comparables específicos para la tarea de detección del inicio de contenido en vídeo. Los modelos base listados son componentes del propio Auto Seek, no alternativas.

## Limitaciones y advertencias

- Contenido explícito: el modelo está etiquetado `not-for-all-audiences` y clasifica actos sexuales explícitos; no es apto para uso sin filtrado o control parental.
- El campo `started` no está entrenado y debe ignorarse.
- Puntos débiles declarados: las finalizaciones (sobre el cuerpo, en la boca) suelen detectarse demasiado pronto y la categoría de creampie casi nunca se encuentra; la detección de posiciones sexuales tiene el acierto más bajo (38-65 %).
- El acierto se mide con la ventana permisiva de ±60 segundos; no debe interpretarse como precisión al fotograma.
- La cuantización dinámica introduce dependencia del tamaño de lote: lotes mayores de uno pueden alterar los scores. Además, el int8 del MLP del bloque 6 degrada la correlación con el modelo float a 0,86 si no se protege.
- Sesgos: el entrenamiento procede de bibliotecas privadas y de etiquetas minadas con un modelo profesor y anotación manual; el autor menciona equilibrio de estudios y retención de estudios completos para test, pero no hay análisis de sesgos demográficos ni geográficos publicado.
- Sin soporte de idioma: no es un modelo de texto.
- La licencia MIT se aplica al repositorio de pesos, pero el autor no declara nada sobre el contenido con el que se entrenó; el repositorio no incluye imágenes, vídeos ni información del material de entrenamiento.
- Repositorio con 0 descargas y 0 likes; actualizado el 2026-12-22. No hay demostraciones públicas más allá del plugin.

## Enlaces

- Hugging Face: https://huggingface.co/mrx-31415/auto-seek
- Plugin de Stash (auto-seek): https://github.com/mrx-31415/stash-auto-seek
- Stash: https://stashapp.cc
- CLIP ViT-B/32 LAION-2B: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
- Modelos base adicionales citados en la model card: laion/CLIP-ViT-B-16-laion2B-s34B-b88K, google/siglip2-so400m-patch14-224, facebook/PE-Core-B16-224 y facebook/PE-Core-L14-336 (no se proporcionan URLs específicas).
