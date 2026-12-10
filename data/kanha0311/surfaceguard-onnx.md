# Kanha0311/surfaceguard-onnx

## Resumen

SurfaceGuard ONNX es un conjunto de exportaciones ONNX de modelos U-Net destinados a la segmentación de defectos superficiales en entornos industriales. Lo desarrolla el usuario Kanha0311 como proyecto de curso del programa BS en Ciencia de Datos y IA del IITM (DL & GenAI, T3 2026), y se publica bajo licencia MIT con el objetivo de servir de motor de inferencia para una demo web alojada en un Space de Hugging Face.

El modelo resuelve un problema de segmentación semántica multiclase sobre imágenes en escala de grises de 128 x 800 píxeles, distinguiendo cuatro clases de defecto. Se ofrecen dos variantes: una U-Net única con backbone ConvNeXt-tiny (orientada a velocidad) y un ensamblado que combina tres U-Nets con backbones ConvNeXt-tiny, SE-ResNeXt50 y ResNet-34, cuyas predicciones se mezclan con pesos ajustados y umbrales por clase definidos en un fichero de configuración.

La relevancia práctica del artefacto está en su formato: al estar exportado a ONNX, puede ejecutarse tanto en servidor como en navegador mediante ONNX Runtime Web, lo que facilita el despliegue de control de calidad visual sin infraestructura GPU dedicada. Es un modelo de nicho, sin descargas ni validación externa más allá de una puntuación de 0,745 en una competición de Kaggle, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbones ConvNeXt-tiny (modelo individual) y ensamblado ConvNeXt-tiny + SE-ResNeXt50 + ResNet-34 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision con entrada fija de 128 x 800 px) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos ONNX en float32) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`surfaceguard_convnext_tiny.onnx`, `surfaceguard_ensemble.onnx`) mas `config.json` con pesos de mezcla y umbrales |
| Entrada | `image`: float32 [1, 1, 128, 800], escala de grises normalizada /255 |
| Salidas | `probs`: [1, 4, 128, 800]; `presence`: [1, 4] (probabilidades sigmoideas) |
| Clases de defecto | 4 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es una U-Net de segmentación semántica adaptada a imágenes alargadas y de un solo canal (128 x 800). El modelo individual emplea un backbone ConvNeXt-tiny como codificador; el ensamblado añade dos codificadores adicionales (SE-ResNeXt50 y ResNet-34) y combina las salidas de las tres redes mediante una mezcla ponderada cuyos coeficientes, junto con los umbrales por clase, el área mínima y la compuerta de presencia, se almacenan en `onnx/config.json`. La salida `presence` actúa como clasificador auxiliar por clase, indicando si el defecto está presente en la imagen con independencia de su localización espacial.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos o regularización más allá de la mención al flip TTA (test-time augmentation con volteo horizontal) empleado en la evaluación de Kaggle. Tampoco se documenta el uso de RLHF, DPO ni ningún otro ajuste por preferencias, algo esperable en un modelo de visión. La innovación técnica destacable es la doble salida (mapa de probabilidades y compuerta de presencia) y la configuración externalizada de umbrales, que permite ajustar el comportamiento del detector sin reentrenar.

## Capacidades

- Segmentación semántica multiclase de defectos superficiales sobre imágenes en escala de grises de 128 x 800 píxeles, con cuatro clases de defecto.
- Detección de presencia por clase mediante la salida `presence` [1, 4], útil para descartar imágenes sin defecto antes de procesar la máscara.
- Segmentación densa a nivel de píxel a través de la salida `probs` [1, 4, 128, 800].
- Modo ensamblado con mezcla ponderada de tres backbones para mayor robustez, y modo individual ConvNeXt-tiny para inferencia rápida.
- Soporte de test-time augmentation con volteo (flip TTA), empleado en la evaluación de Kaggle.
- Ejecución en navegador mediante ONNX Runtime Web, ya que los pesos están exportados a ONNX.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni capacidades multilingües: es un modelo puramente discriminativo de segmentación.

## Casos de uso

