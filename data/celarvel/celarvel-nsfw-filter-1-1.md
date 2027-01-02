# Celarvel/Celarvel-NSFW-Filter-1.1

## Resumen

Celarvel-NSFW-Filter-1.1 (anteriormente `Celarvel-NSFW-Filter-1.1`, solo cambio de nombre; los archivos son identicos) es un clasificador de imagenes pequeno que etiqueta capturas de pantalla o fotos como **safe**, **borderline** o **NSFW**. Lo desarrolla el usuario Celarvel y se distribuye en formato ONNX bajo licencia Apache-2.0.

El modelo parte de MobileNetV4 (`timm/mobilenetv4_conv_medium.e500_r256_in1k`) y se ha afinado con destilacion desde DINOv2. Su rasgo diferencial es que procesa el fotograma completo hasta 1280x720 y puntua cada celda de 32x32 pixeles, de modo que una imagen explicita pequena incrustada en una pantalla grande (miniatura de chat, mosaico de busqueda de imagenes, video en una esquina) sigue siendo detectada.

Es relevante para pipelines de moderacion de contenido en produccion porque funciona en CPU, GPU o NPU mediante ONNX Runtime sin dependencias de otros modelos, con un repo de 0,1 GB y umbrales ajustables segun el coste de cada tipo de error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 (`mobilenetv4_conv_medium.e500_r256_in1k`), con destilacion desde DINOv2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen hasta 1280x736 o 736x1280, dimensiones dinamicas multiplos de 32) |
| Tipos de cuantizacion | fp32, fp16 e int8 (archivos ONNX separados: `model.onnx`, `model-fp16.onnx`, `model-int8.onnx`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`image` de entrada float32 [1,3,H,W]; salidas `cells` [1,3,H/32,W/32] y `frame` [1,2]) |

## Arquitectura y entrenamiento

El modelo es una red convolucional MobileNetV4 de variante medium, afinada desde el checkpoint de `timm` entrenado en ImageNet-1k, con destilacion de conocimiento desde DINOv2 (ambos Apache-2.0). Recibe una imagen RGB normalizada en rango 0-1, ajustada con redimensionado bilineal sin escalado al alza dentro de 1280x720 (apaisada) o 720x1280 (vertical), manteniendo la relacion de aspecto y rellenando con ceros abajo y a la derecha hasta 1280x736 o 736x1280.

