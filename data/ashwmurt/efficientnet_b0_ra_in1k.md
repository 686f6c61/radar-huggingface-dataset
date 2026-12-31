# ashwmurt/efficientnet_b0_ra_in1k

## Resumen

EfficientNet-B0-RA-In1k es una red neuronal convolucional (CNN) de la familia EfficientNet-B0, entrenada sobre ImageNet-1k con la receta de data augmentation RandAugment. El modelo lo publica el usuario ashwmurt en Hugging Face como receta autónoma compatible con la CLI de Qualcomm AI Hub Models, partiendo de la implementación original de `timm/efficientnet_b0.ra_in1k`.

La relevancia de esta ficha no está en la arquitectura (que es un EfficientNet-B0 estándar de 2019), sino en el empaquetado: incluye artefactos ya compilados para ONNX, QNN_DLC y TFLITE listos para ejecutarse sobre NPU de chipsets Qualcomm Snapdragon, con métricas de precisión y latencia medidas en dispositivo (Galaxy S25 con Snapdragon 8 Elite y Dragonwing Q-8750). Resuelve el caso de uso de clasificación de imágenes en el edge con 19 MB de peso en float y 0,61 ms de inferencia.

El repositorio ocupa 0,1 GB, tiene licencia Apache-2.0 y pipeline `image-classification`. Es un modelo de backbone/visión, no un modelo de lenguaje, por lo que las filas de contexto, cuantización y parámetros activos de la tabla siguiente no aplican o no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNet-B0 (compound scaling, MBConv con Squeeze-and-Excitation) |
| Parametros totales | 5,3 M (valor de la implementacion estandar EfficientNet-B0; no detallado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; artefactos publicados solo en precision float (ONNX, QNN_DLC, TFLITE) |
| Idiomas soportados | no disponible (sin etiquetas de idioma; tarea de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (libreria pytorch); artefactos compilados ONNX, QNN_DLC y TFLITE en `release_assets/` |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red convolucional con compound scaling, que escala de forma equilibrada profundidad, anchura y resolucion de entrada. Los bloques MBConv incorporan convoluciones separables en profundidad y modulos de squeeze-and-excitation. El "RA" del nombre indica que el entrenamiento usa la receta RandAugment, y "In1k" que el conjunto de datos es ImageNet-1k (1000 clases).

No se dispone de datos sobre numero de epocas, tokens (no aplica), composicion del dataset mas alla de ImageNet-1k, ni sobre fases de RLHF/DPO (no aplicables a un clasificador de vision). El modelo card indica que la implementacion de referencia es `timm/efficientnet_b0.ra_in1k` y cita el paper original de EfficientNet (arXiv:1905.11946). La innovacion practica de esta publicacion es el pipeline de compilacion y perfilado con Qualcomm AI Hub Workbench sobre runtime de NPU.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Uso como backbone de extraccion de caracteristicas para modelos de vision mas complejos (deteccion, segmentacion, clasificacion transferida).
- Ejecucion en dispositivo sobre NPU Qualcomm via ONNX Runtime, QNN_DLC (Qualcomm AI Engine Direct) y LiteRT/TFLite.
- Perfilado y evaluacion en dispositivos Snapdragon hospedados en la nube mediante AI Hub Workbench.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision-lenguaje ni audio.

## Casos de uso

- Clasificacion de imagenes en movil Android: el artefacto TFLITE de 19 MB se ejecuta en NPU con 0,67 ms de inferencia en Snapdragon 8 Elite, adecuado para filtros de galeria o etiquetado automatico en tiempo real.
- Clasificacion en camaras de bajo consumo: el consumo de memoria pico medido es de 42-50 MB, lo que permite empotrar el modelo en dispositivos con NPU y memoria limitada sin salir del dispositivo.
- Backbone para transfer learning: al ser un EfficientNet-B0 estandar, puede inicializarse con estos pesos y hacer fine-tuning para tareas especificas de dominio con menos datos que entrenando desde cero.
- Deteccion de objetos en el edge: como extractor de caracteristicas previo a cabezales ligeros (SSD, FPN) en pipelines de vision industrial o de seguridad.
- Moderacion de contenido en dispositivo: clasificacion rapida de imagenes subidas por el usuario antes de enviarlas a un servidor, reduciendo coste y latencia.
- Evaluacion comparativa de runtimes: permite medir el delta de precision y latencia entre PyTorch de referencia (top-1 77 %) y ONNX/QNN_DLC/TFLITE sobre el mismo chipset, util para decidir el runtime de despliegue.
- Investigacion en compression y cuantizacion: sirve como linea base pequeña (5,3 M de parametros) para experimentar con tecnicas de eficiencia.

## Benchmarks y rendimiento

Precision top-1 en ImageNet-1k (1000 muestras del split de validacion), dispositivo Samsung Galaxy S25 con Snapdragon 8 Elite y Dragonwing Q-8750:

| Runtime | Precision | Top-1 (%) | Delta vs. PyTorch | Inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|---|
| PyTorch (referencia) | float | 77,0 | - | no disponible | no disponible | no disponible |
| ONNX | float | 76,8 | -0,2 | 0,61 | 0-42 | NPU |
| QNN_DLC | float | 76,8 | -0,2 | 0,68 | 0-45 | NPU |
| TFLITE | float | 76,8 | -0,2 | 0,67 | 0-50 | NPU |

Los valores de latencia y memoria son identicos en ambos chipsets (Snapdragon 8 Elite y Dragonwing Q-8750). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo: los artefactos compilados pesan 19 MB y se ejecutan en NPU Qualcomm con 42-50 MB de memoria pico.
- GPU recomendadas: no disponible; el caso objetivo es NPU Qualcomm (Snapdragon 8 Elite, Dragonwing Q-8750).
- Cabe en hardware de consumo: si, en dispositivos Android con NPU Snapdragon; en PyTorch de escritorio un modelo de 5,3 M de parametros cabe en cualquier GPU o incluso en CPU.
- Opciones de despliegue: ONNX Runtime, QNN_DLC (Qualcomm AI Engine Direct), LiteRT/TFLite en dispositivo; PyTorch y la CLI `qai-hub-models` en local.
- Latencia y throughput medidos: 0,61-0,68 ms por inferencia en NPU (unidades no especificadas); throughput no disponible.
- SDK/runtime de los artefactos: QAIRT 2.51, ONNX Runtime 1.30.0, LiteRT 1.4.2.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 ImageNet | Entrada | Licencia | Disponibilidad en NPU Qualcomm |
|---|---|---|---|---|---|
| EfficientNet-B0 (este repo, RA) | 5,3 M (estandar) | 77,0 (PyTorch ref) / 76,8 (dispositivo) | 224x224 (estandar) | Apache-2.0 | Si (ONNX, QNN_DLC, TFLITE) |
| timm/efficientnet_b0.ra_in1k | 5,3 M (estandar) | 77,0 | 224x224 | Apache-2.0 | No (no incluye artefactos compilados) |
| EfficientNet-B1 | no disponible en la informacion | no disponible | no disponible | Apache-2.0 (original) | no disponible |
| MobileNetV3-Large | no disponible en la informacion | no disponible | no disponible | Apache-2.0 (original) | no disponible |

Nota: los datos de EfficientNet-B1 y MobileNetV3 no se han extraido de la informacion proporcionada y se marcan como no disponibles; la comparacion relevante es con `timm/efficientnet_b0.ra_in1k`, del que este repo es una reempaquetadura para AI Hub.

## Limitaciones y advertencias

- Es un clasificador de 1000 clases ImageNet; fuera de ese dominio su utilidad como clasificador directo es limitada y requiere fine-tuning.
- Precisión top-1 de 76,8 % en dispositivo: margen de error no trivial, inadecuado para decisiones de alta criticidad sin umbral de confianza o validacion adicional.
- Sesgos conocidos de ImageNet (representacion desequilibrada de clases, geografia y demografia) no documentados en la informacion proporcionada.
- Riesgo de alucinacion no aplica (no genera texto); riesgo de error de clasificacion y sobreconfianza en predicciones fuera de distribucion.
- Sin soporte multilingue ni de contexto: no es un modelo de lenguaje.
- Licencia Apache-2.0 permisiva, sin restricciones documentadas de uso comercial; el modelo card remite a la licencia de la implementacion original en timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; el soporte y mantenimiento comunitario no estan verificados.
- Las cifras de precision provienen de 1000 muestras de validacion, no del conjunto completo, por lo que el margen de error estadistico es mayor.
- Requiere cuenta de Qualcomm ID y API token para usar los dispositivos hospedados de AI Hub Workbench.

## Enlaces

- Hugging Face: https://huggingface.co/ashwmurt/efficientnet_b0_ra_in1k
- Implementacion original (timm): https://huggingface.co/timm/efficientnet_b0.ra_in1k
- Paper EfficientNet: https://arxiv.org/abs/1905.11946
- Repositorio Qualcomm AI Hub Models: https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentacion de Workbench: https://workbench.aihub.qualcomm.com/docs/
- Registro Qualcomm (sign up): https://myaccount.qualcomm.com/signup
- Comunidad Slack: https://aihub.qualcomm.com/community/slack
- Contacto de soporte: ai-hub-support@qti.qualcomm.com
- ImageNet: https://www.image-net.org/