- Inspección visual automatizada en línea de producción: el modelo segmenta defectos en imágenes de 128 x 800 px capturadas por cámaras industriales, permitiendo clasificar la pieza como conforme o no conforme a partir de la compuerta `presence` y del área mínima configurada.
- Control de calidad en tiras o superficies alargadas (bandas de acero, tejidos, films plásticos): el formato de entrada 128 x 800 encaja con capturas de tiras longitudinales, y la U-Net devuelve máscaras alineadas píxel a píxel con la imagen original.
- Despliegue en navegador para demos y formación: al estar en ONNX, puede cargarse con ONNX Runtime Web en una página estática, lo que permite mostrar el resultado de la segmentación a operarios o clientes sin instalar software.
- Precribado en sistemas de visión existentes: la salida `presence` puede usarse como filtro barato para descartar imágenes limpias y reservar la inspección humana o modelos más costosos solo para las que presentan indicios de defecto.
- Prototipado rápido de pipelines de inspección: la licencia MIT y el formato ONNX facilitan integrar el modelo en prototipos con Python, C++, C# o JavaScript sin dependencias de frameworks de deep learning pesados.
- Ajuste de sensibilidad por clase en planta: el fichero `config.json` expone umbrales por clase, área mínima y pesos de mezcla, de modo que un ingeniero de calidad puede recalibrar el detector para reducir falsos positivos o falsos negativos sin reentrenar.
- Investigación y docencia en segmentación industrial: sirve como referencia reproducible de un pipeline U-Net multiclase con ensamblado y TTA para cursos de visión por computador.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| Kaggle SurfaceGuard AI: Industrial Surface Anomaly Segmentation (leaderboard publico) | Ensamblado con flip TTA | 0,745 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, ya que el modelo no es de lenguaje. Tampoco se documentan metricas de segmentacion (IoU, Dice, precision/recall por clase) ni latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no conocerse el numero de parametros. El repositorio ocupa 0,5 GB, lo que sugiere que el modelo individual en float32 cabe holgadamente en GPUs de gama media y el ensamblado en GPUs con al menos 2-4 GB libres, aunque es una estimacion, no un dato publicado.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4 GB de VRAM para el ensamblado; el modelo individual ConvNeXt-tiny deberia funcionar en GPUs de gama de entrada (GTX 1650, RTX 3050) e incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de tarjetas con 4 GB o mas, dado el tamano del repositorio. No hay confirmacion oficial.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), ONNX Runtime Web para navegador, y conversiones a otros runtimes compatibles con ONNX. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama no aplican.
- Latencia y throughput estimados: no disponibles. La entrada es pequena (128 x 800 px, un canal), por lo que se espera una latencia baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard ONNX (este modelo) | U-Net + ensamblado, ONNX | 128 x 800, 1 canal | 4 | MIT | Hugging Face, 0 descargas |
| SAM (Segment Anything) | Transformer de segmentacion promptable | variable, RGB | mascaras genericas | Apache 2.0 | Amplia, muy extendido |
| Mask R-CNN (torchvision) | Deteccion + segmentacion de instancias | variable, RGB | configurable | BSD-3 | Amplia |
| U-Net clasica (referencia) | U-Net desde cero | variable | configurable | variable | Multiples implementaciones |

La comparacion directa es limitada: SurfaceGuard esta especializado en un dominio muy concreto (defectos superficiales en escala de grises, 4 clases) y no es un modelo de proposito general. SAM ofrece segmentacion promptable sin entrenamiento especifico, pero no clasifica defectos ni incorpora compuerta de presencia; Mask R-CNN detecta instancias, no segmentacion semantica densa. No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no hay evidencia de uso externo ni validacion independiente de su calidad.
- Unica metrica publicada: 0,745 en un leaderboard de Kaggle con flip TTA. No se reportan IoU, Dice ni matrices de confusion por clase, por lo que se desconoce el rendimiento real por tipo de defecto.
- Entrada muy restringida: solo escala de grises, 128 x 800 px y un canal. Cualquier imagen en color, con otra resolucion o con otra relacion de aspecto requerira preprocesado y probablemente degradara el rendimiento.
- Riesgo de alucinacion en el sentido de falsos positivos: la compuerta `presence` y los umbrales por clase estan ajustados para un dataset concreto; en dominios distintos pueden aparecer detecciones espurias o perderse defectos.
- Sesgo de dominio: al desconocerse el dataset de entrenamiento, no puede evaluarse si el modelo generaliza a otras superficies, iluminaciones o tipos de camara. Probablemente este sobreajustado a las condiciones del proyecto original.
- Sin soporte multilingue ni de lenguaje: no apto para tareas de texto, agentes o razonamiento.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte. Conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Proyecto de curso: sin mantenimiento garantizado, sin versionado semantico y sin documentacion de reproducibilidad del entrenamiento.
- No se distribuyen pesos en otros formatos (PyTorch, GGUF, TensorRT) ni scripts de conversion, lo que limita el ajuste fino y la optimizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kanha0311/surfaceguard-onnx
- Demo en Spaces: https://huggingface.co/spaces/Kanha0311/surfaceguard-ai
- Perfil del autor: https://huggingface.co/Kanha0311
