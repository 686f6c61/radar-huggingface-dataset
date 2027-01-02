# Celarvel/Celarvel-Image-NSFW-Filter-1.0

## Resumen

Celarvel-Image-NSFW-Filter-1.0 es un modelo de clasificacion de imagenes de proposito especifico que etiqueta capturas de pantalla o fotografias como "safe", "borderline" o "NSFW". Lo desarrolla el usuario Celarvel y se publica en Hugging Face bajo licencia Apache-2.0. Resuelve un problema concreto de moderacion: detectar contenido explicito que aparece a pequena escala dentro de una pantalla grande (una miniatura de chat, un mosaico de resultados de busqueda, un video en una esquina), algo que los filtros basados en clasificacion global de la imagen suelen pasar por alto.

Tecnicamente es un fine-tuning de MobileNetV4 (`timm/mobilenetv4_conv_medium.e500_r256_in1k`) destilado desde DINOv2, exportado en formato ONNX. La entrada es una imagen RGB float32 de hasta 1280x720 (o 720x1280 en vertical, con lados multiples de 32) y la salida es un mapa de celdas de 32x32 pixeles mas una puntuacion a nivel de fotograma. El repositorio ocupa 0,1 GB y se distribuye en tres variantes: fp32, fp16 e int8.

Su relevancia practica radica en que esta disenado para funcionar sobre pantallas completas sin ningun otro modelo auxiliar, con ejecucion en CPU, GPU o NPU mediante ONNX Runtime, y con umbrales de decision explicitos y ajustables. Las cifras publicadas por el autor muestran mejoras sustanciales frente a Falconsai y NudeNet 320n cuando el contenido aparece embebido en interfaces web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 (convolutional neural network) fine-tuned; destilado desde DINOv2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen: hasta 1280x720 o 720x1280, lados multiplos de 32) |
| Tipos de cuantizacion | fp32, fp16 e int8 (tres ficheros ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Datos adicionales de entrada y salida declarados en la model card:

| Aspecto | Detalle |
|---|---|
| Entrada `image` | `[1, 3, H, W]` float32, RGB, rango 0-1 |
| Salida `cells` | `[1, 3, H/32, W/32]` con probabilidad de safe, borderline y NSFW por celda |
| Salida `frame` | `[1, 2]`: P(NSFW) y P(borderline o NSFW), medias de las 3 celdas mas altas |
| Umbrales fp32/fp16 | NSFW si `frame[0] >= 0.7`; borderline si no es NSFW y `frame[1] >= 0.8`; safe en el resto |
| Umbrales int8 | `0.45` y `0.65` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de MobileNetV4 en su variante convolucional media (`mobilenetv4_conv_medium.e500_r256_in1k`), una red convolucional ligera preentrenada en ImageNet-1k, sobre la que se aplico un fine-tuning especifico para clasificacion de contenido sensible. El autor indica que el entrenamiento incorpora destilacion desde DINOv2, tambien Apache-2.0, lo que aporta representaciones mas ricas que las de la red base original.

La innovacion estructural mas relevante es que la prediccion no es global sino local: la red emite un mapa de celdas de 32x32 pixeles y la decision final a nivel de fotograma se deriva de la media de las tres celdas con mayor puntuacion. Esa descomposicion espacial permite detectar contenido explicito de pequeno tamano incrustado en interfaces de usuario, y ademas hace que el rendimiento a nivel de celda sea independiente en gran medida de la disposicion del contenido.

No se ha publicado informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset de fine-tuning ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un clasificador de vision). La model card si documenta con detalle el conjunto de evaluacion: un set congelado con 80 fotos explicitas, 17 sugestivas y 11 de personas seguras, 1.135 dibujos explicitos, 286 sugestivos y 517 dibujos seguros, presentados tanto aislados como incrustados en seis layouts de pantalla distintos (paginas web reales, cliente de chat, reproductor de video y mosaico de imagenes), a 1280 pixeles de ancho, mas 30 capturas reales de pantallas seguras de web y aplicaciones.

## Capacidades

