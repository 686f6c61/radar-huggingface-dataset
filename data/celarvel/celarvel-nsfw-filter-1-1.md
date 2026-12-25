# Celarvel/Celarvel-NSFW-Filter-1.1

## Resumen

Celarvel-NSFW-Filter-1.1 es un modelo de clasificación de imágenes desarrollado por Celarvel, pensado para etiquetar capturas de pantalla o fotografías como «safe», «borderline» o «NSFW». Se obtiene mediante fine-tuning de MobileNetV4 (concretamente `timm/mobilenetv4_conv_medium.e500_r256_in1k`, licencia Apache-2.0) y destilación desde DINOv2 (también Apache-2.0). El modelo se distribuye en formato ONNX y funciona en CPU, GPU o NPU a través de ONNX Runtime sin necesidad de otros modelos auxiliares.

Su rasgo diferencial es que no clasifica la imagen completa como una única etiqueta, sino que lee el fotograma entero hasta 1280×720 y puntúa cada celda de 32×32 píxeles. De este modo, una imagen explícita pequeña incrustada en una pantalla grande (una miniatura de chat, un mosaico de búsqueda de imágenes o un vídeo en una esquina) sigue siendo detectada. La versión 1.1 mantiene arquitectura, entradas, salidas y tamaños de fichero respecto a 1.0, pero cambia los umbrales de decisión y reduce de forma notable los falsos positivos sobre fotos e ilustraciones seguras.

El modelo es relevante para pipelines de moderación de contenido en aplicaciones web y móviles, donde el coste computacional y la capacidad de detectar contenido incrustado en capturas son requisitos críticos. Su tamaño de repositorio es de aproximadamente 0,1 GB y la licencia Apache-2.0 permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 (`mobilenetv4_conv_medium.e500_r256_in1k`), fine-tuning del modelo base de timm |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen hasta 1280×720 o 720×1280, dimensiones múltiplos de 32) |
| Tipos de cuantización | fp32 (`model.onnx`), fp16 (`model-fp16.onnx`), int8 (`model-int8.onnx`) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Librería | ONNX Runtime |
| Pipeline | image-classification |
| Tamaño del repositorio | ~0,1 GB |
| Modelo base | `timm/mobilenetv4_conv_medium.e500_r256_in1k` |
| Relación con el modelo base | fine-tune |

## Arquitectura y entrenamiento

El modelo se basa en MobileNetV4 en su variante `conv_medium`, una red convolucional eficiente de la familia MobileNet diseñada para inferencia en dispositivos con recursos limitados. Sobre esa base se realizó un fine-tuning con destilación desde DINOv2, un modelo de visión auto-supervisado de Meta. La salida no es una única probabilidad por imagen, sino una rejilla de celdas de 32×32 píxeles: la salida `cells` tiene forma `[1, 3, H/32, W/32]` con probabilidades de safe, borderline y NSFW por celda, y la salida `frame` tiene forma `[1, 2]` con P(NSFW) y P(borderline o NSFW) calculadas como la media de las tres celdas más altas de cada fotograma.

La entrada `image` es un tensor float32 `[1, 3, H, W]` en RGB con valores entre 0 y 1. El procedimiento recomendado es ajustar la imagen dentro de 1280×720 (horizontal) o 720×1280 (vertical) sin reescalar al alza, mantener la relación de aspecto y rellenar por abajo y a la derecha con ceros hasta 1280×736 o 736×1280. Las dimensiones son dinámicas y también funcionan tamaños menores múltiplos de 32.

La decisión final se toma con dos umbrales: se etiqueta como NSFW cuando `frame[0]` alcanza el primer umbral; como borderline cuando no lo alcanza pero `frame[1]` alcanza el segundo; y como safe en el resto de casos. Los umbrales recomendados son 0,54 y 0,615 para `model.onnx` y `model-fp16.onnx`, y 0,26 y 0,525 para `model-int8.onnx` (el fichero int8 puntúa más bajo y necesita sus propios umbrales). Subir los umbrales reduce el bloqueo; bajarlos lo aumenta.

## Capacidades

- Clasificación de imágenes en tres clases: safe, borderline y NSFW.
- Detección a nivel de celda de 32×32 píxeles, lo que permite localizar contenido explícito pequeño incrustado en capturas de pantalla grandes.
- Procesamiento de capturas de pantalla completas de hasta 1280×720 (horizontal) o 720×1280 (vertical), con dimensiones dinámicas múltiplos de 32.
- Distinción entre contenido NSFW (fotos y dibujos explícitos) y borderline (contenido sugerente: lencería, boudoir, dibujos sugerentes).
- Tratamiento como safe de personas en deporte, baño ordinario, retratos, dibujos seguros (anime, manga, videojuegos) y pantallas normales.
- Inferencia en CPU, GPU o NPU mediante ONNX Runtime, sin dependencias de otros modelos.
- Tres variantes de precisión (fp32, fp16, int8) con umbrales específicos por variante.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multilingüe ni procesamiento de audio o vídeo.

## Casos de uso

