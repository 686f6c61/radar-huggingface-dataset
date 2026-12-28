# dardan-robotics/infrared-plume-baseline

## Resumen

Dardan infrared plume baseline es un modelo de deteccion de objetos en infrarrojos desarrollado por Dardan Robotics, Inc., construido mediante fine-tuning del detector TorchVision Faster R-CNN MobileNetV3 Large 320 FPN. El modelo predice una unica clase de primer plano, `plume_candidate`, sobre fotogramas de video termico, y se publica como referencia de investigacion para la deteccion de penachos candidatos a fuga de gas.

Se ha entrenado sobre 3.947 fotogramas anotados del dataset Plume Boxes, con 18.979.029 parametros y un repositorio de 0,1 GB. El punto de partida es el checkpoint COCO de TorchVision, al que se reemplaza el predictor de cajas.

La relevancia del modelo es metodologica mas que operativa: el autor documenta de forma transparente que el baseline falla 1.352 de las 1.531 regiones de referencia del conjunto de test y desaconseja explicitamente su uso para descartar una fuga o para disparar movimientos de robot, apagados o alarmas. Es, por tanto, una linea base reproducible para investigacion en vision termica industrial, no un sistema de deteccion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone MobileNetV3 Large 320 y FPN (TorchVision) |
| Parametros totales | 18.979.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en punto flotante) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | object-detection |
| Clases | 2 (ID 0: fondo, ID 1: `plume_candidate`) |
| Libreria | torchvision |
| Version de entrenamiento | PyTorch 2.16.0+cu132, TorchVision 0.29.2+cu132 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un detector Faster R-CNN de dos etapas con backbone MobileNetV3 Large 320 y Feature Pyramid Network (FPN), tomado del catalogo de TorchVision. Se parte del checkpoint preentrenado en COCO y se sustituye el predictor de cajas por uno de dos clases (fondo y `plume_candidate`). El modelo devuelve como maximo 12 propuestas por imagen con un umbral de puntuacion interno de 0,01; en inferencia se aplica ademas un umbral operativo de 0,50 en la evaluacion publicada.

El entrenamiento se realizo durante 10 epocas sobre una NVIDIA L40S, con aumento de apariencia y de orientacion horizontal, optimizador SGD y semilla 104. La seleccion del checkpoint se hizo unicamente por AP50 de validacion sobre 781 imagenes, y el autor indica que eligio la epoca 1. El conjunto de entrenamiento incluye fotogramas diurnos y nocturnos, mientras que los conjuntos de validacion y test contienen exclusivamente anotaciones diurnas; el rendimiento nocturno queda sin medir. Los datos provienen de 3.947 fotogramas grabados del dataset Plume Boxes, con anotaciones originales de samhormozian/GasLeakPlumes, y el test agrupa cinco grupos de pistas conectadas.

## Capacidades

- Deteccion de objetos en imagenes infrarrojas con una unica clase de primer plano (`plume_candidate`).
- Localizacion mediante cajas delimitadoras en pixeles de la imagen de entrada, con salida de confianza seguida de coordenadas izquierda, superior, derecha e inferior.
- Procesamiento de imagenes con cajas simultaneas: los clips de test contienen varias cajas por fotograma.
- Inferencia en CPU y GPU; el autor verifico en CPU el reensamblado del modelo frente a los fotogramas primero, medio y ultimo del conjunto reservado, con diferencias inferiores a 0,005 respecto a las puntuaciones en GPU.
- Carga segura de pesos en formato SafeTensors, sin pickle ejecutable.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision general, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en deteccion termica de fugas de gas: el modelo sirve como linea base reproducible con la que comparar detectores mas recientes sobre el mismo conjunto de pistas, dado que se publican curvas de aprendizaje y predicciones crudas de test.
- Analisis de errores en vision industrial: al liberar `eval.json` y `test.jsonl`, permite estudiar falsos positivos y falsos negativos por grupo de pistas y disentir si el problema es de datos (por ejemplo, dos de cinco grupos sin ninguna deteccion) o de arquitectura.
- Prototipado academico de segmentacion y deteccion de penachos: el bajo numero de parametros (18,98 millones) y el tamano de repositorio de 0,1 GB facilitan experimentos rapidos en entornos con recursos limitados.
- Generacion de anotaciones asistidas para revision humana: con un umbral bajo (el modelo emite propuestas hasta 0,01 y como maximo 12 por imagen), puede usarse como preanotador en un bucle de etiquetado, siempre con validacion manual posterior.
- Evaluacion de despliegue en robotica aerea o terrestre: el modelo es adecuado para pruebas de integracion en pipelines de vision embebida con Faster R-CNN MobileNetV3, sin que ello implique uso operativo real.
- Docencia y formacion en fine-tuning de detectores TorchVision: el repositorio incluye `train.py` e `infer.py` y describe el procedimiento completo desde el checkpoint COCO, lo que lo convierte en un ejemplo didactico de extremo a extremo.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test (744 fotogramas positivos, retenidos por pistas de origen conectadas):

