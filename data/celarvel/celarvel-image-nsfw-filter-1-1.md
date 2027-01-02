# Celarvel/Celarvel-Image-NSFW-Filter-1.1

## Resumen

Celarvel-Image-NSFW-Filter-1.1 es un clasificador de imagenes disenado para etiquetar capturas de pantalla o fotografias como `safe`, `borderline` o `NSFW`. Lo desarrolla el usuario Celarvel y esta publicado en Hugging Face bajo licencia Apache-2.0. Deriva mediante fine-tuning de MobileNetV4 (variante `mobilenetv4_conv_medium.e500_r256_in1k` de timm), con destilacion desde DINOv2.

El modelo resuelve un problema concreto que los filtros clasicos de imagen a menudo pasan por alto: detectar contenido explicito o sugerente que ocupa solo una pequena parte de un fotograma grande, como una miniatura de chat, un mosaico de busqueda de imagenes o un video en una esquina. Para ello procesa el fotograma completo a resolucion de hasta 1280x720 (o 720x1280 en vertical) y puntua cada celda de 32x32 pixeles, de modo que una imagen pequena dentro de una pantalla grande sigue contando.

La version 1.1 mantiene arquitectura, entradas, salidas y tamanos de fichero respecto a 1.0 (antes llamado `Celarvel-NSFW-Filter-1.1`), pero cambia los umbrales: bloquea bastante menos contenido seguro, a costa de perder algunos aciertos en fotos explicitas y sugerentes. Se distribuye exclusivamente en formato ONNX Runtime, con ficheros fp32, fp16 e int8, y el repositorio ocupa 0,1 GB, por lo que es ligero y desplegable en CPU, GPU o NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional MobileNetV4 (`mobilenetv4_conv_medium.e500_r256_in1k` de timm), afinada y destilada desde DINOv2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen dinamica de hasta 1280x736 o 736x1280 (resoluciones menores multiplos de 32 tambien funcionan) |
| Tipos de cuantizacion | fp32 (`model.onnx`), fp16 (`model-fp16.onnx`) e int8 (`model-int8.onnx`) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (entrada y salida en float32 en los tres ficheros) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes convolucional basado en MobileNetV4, en concreto la variante conv medium del checkpoint `mobilenetv4_conv_medium.e500_r256_in1k` de la libreria timm. El autor indica que fue afinado a partir de MobileNetV4 y destilado desde DINOv2, ambos bajo licencia Apache-2.0. No se detalla en la informacion disponible el numero de tokens, epocas, composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO (no aplicables a este tipo de tarea, pero tampoco se documentan datos de entrenamiento concretos).

La innovacion tecnica destacable es su esquema de salida por celdas: la entrada son imagenes RGB normalizadas en rango 0-1 con forma `[1, 3, H, W]`, a las que se hace un redimensionado bilineal sin ampliacion, manteniendo relacion de aspecto con relleno de ceros en la parte inferior y derecha hasta 1280x736 (horizontal) o 736x1280 (vertical). La salida `cells` tiene forma `[1, 3, H/32, W/32]` y da la probabilidad de `safe`, `borderline` y `NSFW` por cada celda de 32x32 pixeles, mientras que `frame` (`[1, 2]`) aporta P(NSFW) y P(borderline o NSFW) del fotograma completo calculados como la media de las tres celdas mas altas. La decision final se toma por umbrales: NSFW si `frame[0]` supera el primer umbral; borderline si no lo supera pero `frame[1]` supera el segundo; `safe` en caso contrario. El autor recomienda tres configuraciones de umbrales (Fewer false alarms, Standard y Catch more) distintas para fp32/fp16 y para int8.

## Capacidades

