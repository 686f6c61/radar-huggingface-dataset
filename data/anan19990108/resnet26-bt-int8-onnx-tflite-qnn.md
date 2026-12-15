# anan19990108/resnet26-bt-int8-onnx-tflite-qnn

## Resumen

ResNet26-bt INT8 (ONNX / TFLite / QNN) es un paquete de artefactos cuantizados a 8 bits del clasificador de imágenes `timm/resnet26.bt_in1k`, publicado por el usuario anan19990108. El modelo original es una ResNet de 26 capas entrenada sobre ImageNet-1k con receta "bt" (Bag of Tricks) de la librería `timm`, y clasifica recortes RGB de 224x224 píxeles en 1.000 clases de ImageNet. La aportación de este repositorio no es un modelo nuevo, sino tres formatos de despliegue listos para producción: ONNX, TFLite y un contexto nativo QNN para el HTP de Qualcomm.

La relevancia práctica está en la cuantización W8A8 con E/S de bytes (en lugar de fronteras en coma flotante), que reduce la latencia p95 entre un 19,6 % y un 23,8 % frente a una referencia reconstruida con el cuantizador por defecto de Qualcomm AI Hub, manteniendo una pérdida de precisión inferior a 1 punto porcentual respecto al modelo FP32. El paquete está orientado a inferencia en el borde (edge), concretamente en el SoC QCS8550 con Linux aarch64 y QAIRT 2.47.0.260601114230, aunque los artefactos ONNX y TFLite también funcionan en CPU.

El repositorio es pequeño (alrededor de 15,5 MiB por artefacto), tiene licencia Apache-2.0 y presenta un uso muy bajo (69 descargas, 0 likes), lo que sugiere un proyecto experimental o de nicho más que un modelo ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet de 26 capas (CNN convolucional, familia ResNet con receta "Bag of Tricks" de timm) |
| Parametros totales | No disponible en la información proporcionada (el artefacto INT8 pesa 15,51 MiB en ONNX, 15,68 MiB en TFLite y 15,49 MiB en QNN) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite y contexto QNN (context.bin para HTP) |
| Entrada | Imagen RGB 224x224; NCHW para ONNX/nativo, NHWC con signo para TFLite; píxeles en bruto con normalización incluida en el modelo |
| Salida | Top-5 de IDs de clase, etiquetas y probabilidades de clase cuantizadas |
| Modelo base | timm/resnet26.bt_in1k (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base es `timm/resnet26.bt_in1k`, una ResNet de 26 capas entrenada sobre ImageNet-1k con la receta "bt" (Bag of Tricks) de la librería `timm`. Se trata de una red convolucional clásica con conexiones residuales, sin mecanismos de atención ni arquitecturas híbridas. El repositorio no documenta el número de épocas, el tamaño del dataset de entrenamiento ni si hubo técnicas de aumento de datos específicas más allá de lo que implica la receta "bt" de `timm`.

La innovación técnica de este repositorio reside en la cuantización y el empaquetado para despliegue. Los tres formatos (ONNX, TFLite y QNN) usan pesos y activaciones de 8 bits, con E/S de bytes en lugar de fronteras en coma flotante, y la normalización está incorporada dentro del grafo del modelo. El contexto QNN está compilado específicamente para el HTP del QCS8550 (Linux aarch64, QAIRT 2.47.0.260601114230). El autor indica que la referencia de comparación se reconstruyó desde el mismo checkpoint con el cuantizador W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes, y que no es un modelo publicado por Qualcomm.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224 píxeles.
- Inferencia en tres formatos: ONNX (CPU ONNX Runtime; Linux QNN EP), TFLite (CPU LiteRT; Linux QNN delegate) y contexto nativo QNN (QCS8550 HTP).
- Normalización integrada en el modelo: la entrada son píxeles RGB en bruto, sin preprocesado externo de media/desviación.
- Salida con Top-5 de IDs de clase, etiquetas y probabilidades de clase cuantizadas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con Qualcomm QCS8550: el contexto QNN nativo permite ejecutar inferencia en el HTP con latencia p95 de 2,351 ms (incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5), lo que lo hace adecuado para cámaras inteligentes, robots o terminales industriales con ese SoC.
- Pipelines de visión en CPU sin GPU: los artefactos ONNX y TFLite funcionan en CPU con ONNX Runtime y LiteRT respectivamente, con latencias p95 de 1,147 ms y 1,034 ms en el entorno medido, útiles para servidores modestos o sistemas embebidos Linux.
- Moderación o etiquetado automático de contenido visual: con un modelo de 15,5 MiB y inferencia en milisegundos, se puede desplegar en flotas de dispositivos para preetiquetar imágenes antes de un filtrado más fino.
- Prototipado rápido de clasificadores: al incluir la normalización en el grafo y E/S de bytes, se simplifica la integración en aplicaciones móviles o de escritorio que ya usan TFLite u ONNX Runtime.
- Benchmarking de cuantización: el repositorio documenta métricas de precisión y latencia frente a FP32 y frente a una referencia W8A8, lo que lo convierte en un caso de estudio útil para evaluar el impacto de la cuantización en modelos ResNet pequeños.
- Clasificación en tiempo real en cámaras IP o sistemas de videovigilancia con SoC Qualcomm: la latencia sub-3 ms por imagen (sin contar E/S de fichero) permite procesar múltiples flujos de vídeo en un solo dispositivo.
- Integración en aplicaciones móviles Android mediante TFLite: el formato TFLite con entrada NHWC con signo y normalización interna reduce el código de preprocesado en la app.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesado para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 62,15 % / 83,63 % | 61,88 % / 83,47 % | 61,88 % / 83,47 % | 61,88 % / 83,47 % |
| disjoint | 3.902 | 70,84 % / 90,85 % | 70,58 % / 90,47 % | 70,58 % / 90,47 % | 70,58 % / 90,47 % |
| topimages-confirm | 3.869 | 80,87 % / 95,81 % | 81,03 % / 95,74 % | 81,03 % / 95,74 % | 81,03 % / 95,74 % |

La pérdida relativa de cada ruta cuantizada respecto a FP32 es inferior a 1 punto porcentual. El autor advierte de que el preprocesado difiere de los benchmarks del publicador/paper, que el solapamiento con el preentrenamiento es desconocido y que no se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; tiempo extremo a extremo con decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto; 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo):

