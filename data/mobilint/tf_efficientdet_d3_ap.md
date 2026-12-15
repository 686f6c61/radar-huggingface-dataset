# mobilint/tf_efficientdet_d3_ap

## Resumen

`tf_efficientdet_d3_ap` es un modelo de deteccion de objetos EfficientDet-D3 publicado por mobilint en formato MXQv7, un formato propietario orientado a la compilacion y despliegue en el acelerador de inferencia Aries-RB de mobilint. El modelo procede del repositorio `rwightman/efficientdet-pytorch` y se distribuye como artefacto compilado y verificado ("release check") en lugar de como checkpoint de entrenamiento en PyTorch o safetensors.

El artefacto incluye una evaluacion reproducible sobre COCO val2017 (5000 muestras) con un mAP@[0.50:0.95] de 0,46802, junto con hashes SHA-256 de los datos de evaluacion y del propio archivo. El interes practico del repositorio es la reproducibilidad del pipeline de compilacion para Aries-RB, no la investigacion sobre arquitectura.

Es relevante para desarrolladores que integran deteccion de objetos en hardware de mobilint y necesitan un artefacto ya compilado con metricas verificadas y soporte para cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-D3 (familia EfficientNet + BiFPN, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); ONNX como tag de origen |
| Tamano del artefacto | 28.304.291 bytes (aproximadamente 28,3 MB) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `62e5354788867dcb8085cb107d59882cb5c285ebbd553f0b5016487e973b74f7` |

## Arquitectura y entrenamiento

El modelo corresponde a EfficientDet-D3, una arquitectura de deteccion de objetos de un solo estadio que combina un backbone EfficientNet con una red de fusion bidireccional ponderada (BiFPN) y cabezas de prediccion compartidas. EfficientDet-D3 emplea un backbone EfficientNet-B3 con escala de entrada de 896x896 en la configuracion canonica de la familia; no obstante, la model card no detalla la resolucion de entrada usada en el artefacto compilado.

