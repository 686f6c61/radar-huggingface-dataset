# lansing/MegaDetector-V6-apa-rtdetr-c-ONNX-int8

## Resumen

MegaDetector V6 (variante `apa-rtdetr-c`) es un modelo de deteccion de objetos especializado en fauna salvaje, personas y vehiculos, desarrollado por el autor de Hugging Face `lansing` a partir del modelo MegaDetector V6. Esta ficha concreta corresponde a una exportacion a ONNX con cuantizacion INT8 del modelo base `lansing/MegaDetector-V6-apa-rtdetr-c-ONNX`, pensada para inferencia eficiente en entornos con recursos limitados.

El modelo se apoya en la arquitectura RT-DETR (Real-Time Detection Transformer) de `lyuwenyu`, un detector end-to-end libre de NMS con consultas de objeto aprendidas. La exportacion se ha realizado con la herramienta `megadetector-v6-engine` (revision `d65fe9f`) y ofrece 18 variantes de grafo segun el formato de entrada (uint8 NHWC o fp32 NCHW), la resolucion (320, 448 o 640) y el contrato de salida (`native`, `det` o `v9`).

Su relevancia radica en que permite desplegar un detector de fauna y actividad humana en camaras trampa y flujos de monitoring ecologico sobre CPU o GPU de gama baja, sin necesidad de frameworks de deep learning pesados, gracias al formato ONNX Runtime y a la cuantizacion INT8 con escalas calibradas para cada resolucion. No es un modelo de lenguaje: no genera texto ni razona, solo produce cajas y clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time Detection Transformer), transformer de deteccion end-to-end sin NMS |
| Parametros totales | no disponible (el repo pesa 1,7 GB e incluye 18 ficheros ONNX; no se indica el numero de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; resoluciones de entrada 320, 448 y 640 px) |
| Tipos de cuantizacion | INT8 QDQ: Conv en todo el grafo, Add y MaxPool solo en el backbone, cabezas de deteccion en float32, simetrica por tensor con colocacion region-input |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (18 variantes: uint8 NHWC y fp32 NCHW; salidas native, det y v9) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura RT-DETR propuesta por `lyuwenyu`, un detector de objetos basado en transformer que elimina la necesidad de supresion no maxima (NMS) mediante consultas de objeto aprendidas y coincidencia hungara durante el entrenamiento. La variante `c` corresponde a la escala compacta de la familia RT-DETR. El espacio de clases es reducido a tres: `0=animal`, `1=person`, `2=vehicle`, lo que es coherente con el proposito de MegaDetector en camaras trampa (detectar fauna y actividad humana/vehicular en imagenes de campo).

La exportacion ONNX cuantiza a INT8 las capas convolucionales en todo el grafo y restringe la cuantizacion de operaciones Adicionales (Add y MaxPool) al backbone, dejando las cabezas de deteccion en float32 para preservar la precision de las cajas. La cuantizacion es simetrica por tensor con colocacion region-input. Las escalas se incluyen empaquetadas a 640 px y se recalculan a partir del conjunto de calibracion para 320 y 448 px. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens (no aplica), ni si se empleo RLHF/DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes con tres clases: animal, person y vehicle.
- Deteccion end-to-end sin NMS (contrato RT-DETR nativo con `pred_logits` y `pred_boxes`).
- Tres contratos de salida: `native` (dos tensores), `det` (formato `[1, 300, 6]` con coordenadas en pixeles de entrada y clase) y `v9` (layout estilo YOLOv9, `[1, 7, 300]`).
- Dos formatos de entrada: `uint8-nhwc` (pixeles crudos 0-255, `[1, S, S, 3]`) y `fp32-nchw` (float32 en `[0, 1]`, `[1, 3, S, S]`).
- Tres resoluciones de entrada: 320, 448 y 640 px.
- Inferencia con ONNX Runtime, sin dependencias de frameworks de entrenamiento.
- Capacidades multilingues: no aplica (modelo de vision).
- Tool calling, agentes y razonamiento multi-paso: no aplica.

## Casos de uso

