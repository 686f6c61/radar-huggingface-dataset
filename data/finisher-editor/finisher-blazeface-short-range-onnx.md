# finisher-editor/finisher-blazeface-short-range-onnx

## Resumen

`finisher-blazeface-short-range-onnx` es una conversion no oficial a ONNX del detector de rostros BlazeFace Short Range de Google, publicado originalmente en el ecosistema LiteRT/MediaPipe. Lo mantiene el proyecto Finisher y su funcion concreta es detectar rostros que ocupan una porcion grande de la imagen (al menos el 20 % del encuadre), tipico de primeros planos o selfies capturados a dos metros o menos con la camara frontal de un movil. Dado que es un detector especializado en caras cercanas, no pretende localizar rostros pequenos o lejanos en escenas amplias: ese rol lo cubre el modelo de rango completo dentro del mismo sistema.

El modelo es muy ligero (el fichero `model.onnx` ocupa 416 679 bytes) y devuelve, por cada uno de los 896 anchors, una caja delimitadora con su centro, ancho y alto en pixeles de entrada, ademas de seis landmarks faciales, junto con una puntuacion de confianza previa a la sigmoide. Su relevancia practica para desarrolladores es doble: por un lado, es un detector de caras extremadamente compacto y de baja latencia, apto para ejecucion en CPU o dispositivos de borde; por otro, ilustra un flujo de conversion reproducible desde TensorFlow Lite a ONNX con verificacion numerica documentada frente al original.

El uso previsto por Finisher es el plugin `@finisher/reframe`, que consulta este modelo en la parte superior de la caja de una persona cuando el detector de rango completo no encuentra rostro, con el fin de mantener a las personas en el encuadre cuando un video cambia de formato. Conviene subrayar que se trata de una conversion comunitaria: Google no la ha revisado ni la respalda, aunque la licencia Apache-2.0 del modelo original se conserva en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de deteccion de rostros tipo BlazeFace (single-stage, basada en anchors), modelo original en TensorFlow Lite convertido a ONNX con tf2onnx (opset 17) |
| Parametros totales | No disponible (el modelo original pesa 229 746 bytes en formato TFLite; el ONNX, 416 679 bytes en fp32) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 128x128x3) |
| Tipos de cuantizacion | El modelo se distribuye en fp32; la tarjeta menciona que el upstream almacena los pesos en media precision, pero no documenta variantes cuantizadas |
| Idiomas soportados | No aplica (modelo de vision, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, opset 17, fp32) |

## Arquitectura y entrenamiento

Se trata de una red de deteccion single-stage basada en anchors, disenada para detectar rostros grandes en la imagen. La entrada es un tensor `image` de forma `[1, 128, 128, 3]` en fp32, con valores RGB normalizados como `(v - 127.5) / 127.5`, manteniendo la relacion de aspecto original y rellenando con negro el espacio sobrante. La salida consta de dos tensores: `boxes` de forma `[1, 896, 16]`, que contiene por cada anchor el centro (relativo al anchor), el ancho y el alto en pixeles de entrada y seis landmarks faciales, y `scores` de forma `[1, 896, 1]` con valores previos a la sigmoide. Los anchors se distribuyen en una rejilla de 16x16 celdas con 2 anchors por celda mas una rejilla de 8x8 celdas con 6 anchors por celda (256 x 2 + 64 x 6 = 896).

La conversion a ONNX fue realizada con `tf2onnx` (version 1.17.0) sobre el fichero `blaze_face_short_range.tflite` (229 746 bytes, SHA-256 `b4578f35940bf5a1a655214a1cce5cab13eba73c1297cd78e1a04c2380b0152f`), renombrando las entradas y salidas. El proceso es reproducible: segun la tarjeta, la conversion se ejecuto dos veces en procesos separados y produjo exactamente los mismos bytes. Los pesos, almacenados en media precision en el upstream, se recogen aqui en fp32. La verificacion frente al original en TensorFlow Lite sobre cuatro imagenes de prueba muestra diferencias absolutas maximas de 8,39e-05 a 1,53e-04 en `boxes` (frente a un limite de 0,05) y de 3,34e-05 a 1,83e-04 en `scores` (limite de 0,01), lo que indica una equivalencia numerica practicamente exacta.