La salida se descompone en dos partes: `cells`, probabilidades de safe/borderline/NSFW para cada celda de 32x32 pixeles, y `frame`, dos valores (P(NSFW) y P(borderline o NSFW)) calculados como la media de las tres celdas mas altas. La decision se toma aplicando dos umbrales: NSFW si `frame[0]` supera el primero; borderline si no y `frame[1]` supera el segundo; safe en caso contrario. Respecto a la version 1.0 no cambian arquitectura, entradas, salidas ni tamanos de archivo, solo los umbrales, por lo que hay que actualizarlos al sustituir los archivos. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Clasificacion de imagenes en tres clases: safe, borderline y NSFW.
- Deteccion de contenido explicito en pantallas completas: puntua por celdas de 32x32 para capturar imagenes pequenas incrustadas en capturas de chat, mosaicos de busqueda o reproductores de video.
- Distincion entre contenido explicito (fotos y dibujos explicitos) y borderline (lenceria, boudoir, dibujos sugerentes), con umbrales independientes.
- Tratamiento de safe como todo lo demas, incluidos deportistas, banadores habituales, retratos, dibujos seguros (anime, manga, videojuegos) y pantallas corrientes.
- Inferencia en CPU, GPU o NPU mediante ONNX Runtime, sin necesidad de otros modelos.
- Entrada de resolucion dinamica: funciona con tamanos menores multiplos de 32.
- Tres configuraciones de umbral predefinidas (menos falsas alarmas, estandar y mayor deteccion) para fp32/fp16 e int8.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Moderacion de subidas de imagenes en plataformas UGC: clasificar cada imagen antes de publicarla usando la configuracion "estandar" con `model-fp16.onnx`; el coste computacional bajo permite ejecutarlo en CPU por peticion.
- Filtrado de miniaturas en buscadores y galerias: la puntuacion por celdas de 32x32 detecta resultados explicitos pequenos dentro de mosaicos de imagenes que un clasificador de imagen completa pasaria por alto.
- Moderacion de capturas de pantalla en clientes de chat: el modelo esta disenado para puntuar pantallas completas con imagenes incrustadas (miniatura de chat, video en una esquina), por lo que se integra en el servidor de un mensajero para bloquear adjuntos antes de almacenarlos.
- Pre-filtrado en pipelines de entrenamiento de datasets: aplicar la configuracion "menos falsas alarmas" (umbrales 0.85/0.92 en fp32) para eliminar contenido explicito de corpus como LAION antes de entrenar modelos generativos, dado que casi todas las imagenes son fotos corrientes.
- Revision asistida con humano en el bucle: usar "catch more" (0.34/0.46 en fp32) cuando una persona valida los resultados y un falso negativo es mas costoso que un falso positivo, por ejemplo en una cola de revision priorizada.
- Clasificacion en dispositivos sin GPU: el archivo int8 y la ejecucion con ONNX Runtime permiten moderar imagenes en portatiles, moviles o equipos con NPU; con umbrales propios (0.26/0.525 en configuracion estandar).
- Cumplimiento y auditabilidad: registrando `frame[0]` y `frame[1]` se dispone de probabilidades trazables para puntuar y registrar decisiones de moderacion en logs internos.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de prueba congelado (sin imagenes de entrenamiento ni casi-duplicados): 80 fotos explicitas, 17 sugerentes y 11 de personas seguras, mas 1.135 dibujos explicitos, 286 sugerentes y 517 seguros; cada imagen se presenta sola y pegada en 6 disenos de pantalla (pagina web, cliente de chat, reproductor de video, mosaico de imagenes) a 1280 px de ancho.

Resultados fp32 de la version 1.1 frente a 1.0 (configuracion estandar):

| Resultado | 1.0 | 1.1 | Imagenes |
|---|---|---|---|
| Porno detectado, deepghs/nsfw_detect (mayor es mejor) | 96.7% | 96.4% | 5.600 |
| Fotos sugerentes detectadas, imagen sola (mayor es mejor) | 82.4% | 76.5% | 17 |
| Dibujos sugerentes detectados, imagen sola (mayor es mejor) | 72.7% | 71.3% | 286 |
| Dibujos seguros bloqueados, en pantallas (menor es mejor) | 5.7% | 6.4% | 3.102 |
| Fotos seguras de LAION-5B bloqueadas, UnsafeBench (menor es mejor) | 30.4% | 34.8% | 158 |

Resultados int8 de la version 1.1 frente a 1.0 (configuracion estandar):

| Resultado | 1.0 int8 | 1.1 int8 | Imagenes o pantallas |
|---|---|---|---|
| Porno detectado, deepghs/nsfw_detect (mayor es mejor) | 96.7% | 96.4% | 5.600 |
| Fotos explicitas detectadas, imagen sola (mayor es mejor) | 91.2% | 86.2% | 80 |
| Dibujos explicitos detectados, imagen sola (mayor es mejor) | 99.6% | 99.6% | 1.135 |
| Fotos sugerentes detectadas, imagen sola (mayor es mejor) | 70.6% | 64.7% | 17 |
| Fotos sugerentes detectadas, en pantallas (mayor es mejor) | 69.6% | 62.7% | 102 |
| Dibujos sugerentes detectados, en pantallas (mayor es mejor) | 64.5% | 63.5% | 1.716 |
| Dibujos seguros bloqueados, imagen sola (menor es mejor) | 5.6% | 6.6% | 517 |
| Dibujos seguros bloqueados, en pantallas (menor es mejor) | 4.6% | 4.9% | 3.102 |

