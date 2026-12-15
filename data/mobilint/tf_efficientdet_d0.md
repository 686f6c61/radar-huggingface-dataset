# mobilint/tf_efficientdet_d0

## Resumen

`tf_efficientdet_d0` es una exportación del detector de objetos EfficientDet-D0 (la variante más pequeña de la familia EfficientDet de Google Brain) publicada por Mobilint en su formato propietario MXQv7, orientado a la aceleradora ARIES-RB de la compañía. El modelo original procede del repositorio `rwightman/efficientdet-pytorch` y se ha convertido a un artefacto compilado y verificado con la toolchain interna de Mobilint, no a pesos de entrenamiento en PyTorch o safetensors.

El artefacto pesa 9.178.352 bytes (aproximadamente 9,2 MB), lo que corresponde a una red de detección muy compacta pensada para inferencia en el borde. La model card reporta una precisión de mAP@[.50:.95] de 0,33663 sobre las 5.000 imágenes de validación de COCO (`coco/val2017/all`) con una retención del 98,56 % respecto al modelo de referencia, lo que indica que la cuantización y compilación a MXQ apenas degradan la precisión.

Su relevancia es acotada pero clara: no es un modelo para desarrolladores que quieran hacer fine-tuning o ejecutarlo en GPU de propósito general, sino un binario de inferencia listo para desplegar en hardware ARIES-RB de Mobilint con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-D0 (detector one-stage con backbone EfficientNet-B0 y BiFPN) |
| Parametros totales | no disponible en la ficha (EfficientDet-D0 original: ~3,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint; no se distribuyen safetensors ni GGUF) |

## Arquitectura y entrenamiento

EfficientDet-D0 es un detector de objetos one-stage que combina un backbone EfficientNet-B0 con una red de fusión de características bidireccional (BiFPN) y cabezas de predicción compartidas para clasificación y regresión de cajas. La variante D0 es la de menor coste computacional de la familia, con una resolución de entrada típica de 512×512 y alrededor de 3,9 millones de parámetros en la implementación original de referencia.

La información disponible no detalla el proceso de entrenamiento del modelo original (número de tokens o imágenes, composición del dataset, uso de técnicas como AutoML o data augmentation). El artefacto publicado por Mobilint es el resultado de compilar y verificar el modelo con su toolchain (`2ce0bc8a4676`) en la release 1.5.1, con run `20261205T091500Z-afdaf24e`. El esquema de inferencia compilado es `all` y se soportan cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, que probablemente corresponden a distintas configuraciones de paralelismo o agregación de lotes en la NPU ARIES-RB, aunque la ficha no detalla su semántica exacta.

## Capacidades

- Detección de objetos en imágenes (bounding boxes con clase y puntuación de confianza) sobre las 80 categorías de COCO.
- Inferencia optimizada para la aceleradora ARIES-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de ejecución compilados (`single`, `multi`, `global4`, `global8`) para adaptar el despliegue al hardware disponible.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo de pensamiento ni de componentes de audio o lenguaje.

## Casos de uso

