# Gabriel/htr-finders-onnx

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino dos modelos de segmentación de imágenes convertidos a ONNX para su ejecución en navegador: `lines.onnx` (42 MB), que detecta líneas de texto manuscrito sobre una página completa, y `regions.onnx` (102 MB), que detecta regiones de texto. Ambos derivan de modelos publicados por Riksarkivet (Archivo Nacional de Suecia) y forman parte del proyecto ra-atr, donde actúan como etapa de localización previa a un modelo de reconocimiento de líneas (HTR, handwritten text recognition).

El valor práctico del repositorio es que empaqueta modelos entrenados para documentos históricos en un formato portable (ONNX Runtime) con entradas y salidas documentadas de forma explícita, de modo que pueden integrarse en pipelines de HTR o ejecutarse íntegramente en el cliente sin GPU dedicada. `lines.onnx` proviene de `Riksarkivet/yolo26s-handwritten-lines-2` (versión 1.0.0, exportado con Ultralytics) y `regions.onnx` de `Riksarkivet/rtmdet_regions`; la conversión no modifica lo aprendido por los modelos originales.

La relevancia es acotada pero clara para proyectos de digitalización de patrimonio documental: permite construir un buscador o visor de archivística en el navegador con segmentación de líneas y regiones, sin depender de infraestructura de servidor. El autor declara una licencia mixta (MIT y CC BY 4.0) que refleja la procedencia distinta de cada modelo, e incluye una advertencia relevante sobre Ultralytics y su licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de detección/segmentación de instancias exportadas a ONNX: YOLO (Ultralytics) para `lines.onnx` y RTMDet para `regions.onnx` |
| Parametros totales | No disponible (el tamaño del repo es de 0,1 GB: `lines.onnx` 42 MB y `regions.onnx` 102 MB) |
| Parametros activos | No se trata de un modelo MoE |
| Longitud de contexto | No aplica (modelo de visión); entradas fijas de 1024x1024 para líneas y 640x640 para regiones |
| Tipos de cuantizacion | No disponible (el tag `base_model:quantized` aparece en los metadatos del repo, pero la model card no describe cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT y CC BY 4.0 (`mit-and-cc-by-4.0`); la tarjeta advierte que el original de `lines.onnx` fue entrenado con Ultralytics, que impone AGPL-3.0 |
| Formato de pesos | ONNX (ejecutado con onnxruntime) |

Detalle de entradas y salidas declarado en la model card:

| Modelo | Entrada | Salidas |
|---|---|---|
| `lines.onnx` | `images` [1, 3, 1024, 1024], RGB en rango 0-1, página centrada en un cuadrado gris (128) | `output0` [1, 37, 21504] (centro, ancho, altura, confianza y 32 números de máscara por caja); `output1` [1, 32, 256, 256] (máscaras) |
| `regions.onnx` | `image` [1, 3, 640, 640], rango 0-1, página en la esquina superior izquierda de un cuadrado gris (114) | `cls_scores` [1, 8400, 80] (solo se usa la primera clase, antes de sigmoid); `bbox_preds` [1, 8400, 4] (desplazamientos izquierda, arriba, derecha y abajo a pasos de 8, 16 y 32 píxeles) |

## Arquitectura y entrenamiento

`lines.onnx` es la exportación a ONNX de `Riksarkivet/yolo26s-handwritten-lines-2` (versión 1.0.0), un detector YOLO de la familia Ultralytics orientado a segmentación de instancias, como indica la salida dual con cajas y máscaras de 32 canales. La exportación se realizó con `export_line_finder.py`, del repositorio AI-Riksarkivet/ra-atr. La model card no detalla el conjunto de datos original, el número de pasos de entrenamiento ni funciones de pérdida; el resultado es un detector de líneas manuscritas sobre páginas completas, con un preprocesado concreto (página centrada sobre cuadrado gris 128) que debe respetarse en inferencia.

`regions.onnx` es la conversión de `Riksarkivet/rtmdet_regions`, correspondiente a una arquitectura RTMDet de detección. El autor de la conversión no documentó el proceso, y la tarjeta solo afirma que los pesos no tocados por la conversión coinciden número a número con el original. La salida de puntuaciones tiene capacidad para 80 clases, aunque en la práctica solo se consume la primera, lo que sugiere un consumo volcado al dominio de regiones de texto en el fine-tuning del modelo original. No se documenta evaluación ni el número de datos de entrenamiento.

## Capacidades

- Detección y segmentación de líneas de texto manuscrito sobre una página completa (`lines.onnx`), con cajas y máscaras de instancia a resolución 1024x1024.
- Detección de regiones de texto (`regions.onnx`) a resolución 640x640, con una única clase considerada (la primera de las 80 disponibles).
- Ejecución en navegador mediante ONNX Runtime y ejecución en CPU sin requisito de GPU documentado.
- Integración como etapa "finder" en pipelines de reconocimiento de escritura manuscrita histórica: localizar regiones y líneas antes de pasar cada línea a un modelo de lectura.
- Manejo de solapamientos de cajas: la tarjeta advierte explícitamente de que las cajas que se solapan deben resolverse a posteriori (postprocesado tipo NMS a cargo del usuario).
- No dispone de generación de texto, tool calling, razonamiento, multilingüismo ni capacidades de audio: no es un modelo generativo.

## Casos de uso

- Visor web de documentos históricos con segmentación en cliente: al ejecutarse con ONNX Runtime en el navegador, permite resaltar regiones y líneas sobre manuscritos escaneados sin subir imágenes a un servidor, reduciendo costes y mejorando la privacidad de fondos documentales.
- Pipeline de HTR en archivos y bibliotecas: el flujo habitual es aplicar `regions.onnx` para acotar zonas y `lines.onnx` para extraer líneas individuales, que luego se recortan y envían a un modelo de reconocimiento de texto manuscrito; encaja con el proyecto ra-atr.
- Indexación y búsqueda de fondos manuscritos: la segmentación previa de líneas permite alimentar un OCR/HTR y construir índices de texto, habilitando búsqueda sobre documentos de archivo no transcritos.
- Preprocesado reproducible offline en estaciones de trabajo modestas: al ser ONNX y no requerir GPU, se puede procesar un lote de digitalizaciones en un portátil, con las entradas normalizadas (0-1, relleno gris definido) documentadas en la tarjeta.
- Investigación en restauración y detección de texto posterior en documentos deteriorados: las máscaras de `output1` permiten ajustar visualizaciones y experimentar con posprocesado de máscaras solapadas sin reentrenar los modelos.
- Integración en herramientas de transcripción colaborativa: servir las coordenadas de las líneas a un editor de transcripciones para que los voluntarios naveguen la transcripción sincronizada con la imagen.
- Comparación de enfoques de segmentación (YOLO frente a RTMDet) sobre el mismo corpus: al exponer ambos en el mismo formato de entrada salida controlado, facilita protocolos de evaluación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas (mAP, IoU, precisión/recall de detección) ni datos de latencia o throughput. Cualquier cifra de rendimiento deberá obtenerse midiendo sobre el corpus propio.

## Requisitos de hardware

- VRAM: no aplica para ejecución en CPU; para inferencia en GPU no hay requisitos documentados. Los tamaños de archivo (42 MB y 102 MB) indican que el modelo completo cabe holgadamente en cualquier GPU moderna, incluso en tarjetas de gama baja.
- GPU recomendadas: no disponibles en la información proporcionada; con el tamaño de los archivos, cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) o incluso una RTX 3060 en adelante sería suficiente.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU consumer actual, aunque el uso previsto por el autor es en navegador/CPU.
- Despliegue: ONNX Runtime (web, Python, C++ y otros bindings); no se mencionan conversiones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponible. Las entradas son fijas (1024x1024 y 640x640), por lo que la latencia será acotada y predecible, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gabriel/htr-finders-onnx (este repo) | YOLO + RTMDet convertidos a ONNX para segmentación HTR | 42 MB y 102 MB | 1024x1024 y 640x640 | MIT y CC BY 4.0, con aviso sobre AGPL-3.0 de Ultralytics | ONNX Runtime, navegador |
| Riksarkivet/yolo26s-handwritten-lines-2 | YOLO original de líneas manuscritas | No disponible | No disponible | CC BY 4.0 según la tarjeta citada | PyTorch/Ultralytics |
| Riksarkivet/rtmdet_regions | RTMDet original de regiones de texto | No disponible | No disponible | MIT según la tarjeta citada | No disponible |
| Alternativas genéricas de detección de texto (no disponibles en la búsqueda) | No disponible | No disponible | No disponible | No disponible | No disponible |

