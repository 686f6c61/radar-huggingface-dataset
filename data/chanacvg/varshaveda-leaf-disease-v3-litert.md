# chanacvg/varshaveda-leaf-disease-v3-litert

## Resumen

VarshaVeda Leaf Disease Classifier v3 (LiteRT FP16) es un clasificador de imagenes de hojas de cultivo con 69 clases, desarrollado por el usuario chanacvg para su uso en una aplicacion Android de agricultura de precision con funcionamiento offline. El modelo parte de la arquitectura EfficientNetV2B0 y se ha entrenado mediante transferencia de aprendizaje en dos etapas sobre datos de PlantVillage, PlantDoc y varios conjuntos de cultivos indios (cacahuete, chile, algodon y arroz). Ademas incorpora una clase explicita de rechazo (`unknown non leaf`) para descartar imagenes que no correspondan a hojas.

El artefacto se distribuye en formato TFLite/LiteRT con pesos en FP16 (11,52 MB), lo que permite ejecucion en dispositivo movil mediante la API compiled de LiteRT de los servicios de Google Play, con respaldo de GPU a CPU. Es relevante porque cubre enfermedades de cultivos presentes en campos indios que no aparecen en PlantVillage, un conjunto mayoritariamente de laboratorio, y ofrece un contrato de preprocesado claro y un rechazo de no-hojas medido en validacion (98,18%).

La licencia del artefacto es CC-BY-4.0, coherente con los terminos de atribucion de los conjuntos de datos empleados. No se proporcionan datos de idiomas ni de contexto, al tratarse de un modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2B0 (`include_preprocessing=False`), transferencia de aprendizaje en dos etapas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de imagen) |
| Tipos de cuantizacion | FP16 (pesos FP16, E/S FP32) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite/LiteRT FlatBuffer (`TFL3`), archivo `leaf_disease_fp16.tflite` |
| Numero de clases | 69 (38 de PlantVillage + 30 de cultivos indios + `unknown non leaf`) |
| Entrada | `[1, 224, 224, 3]`, NHWC, RGB, float32 |
| Salida | `[1, 69]`, float32, probabilidades softmax |
| Preprocesado | `((pixel / 255.0) - mean) / std`, mean `[0.485, 0.456, 0.406]`, std `[0.229, 0.224, 0.225]` |
| Tamano del archivo | 11,52 MB |
| Runtime verificado | LiteRT `CompiledModel` API (GPU hasta CPU fallback) |

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNetV2B0 de Keras Applications (licencia Apache-2.0) sin capa de preprocesado incorporada, ajustada alectora a partir de la distribucion de pesos original y entrenada con dos etapas de transferencia de aprendizaje. La cabeza produce 69 logits correspondientes a las etiquetas del archivo `labels.txt`: 38 clases de PlantVillage, 30 clases de enfermedades de cultivos indios repartidas entre Groundnut, Chilli, Cotton y Paddy, y una clase adicional `unknown non leaf` para rechazar imagenes que no son hojas.

Los datos de entrenamiento proceden de doce conjuntos distintos: PlantVillage, PlantDoc, varios conjuntos de Project-AgML (groundnut, chilli COLD, cotton de Bangladesh, cotton de clasificacion, rice de Bangladesh), el conjunto InriaXagriscienceFM de chile, el CoSev Cotton Leaf Clean y los conjuntos Imagenette y DTD usados para la clase de rechazo. No se indica el numero total de imagenes ni de pasos de entrenamiento en la informacion disponible. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias; el paradigma es exclusivamente de clasificacion supervisada. La verificacion de paridad entre la implementacion en Keras y el modelo convertido a TFLite cubre 20 muestras con un acuerdo Top-1 del 100% y una diferencia absoluta maxima de 0,002643.

## Capacidades