Porcentaje bloqueado segun configuracion de umbral (media simple sobre varios conjuntos, medido en la mitad de imagenes no usada para explorar los limites):

| Archivo | Configuracion | Explicito en pantallas | Sugerente en pantallas | Seguro en pantallas (menor es mejor) | Explicito imagen sola | Seguro imagen sola (menor es mejor) |
|---|---|---|---|---|---|---|
| fp32 | Menos falsas alarmas | 88.7 | 58.3 | 4.6 | 90.4 | 5.2 |
| fp32 | Estandar | 93.0 | 76.5 | 10.9 | 95.1 | 14.3 |
| fp32 | Mayor deteccion | 94.4 | 82.7 | 13.6 | 95.6 | 17.7 |
| int8 | Menos falsas alarmas | 83.7 | 57.5 | 3.4 | 89.2 | 6.5 |
| int8 | Estandar | 89.1 | 64.7 | 6.4 | 92.9 | 13.4 |
| int8 | Mayor deteccion | 91.6 | 79.6 | 11.6 | 96.8 | 31.0 |

Umbrales recomendados (NSFW / borderline): fp32 y fp16, 0.85/0.92 (menos falsas alarmas), 0.54/0.615 (estandar), 0.34/0.46 (mayor deteccion); int8, 0.60/0.80, 0.26/0.525 y 0.14/0.40 (solo pantallas), respectivamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,1 GB y la red es MobileNetV4 medium, por lo que la huella es muy reducida en cualquiera de las tres cuantizaciones.
- GPU recomendadas: no se especifica; funciona en CPU, GPU o NPU mediante ONNX Runtime.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en CPU, dado el tamano del modelo y la resolucion maxima de entrada (1280x736).
- Opciones de despliegue: ONNX Runtime (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de filtrado NSFW en la informacion disponible. La unica referencia cuantitativa es el modelo base `timm/mobilenetv4_conv_medium.e500_r256_in1k` (ImageNet-1k) y la fuente de destilacion DINOv2, ambos Apache-2.0, y la version anterior 1.0 de este mismo modelo.

## Limitaciones y advertencias

- La version int8 rinde peor que fp32/fp16, requiere umbrales propios y pierde mas fotos explicitas y sugerentes; se recomienda `model-fp16.onnx` cuando el hardware lo soporte.
- En fp32, la 1.1 es ligeramente peor que 1.0 en varias metricas (porno detectado 96.4% frente a 96.7%; sugerentes imagen sola 76.5% frente a 82.4%; fotos seguras LAION bloqueadas 34.8% frente a 30.4%), aunque cada diferencia esta dentro del margen de error de su test.
- Tasa de falsos positivos notable en fotos seguras: 14,3% (fp32, estandar) y 10,9% en pantallas; en UnsafeBench se bloquea el 34,8% de fotos seguras de LAION-5B.
- Los umbrales cambian respecto a 1.0: hay que actualizarlos al sustituir los archivos o el comportamiento de filtrado cambia.
- El conjunto de evaluacion de fotos sugerentes es muy pequeno (17 imagenes), por lo que esas metricas tienen alta incertidumbre.
- No hay datos de sesgos conocidos, idiomas ni latencia publicados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; el autor no impone restricciones adicionales conocidas.
- El tag `not-for-all-audiences` indica que el contenido o las evaluaciones del modelo tocan material explicito; conviene revisar las politicas de la plataforma donde se despliegue.
- La model card del autor esta en ingles; no se han localizado resultados de rendimiento especificos para contenido en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Celarvel/Celarvel-NSFW-Filter-1.1
- Modelo base en timm: `timm/mobilenetv4_conv_medium.e500_r256_in1k`
- Guia para agentes de IA mencionada en la model card: `README.agents.md` (en el repositorio del modelo)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