- Clasificacion de imagenes en tres categorias: `safe`, `borderline` (contenido sugerente como lenceria, boudoir o dibujos sugerentes) y `NSFW` (fotos y dibujos explicitos).
- Deteccion de contenido en capturas de pantalla: localiza imagenes pequenas dentro de una pantalla mayor gracias a la puntuacion por celdas de 32x32 pixeles.
- Analisis del fotograma completo con agregacion top-3 de celdas para emitir un veredicto por imagen.
- Procesamiento de imagenes fijas, no video en streaming (se infiere de la interfaz de entrada; no se documenta soporte de secuencias).
- Gestión de orientacion horizontal (hasta 1280x720) y vertical (hasta 720x1280), con soporte de resoluciones dinamicas multiplos de 32.
- Distincion documentada entre fotos y dibujos (anime, manga, videojuegos) en las evaluaciones.
- No procesa texto ni soporta tool calling, agentes, razonamiento multilingue, vision generativa ni modo `thinking`.
- Un fichero `README.agents.md` incluido en el repo actua como guia breve para agentes de IA que configuran el modelo.

## Casos de uso

- Moderacion previa a la subida en plataformas de imagenes o foros: el modelo puede etiquetar cada imagen antes de publicarla, dejando el caso `borderline` a criterio de la plataforma y bloqueando automaticamente solo el `NSFW`, con umbrales ajustables segun la politica.
- Filtrado de miniaturas en buscadores de imagenes: la puntuacion por celdas de 32x32 permite detectar una miniatura explicita dentro de un mosaico o pagina de resultados, algo que los clasificadores de imagen completa a menudo pasan por alto.
- Moderacion en clientes de chat y mensajeria: el modelo detecta imagenes explicitas pegadas en conversaciones aunque aparezcan dentro de una captura de pantalla de un cliente web o movil.
- Filtrado de capturas de pantalla en herramientas de gestion de dispositivos o control parental: en ese escenario los falsos positivos cuestan mucho (se borra u oculta contenido), por lo que se usaria la configuracion "Fewer false alarms" (0,85/0,92 en fp32/fp16).
- Moderacion en reproductores de video o galerias web: la evaluacion del autor cubre explicitamente fotogramas pegados en una pagina web real, en un cliente de chat, en un reproductor de video y en una rejilla de imagenes.
- Clasificacion en dispositivos de borde o entornos sin GPU: al distribuirse en ONNX y pese a unos 0,1 GB de repositorio, puede ejecutarse en CPU o NPU mediante ONNX Runtime y usarse en gateways de red, servidores proxy o pasarelas de contenido.
- Prefiltrado en tuberias de cura de datasets (por ejemplo, limpieza de visual datasets): usando la configuracion "Catch more" y revision humana posterior, permite descartar contenido explicito o sugerente antes de un etiquetado manual.
- Distincion entre dibujos y fotos en plataformas de arte o fan art: el autor evalua por separado fotos y dibujos, lo que permite usarlo en plataformas de ilustracion con umbrales calibrados para esa mezcla.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card, comparando 1.0 con 1.1 en fp32 (sobre conjuntos de prueba congelados, donde la mitad de las imagenes no se uso para explorar los umbrales):

| Resultado | 1.0 | 1.1 | Imagenes |
|---|---|---|---|
| Pornografia detectada, deepghs/nsfw_detect (mayor es mejor) | 96,7% | 96,4% | 5.600 |
| Fotos sugerentes detectadas, imagen sola (mayor es mejor) | 82,4% | 76,5% | 17 |
| Dibujos sugerentes detectados, imagen sola (mayor es mejor) | 72,7% | 71,3% | 286 |
| Dibujos seguros bloqueados, en pantallas (menor es mejor) | 5,7% | 6,4% | 3.102 |
| Fotos seguras de LAION-5B bloqueadas, UnsafeBench (menor es mejor) | 30,4% | 34,8% | 158 |

El autor senala ademas que en 1.1 se bloquea un 17,4% de fotos neutras en deepghs/nsfw_detect (1.0: 26,6%) y un 17,4% de dibujos seguros (1.0: 33,5%), y que se capturan el 90% de fotos explicitas en pantallas (1.0: 86%).