- Clasificacion de imagenes en 69 clases de enfermedades y estados foliares de cultivos.
- Deteccion de clases de enfermedad de cultivos indios: Groundnut, Chilli, Cotton y Paddy.
- Rechazo explicito de imagenes que no son hojas mediante la clase `unknown non leaf`.
- Ejecucion en dispositivo movil en formato LiteRT/TFLite con soporte GPU y respaldo a CPU.
- Entrada estandarizada a 224x224 RGB float32 con normalizacion ImageNet documentada.
- Adecuado para inferencia offline sin conexion a red (uso en campo).
- No dispone de tool calling, razonamiento multi-paso, generacion de texto ni capacidades multilingues; es un clasificador puro de imagenes.

## Casos de uso

- Deteccion asistida de enfermedades en hojas de algodon: el modelo fue validado especificamente sobre campo indio con un recall alto en enfermedades raras (cercospora 100% sobre 7/7, grey mildew 100% sobre 4/4), por lo que puede integrarse en una app de extension agraria para priorizar visitas tecnicas.
- Diagnostico asistido de Groundnut en explotaciones de pequeno tamano: con 91,01% de exactitud en campo sobre las clases de cacahuete, sirve como filtro previo antes de consultar a un agronomo o KVK.
- Aplicacion Android offline para inspectores de campo: el modelo de 11,52 MB se ejecuta con LiteRT GPU/CPU en dispositivo, sin infraestructura ni conexion, ideal para zonas rurales con cobertura intermitente.
- Clasificacion de hojas de arroz (Paddy) en Bangladesh y la India: con 93,60% de exactitud en campo, puede usarse como primer nivel de triaje en cooperativas arroceras.
- Filtrado automatico de imagenes no validas en una app de captura: la clase `unknown non leaf` (98,18% de exactitud en validacion) evita que fotos de suelo, manos o cielo contaminen el flujo de inferencia.
- Prototipado rapido de asistentes agro en Android: el contrato de E/S documentado (`[1,224,224,3]` float32, softmax sobre 69 etiquetas alineadas con `labels.txt`) reduce el tiempo de integracion en apps de terceros.
- Screening en chile con el dataset COLD: 95,90% de exactitud en campo para cultivos de chile indio, util en programas de vigilancia fitosanitaria.
- Uso en estaciones de campo con GPU integrada (Jetson) mediante LiteRT compilado, sustituyendo el flujo cloud por inferencia local.

## Benchmarks y rendimiento

Metricas de validacion publicadas en la model card (conjuntos held-out):

| Conjunto | Accuracy | Loss |
|---|---:|---:|
| PlantVillage (hoja unica de laboratorio) | 98,73% | 0,0388 |
| PlantDoc (campo real) | 65,37% | 1,6625 |
| Cultivos indios (campo, global) | 93,63% | 0,2067 |
| Rechazo no-hoja (`unknown non leaf`) | 98,18% | 0,0849 |

Exactitud por cultivo indio en campo:

| Cultivo | Accuracy |
|---|---:|
| Cotton | 96,30% |
| Chilli | 95,90% |
| Paddy | 93,60% |
| Groundnut | 91,01% |

Recall en clases raras de algodon:

| Clase | Recall |
|---|---:|
| cotton cercospora leaf spot | 100% (7/7) |
| cotton grey mildew | 100% (4/4) |
| cotton alternaria leaf spot | 75% (3/4) |

Paridad Keras frente a TFLite (20 muestras): acuerdo Top-1 del 100%, `max_abs_diff = 0,002643`. No hay datos de benchmarks comparativos con otros modelos de clasificacion de enfermedades de plantas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo pesa 11,52 MB en FP16, por lo que la huella de memoria de inferencia es del orden de decenas de MB.
- Ejecucion en dispositivo movil Android verificada con LiteRT `CompiledModel` API (GPU hasta CPU de respaldo), lo que sugiere compatibilidad con GPUs Adreno y Mali de gama media y alta.
- Cabe ampliamente en cualquier GPU de consumo (GTX 1660, RTX 3060, RTX 4090) e incluso en CPU de portatil, dado el tamano del modelo.
- Despliegue: LiteRT/TFLite nativo en Android; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada. La verja de entrada fija de 224x224 hace que el coste por inferencia sea muy bajo en GPUs moviles.
- Memoria adicional: la integracion Android requiere solo el archivo `leaf_disease_fp16.tflite`, `labels.txt` y la logica de preprocesado documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| VarshaVeda Leaf Disease v3 LiteRT | no disponible (EfficientNetV2B0, 11,52 MB) | 69 clases, entrada 224x224 | CC-BY-4.0 | Hugging Face (tflite) |
| PlantVillage classifiers (publi-cados en Kaggle/HF) | no disponible | tipicamente 38 clases de laboratorio | variable | multiples; no hay comparativa directa disponible |
| PlantDoc baseline (Singh et al., 2020) | no disponible | 27 clases de campo | CC-BY-4.0 (datos) | publicacion + conjuntos, sin artefacto TFLite comparable |

