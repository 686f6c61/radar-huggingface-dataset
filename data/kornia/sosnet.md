# kornia/sosnet

## Resumen

SOSNet es un descriptor local de parches de imagen de 128 dimensiones desarrollado originalmente por Yurong Tian, Xin Yu, Bin Fan, Fuchao Wu, Huub Heijnen y Vassileios Balntas, presentado en CVPR 2019. El repositorio `kornia/sosnet` distribuye los pesos preentrenados que consume la clase `kornia.feature.SOSNet` de la libreria Kornia, orientada a vision por computador diferenciable sobre PyTorch.

El modelo resuelve el problema de la correspondencia de puntos clave entre imagenes, es decir, el emparejamiento de descriptores de parches locales para tareas de vision como estimacion de homografias, reconstruccion 3D o registro de imagenes. Su aportacion tecnica principal es un termino de regularizacion de similitud de segundo orden anadido a la perdida de HardNet, que impone que la estructura del espacio de descriptores refleje la similitud entre parches a multiples escalas.

Es relevante para desarrolladores e investigadores porque ofrece pesos ligeros (el repositorio ocupa 0.0 GB segun Hugging Face, consistente con dos ficheros de pesos de una red convolucional pequena), licencia MIT y una integracion directa con Kornia, lo que permite usar el descriptor dentro de pipelines diferenciables de PyTorch sin dependencias adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional para descripcion de parches (patch descriptor), salida de 128 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de parches de 32x32) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, ficheros `.pth`) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`); ficheros `sosnet_32x32_liberty.pth` y `sosnet_32x32_hpatches_a.pth` |

## Arquitectura y entrenamiento

SOSNet es una red convolucional entrenada para producir descriptores de parches de 32x32 pixeles con salida de 128 dimensiones. La innovacion respecto a trabajos previos como HardNet es la inclusion de un termino de regularizacion de similitud de segundo orden en la funcion de perdida, que fuerza a que las relaciones de similitud entre descriptores (no solo los pares positivos y negativos directos) se preserven en el espacio de representacion a multiples escalas.

Los datos de entrenamiento no se detallan en la model card mas alla de los dos conjuntos asociados a los ficheros publicados: `sosnet_32x32_liberty.pth` entrenado con Liberty y `sosnet_32x32_hpatches_a.pth` entrenado con HPatches-A. No se indica el numero de tokens ni de muestras (no aplica al ser vision), ni si hubo etapas de ajuste adicionales, ni la composicion exacta del dataset.

## Capacidades

- Descripcion de parches de imagen de 32x32 en vectores de 128 dimensiones.
- Emparejamiento de puntos clave entre imagenes mediante similitud de descriptores.
- Integracion con `kornia.feature.SOSNet` dentro de pipelines de PyTorch diferenciables.
- Uso en tareas de vision geometrica: estimacion de homografias, matrices fundamentales y registro de imagenes.
- No dispone de capacidades linguisticas, de generacion de texto, codigo, matematicas ni tool calling.
- No dispone de modo de razonamiento ni etiquetas `think`.
- No dispone de soporte de agentes ni de vision multimodal de alto nivel (es un descriptor, no un modelo vision-language).

## Casos de uso

- Emparejamiento de puntos clave en SLAM visual: el descriptor de 128 dimensiones se usa para asociar caracteristicas entre fotogramas consecutivos y estimar el movimiento de la camara mediante matrices esenciales o fundamentales.
- Registro de imagenes medicas o satelitales: emparejamiento de parches entre dos tomas con cambios de iluminacion o perspectiva para calcular una homografia o una transformacion rigida.
- Reconstruccion 3D multi-vista: generacion de correspondencias densas o dispersas entre pares de imagenes como entrada a un pipeline de structure-from-motion.
- Estimacion de homografia para eliminacion de perspectiva en documentos o fotos: se extraen keypoints, se describen con SOSNet y se filtran con RANSAC para obtener la transformacion proyectiva.
- Pipelinas diferenciables de vision en PyTorch: al integrarse en Kornia, el descriptor puede usarse dentro de una red entrenada de extremo a extremo para tareas de correspondencia o estimacion geometrica.
- Evaluacion comparativa de descriptores locales: los dos ficheros de pesos (Liberty y HPatches-A) permiten reproducir experimentos de referencia sobre los conjuntos HPatches y Liberty para comparar frente a HardNet o SIFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de una red convolucional para parches de 32x32, la huella de memoria es muy reducida (del orden de decenas o pocos cientos de MB en funcion del tamano batch y la resolucion de la imagen sobre la que se extraen los parches).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; tambien puede ejecutarse en CPU para lotes pequenos.
- Compatibilidad con GPU de consumo: si, cabe ampliamente en GPUs consumer (por ejemplo, RTX 3060, RTX 4090) y en GPUs integradas para inferencia de baja carga.
- Opciones de despliegue: PyTorch y Kornia como via principal; no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Salida del descriptor | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| SOSNet (este modelo) | 128 dimensiones | PyTorch (`.pth`) | MIT | Hugging Face `kornia/sosnet` |
| HardNet | 128 dimensiones | PyTorch | no disponible en la informacion | Repositorios de los autores |
| SIFT (descriptor clasico) | 128 dimensiones | no aplica (algoritmo) | patente historica / uso abierto segun implementacion | OpenCV, librerias varias |
| SuperPoint | 256 dimensiones | PyTorch | no disponible en la informacion | Repositorios de los autores |

La comparativa se limita a los descriptores de parches locales mas habituales; no se dispone de datos de rendimiento de SOSNet en esta ficha para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es un descriptor de parches, no un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- Riesgo de correspondencias erroneas en escenas con texturas repetitivas, cambios extremos de iluminacion o grandes variaciones de escala; se recomienda filtrar con RANSAC u otra verificacion geometrica.
- La model card no documenta sesgos ni evaluaciones de robustez fuera de Liberty y HPatches-A.
- No se especifica el rendimiento en dominios distintos a los de entrenamiento (por ejemplo, imagenes medicas o termicas).
- La licencia MIT permite uso comercial y modificacion, pero se recomienda citar el paper original (CVPR 2019) en publicaciones derivadas.
- El repositorio en Hugging Face figura con 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden estar gestionados por punteros o LFS; conviene verificar la descarga real de los ficheros `.pth` antes de integrarlo en produccion.
- No se dispone de informacion sobre cuantizacion ni sobre exportacion a formatos ligeros; el despliegue en entornos sin PyTorch requerira conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/sosnet
- Repositorio original de los autores: https://github.com/yuruntian/SOSNet
- Documentacion de Kornia para `SOSNet`: https://kornia.readthedocs.io/en/latest/feature.html
- Paper (CVPR 2019): SOSNet: Second Order Similarity Regularization for Local Descriptor Learning (Tian, Yu, Fan, Wu, Heijnen, Balntas)
