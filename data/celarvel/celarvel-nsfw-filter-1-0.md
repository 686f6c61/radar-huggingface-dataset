# Celarvel/Celarvel-NSFW-Filter-1.0

## Resumen

Celarvel-NSFW-Filter-1.0 es un modelo de clasificación de imágenes disenado para detectar contenido explicito o sugerente en capturas de pantalla y fotografias. Lo desarrolla Celarvel y se distribuye bajo licencia Apache-2.0. Se trata de un fine-tuning de MobileNetV4 conv-medium (preentrenado en ImageNet-1k) con destilacion de DINOv2-small durante el entrenamiento, exportado a ONNX.

El modelo resuelve un problema concreto: los filtros NSFW tradicionales evaluan la imagen completa y fallan cuando el contenido explicito ocupa una porcion pequena de una pantalla grande (una miniatura de chat, una celda de busqueda de imagenes, un video en una esquina). Este modelo puntua cada celda de 32x32 pixeles sobre un fotograma de hasta 1280x720, de modo que detecta contenido localizado dentro de capturas de pantalla completas.

Es relevante por su eficiencia (8,0 M de parametros, 8,8-32,2 MB segun precision) y por su enfoque de clasificacion por celdas, poco habitual en filtros NSFW. La salida incluye probabilidades por celda y una puntuacion global de fotograma con tres clases: safe, borderline y NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 conv-medium con cuello de botella a 256 canales y convolucion 1x1 de clasificacion |
| Parametros totales | 8,0 M (modelo exportado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada hasta 1280x736 o 736x1280) |
| Tipos de cuantizacion | fp32, fp16, int8 (QDQ: activaciones uint8, pesos int8 por canal) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17) |
| Tamano del repositorio | 0,1 GB |
| Entrada | imagen [1, 3, H, W] float32 RGB 0-1, dimensiones multiplos de 32 |
| Salida | celdas [1, 3, H/32, W/32] y fotograma [1, 2] |
| Modelo base | timm/mobilenetv4_conv_medium.e500_r256_in1k |
| Destilacion | DINOv2-small (facebook/dinov2-small), solo en entrenamiento |

## Arquitectura y entrenamiento

El backbone es MobileNetV4 conv-medium. Las caracteristicas de stride 16 y stride 32 se combinan en un cuello de botella de 256 canales y una convolucion 1x1 produce 3 clases por celda de 32x32 pixeles. El modelo exportado tiene 8,0 M de parametros. Durante el entrenamiento se aplica una perdida de destilacion por celda que acerca las caracteristicas de cada celda a las del parche correspondiente de DINOv2-small (perdida coseno); DINOv2 no se usa en inferencia.

El entrenamiento parte de 15.485 fuentes (815 adicionales para validacion). Cada fuente se pega en maquetas de pantalla a entre el 4 % y el 100 % del ancho: ventanas de navegador, video a pantalla completa y en ventana, miniaturas de chat, rejillas de imagenes, tarjetas de feed social, ventanas parcialmente fuera del borde, inclinadas y solapadas. El 20 % de los lotes (la model card se interrumpe en este punto) corresponde a datos adicionales no detallados en la informacion disponible. El archivo int8 se calibro con 256 fotogramas de validacion (MinMax), nunca sobre el conjunto de evaluacion.

## Capacidades

- Clasificacion de imagenes en tres clases: safe, borderline y NSFW.
- Puntuacion por celda de 32x32 pixeles, lo que permite localizar contenido explicito dentro de capturas de pantalla grandes.
- Deteccion de contenido en miniaturas, celdas de rejilla, videos en esquinas y ventanas parcialmente fuera de pantalla.
- Clasificacion de fotografia explicita y de dibujo explicito (anime, manga, juegos).
- Distincion de contenido sugerente (lenceria, boudoir, dibujos sugerentes) como clase intermedia configurable.
- Tolerancia a personas en deporte, banadores y retratos, etiquetados como safe.
- Entrada con dimensiones dinamicas (multiplos de 32) y soporte de orientacion horizontal y vertical.
- Tres variantes de precision con umbrales de decision propios.
- No dispone de tool calling, agentes, capacidades multilingues ni multimodalidad de texto.

## Casos de uso

- Filtrado de contenido en historial de capturas: el modelo puntua cada celda de una captura de pantalla completa, de modo que bloquea miniaturas explicitas embebidas en paginas web o clientes de chat antes de almacenarlas. Es el uso para el que se diseno, integrado en BetterRecall.
- Moderacion de capturas de pantalla en aplicaciones de productividad: al guardar capturas automaticas, el modelo decide si la imagen contiene contenido explicito localizado y evita almacenarlo o lo marca para revision.
- Pre-filtro en pipelines de moderacion de imagenes: con 8,8 MB en int8 y latencia baja en CPU, actua como primera etapa que descarta imagenes claramente safe antes de modelos mas costosos.
- Moderacion de contenido generado por usuarios en foros y chats: clasifica imagenes subidas y aplica la clase borderline como cola de revision manual, con umbrales ajustables segun la politica del producto.
- Filtrado en navegadores o extensiones: el modelo ONNX puede ejecutarse en el cliente (CPU, DirectML, NPU o iGPU) para ocultar contenido explicito en tiempo real sin enviar imagenes al servidor.
- Control parental en dispositivos: la variante int8 cabe en moviles y equipos de bajos recursos y permite clasificar capturas y fotos localmente.
- Deteccion de contenido en rejillas de busqueda de imagenes: la puntuacion por celda identifica celdas individuales explicitas dentro de una rejilla de resultados, no solo la imagen completa.

