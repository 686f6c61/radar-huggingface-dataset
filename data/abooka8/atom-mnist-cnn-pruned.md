# abooka8/ATOM-MNIST-CNN-Pruned

## Resumen

ATOM-MNIST-CNN-Pruned es un paquete de tres exportaciones ONNX de una red neuronal convolucional (CNN) entrenada para clasificar imagenes de 28x28 pixeles en escala de grises con un unico digito manuscrito centrado (clases 0 a 9). Lo publica el usuario abooka8 bajo licencia MIT y forma parte de los experimentos ATOM, orientados a producir modelos pequenos y desplegables sin dependencias de codigo remoto ni servicios externos.

El paquete incluye tres variantes con anchuras completas, media y cuarta: 105.866, 26.698 y 6.794 parametros respectivamente, todas en FP32. Las versiones reducidas se obtuvieron mediante poda estructurada L2 y dos epocas de destilacion de conocimiento desde el modelo completo a temperatura 2. La variante media alcanza un 98,66% de precision top-1 en el conjunto de test de MNIST con solo 107.467 bytes de peso, lo que la convierte en una opcion practica para inferencia en CPU y entornos con recursos muy limitados.

Su relevancia es acotada pero clara: no compite con modelos de lenguaje ni de vision general, sino que sirve como referencia reproducible de poda y destilacion sobre una tarea bien definida, con artefactos ONNX autocontenidos y un script de evaluacion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con dos bloques de convolucion 3x3 + ReLU + max pooling, seguidos de dos capas lineales con ReLU intermedia |
| Parametros totales | 105.866 (full), 26.698 (half), 6.794 (quarter) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, no secuencial) |
| Tipos de cuantizacion | no disponible (las tres exportaciones son FP32) |
| Idiomas soportados | no disponible (no aplica; clasificacion de digitos) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32) |

Anchuras por variante: full (16, 32, 64), half (8, 16, 32), quarter (4, 8, 16). Las dos primeras cifras indican canales de los bloques convolucionales y la tercera, unidades ocultas de la capa lineal.

## Arquitectura y entrenamiento

La red consta de dos bloques convolucionales de 3x3 con activacion ReLU y max pooling, seguidos de dos capas completamente conectadas con una ReLU entre ellas. El modelo original se entreno desde cero en PyTorch durante cinco epocas con AdamW sobre las primeras 55.000 imagenes de entrenamiento de MNIST; las 5.000 restantes se reservaron como conjunto de validacion. La evaluacion corresponde a una unica ejecucion de entrenamiento.

Las variantes reducidas se generaron con poda estructurada L2 y dos epocas de destilacion de profesor a alumno con temperatura 2. La variante half cumplio la tolerancia de 0,5 puntos porcentuales respecto al modelo completo; la quarter no la cumplio. Los tres grafos ONNX exportados coinciden en todas las predicciones de clase con sus respectivos checkpoints de PyTorch.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28x28 pixeles con un unico digito manuscrito centrado, devolviendo una de diez clases (0-9).
- Inferencia offline mediante ONNX Runtime, sin codigo remoto ni llamadas a servicios externos.
- Ejecucion en CPU con un consumo de memoria minimo (el fichero half.onnx ocupa 107.467 bytes).
- Preprocesado documentado: conversion a float32, normalizacion con media 0,1307 y desviacion 0,3081 sobre valores uint8 divididos por 255.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Clasificacion de digitos en formularios escaneados: el modelo procesa recortes de 28x28 pixeles en escala de grises y devuelve la clase 0-9 con un 98,66% de precision en la variante half, adecuado para campos numericos de un solo digito en digitalizacion de documentos.
- Inferencia en dispositivos embebidos y microcontroladores con ONNX Runtime: el fichero quarter.onnx ocupa 27.849 bytes y 6.794 parametros, lo que permite integrarlo en sistemas con memoria muy restringida donde no cabe un modelo mayor.
- Validacion de pipelines de poda y destilacion: el repositorio incluye tres variantes con metricas comparadas (full, half, quarter) y un script de evaluacion local, util como caso de referencia reproducible para experimentos de compresion.
- Clasificacion en tiempo real de bajo coste en CPU: con lotes de 128 imagenes y dos hilos intra-op, una pasada completa sobre las 10.000 imagenes de test de MNIST es viable en CPU sin GPU, lo que sirve para prototipos de lectura de digitos en tiempo real.
- Componente de un pipeline OCR de varias etapas: tras segmentar caracteres de una imagen mayor, este modelo clasifica cada recorte de un solo digito; su tamano reducido facilita el despliegue junto a otros modelos en el mismo proceso.
- Educacion y docencia en aprendizaje profundo: la arquitectura simple (dos bloques convolucionales y dos capas lineales) y las exportaciones ONNX permiten ilustrar conceptos de poda estructurada, destilacion y despliegue sin infraestructura compleja.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados sobre las 10.000 imagenes de test de MNIST con ONNX Runtime 1.30.0 en CPU, dos hilos intra-op, lotes de 128 y un ultimo lote menor. Precision top-1.

