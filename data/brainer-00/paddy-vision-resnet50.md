# brainer-00/paddy-vision-resnet50

## Resumen

Paddy Vision ResNet50 es un clasificador de imagenes de hojas de arroz desarrollado por el usuario brainer-00. Se trata de un ajuste fino (fine-tuning) independiente de ImageNet sobre un subconjunto de cuatro clases del conjunto de datos Paddy Doctor, orientado a la identificacion de enfermedades del arroz: brown_spot, healthy, leaf_blast y tungro. El modelo se publica como prototipo educativo de investigacion, no como producto listo para produccion.

La arquitectura es una ResNet50 estandar seguida de una capa Flatten, una capa densa de 256 neuronas con activacion ReLU y una salida softmax de cuatro clases. El total de parametros asciende a 49.279.108 y el fichero de inferencia ocupa 197.762.755 bytes (aproximadamente 198 MB). El modelo se ha entrenado con un unico seed (42) sobre una particion agrupada compartida de 3.856 imagenes de entrenamiento, 826 de validacion y 826 de test.

Su relevancia radica en que documenta de forma transparente los resultados medidos de forma independiente (accuracy del 96,3680% y macro F1 del 96,0495% sobre 826 imagenes de test), los hashes de verificacion y las limitaciones de alcance, algo poco habitual en modelos de nicho agricola. No obstante, carece de declaracion de licencia y de validacion de campo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (ImageNet backbone) + Flatten + Dense(256, ReLU) + softmax de 4 clases |
| Parametros totales | 49.279.108 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes; entrada fija de 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de texto) |
| Licencia | no disponible (el autor no declara licencia nueva; el dataset espejo tampoco la declara) |
| Formato de pesos | Keras/TensorFlow (fichero de inferencia de 197.762.755 bytes) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Entrada | Imagen RGB corregida por EXIF, redimensionada bilinealmente a 224x224, convertida a BGR y normalizada restando [103.939, 116.779, 123.68] |
| Salida | Vector de 4 probabilidades softmax en orden fijo: brown_spot, healthy, leaf_blast, tungro |
| Tamano del repo | 0,2 GB |
| Biblioteca | keras |
| Pipeline | image-classification |
| Dataset de entrenamiento | Project-AgML/paddy_disease_classification (subconjunto de Paddy Doctor) |

## Arquitectura y entrenamiento

El modelo parte de una ResNet50 preentrenada en ImageNet y le anade una cabeza de clasificacion compuesta por Flatten, una capa densa de 256 unidades con ReLU y una capa final softmax de cuatro clases. La arquitectura deriva de Mahmud et al. (2025), publicado en IEEE Access, con una implementacion de referencia disponible en GitHub (sharmin133/Rice-Leaf). El modelo se ha entrenado mediante transfer learning independiente, sin datos originales incluidos en el repositorio.

El conjunto de datos empleado es un subconjunto de cuatro clases de Paddy Doctor (Petchiammal et al., DOI 10.1145/3570991.3570994; registro del dataset DOI 10.21227/hz4v-af08), alojado en el espejo fijado Project-AgML/paddy_disease_classification (commit e7cd4e729b637a24d3b66fbf3cf2ead4761d5c33). La particion agrupada compartida consta de 3.856 imagenes de entrenamiento, 826 de validacion y 826 de test, tras eliminar 45 duplicados exactos y poner en cuarentena dos imagenes ambiguas. Se uso un unico seed (42) y no se realizo ajuste sobre el conjunto de test. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por ser un modelo de clasificacion.

## Capacidades

- Clasificacion de imagenes de hojas de arroz en cuatro categorias: brown_spot, healthy, leaf_blast y tungro.
- Salida de vector de probabilidades softmax de cuatro clases en orden fijo.
- Inferencia por CPU con latencia medida: mediana de 71,873 ms y percentil 95 de 80,618 ms por forward pass en el mismo host de Colab.
- Soporte de atribucion de clase mediante Grad-CAM cuendo se usa la API acompanante (no es segmentacion de enfermedad).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking ni de capacidades de vision mas alla de la clasificacion de la imagen de entrada.

## Casos de uso

- Clasificacion automatica de hojas de arroz en entornos educativos: el modelo permite montar una demostracion de inferencia sobre imagenes de hojas y mostrar la distribucion de probabilidades entre las cuatro clases, con la ventaja de que el codigo y la metodologia estan publicados en el repositorio del proyecto (Brainer-00/paddy-vision).
- Integracion en una API de subida de imagenes: el modelo esta pensado para usarse con el Predictor compartido y la API del proyecto, que gestionan la correccion EXIF, la conversion a RGB, el redimensionado a 224x224 y la normalizacion; es adecuado para prototipos de servicio web de diagnostico de enfermedades.
- Investigacion sobre transfer learning en agricultura: sirve como referencia reproducible de un ajuste fino de ResNet50 sobre un subconjunto de Paddy Doctor con particion agrupada, hashes de commit y de manifiesto documentados, util para comparar metodologias.
- Analisis exploratorio de atribucion visual: combinado con la API acompanante, permite generar mapas Grad-CAM para inspeccionar que regiones de la hoja influyen en la prediccion de cada clase, aunque el propio autor advierte de que se trata de atribucion de clase y no de segmentacion de enfermedad.
- Evaluacion comparativa de modelos de clasificacion agricola: los resultados de test (accuracy 96,3680%, macro F1 96,0495%) y las latencias de CPU permiten usarlo como linea base en estudios comparativos con otros backbones o tecnicas.
- Filtrado o triaje preliminar de imagenes en un pipeline de datos agricolas: dado que devuelve una etiqueta entre cuatro clases, puede usarse para preclasificar lotes de imagenes antes de una revision humana, siempre con la advertencia de que solo puede devolver una de esas cuatro etiquetas incluso ante imagenes no relacionadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Accuracy | 96,3680% |
| Macro F1 | 96,0495% |
| Macro precision | 96,4298% |
| Macro recall | 95,7440% |
| Imagenes de test | 826 |
| Parametros | 49.279.108 |
| Bytes del fichero de inferencia | 197.762.755 |
| Latencia mediana de forward pass en CPU | 71,873 ms |
| Latencia P95 de forward pass en CPU | 80,618 ms |