No se dispone de comparativas cuantitativas publicadas frente a otros modelos de clasificacion de enfermedades foliares en la informacion suministrada; la ventaja diferenciadora documentada es la cobertura de cultivos indios en campo y la clase de rechazo no-hoja, ausentes en los artefactos PlantVillage clasicos.

## Limitaciones y advertencias

- La exactitud cae a 65,37% en PlantDoc, ilustrando la brecha tipica entre validacion de laboratorio (98,73%) y campo real con oclusiones y multiples hojas.
- No es un diagnostico definitivo: la model card lo describe como apoyo a la decision junto a extensionistas (KVK, agronomos).
- Fertilidad reducida con cultivos fuera de `labels.txt` o de distribucion fuera de los datos de entrenamiento.
- La clase `unknown non leaf` depende del entrenamiento con Imagenette y DTD; es expectable confusion con hojas sanas de cultivos no vistos.
- Sesgo probable hacia variedades y condiciones de cultivo indias (los conjuntos de Bangladesh y India estan sobrerrepresentados frente a otras regiones).
- Licencia CC-BY-4.0: requiere atribucion a los conjuntos de datos y al autor; no impide uso comercial pero obliga a citar fuentes.
- No hay informacion de idiomas, parametros totales, latencia ni cuantizaciones distintas de FP16; no se debe inferir rendimiento en INT8 sin medicion.
- El modelo se publico el 2026-12-24 con 0 descargas y 1 like; no existe evidencia comunitaria de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/chanacvg/varshaveda-leaf-disease-v3-litert
- PlantVillage (dataset): https://huggingface.co/datasets/DScomp380/plant_village
- PlantDoc (dataset): https://huggingface.co/datasets/geraldmc/plantdoc-full
- Project-AgML Groundnut Leaf Disease Classification 2: https://huggingface.co/datasets/Project-AgML/groundnut_leaf_disease_classification_2
- Project-AgML Groundnut Leaf Disease Classification: https://huggingface.co/datasets/Project-AgML/groundnut_leaf_disease_classification
- Project-AgML COLD Chili Dataset: https://huggingface.co/datasets/Project-AgML/COLD_chili_leaf_disease_classification
- InriaXagriscienceFM Chilli Leaf Disease Dataset: https://huggingface.co/datasets/InriaXagriscienceFM/chilli_pepper_chili_leaf_disease_annotated_sma_unlabeled
- Project-AgML Cotton Leaf Disease Classification (Bangladesh 2): https://huggingface.co/datasets/Project-AgML/cotton_leaf_disease_classification_bangladesh_2
- Project-AgML Cotton Disease Classification: https://huggingface.co/datasets/Project-AgML/cotton_disease_classification
- CoSev Cotton Leaf Clean: https://huggingface.co/datasets/yashalnawaid/cosev-cotton-leaf-clean
- Project-AgML Rice Leaf Disease Classification 2: https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_2
- Project-AgML Rice Leaf Disease Classification (Bangladesh Aman 2025): https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_bd
- Imagenette: https://huggingface.co/datasets/frgfm/imagenette
- Describable Textures Dataset (DTD): https://huggingface.co/datasets/mcimpoi/dtd_split_1