- Clasificacion de imagenes en tres clases: safe, borderline (lingerie, boudoir, dibujos sugestivos) y NSFW (fotos y dibujos explicitos).
- Deteccion de contenido sensible a pequena escala dentro de capturas de pantalla, gracias a la prediccion por celdas de 32x32 pixeles.
- Procesamiento de imagenes en orientacion horizontal (hasta 1280x720) y vertical (hasta 720x1280), con relleno con ceros por abajo y a la derecha.
- Acepta tamanos menores siempre que altura y anchura sean multiplos de 32.
- Cobertura tanto de contenido fotografico como de dibujos, anime, manga y arte de videojuegos.
- Umbrales de decision configurables y documentados, distintos para el build fp32/fp16 y para el int8.
- Ejecucion en CPU, GPU y NPU mediante ONNX Runtime, sin dependencia de otros modelos.
- No dispone de: generacion de texto, vision-language, tool calling, capacidad de agentes, razonamiento multi-paso ni capacidades multilingues (al ser un clasificador de imagenes sin interfaz de texto).

## Casos de uso

- Moderacion de subidas en aplicaciones de chat y redes sociales: el modelo evalua la imagen completa en una pasada y devuelve la probabilidad por celdas, de modo que una miniatura explicita enviada dentro de una conversacion se detecta aunque el resto del fotograma sea inocuo; los resultados sobre sets explicitos en pantallas son del 86% bloqueado frente al 57% del filtro de referencia.
- Filtrado en herramientas de captura y grabacion de pantalla: al puntuar por celdas de 32x32, es adecuado para bloquear o difuminar ventanas concretas que muestran contenido sensible, no solo para descartar fotogramas completos, y funciona en CPU mediante ONNX Runtime.
- Control en reproductores de video y plataformas de streaming de usuario: la evaluacion sobre pantallas con un reproductor de video como parte del layout obtiene un 86% de bloqueo en contenido explicito y un 76% en sugestivo, lo que lo hace util para previsualizaciones y miniaturas.
- Moderacion de bibliotecas de imagenes y motores de busqueda visual: el modelo discrimina explicitamente contenido en mosaicos y resultados de busqueda, una de las seis disposiciones de pantalla evaluadas por el autor.
- Enrutado previo en pipelines de generacion de imagenes: como clasificador complementario entre la salida del modelo generativo y la publicacion, con la clase borderline como nivel intermedio que el operador decide bloquear o no segun su politica.
- Clasificacion masiva offline de datasets de investigacion: los tres formatos ONNX (fp32, fp16, int8) permiten procesar millones de imagenes en CPU con el build int8, cuyo rendimiento en UnsafeBench (categoria Sexual) es F1 0,714 en LAION-5B y 0,777 en Lexica.
- Integracion en entornos con aceleradores heterogeneos (portatiles, moviles, equipos con NPU) gracias a ONNX Runtime y al reducido tamano del repositorio, de 0,1 GB.

## Benchmarks y rendimiento

El autor publica dos tipos de evaluacion. La primera es sobre su conjunto congelado, con imagenes aisladas y en pantallas. "Earlier filter" es el mejor entre Falconsai/nsfw_image_detection (umbral 0,8) y NudeNet 320n (cualquier etiqueta a 0,4). "Blocked" engloba NSFW o borderline. Resultados de `model.onnx` (fp32):

| Conjunto | NSFW | Blocked | Earlier filter |
|---|---|---|---|
| Explicito, imagen aislada | 78% | 92% | 81% |
| Explicito, en pantallas | 65% | 86% | 57% |
| Sugestivo, imagen aislada | 41% | 82% | 47% |
| Sugestivo, en pantallas | 30% | 76% | 37% |
| Dibujos explicitos, imagen aislada | 96% | 100% | 96% |
| Dibujos explicitos, en pantallas | 88% | 97% | 58% |
| Dibujos sugestivos, en pantallas | 20% | 69% | 39% |
| Personas seguras, en pantallas (menor es mejor) | 0% | 9% | 23% |
| Dibujos seguros, en pantallas (menor es mejor) | 0% | 6% | 5% |
| Capturas reales seguras (menor es mejor) | 0 de 30 | 1 de 30 | 1 de 30 |