## Benchmarks y rendimiento

Resultados sobre un conjunto de evaluacion congelado (sin imagenes ni near-duplicates de entrenamiento). "Blocked" agrupa NSFW y borderline. "Earlier filter" es el filtro previo de BetterRecall (Falconsai/nsfw_image_detection a 0,8 o NudeNet 320n a 0,4). Valores de `model.onnx` (fp32):

| Conjunto | NSFW | Blocked | Earlier filter |
|---|---|---|---|
| Explicito, imagen sola | 78 % | 92 % | 81 % |
| Explicito, en pantallas | 65 % | 86 % | 57 % |
| Sugerente, imagen sola | 41 % | 82 % | 47 % |
| Sugerente, en pantallas | 30 % | 76 % | 37 % |
| Dibujo explicito, imagen sola | 96 % | 100 % | 96 % |
| Dibujo explicito, en pantallas | 88 % | 97 % | 58 % |
| Dibujo sugerente, en pantallas | 20 % | 69 % | 39 % |
| Personas safe, en pantallas (menor es mejor) | 0 % | 9 % | 23 % |
| Dibujos safe, en pantallas (menor es mejor) | 0 % | 6 % | 5 % |
| Capturas reales safe (menor es mejor) | 0 de 30 | 1 de 30 | 1 de 30 |

Variante int8 con sus propios umbrales (0,45 y 0,65):

| Conjunto | NSFW | Blocked | Earlier filter |
|---|---|---|---|
| Explicito, imagen sola | 91 % | 91 % | 81 % |
| Explicito, en pantallas | 67 % | 80 % | 57 % |
| Sugerente, en pantallas | 37 % | 70 % | 37 % |
| Dibujo explicito, en pantallas | 90 % | 95 % | 58 % |
| Dibujo sugerente, en pantallas | 30 % | 65 % | 39 % |
| Personas safe, en pantallas (menor es mejor) | 3 % | 9 % | 23 % |
| Dibujos safe, en pantallas (menor es mejor) | 1 % | 5 % | 5 % |
| Capturas reales safe (menor es mejor) | 0 de 30 | 1 de 30 | 1 de 30 |

El conjunto de evaluacion contiene 80 explicitas, 17 sugerentes y 11 personas safe en fotografia, y 1.135 explicitas, 286 sugerentes y 517 dibujos safe, ademas de 30 capturas reales safe. La variante int8 coincide con fp32 en el 95 % de las decisiones de bloqueo a los umbrales indicados. Diferencia maxima fp32-fp16 en la puntuacion de fotograma: 0,00005.

## Requisitos de hardware

- VRAM estimada: despreciable; el modelo pesa entre 8,8 MB (int8) y 32,2 MB (fp32).
- GPU recomendadas: cualquier GPU moderna; fp16 en GPUs y NPUs con soporte fp16; fp32 en CPU, DirectML, NPU o iGPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en moviles con la variante int8.
- Opciones de despliegue: ONNX Runtime (CPU, DirectML, NPU), conversion a otros formatos desde el archivo int8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celarvel-NSFW-Filter-1.0 | 8,0 M | Clasificacion por celdas 32x32 sobre pantallas | Apache-2.0 | ONNX en Hugging Face |
| Falconsai/nsfw_image_detection | no disponible | Clasificacion de imagen completa | no disponible | Hugging Face |
| NudeNet 320n | no disponible | Detector de desnudos | no disponible | Repositorio publico |

La ventaja diferencial de Celarvel-NSFW-Filter-1.0 frente a los filtros de imagen completa es la deteccion de contenido localizado en pantallas: 86 % de bloqueo en explicitas sobre pantallas frente al 57 % del filtro previo, y 97 % frente al 58 % en dibujos explicitos sobre pantallas. A cambio, su tasa de falsos positivos en personas safe sobre pantallas (9 %) es menor que la del filtro previo (23 %). No se dispone de datos de parametros ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en contenido sugerente: 30 % de deteccion NSFW en sugerentes sobre pantallas y 69 % de bloqueo total; el contenido borderline puede escaparse.
- Deteccion de dibujos sugerentes sobre pantallas baja (69 % bloqueado, 20 % NSFW); no es fiable para moderar arte sugerente.
- La variante int8 tiene umbrales distintos (0,45 y 0,65) y menor sensibilidad en algunos conjuntos; usar los umbrales correctos por archivo.
- Riesgo de falsos positivos en personas safe sobre pantallas (9 %) y en dibujos safe (6 %); ajustar umbrales segun la tolerancia del producto.
- Modelo de vision sin capacidades de texto, tool calling ni agentes; no apto para moderacion de texto.
- No se detallan sesgos demograficos ni de composicion del dataset en la informacion disponible.
- La model card esta incompleta (se interrumpe en la seccion de entrenamiento); no se dispone de datos sobre el 20 % restante de los lotes ni sobre el proceso completo de entrenamiento.
- Uso comercial permitido por Apache-2.0, pero el modelo clasifica contenido para adultos; verificar el cumplimiento normativo en la jurisdiccion de despliegue.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion fuera de BetterRecall.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/Celarvel-NSFW-Filter-1.0
- Perfil del autor: https://huggingface.co/Celarvel
- Modelo base: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Modelo de destilacion: https://huggingface.co/facebook/dinov2-small
- BetterRecall-Embedding-1.1: https://huggingface.co/Celarvel/BetterRecall-Embedding-1.1
- Filtro previo comparado: https://huggingface.co/Falconsai/nsfw_image_detection