Sobre el entrenamiento, la model card de Google indica, segun cita esta tarjeta, que el modelo se entreno y evaluo con imagenes consentidas de personas capturadas con camaras de smartphone mediante una aplicacion de realidad aumentada para movil; no se identifica el dataset concreto. Ningun dato de Finisher participo en el entrenamiento.

## Capacidades

- Deteccion de rostros grandes en imagenes RGB a resolucion de entrada fija de 128x128 pixeles, con cajas delimitadoras en coordenadas de pixel de entrada.
- Prediccion de seis landmarks faciales por rostro detectado, parte del tensor de salida `boxes`.
- Puntuacion de confianza previa a la sigmoide por cada uno de los 896 anchors, que el desarrollador debe procesar con funcion sigmoide.
- Disenado para rostros a dos metros o menos de una camara frontal, ocupando al menos el 20 % del encuadre.
- No realiza reconocimiento de identidad, conteo de multitudes, vigilancia ni deteccion de rostros girados lejos de la camara; la propia model card de Google declara esos usos fuera de alcance.
- No incluye en el grafo la decodificacion de anchors ni la union de cajas solapadas (NMS), que deben implementarse fuera del modelo.
- No dispone de capacidades de texto, codigo, tool calling ni agentes: es exclusivamente un modelo de vision.

## Casos de uso

- Reencuadre automatico de video en el plugin `@finisher/reframe`: cuando un video cambia de relacion de aspecto, el plugin consulta este modelo en la parte superior de la caja detectada de una persona cuando el detector de rango completo no encuentra rostro, y ajusta el encuadre para mantenerla visible. Es adecuado por su reducido tamano y su especializacion en caras grandes y cercanas.
- Deteccion de rostros en tiempo real en movil o dispositivo de borde: con una entrada de 128x128 y un fichero de 416 KB, puede ejecutarse en CPU o aceleradores modestos sin apenas presupuesto de memoria, por ejemplo en aplicaciones de selfie o efectos de camara AR.
- Preprocesado para pipelines de moderacion de imagenes: filtrar automaticamente imagenes en las que aparezca un rostro en primer plano antes de pasar a un clasificador de contenido, reduciendo el coste de etapas posteriores mas pesadas.
- Verificacion de presencia humana en videollamadas o kioscos interactivos: usando las coordenadas de la caja, un sistema puede comprobar si hay alguien delante de la camara y accionar la interfaz en consecuencia.
- Anclaje de efectos o filtros faciales: los seis landmarks por rostro permiten alinear superposiciones simples (gafas, sombreros virtuales, indicadores) en aplicaciones de realidad aumentada ligera, aunque no sensibles a pose extrema.
- Relleno de huecos en cadenas de deteccion: en sistemas con un detector general de rango completo, usar este modelo como segunda pasada sobre regiones donde el detector principal fallo, tal como describe la propia tarjeta con el ejemplo del plugin de reencuadre.
- Aplicaciones de fotografia automatica en las que se recorta el encuadre alrededor del rostro detectado: las cajas y landmarks permiten centrar el recorte en el sujeto principal de primer plano sin necesidad de un detector pesado.

## Benchmarks y rendimiento

La tarjeta no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un detector de rostros. Como datos de validacion si documenta la comparacion numerica frente al modelo TFLite original y las cifras reportadas por Google en su model card:

| Metrica | Valor |
|---|---|
| Diff. maxima en `boxes` frente al TFLite original | 8,39e-05 a 1,53e-04 (limite 0,05) |
| Diff. maxima en `scores` frente al TFLite original | 3,34e-05 a 1,83e-04 (limite 0,01) |
| Recall medio reportado por Google por grupo de tono de piel | 94,7 % a 100 % |
| Recall medio reportado por Google por 17 regiones del mundo | 92,5 % a 100 % |
| Precision media reportada por Google | 98,6 % a 100 % (y 94,9 % a 95,2 % en el otro conjunto reportado) |

En cuanto a la inferencia en produccion, no se han publicado latencias ni metricas de throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ONNX ocupa 416 679 bytes, por lo que el modelo cabe holgadamente en cualquier GPU consumer, incluso en memoria de CPU sola.
- GPU recomendadas: no se especifica ninguna por el autor; por tamano, puede ejecutarse en cualquier GPU (RTX 4090, A100, H100, integradas) o en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, sin restricciones apreciables de memoria.
- Opciones de despliegue: la libreria declarada es ONNX (`library_name: onnx`), con ejecucion principal mediante ONNX Runtime; compatible en teoria con los ejecutores ONNX usuales. La tarjeta menciona ONNX Runtime y la verificacion hecha con `onnxruntime` 1.31.1.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo y tamano | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `finisher-blazeface-short-range-onnx` | Detector de rostros BlazeFace Short Range en ONNX, 416 679 bytes | Imagen 128x128x3 | Apache-2.0 | Hugging Face (finisher-editor) |
| `MediaPipe-FaceDetector-BlazeFace-Short-Range` (litert-community) | Modelo original en TFLite, 229 746 bytes | Imagen 128x128x3 | Apache-2.0 | Hugging Face (litert-community) |
| Detector de rango completo de MediaPipe/BlazeFace | Detector de rostros en rango amplio | No disponible | No disponible | No disponible en esta ficha |

La diferencia principal con el modelo base de `litert-community` es el formato: el original se distribuye en TFLite y este en ONNX fp32, con equivalencia numerica verificada y renombrado de entradas y salidas. No se dispone de datos comparativos de rendimiento frente a otros detectores de rostros en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto restringido: pensado para camaras frontales de movil y rostros a dos metros o menos que ocupen al menos el 20 % de la imagen; no es un detector para caras lejanas o pequenas en la escena.
- Usos fuera de alcance segun Google: vigilancia, reconocimiento de identidad, conteo de multitudes y rostros girados lejos de la camara; no debe usarse para decisiones criticas de vida.
- Postprocesado imprescindible: la decodificacion de anchors y la union de cajas solapadas no estan en el grafo; el usuario debe implementarlas, y no hacerlo correctamente degrada los resultados.
- Sesgos: los datos de entrenamiento proceden de imagenes consentidas de usuarios de una aplicacion de AR movil, sin dataset publico detallado; aunque Google reporta recall y precision por grupos de tono de piel y regiones, puede persistir sesgo en poblaciones o condiciones no cubiertas.
- Riesgo de falsos positivos y negativos: la tarjeta no documenta tasas de error extremas en condiciones de poca luz, occlusiones o angulos laterales; los valores de recall reportados bajan hasta 92,5 % en algunas regiones.
- Licencia: Apache-2.0 permite uso comercial y modificaciones con atribucion; el modelo se distribuye como conversion no oficial y Google no la ha revisado ni respalda, lo que el usuario debe tener en cuenta en entornos regulados.
- Repositorio de tamano 0.0 GB y sin descargas ni likes en el momento de la consulta: la madurez de mantenimiento comunitario es baja, aunque la procedencia de la conversion esta documentada con SHA-256 y registro completo en `conversion.json`.

## Enlaces

- Hugging Face: https://huggingface.co/finisher-editor/finisher-blazeface-short-range-onnx
- Modelo base: https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range
- Fichero original `blaze_face_short_range.tflite` (referenciado en la tarjeta): disponible en el repositorio del modelo base
- Repositorio Finisher (referenciado en la tarjeta): no se proporciona URL directa