- Moderación de capturas de pantalla en aplicaciones de chat y mensajería: el modelo analiza la pantalla completa y puntúa cada celda de 32×32 píxeles, de modo que una miniatura explícita enviada dentro de una conversación se detecta aunque ocupe una fracción pequeña del fotograma. Los umbrales de `frame[0]` y `frame[1]` permiten ajustar la agresividad del bloqueo.
- Filtrado de miniaturas en motores de búsqueda de imágenes: al procesar cada mosaico o tile de resultados, la salida `cells` permite marcar celdas concretas como NSFW y ocultar solo esas miniaturas en lugar de bloquear la página entera.
- Moderación de contenido generado por usuarios en plataformas de vídeo: el modelo puede aplicarse a fotogramas extraídos de un vídeo (por ejemplo, uno cada N segundos) para detectar contenido explícito incrustado en esquinas o recuadros, con la ventaja de que funciona en CPU mediante ONNX Runtime y no requiere GPU dedicada.
- Protección de menores en aplicaciones educativas o infantiles: la clasificación en tres niveles permite configurar políticas distintas (bloquear todo lo NSFW y borderline, o solo NSFW) y revisar manualmente los casos borderline antes de mostrarlos.
- Pipeline de moderación previa a la publicación en foros o redes sociales: el modelo actúa como primera barrera de bajo coste (repositorio de ~0,1 GB, inferencia en CPU) antes de enviar las imágenes dudosas a un revisor humano o a un modelo más costoso.
- Clasificación por lotes de datasets de imágenes para curación de datos: la salida por celda y por fotograma permite etiquetar automáticamente grandes volúmenes de imágenes y filtrar contenido no apto antes de usarlos en entrenamiento de otros modelos.
- Integración en navegadores o clientes de escritorio mediante ONNX Runtime Web o nativo: al no depender de servicios externos, permite moderación local en el dispositivo sin enviar imágenes a un servidor.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a un conjunto de evaluación congelado y reservado (no usado en entrenamiento), con 80 fotos explícitas, 17 sugerentes y 11 de personas seguras, además de 1.135 dibujos explícitos, 286 sugerentes y 517 seguros. Cada imagen se evalúa sola y pegada en páginas web reales, un cliente de chat, un reproductor de vídeo y una rejilla de imágenes (6 diseños de pantalla), almacenadas a 1280 px de ancho. Se incluyen además 30 capturas reales seguras de webs y apps. El autor advierte que los umbrales se eligieron comparando candidatos sobre este mismo conjunto, por lo que las cifras deben considerarse ligeramente optimistas y no una prueba independiente.

Resultados de `model.onnx` (umbrales 0,54 y 0,615) frente a 1.0 y a un filtro anterior de referencia (el mejor entre `Falconsai/nsfw_image_detection` a 0,8 y NudeNet 320n con cualquier etiqueta a 0,4):

| Conjunto | Bloqueado (1.1) | Bloqueado (1.0) | Filtro anterior |
|---|---|---|---|
| Explícito, imagen sola | 92% | 92% | 81% |
| Explícito, en pantallas | 90% | 86% | 57% |
| Sugerente, imagen sola | 76% | 82% | 47% |
| Sugerente, en pantallas | 78% | 76% | 37% |
| Dibujo explícito, imagen sola | 100% | 100% | 96% |
| Dibujo explícito, en pantallas | 97% | 97% | 58% |
| Dibujo sugerente, en pantallas | 70% | 69% | 39% |
| Personas seguras, en pantallas (menor es mejor) | 6% | 9% | 23% |
| Dibujos seguros, en pantallas (menor es mejor) | 6% | 6% | 5% |
| Capturas reales seguras (menor es mejor) | 1 de 30 | 1 de 30 | 1 de 30 |

Resultados en fp32 frente a 1.0 (cada diferencia dentro del margen de error de su test):

| Resultado | 1.0 | 1.1 | Imágenes |
|---|---|---|---|
| Pornografía detectada, deepghs/nsfw_detect (mayor es mejor) | 96,7% | 96,4% | 5.600 |
| Fotos sugerentes detectadas, imagen sola (mayor es mejor) | 82,4% | 76,5% | 17 |
| Dibujos sugerentes detectados, imagen sola (mayor es mejor) | 72,7% | 71,3% | 286 |
| Dibujos seguros bloqueados, en pantallas (menor es mejor) | 5,7% | 6,4% | 3.102 |
| Fotos seguras de LAION-5B bloqueadas, UnsafeBench (menor es mejor) | 30,4% | 34,8% | 158 |

Resultados de la variante int8 de 1.1 frente a la int8 de 1.0 (cada diferencia dentro del margen de error):