| Runtime | p95 de referencia por defecto (ms) | p95 de este modelo (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,504 | 1,147 | 23,8 % |
| tflite | 1,287 | 1,034 | 19,6 % |
| nativo | 2,989 | 2,351 | 21,3 % |

La referencia se reconstruyó desde el mismo checkpoint con el W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración existente de 400 imágenes; no es un modelo publicado por Qualcomm. La referencia mantiene E/S en coma flotante, mientras que este modelo usa E/S de bytes. La precisión de la referencia se comprobó en 500 imágenes de diagnóstico; los tres conjuntos de precisión mayores comparan este modelo con FP32.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 15,5 MiB por artefacto en disco; el consumo en memoria en tiempo de ejecución no está documentado, pero por el tamaño del modelo es del orden de decenas de MiB, apto para dispositivos con recursos muy limitados.
- GPU recomendadas: no aplica GPU de escritorio; el contexto QNN está compilado para el HTP del Qualcomm QCS8550. Los artefactos ONNX y TFLite se ejecutan en CPU (ONNX Runtime, LiteRT) y en el QNN EP/delegate de Linux.
- Cabe en GPU de consumo: no aplica (modelo de visión de borde; no se documenta ejecución en GPU de consumo).
- Opciones de despliegue: ONNX Runtime (CPU y Linux QNN EP), LiteRT/TFLite (CPU y Linux QNN delegate), y ejecución nativa QNN con `qnn-net-run`, `libQnnHtp.so` y librerías de runtime/DSP del objetivo (suministradas por separado).
- Entorno de referencia: Python 3.12 en host Linux para los ejemplos; el objetivo nativo requiere Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia y throughput estimados: p95 de 1,147 ms (ONNX), 1,034 ms (TFLite) y 2,351 ms (nativo) en QCS8550 HTP, según las condiciones de medición descritas. El throughput no se publica explícitamente, pero la latencia sub-3 ms por imagen implica cientos de imágenes por segundo en un solo flujo secuencial.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información proporcionada. El propio repositorio solo compara el modelo cuantizado con su versión FP32 y con una referencia W8A8 reconstruida desde el mismo checkpoint, no con otros clasificadores. Como referencia de categoría, el modelo base `timm/resnet26.bt_in1k` es una ResNet de 26 capas para ImageNet-1k, pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas como ResNet-18, ResNet-34 o MobileNetV3 en la información disponible.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo de propósito general ni de visión generativa.
- La precisión se evaluó en splits de ImageNetV2, no en la validación completa de ImageNet-1k, y el preprocesado difiere de los benchmarks del publicador/paper.
- El solapamiento entre los datos de evaluación y el preentrenamiento del modelo base es desconocido, por lo que las cifras de precisión deben interpretarse con cautela.
- La comparación de latencia frente a la referencia W8A8 de Qualcomm AI Hub no aísla algoritmos de cuantización: compara artefactos desplegables con distintos presupuestos de optimización local.
- El contexto QNN nativo está compilado para una versión concreta de QAIRT (2.47.0.260601114230) y para el HTP del QCS8550; no es portable a otros SoC o versiones de runtime sin recompilación.
- Las librerías de runtime y DSP del objetivo (`qnn-net-run`, `libQnnHtp.so` y dependencias) se suministran por separado y no forman parte del repositorio.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas WordNet tienen su propia licencia (recogida en `THIRD_PARTY_LICENSES.txt`), que debe revisarse antes de uso comercial.
- El repositorio tiene un uso muy bajo (69 descargas, 0 likes) y no hay evidencia de mantenimiento continuado ni de soporte de la comunidad.
- No se documentan sesgos del modelo base ni riesgos de alucinación (no aplica a un clasificador), pero sí debe considerarse el sesgo inherente de ImageNet-1k en las clases y su distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet26.bt_in1k
- Checkpoint original (pinned): https://huggingface.co/timm/resnet26.bt_in1k/resolve/76ee10a47c8d677cfce096a8ff2c813d0c29b739/model.safetensors
- README del modelo base (pinned): https://huggingface.co/timm/resnet26.bt_in1k/blob/76ee10a47c8d677cfce096a8ff2c813d0c29b739/README.md
- Artefacto ONNX: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Artefacto TFLite: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de comprobación: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