| Medida de test | Valor |
|---|---|
| AP50, una clase, 101 niveles de recall | 0,0856 |
| Precision con puntuacion >= 0,50 | 44,09% |
| Recall con puntuacion >= 0,50 | 11,69% |
| Detecciones con puntuacion >= 0,50 | 406 |
| Cajas de referencia emparejadas (IoU >= 0,50) | 179 |
| Detecciones sin emparejar | 227 |
| Regiones de referencia falladas | 1.352 de 1.531 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 18,98 millones de parametros en punto flotante de 32 bits, el peso ronda los 76 MB, por lo que la huella de memoria en inferencia es pequena y dominada por las activaciones y la imagen de entrada.
- GPU recomendadas: el autor entreno en una NVIDIA L40S; cualquier GPU CUDA con al menos unos pocos GB de VRAM es suficiente para ejecutar el modelo.
- Cabe en GPU de consumo: si, la arquitectura MobileNetV3 con resolucion de entrada de 320 pixeles es de las mas ligeras de TorchVision y puede ejecutarse en GPUs de gama de entrada; el autor tambien verifico la inferencia en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y TorchVision (`python infer.py /ruta/frame.png`); el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles. El model card no publica tiempos de inferencia; solo indica variabilidad en ejecucion en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia, el propio autor indica que el modelo parte del checkpoint COCO de TorchVision Faster R-CNN MobileNetV3 Large 320 FPN, cuyo rendimiento en COCO no se traslada a este dominio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dardan infrared plume baseline | 18.979.029 | no disponible | CC BY 4.0 | Hugging Face (0 descargas, 0 likes) |
| Faster R-CNN MobileNetV3 Large 320 FPN (TorchVision COCO) | no disponible en esta ficha | no disponible | Licencia de PyTorch Vision (BSD) | Documentacion de PyTorch Vision |
| Alternativas de deteccion termica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: con umbral 0,50, el recall es del 11,69% y se pierden 1.352 de 1.531 regiones de referencia. El autor prohibe explicitamente usarlo para descartar una fuga o para disparar movimientos de robot, apagados o alarmas.
- Dos de los cinco grupos de pistas del test no producen ninguna deteccion, lo que incluye 1.087 de los 1.531 objetivos. La recall agregada mezcla cajas de grupos con conexiones de origen o instalacion compartidas y no sustituye a validacion en sitios independientes.
- El rendimiento nocturno no esta medido: el entrenamiento incluye noche, pero validacion y test solo tienen anotaciones diurnas.
- No hay grabaciones negativas confirmadas, por lo que las horas entre falsas alarmas y los umbrales operativos seguros son desconocidos.
- El conjunto de test contiene varias cajas simultaneas por fotograma, mientras que validacion tiene una de media por imagen, por lo que la distribucion de test es mas dificil que la de seleccion.
- Riesgo de alucinacion: no aplica en sentido textual, pero si en forma de falsos positivos, con 227 detecciones sin emparejar frente a 179 emparejadas en el umbral 0,50. La precision es del 44,09%.
- La identidad del gas y la tasa de liberacion son desconocidas para el modelo.
- Restricciones de licencia: CC BY 4.0 exige atribucion a Dardan Robotics, Inc. y a las anotaciones originales de samhormozian/GasLeakPlumes, y conservar el aviso de alcance upstream y los derechos de terceros. El desarrollo del modelo no concede nuevos derechos sobre los videos de origen.
- Seguridad en produccion: los pesos se almacenan en SafeTensors sin pickle ejecutable, pero el autor advierte de cargar solo codigo revisado (los scripts `infer.py` y `train.py`).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/infrared-plume-baseline
- Dataset de entrenamiento (Plume Boxes): https://huggingface.co/datasets/dardan-robotics/plume-boxes
- Anotaciones originales (GasLeakPlumes): https://huggingface.co/datasets/samhormozian/GasLeakPlumes
- Checkpoint base de TorchVision: https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.detection.fasterrcnn_mobilenet_v3_large_320_fpn.html
- Repositorio PyTorch Vision y su licencia: https://github.com/pytorch/vision/blob/main/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Artefactos mencionados en el model card (relativos al repositorio): `by-track.csv`, `eval.json`, `test.jsonl`, `infer.py`, `train.py`.