La búsqueda web devuelta para el autor "Gabriel" no arroja información sobre modelos comparables; todos los resultados son páginas sobre el nombre propio y sobre el ángel Gabriel. Por tanto, no hay comparativa cuantitativa de rendimiento con otros modelos de la misma tarea en la información disponible.

## Limitaciones y advertencias

- Preprocesado rígido: `lines.onnx` exige la página centrada sobre un cuadrado gris de valor 128 a 1024x1024 y `regions.onnx` exige la página en la esquina superior izquierda sobre gris 114 a 640x640; no respetarlo degrada la detección.
- Postprocesado obligatorio: las cajas que se solapan deben resolverse manualmente, y en `regions.onnx` la salida de puntuaciones tiene 80 clases de las que solo se usa la primera, antes de aplicar sigmoid.
- Procedencia incompletamente documentada: el autor de la conversión de `regions.onnx` no registró el origen ni el procedimiento, y la verificación se limita a la coincidencia numérica de los pesos no alterados.
- Licencia con ambigüedad relevante para producción: la tarjeta declara MIT y CC BY 4.0, pero advierte de que `lines.onnx` proviene de un entrenamiento con Ultralytics, que inyecta AGPL-3.0; debe revisarse antes de un uso comercial o distribuido.
- Datos de entrenamiento no disponibles: no se documenta el corpus de procedencia de los modelos originales, por lo que no puede evaluarse el sesgo de dominio (caligrafías, idiomas, épocas, tipos de soporte) antes de desplegarlos.
- Sin métricas publicadas: no hay mAP ni precisión/recall en la tarjeta; solo un benchmark propio valida el uso en producción.
- No es un modelo de texto: no traduce, no genera ni reconoce caracteres; solo delimita regiones y líneas. La transcripción requiere un modelo HTR independiente.
- Tamaño del repositorio pequeño (0,1 GB) y repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema mínimo, poca validación por terceros y riesgo de que no haya mantenimiento continuo.
- Idiomas: no disponibles en los metadatos; los modelos originales son del Archivo Nacional de Suecia y se orientan a manuscritos históricos suecos, extremo que habrá que validar en cada caso.

## Enlaces

- [Modelo en Hugging Face: Gabriel/htr-finders-onnx](https://huggingface.co/Gabriel/htr-finders-onnx)
- [Sección de procedencia y licencias de la model card](https://huggingface.co/Gabriel/htr-finders-onnx#where-they-come-from)
- [Modelo original de líneas: Riksarkivet/yolo26s-handwritten-lines-2](https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-2)
- [Modelo original de regiones: Riksarkivet/rtmdet_regions](https://huggingface.co/Riksarkivet/rtmdet_regions)
- [Proyecto ra-atr (AI-Riksarkivet)](https://github.com/AI-Riksarkivet/ra-atr)
- [Script de exportación export_line_finder.py](https://github.com/AI-Riksarkivet/ra-atr/tree/main/tools/export-line-finder)
- [Ultralytics](https://github.com/ultralytics/ultralytics)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Licencia MIT](https://opensource.org/license/mit)