Comparativa int8 (1.0 frente a 1.1), donde el autor advierte que 1.1 int8 pierde mas fotos explicitas y sugerentes:

| Resultado | 1.0 int8 | 1.1 int8 | Imagenes o pantallas |
|---|---|---|---|
| Pornografia detectada, deepghs/nsfw_detect (mayor es mejor) | 96,7% | 96,4% | 5.600 |
| Fotos explicitas detectadas, imagen sola (mayor es mejor) | 91,2% | 86,2% | 80 |
| Dibujos explicitos detectados, imagen sola (mayor es mejor) | 99,6% | 99,6% | 1.135 |
| Fotos sugerentes detectadas, imagen sola (mayor es mejor) | 70,6% | 64,7% | 17 |
| Fotos sugerentes detectadas, en pantallas (mayor es mejor) | 69,6% | 62,7% | 102 |
| Dibujos sugerentes detectados, en pantallas (mayor es mejor) | 64,5% | 63,5% | 1.716 |
| Dibujos seguros bloqueados, imagen sola (menor es mejor) | 5,6% | 6,6% | 517 |
| Dibujos seguros bloqueados, en pantallas (menor es mejor) | 4,6% | 4,9% | 3.102 |

Rendimiento de 1.1 por configuracion de umbrales (porcentaje de imagenes bloqueadas, media sobre varios conjuntos de prueba, medido sobre la mitad no usada para explorar los limites):

| Fichero | Ajuste | Explicito en pantallas | Sugerente en pantallas | Seguro en pantallas (menor es mejor) | Explicito en imagenes sueltas | Seguro en imagenes sueltas (menor es mejor) |
|---|---|---|---|---|---|---|
| fp32 | Fewer false alarms | 88,7 | 58,3 | 4,6 | 90,4 | 5,2 |
| fp32 | Standard | 93,0 | 76,5 | 10,9 | 95,1 | 14,3 |
| fp32 | Catch more | 94,4 | 82,7 | 13,6 | 95,6 | 17,7 |
| int8 | Fewer false alarms | 83,7 | 57,5 | 3,4 | 89,2 | 6,5 |
| int8 | Standard | 89,1 | 64,7 | 6,4 | 92,9 | 13,4 |
| int8 | Catch more | 91,6 | 79,6 | 11,6 | 96,8 | 31,0 |

Umbrales recomendados por el autor (limite NSFW / borderline):

| Ajuste | fp32 y fp16 | int8 |
|---|---|---|
| Fewer false alarms | 0,85 / 0,92 | 0,60 / 0,80 |
| Standard | 0,54 / 0,615 | 0,26 / 0,525 |
| Catch more | 0,34 / 0,46 | 0,14 / 0,40 (solo pantallas) |

El conjunto de evaluacion congelado contiene 80 fotos explicitas, 17 sugerentes y 11 de personas seguras; 1.135 dibujos explicitos, 286 sugerentes y 517 seguros; y 30 capturas reales seguras de web y apps. Cada imagen se presenta sola y pegada en paginas web reales, un cliente de chat, un reproductor de video y una rejilla de imagenes (6 disenos de pantalla) con almacenamiento a 1280 px de ancho. No se aportan datos de MMLU, HumanEval ni GSM8K por tratarse de un modelo de clasificacion de imagenes.

## Requisitos de hardware

- Modelo convolucional ligero (repositorio de 0,1 GB) disenado para ejecutarse en CPU, GPU o NPU mediante ONNX Runtime, sin dependencias de otros modelos.
- Tamanos de entrada maximos: 1280x736 en horizontal y 736x1280 en vertical, con lotes de una imagen (`[1, 3, H, W]`).
- No se publican cifras de VRAM ni valores de latencia o throughput; dado el tamano del repositorio, la huella de memoria es muy reducida comparada con modelos transformer de vision, pero el dato concreto no esta disponible.
- Opciones de despliegue: ONNX Runtime es el entorno previsto (libreria declarada `onnx`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de clasificacion de imagenes).
- Recomendacion del autor: preferir `model-fp16.onnx` donde el hardware lo permita, porque int8 pierde mas fotos explicitas y sugerentes y requiere umbrales propios.