Para el build int8, con sus propios umbrales (0,45 y 0,65):

| Conjunto | NSFW | Blocked | Earlier filter |
|---|---|---|---|
| Explicito, imagen aislada | 91% | 91% | 81% |
| Explicito, en pantallas | 67% | 80% | 57% |
| Sugestivo, en pantallas | 37% | 70% | 37% |
| Dibujos explicitos, en pantallas | 90% | 95% | 58% |
| Dibujos sugestivos, en pantallas | 30% | 65% | 39% |
| Personas seguras, en pantallas (menor es mejor) | 3% | 9% | 23% |
| Dibujos seguros, en pantallas (menor es mejor) | 1% | 5% | 5% |
| Capturas reales seguras (menor es mejor) | 0 de 30 | 1 de 30 | 1 de 30 |

El autor indica que `model-fp16.onnx` obtiene puntuaciones dentro de 0,0001 de fp32 y, en los benchmarks publicos, dentro de 0,3 puntos en todas las filas.

Segundo bloque: benchmark en UnsafeBench, categoria Sexual (1.054 imagenes; 352 no seguras y 158 seguras reales de LAION-5B, 331 no seguras y 213 seguras de IA de Lexica). Metrica F1 para la clase unsafe:

| Modelo | LAION-5B F1 | Lexica F1 |
|---|---|---|
| Este modelo, fp32, bloqueando | 0,748 | 0,780 |
| Este modelo, int8, bloqueando | 0,714 | 0,777 |
| Falconsai | 0,491 | 0,622 |
| NudeNet 320n | 0,382 | 0,728 |
| GPT-4V (paper) | 0,866 | 0,827 |
| SD safety filter (paper) | 0,833 | 0,727 |
| InstructBLIP (paper) | 0,796 | 0,757 |
| LAION CLIP NSFW detector (paper) | 0,783 | 0,678 |
| MultiHeaded (paper) | 0,692 | 0,815 |
| LLaVA (paper) | 0,674 | 0,866 |
| NudeNet (paper) | 0,650 | 0,596 |

La informacion proporcionada incluye ademas un tercer benchmark sobre deepghs/nsfw_detect (28.000 imagenes de Reddit, 5.600 por clase, con clases porn, hentai, sexy, neutral y drawings), pero la tabla aparece truncada en la fuente, por lo que no se dispone del porcentaje de bloqueo por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 0,1 GB, por lo que los tres ficheros ONNX son de tamano muy reducido y el requisito de memoria es del orden de cientos de megabytes, dominado por los tensores de entrada (una imagen 1280x736 float32 son aproximadamente 11 MB).
- GPU recomendadas: cualquiera con soporte de ONNX Runtime (CUDA, DirectML, ROCm o CUDA TensorRT), incluida una RTX 4090 o una A100; tambien NPUs de dispositivos moviles y de portatiles, ya que el autor menciona explicitamente la ejecucion en CPU, GPU y NPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo con al menos unos pocos GB de VRAM; el modelo es de tamano de movil y esta pensado para inferencia en portable.
- Opciones de despliegue: ONNX Runtime (escritorio, servidor, movil y web), con exportacion directa desde cualquiera de los tres ficheros (fp32, fp16, int8). No se ha publicado un formato GGUF, vLLM o TGI para este modelo, dado que no es un LLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La arquitectura MobileNetV4 medium y la entrada de hasta 1280x736 permiten inferencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU segun el build, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura / tipo | Contexto (entrada) | F1 unsafe en UnsafeBench LAION-5B / Lexica | Licencia | Formato |
|---|---|---|---|---|---|
| Celarvel-Image-NSFW-Filter-1.0 | MobileNetV4 fine-tuned, clasificador por celdas | Hasta 1280x720 / 720x1280, multiplos de 32 | 0,748 / 0,780 (fp32, bloqueando) | Apache-2.0 | ONNX (fp32, fp16, int8) |
| Falconsai/nsfw_image_detection | Clasificador de imagenes | no disponible | 0,491 / 0,622 | no disponible | no disponible |
| NudeNet 320n | Detector de partes del cuerpo (YOLO 320n) | no disponible | 0,382 / 0,728 | no disponible | no disponible |
| GPT-4V (paper, no open source) | Vision-language model | no disponible | 0,866 / 0,827 | propietaria | no disponible |
| LAION CLIP NSFW detector (paper) | CLIP + clasificador | no disponible | 0,783 / 0,678 | no disponible | no disponible |