- Analisis de camaras trampa en proyectos de conservacion: el modelo detecta animales y personas en imagenes de campo; la salida `det` con coordenadas en pixeles de entrada facilita el filtrado de imagenes vacias antes de revision humana.
- Monitoring de presencia humana y vehicular en espacios naturales: las clases `person` y `vehicle` permiten alertar de intrusiones o actividad en areas protegidas.
- Clasificacion y recuento de fauna en grandes volumenes de imagenes: el formato `v9` (layout YOLOv9) se integra directamente en pipelines existentes de deteccion basados en ese contrato.
- Despliegue en dispositivos perifericos o CPU: la variante INT8 uint8-NHWC a 320 px reduce el coste computacional y permite ejecutar inferencia en Raspberry Pi o mini-PC sin GPU, gracias a ONNX Runtime.
- Preprocesado de datasets ecologicos en la nube: la variante fp32-NCHW a 640 px ofrece mayor fidelidad para tareas de anotacion semi-automatica y generacion de etiquetas.
- Integracion en servicios de gestion de infraestructuras lineales (carreteras, tendidos): la deteccion de vehiculos y personas sobre imagenes aereas o de campo puede alimentar alertas operativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo pesa 1,7 GB por incluir 18 grafos ONNX, pero cada fichero individual es sustancialmente menor (ver `manifest.json` para tamano por fichero). Un grafo INT8 de RT-DETR escala `c` se puede ejecutar tipicamente en menos de 1 GB de RAM/VRAM.
- GPU recomendadas: no se especifican. Cualquier GPU con soporte de ONNX Runtime CUDA o TensorRT deberia poder ejecutar los grafos, al tratarse de un modelo compacto.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con ONNX Runtime CUDA o incluso en CPU, aunque no se confirman cifras.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML, OpenVINO), integracion en pipelines Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Clases | Licencia | Formato |
|---|---|---|---|---|---|
| MegaDetector V6 apa-rtdetr-c ONNX INT8 (esta ficha) | no disponible | 320 / 448 / 640 px | animal, person, vehicle | apache-2.0 | ONNX INT8 |
| MegaDetector V6 apa-rtdetr-c ONNX (base, sin cuantizar) | no disponible | 320 / 448 / 640 px | animal, person, vehicle | apache-2.0 | ONNX |
| RT-DETR upstream (`lyuwenyu/RT-DETR`) | depende de la escala (r50, etc.) | configurable | COCO 80 clases | apache-2.0 | PyTorch |
| MegaDetector (versiones anteriores, no V6) | no disponible | variable | animal, person, vehicle | no disponible en la fuente proporcionada | varía |

No se dispone de mas datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta tres clases (`animal`, `person`, `vehicle`); no identifica especies ni otros objetos.
- Las cabezas de deteccion permanecen en float32 mientras el backbone y las convoluciones estan en INT8, por lo que la ganancia de rendimiento es parcial y la precision puede degradarse respecto al modelo base sin cuantizar; no se han publicado metricas de validacion que cuantifiquen esta perdida.
- Las escalas de cuantizacion se recalcularon con un conjunto de calibracion para 320 y 448 px; pueden aparecer diferencias de precision entre resoluciones.
- Riesgo de alucinacion de detecciones falsas en imagenes con condiciones adversas (baja luz, oclusion, dominio distinto al de entrenamiento); no se dispone de datos sobre el dominio de entrenamiento ni sobre estudios de falsos positivos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base proviene de RT-DETR (Apache 2.0) y de MegaDetector; se recomienda verificar la compatibilidad de licencias en la cadena de dependencias antes de uso productivo.
- El repo no incluye idiomas soportados (no aplica) ni una model card extendida con datos de entrenamiento; la documentacion se limita al README y al `manifest.json`.
- Al ser un modelo recien creado (24-12-2026) con 0 descargas y 0 likes, no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-c-ONNX-int8
- Modelo base: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-c-ONNX
- Upstream RT-DETR: https://github.com/lyuwenyu/RT-DETR
- Exportador megadetector-v6-engine: https://github.com/lansing/megadetector-v6-engine (revision `d65fe9f`)
- Fichero de manifiesto con tamanos y validacion: `manifest.json` dentro del repositorio