No se proporciona informacion sobre el proceso de entrenamiento original (numero de tokens o imagenes, composicion del dataset, uso de tecnicas de aumento de datos o ajuste fino). El modelo proviene del repositorio `rwightman/efficientdet-pytorch`, que a su vez reimplementa los pesos originales de EfficientDet; el artefacto publicado por mobilint es el resultado de compilar esos pesos a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`) y ejecutar una verificacion de release (version 1.5.1, run `20261205T091500Z-cebd8519`). La innovacion tecnica destacable es la propia cadena de compilacion y verificacion: el JSON embebido en la model card registra hashes del conjunto de evaluacion, el esquema de inferencia (`all`) y el porcentaje de retencion de precision tras la compilacion (`retention_percent` de 98,22 % en mAP@[0.50:0.95]).

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras (bounding boxes) y clases COCO.
- Inferencia compilada para el acelerador Aries-RB de mobilint en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Evaluacion reproducible con protocolo `coco/coco-bbox-map@1` sobre `coco/val2017/all`.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo exclusivamente de vision.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje.
- No dispone de modo de vision-lenguaje, audio ni thinking mode.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos con acelerador Aries-RB: el artefacto MXQv7 esta compilado y verificado para ese hardware, por lo que puede desplegarse directamente sin pasar por un pipeline de conversion propio.
- Sistemas de videovigilancia y analitica de escenas: EfficientDet-D3 ofrece un equilibrio entre precision (mAP@[0.50:0.95] de 0,46802 en COCO val2017) y coste computacional adecuado para procesar flujos de video en el borde.
- Conteo y localizacion de objetos en lineas de produccion industrial: el modelo detecta las clases COCO, por lo que resulta util en escenarios donde los objetos de interes coinciden con dichas clases o se ha realizado un ajuste fino previo no documentado en esta ficha.
- Control de aforo y analisis de espacios publicos: la deteccion de personas y vehiculos (clases COCO) permite estimar ocupacion y flujo en camaras fijas.
- Validacion de pipelines de compilacion: el JSON embebido con hashes de datos, toolchain y porcentaje de retencion permite auditar que la version compilada mantiene la precision esperada antes de desplegarla en produccion.
- Benchmarking de hardware Aries-RB: los cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) permiten comparar latencia y throughput del acelerador bajo distintas configuraciones de paralelismo.
- Prototipado de sistemas de deteccion en entornos moviles o embebidos: el tamano reducido del artefacto (28,3 MB) facilita su inclusion en imagenes de contenedor o firmware.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Protocolo |
|---|---|---|---|---|
| mAP@[0.50:0.95] | 0,46802 | COCO val2017 | 5000 | coco/coco-bbox-map@1 |
| Retencion de precision tras compilacion | 98,22 % | COCO val2017 | 5000 | retention_percent.map50_95 |

Los resultados provienen del release check 1.5.1 (run `20261205T091500Z-cebd8519`, toolchain `2ce0bc8a4676`). No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP@0.50, latencia o throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto esta compilado para el acelerador Aries-RB de mobilint, no para GPU de proposito general, por lo que las estimaciones de VRAM en GPU no aplican directamente.
- GPU recomendadas: no disponible. El despliegue previsto es sobre hardware Aries-RB de mobilint.
- Compatibilidad con GPU consumer: no disponible. El formato MXQv7 es propietario y no se indica soporte para RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: runtime de mobilint para Aries-RB (libreria `mobilint`). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime en la informacion proporcionada.
- Latencia y throughput estimados: no disponible. La model card no publica tiempos de inferencia para ninguno de los cuatro modos (`single`, `multi`, `global4`, `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@[0.50:0.95] COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_efficientdet_d3_ap (mobilint) | no disponible | no aplica | 0,46802 (val2017, 5000 muestras) | Apache 2.0 | Hugging Face, formato MXQv7 |
| EfficientDet-D3 (referencia rwightman/efficientdet-pytorch) | no disponible en esta ficha | no aplica | no disponible en esta ficha | Apache 2.0 | GitHub |
| EfficientDet-D4 (referencia) | no disponible en esta ficha | no aplica | no disponible en esta ficha | Apache 2.0 | GitHub |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria (por ejemplo, YOLOv8, YOLOv9 o Faster R-CNN). La unica cifra verificable es el mAP@[0.50:0.95] de 0,46802 del artefacto compilado sobre COCO val2017.

## Limitaciones y advertencias

- El artefacto esta compilado en formato MXQv7, propietario de mobilint, y solo es ejecutable en el acelerador Aries-RB; no es portable a GPU de proposito general ni a runtimes estandar como ONNX Runtime o TensorRT.
- La model card no documenta sesgos conocidos del modelo; al entrenarse sobre COCO, hereda los sesgos de dicho conjunto (predominio de clases y escenas occidentales, infrarepresentacion de ciertas categorias).
- Riesgo de alucinacion en deteccion: como todo detector, puede producir falsos positivos en escenas con objetos parcialmente ocultos o con clases visualmente similares; no se publican curvas de precision-recall por clase.
- Limitaciones de contexto o idioma: no aplica, al ser un modelo de vision sin componente linguistico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el formato MXQv7 y el runtime de mobilint pueden estar sujetos a condiciones adicionales no detalladas en la model card.
- Caveat para produccion: el porcentaje de retencion de precision tras la compilacion es del 98,22 %, lo que implica una perdida de aproximadamente 1,78 puntos porcentuales respecto al modelo de referencia; debe validarse en el dominio concreto de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y ausencia de validacion por parte de la comunidad.
- No se documenta la resolucion de entrada ni el preprocesado exacto esperado por el artefacto compilado, lo que puede dificultar la integracion sin consultar el toolchain de mobilint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_d3_ap
- Repositorio de origen (efficientdet-pytorch): https://github.com/rwightman/efficientdet-pytorch.git
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_d3_ap