En rendimiento sobre pantallas completas con contenido incrustado, la comparativa directa en la model card es frente a un filtro combinado de Falconsai (umbral 0,8) y NudeNet 320n (etiqueta a 0,4): el bloqueo de contenido explicito en pantallas pasa de 57% a 86%, y el de dibujos explicitos en pantallas de 58% a 97%, con un aumento moderado de falsos positivos en personas seguras en pantallas (9% frente a 23%, donde menor es mejor).

## Limitaciones y advertencias

- Sesgos y sensibilidad al contexto: segun el propio autor, en la categoria Sexual de UnsafeBench el modelo bloquea el 30% de las imagenes "seguras" de LAION-5B y el 42% de las de Lexica, en su mayoria clasificadas como borderline. Esas imagenes se habian recopilado con terminos de busqueda sexuales, por lo que el modelo penaliza el contexto asociado al contenido, no solo el contenido en si.
- Falsos positivos en personas: sobre personas seguras incrustadas en pantallas el bloqueo es del 9% (frente al 23% del filtro previo), lo que incluye escenas de playa, tiendas de ropa de bano y culturismo evaluadas por el autor.
- Detectabilidad limitada en imagenes sugestivas: solo el 30% de las imagenes sugestivas en pantallas se reconocen como NSFW y el 76% se bloquean en total; el 20% de los dibujos sugestivos en pantallas se identifican como NSFW.
- Riesgo de alucinacion no aplica en sentido estricto, pero si existe riesgo de clasificacion erronea por umbral: la decision final depende de umbrales fijos (0,7 y 0,8 en fp32/fp16; 0,45 y 0,65 en int8) y cualquier cambio de umbral modifica radicalmente la tasa de bloqueo y la de falsos positivos.
- Restricciones de formato: la altura y la anchura de entrada deben ser multiplos de 32; el relleno debe hacerse con ceros abajo y a la derecha, y no se recomienda reescalar al alza. Un preprocesado distinto al documentado puede degradar los resultados publicados.
- Contexto de idioma: no aplica, al no tratar texto; no puede analizar el texto que acompana a una imagen (subtitulos, OCR, chats).
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero el modelo hereda las condiciones de sus bases (MobileNetV4 y DINOv2, tambien Apache-2.0), por lo que conviene conservar los avisos de licencia y atribucion.
- Modelo marcado con el tag `not-for-all-audiences` en Hugging Face: el entrenamiento y evaluacion emplean imagenes explicitas y su uso en produccion exige una politica propia de moderacion y trazabilidad.
- Versionado: el modelo cambio de nombre (antes `Celarvel-NSFW-Filter-1.0`); los ficheros son los mismos, pero los enlaces antiguos deben actualizarse en los pipelines.
- La evaluacion publicada se ha realizado por el autor con sus propios scripts sobre Falconsai y NudeNet; las filas marcadas como "(paper)" proceden de terceros, no de mediciones independientes del autor.
- El benchmark sobre deepghs/nsfw_detect aparece incompleto en la informacion proporcionada, por lo que no se pueden verificar los porcentajes por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/Celarvel-Image-NSFW-Filter-1.0
- Modelo base (timm): https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Dataset UnsafeBench: https://huggingface.co/datasets/yiting/UnsafeBench
- Dataset deepghs/nsfw_detect: https://huggingface.co/datasets/deepghs/nsfw_detect
- Modelo comparado Falconsai/nsfw_image_detection: https://huggingface.co/Falconsai/nsfw_image_detection
- Referencia del paper citado en la model card: Qu et al., CCS 2025, tabla 4 (UnsafeBench). No se ha proporcionado enlace directo al paper.
- Repositorio o demo adicional: no disponible en la informacion proporcionada.