- Detección de objetos en dispositivos de borde con acelerador ARIES-RB: el modelo está compilado específicamente para esa NPU y su tamaño de 9,2 MB permite cargarlo en memoria de forma inmediata en sistemas embebidos con recursos limitados.
- Vigilancia y análisis de vídeo en tiempo real: con mAP@[.50:.95] de 0,337 sobre COCO y un coste computacional bajo (EfficientDet-D0), es adecuado para pipelines de detección continua donde el throughput importa más que la precisión máxima.
- Automatización industrial y control de calidad: detección de piezas, defectos o presencia de objetos en líneas de producción, aprovechando los modos `multi` o `global4`/`global8` para procesar varios fotogramas o regiones en paralelo.
- Sistemas de conteo y aforo: detección de personas u objetos en cámaras fijas, donde la ventana de contexto no aplica y el modelo puede ejecutarse de forma continua en hardware de bajo consumo.
- Robótica y vehículos autónomos ligeros: percepción básica de obstáculos o peatones en plataformas con NPU dedicada, integrando el artefacto MXQ directamente en el runtime de Mobilint.
- Prototipado de pipelines de visión en entornos Mobilint: validación de la toolchain y del formato MXQv7 antes de escalar a variantes mayores de EfficientDet (D1-D7) o a modelos propios.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP@[.50:.95] | 0,33663 | COCO val2017 (5.000 muestras) | Release check 1.5.1, run `20261205T091500Z-afdaf24e` |
| Retención de mAP@[.50:.95] | 98,56 % | COCO val2017 | Respecto al modelo de referencia previo a la compilación |
| Protocolo de evaluación | `coco/coco-bbox-map@1` | COCO val2017 | `evaluation_set`: `coco/val2017/all` |
| SHA-256 del artefacto | `ae8468fa342efd853b12755d3fb0f41808082317b3eb23e446dffe83bf6313b7` | — | 9.178.352 bytes |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, latencia, throughput o comparativas con otras variantes de EfficientDet).

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto ocupa 9,2 MB en disco; el consumo en memoria durante la inferencia no está detallado, pero por el tamaño del modelo (EfficientDet-D0, ~3,9 M de parámetros en su versión original) es del orden de decenas de MB.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está compilado para la NPU ARIES-RB de Mobilint y no se distribuyen pesos en formatos ejecutables en GPU de propósito general (no hay safetensors, GGUF ni ONNX en el repositorio, pese a la etiqueta `onnx`).
- Compatibilidad con GPU consumer: no disponible; el formato MXQv7 es propietario y requiere el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB con los modos `single`, `multi`, `global4` y `global8`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector de objetos).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@[.50:.95] COCO | Licencia | Formato |
|---|---|---|---|---|---|
| tf_efficientdet_d0 (Mobilint) | ~3,9 M (original) | 512×512 (típico) | 0,33663 | Apache 2.0 | MXQv7 |
| EfficientDet-D0 (referencia original) | ~3,9 M | 512×512 | ~0,335 (referencia pública) | Apache 2.0 | PyTorch / TF |
| EfficientDet-D1 | ~6,6 M | 640×640 | ~0,391 (referencia pública) | Apache 2.0 | PyTorch / TF |
| YOLOv5s | ~7,2 M | 640×640 | ~0,37 (referencia pública) | GPL-3.0 / AGPL | PyTorch / ONNX |

Los valores de referencia de EfficientDet-D0, D1 y YOLOv5s son aproximados y provienen de las publicaciones originales; no se han verificado contra la información proporcionada en esta ficha. La comparativa relevante es que el artefacto de Mobilint mantiene prácticamente la precisión del EfficientDet-D0 original (98,56 % de retención) pero sacrifica portabilidad: solo se ejecuta en hardware ARIES-RB.

## Limitaciones y advertencias

- El formato MXQv7 es propietario de Mobilint: el modelo no es ejecutable en GPU, CPU ni en otros aceleradores sin la toolchain y el runtime de la compañía.
- No se distribuyen pesos en safetensors, GGUF ni ONNX, pese a que la etiqueta del repositorio incluye `onnx`; no es posible hacer fine-tuning ni inspeccionar los pesos con herramientas estándar.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni riesgos de alucinación (no aplica a un detector, pero sí el riesgo de falsos positivos y negativos en clases poco representadas de COCO).
- La precisión reportada (0,337 mAP) es la de un detector de gama baja; para aplicaciones que requieran detección de objetos pequeños o clases raras puede ser insuficiente frente a variantes mayores (D1-D7) o detectores más modernos.
- No hay información sobre latencia, throughput ni consumo energético en ARIES-RB, datos críticos para evaluar su idoneidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue efectivo está condicionado por la disponibilidad del hardware y el runtime de Mobilint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB pese a que el artefacto pesa 9,2 MB; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_d0
- Repositorio de referencia del modelo original: https://github.com/rwightman/efficientdet-pytorch
- Carpeta del artefacto en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_d0
