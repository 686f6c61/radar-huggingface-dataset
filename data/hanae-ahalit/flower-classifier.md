# Hanae-Ahalit/flower-classifier

## Resumen

Flower classifier es un modelo de clasificacion de imagenes desarrollado por Hanae-Ahalit que distingue entre cinco tipos de flores: margaritas (daisy), dientes de leon (dandelion), rosas, girasoles y tulipanes. Se basa en MobileNetV2 preentrenado con pesos de ImageNet, al que se anade una cabeza densa y se somete a un proceso de fine-tuning en dos fases sobre el conjunto de datos TensorFlow flower photos. El modelo se distribuye en formato nativo de Keras (`.keras`) y se carga mediante `tensorflow.keras` o `keras`.

Con 0 descargas y 0 likes en el momento de la consulta, se trata de un proyecto personal de transfer learning sin traccion publica. Su relevancia es acotada: sirve como ejemplo reproducible de un pipeline de clasificacion de imagenes con MobileNetV2, augmentation controlado y ajuste fino parcial del backbone, pero no esta pensado como modelo de proposito general ni como base para produccion a gran escala.

La informacion disponible sobre el modelo es limitada: no se publican el numero exacto de parametros, la licencia, los idiomas ni el tamano en disco (el repositorio aparece con 0.0 GB, lo que probablemente indica que los pesos no estan correctamente subidos o que el calculo de tamano no se ha completado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (backbone con pesos ImageNet) + cabeza densa (256 unidades, dropout 0.32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 180x180 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | `.keras` (formato nativo de Keras 3) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional MobileNetV2 preentrenada en ImageNet como extractor de caracteristicas, seguida de una cabeza densa de 256 unidades con dropout de 0.32. El entrenamiento se divide en dos fases: en la primera se congela el backbone y se entrena solo la cabeza con una tasa de aprendizaje de 0.00015, hiperparametros obtenidos mediante busqueda con Optuna; en la segunda se descongelan las 30 capas superiores del backbone y se ajustan con una tasa de aprendizaje de 1e-5. Ambas fases usan early stopping sobre la perdida de validacion.

Los datos provienen del conjunto TensorFlow flower photos, con una particion 70/15/15 realizada **antes** de aplicar augmentation, de modo que solo el conjunto de entrenamiento se aumenta (volteo, rotacion, zoom, contraste, brillo y recorte). La entrada es una imagen RGB de 180x180 pixeles, y el escalado de pixeles forma parte del propio modelo, por lo que deben pasarse valores crudos en rango 0-255. El orden de las clases se proporciona en el archivo `class_names.json`.

## Capacidades

- Clasificacion de imagenes en cinco clases: daisy, dandelion, roses, sunflowers y tulips.
- Inferencia sobre imagenes RGB de 180x180 pixeles con preprocesado integrado en el modelo.
- Carga directa desde Keras (`keras.models.load_model`) sin dependencias adicionales mas alla de TensorFlow/Keras y `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de otro tipo: es exclusivamente un clasificador de vision.

## Casos de uso

- Clasificacion automatica de fotos de flores en aplicaciones de jardineria o botanica amateur: el modelo devuelve una de las cinco etiquetas con una precision de validacion del 89,4 %, suficiente para tareas de etiquetado asistido donde el usuario confirma el resultado.
- Prototipado de pipelines de transfer learning: sirve como plantilla reproducible para quien quiera adaptar MobileNetV2 a un conjunto de datos propio con augmentation y fine-tuning parcial documentados.
- Filtrado o organizacion de galerias fotograficas: permite separar imagenes de flores por especie en un flujo batch, siempre que las imagenes pertenezcan a las cinco clases cubiertas.
- Docencia y formacion en vision por computador: el codigo de entrenamiento en dos fases y el uso de Optuna lo convierten en un ejemplo didactico de ajuste fino controlado.
- Aplicaciones moviles o embebidas de bajo coste: MobileNetV2 es una arquitectura ligera disenada para dispositivos con recursos limitados, aunque no se han publicado medidas de latencia ni tamano de pesos.
- Pruebas de integracion con el ecosistema Hugging Face y Keras: util para verificar flujos de descarga (`hf_hub_download`) y carga de modelos `.keras` en entornos de CI.

## Benchmarks y rendimiento

| Conjunto | Precision |
|---|---|
| Validacion | 0.894 |
| Test | 0.896 |

No se han publicado resultados de benchmarks adicionales (ni comparativas con otros modelos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. MobileNetV2 es una arquitectura ligera, pero no se publica el tamano exacto de los pesos ni el consumo medido.
- GPU recomendadas: no disponible. Por la naturaleza de MobileNetV2, cabria esperar ejecucion adecuada en GPU de gama media y en CPU, pero no hay datos confirmados.
- Cabe en GPU consumer: previsiblemente si, dado que MobileNetV2 se disena para entornos ligeros, aunque no se aportan mediciones.
- Opciones de despliegue: Keras/TensorFlow nativo (carga con `keras.models.load_model`); no se documentan exportaciones a ONNX, TFLite, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanae-Ahalit/flower-classifier | no disponible | 180x180 px | 0.896 (test) | no disponible | Hugging Face, formato `.keras` |
| MobileNetV2 (ImageNet) | ~3.5 M (referencia de arquitectura) | 224x224 px | no aplica a esta tarea | Apache 2.0 (referencia) | TensorFlow/Keras, PyTorch |
| EfficientNet-B0 (referencia) | ~5.3 M (referencia de arquitectura) | 224x224 px | no aplica a esta tarea | Apache 2.0 (referencia) | Multiples frameworks |

No se dispone de comparativas directas publicadas por el autor frente a otros clasificadores de flores. Las filas de MobileNetV2 y EfficientNet-B0 se incluyen solo como referencia de arquitectura y no como resultados medidos sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- El modelo siempre predice una de las cinco clases, incluso ante objetos que no son flores; no incorpora clase "desconocido" ni umbral de confianza.
- Entrenado con aproximadamente 2.500 fotos distintas de cinco especies; la generalizacion fuera de esa distribucion (iluminacion, fondo, angulo, especies distintas) no esta garantizada.
- No se especifica la licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- El repositorio aparece con 0.0 GB de tamano; conviene verificar que el archivo `flower_model.keras` y `class_names.json` estan efectivamente disponibles antes de depender del modelo.
- No se documentan sesgos, pero el conjunto de datos de flores de TensorFlow tiene una composicion limitada y puede sobrerrepresentar ciertas condiciones de fotografia.
- No hay informacion sobre cuantizacion, exportacion a formatos moviles ni metricas de latencia, lo que limita su uso directo en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Hanae-Ahalit/flower-classifier
- Conjunto de datos TensorFlow flower photos: no se proporciona enlace en la informacion disponible.
- Paper o blog del autor: no disponible.