El autor precisa que estos resultados son mediciones independientes y no las cifras del articulo original ni la latencia extremo a extremo de la API. Los tiempos de CPU se midieron en el mismo host de Colab. Las latencias corresponden a un unico forward pass, no a un servicio completo.

Datos de verificacion publicados:

| Elemento | Valor |
|---|---|
| Commit de entrenamiento | 8e34a6ea756197d773797dd819b48ff260478742 |
| SHA-256 del manifiesto | 4e99b4d22157e887611f75075823fcfdd07312dfec33ea277beaef61355e7d97 |
| SHA-256 del modelo | e4b5f063b626b2642011beb6820d022bed29d5ef83b2febbc6dd92f1b9d283fb |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el fichero de pesos ocupa aproximadamente 198 MB, lo que sugiere un perfil de memoria moderado para un modelo de 49,3 M de parametros, pero no se aportan cifras de VRAM medidas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no se confirma ni se descarta explicitamente; el unico dato de ejecucion es la latencia medida en CPU (mediana de 71,873 ms), lo que indica que el modelo puede ejecutarse sin GPU.
- Opciones de despliegue: el modelo se distribuye en formato Keras/TensorFlow y se usa con el Predictor y la API del proyecto. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision en Keras).
- Latencia y throughput estimados: mediana de 71,873 ms y P95 de 80,618 ms por forward pass en CPU en el host de Colab del autor; no se publica throughput ni latencia en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos comparables evaluados sobre el mismo subconjunto de cuatro clases ni sobre la misma particion agrupada. Como referencia estructural, el propio modelo declara derivar de la arquitectura de Mahmud et al. (2025), pero no se incluyen sus metricas en la informacion disponible.

| Modelo | Arquitectura | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paddy Vision ResNet50 (brainer-00) | ResNet50 + Dense(256) | 49.279.108 | Imagen 224x224 | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Mahmud et al. (2025), IEEE Access | no disponible | no disponible | no disponible | no disponible | Articulo y repo publicados (sharmin133/Rice-Leaf) |
| Otros clasificadores de Paddy Doctor | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible para una comparativa numerica de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Prototipo de investigacion: el autor lo describe explicitamente como prototipo de investigacion, no como sistema listo para produccion.
- Clases cerradas: el modelo solo puede devolver una de las cuatro etiquetas (brown_spot, healthy, leaf_blast, tungro), incluso si la imagen de entrada no guarda relacion con hojas de arroz.
- Confianza no certificada: la probabilidad softmax no equivale a certeza diagnostica de enfermedad; el autor aconseja no interpretarla como tal.
- Sin validacion de campo independiente: no existe validacion en campo ni en sitios independientes; pueden existir imagenes de la misma planta no detectadas en la particion, ruido en etiquetas y domain shift.
- Grad-CAM: la atribucion de clase que proporciona la API acompanante no es segmentacion de enfermedad y no debe usarse como tal.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; cabe esperar sesgos de dominio derivados del conjunto de datos de origen.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero si en el sentido de que el modelo siempre asigna una de las cuatro clases, con posibles falsos positivos y falsos negativos.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Licencia: el espejo del dataset no declara licencia y el autor no declara una licencia nueva para los pesos; se advierte de que los terminos de la competicion original deben ser verificados por el propietario antes de publicar los pesos, por lo que el uso comercial queda sin aclarar.
- Datos no incluidos: el repositorio no incluye imagenes de los datos originales.
- Cifras: los resultados de benchmarks son mediciones independientes del autor, no las afirmaciones del articulo original, y las latencias son por forward pass en un host de Colab concreto, no latencia extremo a extremo de la API.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/brainer-00/paddy-vision-resnet50
- Dataset de entrenamiento (espejo fijado): https://huggingface.co/datasets/Project-AgML/paddy_disease_classification/tree/e7cd4e729b637a24d3b66fbf3cf2ead4761d5c33
- Articulo de arquitectura (Mahmud et al., 2025, IEEE Access): https://doi.org/10.1109/ACCESS.2025.3609671
- Implementacion de referencia: https://github.com/sharmin133/Rice-Leaf
- Codigo y metodologia del proyecto: https://github.com/Brainer-00/paddy-vision
- Articulo de Paddy Doctor (Petchiammal et al.): https://doi.org/10.1145/3570991.3570994
- Registro del dataset Paddy Doctor: https://doi.org/10.21227/hz4v-af08