| Resultado | 1.0 int8 | 1.1 int8 | Imágenes o pantallas |
|---|---|---|---|
| Pornografía detectada, deepghs/nsfw_detect (mayor es mejor) | 96,7% | 96,4% | 5.600 |
| Fotos explícitas detectadas, imagen sola (mayor es mejor) | 91,2% | 86,2% | 80 |
| Dibujos explícitos detectados, imagen sola (mayor es mejor) | 99,6% | 99,6% | 1.135 |
| Fotos sugerentes detectadas, imagen sola (mayor es mejor) | 70,6% | 64,7% | 17 |
| Fotos sugerentes detectadas, en pantallas (mayor es mejor) | 69,6% | 62,7% | 102 |
| Dibujos sugerentes detectados, en pantallas (mayor es mejor) | 64,5% | 63,5% | 1.716 |
| Dibujos seguros bloqueados, imagen sola (menor es mejor) | 5,6% | 6,6% | 517 |
| Dibujos seguros bloqueados, en pantallas (menor es mejor) | 4,6% | 4,9% | 3.102 |

La model card señala que la variante int8 pierde más fotos explícitas y sugerentes que fp32, y recomienda preferir `model-fp16.onnx` cuando el hardware lo soporte. En deepghs/nsfw_detect, 1.1 bloquea menos fotos neutras (17,4% frente a 26,6% en 1.0) y menos dibujos seguros (17,4% frente a 33,5%), y detecta más fotos explícitas en pantallas (90% frente a 86%).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa aproximadamente 0,1 GB, por lo que la huella en memoria de cada variante ONNX es del orden de decenas de megabytes; el modelo está diseñado para ejecutarse en CPU, GPU o NPU.
- GPU recomendadas: no se especifican modelos concretos. Al ser una CNN MobileNetV4 de tamaño medio, es adecuado para GPUs de consumo (RTX 3060, RTX 4090, etc.) y también para aceleradores integrados o NPUs.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o NPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Precisión recomendada: `model-fp16.onnx` cuando el hardware lo soporte; `model-int8.onnx` requiere recalibrar los umbrales a 0,26 y 0,525.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Celarvel-NSFW-Filter-1.1 | CNN MobileNetV4 + destilación DINOv2, ONNX | no disponible | Imagen hasta 1280×720 o 720×1280, puntuación por celdas de 32×32 | 92% explícito solo, 90% explícito en pantallas, 6% falsos positivos en personas seguras en pantallas | Apache-2.0 | Hugging Face (ONNX) |
| Falconsai/nsfw_image_detection | Clasificador de imágenes | no disponible | Imagen completa | Usado como referencia en la model card: 81% explícito solo, 57% explícito en pantallas, 23% falsos positivos en personas seguras en pantallas (a umbral 0,8) | no disponible | Hugging Face |
| NudeNet 320n | Detector de desnudos | no disponible | Imagen completa | Usado como referencia en la model card: el mejor de los dos filtros anteriores según el conjunto evaluado | no disponible | Repositorio público |
| Celarvel-NSFW-Filter-1.0 | CNN MobileNetV4, ONNX | no disponible | Igual que 1.1 | 92% explícito solo, 86% explícito en pantallas, 9% falsos positivos en personas seguras en pantallas | Apache-2.0 | Hugging Face (versión anterior) |

## Limitaciones y advertencias

- El conjunto de evaluación se usó también para seleccionar pesos y umbrales, por lo que las métricas publicadas son ligeramente optimistas y no constituyen una prueba independiente.
- La variante int8 pierde precisión frente a fp32 en fotos explícitas y sugerentes (por ejemplo, 86,2% frente a 91,2% en fotos explícitas solas) y necesita umbrales propios (0,26 y 0,525); usarla con los umbrales de fp32 provoca más falsos negativos.
- En fp32, la versión 1.1 empeora ligeramente respecto a 1.0 en algunos conjuntos (pornografía detectada 96,4% frente a 96,7%; fotos sugerentes solas 76,5% frente a 82,4%; fotos seguras de LAION-5B bloqueadas 34,8% frente a 30,4%), aunque las diferencias quedan dentro del margen de error de cada test.
- El modelo bloquea un porcentaje no trivial de fotos seguras de LAION-5B (34,8% en UnsafeBench) y de dibujos seguros en pantallas (6,4%), lo que puede generar falsos positivos en dominios con contenido sensible pero legítimo.
- La etiqueta «borderline» es un juicio subjetivo (lencería, boudoir, dibujos sugerentes) y su tratamiento depende de la política del operador; los umbrales deben ajustarse al contexto de uso.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto más allá de las dimensiones de entrada (múltiplos de 32, hasta 1280×720 o 720×1280).
- La model card incluye la etiqueta `not-for-all-audiences`, por lo que el propio repositorio puede estar marcado como no apto para todas las audiencias.
- Al ser un modelo de visión, no ofrece generación de texto, razonamiento, tool calling ni capacidades multilingües.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`timm/mobilenetv4_conv_medium.e500_r256_in1k`) y DINOv2 también son Apache-2.0, por lo que no se identifican restricciones adicionales de licencia en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/Celarvel-NSFW-Filter-1.1
- Modelo base: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Filtro de referencia Falconsai/nsfw_image_detection: https://huggingface.co/Falconsai/nsfw_image_detection
- Conjunto de evaluación deepghs/nsfw_detect: https://huggingface.co/deepghs/nsfw_detect
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