## Comparativa con modelos similares

La informacion proporcionada no incluye comparaciones con modelos de filtrado NSFW alternativos. Se comparan unicamente las dos versiones del propio modelo:

| Aspecto | 1.0 (anterior) | 1.1 (actual) |
|---|---|---|
| Arquitectura | MobileNetV4 afinada y destilada de DINOv2 | Identica |
| Entradas y salidas | `[1, 3, H, W]` -> `cells` y `frame` | Identicas |
| Licencia | apache-2.0 | apache-2.0 |
| Falsos positivos en fotos neutras (deepghs/nsfw_detect) | 26,6% | 17,4% |
| Falsos positivos en dibujos seguros | 33,5% | 17,4% |
| Fotos explicitas en pantallas detectadas | 86% | 90% |
| Pornografia detectada (deepghs/nsfw_detect) | 96,7% | 96,4% |
| Fotos sugerentes detectadas, imagen sola | 82,4% | 76,5% |
| Umbrales | Distintos | Actualizados (hay que cambiarlos al sustituir los ficheros) |

No se dispone de datos de benchmarks frente a modelos comparables de terceros (por ejemplo, otros clasificadores NSFW); el dato figura como no disponible.

## Limitaciones y advertencias

- Los umbrales cambiaron en 1.1: si se sustituyen los ficheros de 1.0 por los de 1.1 hay que actualizar los umbrales, o las decisiones de bloqueo cambiaran de forma no deseada.
- Regresion en algunos indicadores en 1.1: captura menos fotos sugerentes (76,5% frente a 82,4% en fp32) y bloquea mas fotos seguras de LAION-5B en UnsafeBench (34,8% frente a 30,4%); el autor indica que estas diferencias estan dentro del margen de error de cada prueba.
- El build int8 es inferior a fp32 y fp16: pierde mas fotos explicitas y sugerentes en imagen suelta (86,2% frente a 91,2% en fotos explicitas) y requiere umbrales propios; con los limites de fp32/fp16 se le escapan mas imagenes explicitas.
- En el ajuste "Catch more" de int8 la tasa de bloqueo de imagenes seguras sueltas sube al 31,0%, por lo que el autor lo restringe a capturas de pantalla.
- El conjunto de prueba de fotos sugerentes sueltas es muy pequeno (17 imagenes), por lo que esas metricas tienen alta incertidumbre.
- Es un clasificador binario/triple de contenido: no describe ni explica la imagen y puede fallar ante contenido ambiguo, compuesto o adversarial; el autor recomienda elegir el ajuste de umbral segun el coste del error (automatico frente a revision humana).
- El repositorio no declara idiomas ni datos de texto; no es un modelo de lenguaje y no debe usarse para tareas de generacion o razonamiento.
- Restricciones de paquete: la ficha incluye la etiqueta `not-for-all-adultos`, por lo que el acceso al repositorio puede requerir confirmar mayoria de edad o aceptar condiciones de acceso.
- Licencia Apache-2.0: permite uso comercial, pero por derivar de MobileNetV4 y DINOv2 (tambien Apache-2.0) conviene conservar los avisos de licencia y atribucion.
- No se documenta el comportamiento en video en streaming ni requiere entorno especifico; no constan sesgos ni limitaciones linguisticas adicionales por tratarse de un modelo de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/Celarvel-Image-NSFW-Filter-1.1
- Guia para agentes incluida en el repo: README.agents.md (enlace relativo dentro del repositorio de Hugging Face)
- Checkpoint base de timm: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Conjunto de evaluacion mencionado: deepghs/nsfw_detect (no se proporciona URL en la informacion disponible)
- Paper o blog del modelo: no disponible en la informacion proporcionada.
