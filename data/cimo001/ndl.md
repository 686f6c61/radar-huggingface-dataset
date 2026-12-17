# cimo001/ndl

## Resumen

NDL es un conjunto de modelos ONNX para reconocimiento de texto (OCR) en japones, publicado por el usuario cimo001 en Hugging Face. Se basa en la arquitectura PARSeq-tiny, una red encoder-decoder para reconocimiento de lineas de texto, y se distribuye exclusivamente en formato ONNX con pesos separados (`.onnx` y `.onnx_data`). El modelo hereda del modelo base `ndl-lab` y esta etiquetado como `image-to-text` con licencia CC-BY-4.0.

El repositorio ocupa aproximadamente 0,2 GB e incluye tres variantes de la misma red diferenciadas por la longitud maxima de linea que pueden procesar: 30, 50 y 100 caracteres. Su relevancia practica radica en que cubre OCR japones tanto horizontal como vertical, un caso poco frecuente en los modelos OCR genericos, y lo hace con un pipeline autocontenido (preprocesado, inferencia y postprocesado) listo para ejecutarse con `onnxruntime`.

No se dispone de informacion sobre el numero de parametros, el contexto de entrenamiento ni los datos utilizados, ya que la model card se centra en el uso del pipeline y no en la arquitectura detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq-tiny (encoder-decoder para reconocimiento de texto, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; longitud maxima de linea: 30, 50 o 100 caracteres segun variante |
| Tipos de cuantizacion | FP32 (unica precision indicada en la model card) |
| Idiomas soportados | japones (ja) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx_data` separados) |

## Arquitectura y entrenamiento

La model card identifica el modelo como PARSeq-tiny, una red de reconocimiento de texto de tipo encoder-decoder. El pipeline espera una unica linea de texto como entrada, en orientacion horizontal; para texto vertical se rota la columna 90 grados en sentido antihorario antes de la inferencia, de modo que los caracteres quedan "tumbados", que es la orientacion con la que se entreno el modelo. La entrada es una imagen RGB redimensionada al tamano del modelo sin mantener el aspect ratio, escalada al rango -1..1 y en formato CHW con dimension de batch.

Las tres variantes comparten red y difieren solo en la resolucion de entrada y la longitud maxima de linea: `parseq-tiny_30.onnx` con `[1, 3, 24, 256]` y hasta 30 caracteres; `parseq-tiny_50.onnx` con `[1, 3, 24, 384]` y hasta 50 caracteres; y `parseq-tiny_100.onnx` con `[1, 3, 24, 768]` y hasta 100 caracteres. La salida son logits crudos de forma `[1, count + 1, 7142]`, un vector por caracter, con argmax por fila y parada en el indice 0 (fin de texto). El diccionario de caracteres ocupa los indices 1..7141 y se distribuye en `PARSeq-tiny/onnx/dictionary.txt`. La puntuacion de confianza es la media de la probabilidad softmax de los caracteres conservados.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto (OCR) en japones, tanto en lineas horizontales como en bloques verticales.
- Deteccion de bloques de texto vertical: el ejemplo divide la imagen en columnas por los huecos en blanco y las lee de derecha a izquierda.
- Seleccion automatica de variante segun la longitud de la linea: se empieza por la mas corta y se escala a la siguiente cuando la linea no cabe o el texto llena la capacidad.
- Salida con puntuacion de confianza por caracter (media de probabilidades softmax).
- Ejecucion en CPU o GPU mediante `onnxruntime` (con `onnxruntime-gpu` para GPU).
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, vision general).

## Casos de uso

- Digitalizacion de documentos japoneses escaneados: el pipeline procesa lineas horizontales y bloques verticales, por lo que es adecuado para formularios, cartas y publicaciones con maquetacion japonesa tradicional.
- Extraccion de texto de manga y comics: la lectura de columnas verticales de derecha a izquierda con separacion por huecos en blanco encaja con el formato de bocadillos y rotulos verticales.
- OCR en aplicaciones de movil o escritorio: al distribuirse en ONNX y ejecutarse con `onnxruntime`, puede integrarse en apps nativas sin depender de frameworks de deep learning completos.
- Procesamiento por lotes de archivos de imagen: el ejemplo `src/example.py` incluye preprocesado, inferencia y postprocesado, lo que facilita su incorporacion en scripts de conversion masiva.
- Indexacion y busqueda de archivos escaneados: la salida con confianza por caracter permite filtrar lineas de baja calidad antes de alimentar un indice de busqueda.
- Validacion de calidad de impresion o escaneo: las puntuaciones de confianza (en el ejemplo, valores cercanos a 0,99) sirven para detectar lineas mal escaneadas o rotadas incorrectamente.
- Pipelines de accesibilidad: conversion de texto impreso japones a texto digital para lectores de pantalla o subtitulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo muestra un ejemplo cualitativo con puntuaciones de confianza (0,997674, 0,999972 y 0,999093) sobre una imagen de prueba de texto vertical.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que la huella en memoria de cada variante es pequena y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser modelos ONNX de tamano reducido, cualquier GPU compatible con `onnxruntime-gpu` es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (GPU), con seleccion de provider, hilos y opciones de memoria mediante el helper incluido (`src/helper.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Nota practica de la model card: `onnxruntime` emite numerosos avisos `ScatterND` al cargar estos modelos, que el ejemplo silencia con `onnxruntime.set_default_logger_severity(3)`.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, el propio repositorio incluye tres variantes del mismo modelo (30, 50 y 100 caracteres) que actuan como alternativas entre si segun la longitud de linea:

| Variante | Entrada | Longitud maxima | Uso recomendado |
|---|---|---|---|
| parseq-tiny_30 | [1, 3, 24, 256] | 30 caracteres | Lineas cortas; primera opcion |
| parseq-tiny_50 | [1, 3, 24, 384] | 50 caracteres | Lineas medianas |
| parseq-tiny_100 | [1, 3, 24, 768] | 100 caracteres | Lineas largas |

## Limitaciones y advertencias

- Solo soporta japones; no hay evidencia de rendimiento en otros idiomas.
- Entrada restringida a una unica linea de texto por inferencia; los bloques verticales requieren el troceado en columnas que implementa el ejemplo.
- El texto vertical debe rotarse 90 grados en sentido antihorario antes de la inferencia, ya que el modelo se entreno con caracteres en esa orientacion.
- El redimensionado no conserva el aspect ratio, lo que puede distorsionar lineas con proporciones extremas.
- La seleccion de variante es heuristica (relacion ancho/alto frente al numero de caracteres menos 5) y puede requerir ajuste en casos limite.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio acreditar al autor.
- Riesgo de alucinacion en OCR: el modelo puede producir caracteres plausibles en imagenes degradadas; conviene usar la puntuacion de confianza como filtro.
- Los avisos `ScatterND` de `onnxruntime` al cargar los modelos son esperados y no indican un fallo.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones formales, lo que limita la evaluacion de riesgos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cimo001/ndl
- Imagen de prueba (texto vertical japones): https://github.com/cimo/One_workspace/blob/main/file/test/language/jp_vert_1.jpg
- Repositorio de workspace del autor: https://github.com/cimo/One_workspace