| Fichero | Bytes | Precision | Predicciones coincidentes con el modelo full FP32 (de 10.000) |
|---|---:|---:|---:|
| full.onnx | 424.143 | 98,82% | 10.000 |
| half.onnx | 107.467 | 98,66% | 9.933 |
| quarter.onnx | 27.849 | 96,86% | 9.704 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Latencia y consumo dependen del hardware y de la configuracion del runtime, y no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la practica; los modelos corren en CPU. El fichero mayor ocupa 424.143 bytes y el menor 27.849 bytes, por lo que caben en cualquier dispositivo con unos pocos kilobytes de memoria libre.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU con ONNX Runtime (CPUExecutionProvider). Cualquier GPU compatible con ONNX Runtime podria ejecutarlo, pero no aporta ventaja relevante por el tamano.
- Caben en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: ONNX Runtime (documentado en la model card), con soporte de otros runtimes compatibles con ONNX no verificado en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que dependen del hardware y de la configuracion del runtime.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La comparativa interna entre las tres variantes del propio paquete es la siguiente:

| Variante | Parametros | Bytes | Precision top-1 | Licencia |
|---|---:|---:|---:|---|
| full.onnx | 105.866 | 424.143 | 98,82% | MIT |
| half.onnx | 26.698 | 107.467 | 98,66% | MIT |
| quarter.onnx | 6.794 | 27.849 | 96,86% | MIT |

## Limitaciones y advertencias

- Alcance muy restringido: solo clasifica imagenes de 28x28 pixeles en escala de grises con un unico digito manuscrito centrado. La model card indica explicitamente que la escritura manuscrita general, fotografias, cadenas de varios digitos y otros alfabetos quedan fuera de la evaluacion.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si hay riesgo de clasificacion erronea fuera de la distribucion de MNIST; la variante quarter tiene una penalizacion de precision mayor (96,86% frente a 98,82%).
- La evaluacion corresponde a una unica ejecucion de entrenamiento, sin intervalos de confianza ni validacion cruzada.
- La variante quarter no cumplio la tolerancia de 0,5 puntos porcentuales respecto al modelo completo, por lo que su uso en produccion requiere validacion propia.
- Las exportaciones son FP32; no se ofrecen versiones cuantizadas.
- Licencia MIT para los pesos y el codigo de evaluacion; el dataset MNIST conserva su propia licencia CC BY-SA 3.0, aunque el paquete no contiene imagenes ni etiquetas.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera del dominio de digitos manuscritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ATOM-MNIST-CNN-Pruned
- Dataset MNIST (Keras): https://keras.io/api/datasets/mnist/
- Archivo Keras de MNIST: https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz
- Licencia CC BY-SA 3.0 del dataset: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia MIT del repositorio: https://huggingface.co/abooka8/ATOM-MNIST-CNN-Pruned/blob/main/LICENSE
