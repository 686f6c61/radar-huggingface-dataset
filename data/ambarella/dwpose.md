# Ambarella/DWPose

## Resumen

DWPose es un framework de estimacion de pose humana de cuerpo completo (whole-body pose estimation) que detecta keypoints de cuerpo, cara, manos y pies en un unico modelo. Fue desarrollado originalmente por IDEA-Research y publicado en el paper "Effective Whole-body Pose Estimation with Two-stages Distillation" (arXiv:2307.15880). La version alojada en este repositorio, `Ambarella/DWPose`, es un port de la variante Tiny (DWPose-t) preparado por Ambarella para su despliegue en los aceleradores de vision de la compania (N1-655, X7, CV7, CV72 y CV75) a traves del SDK Cooper 3.0.0 y Cooper Foundry 3.0.

Se trata de un modelo de vision por computador especializado, no de un modelo de lenguaje: no genera texto ni mantiene conversacion. Su relevancia radica en que integra en una sola red la deteccion de las cuatro regiones anatomicas (body, face, hands, feet) con una resolucion de entrada de 3x256x192, lo que lo hace adecuado para inferencia en tiempo real en dispositivos de borde (edge) y como componente de condicionamiento de pose en pipelines de generacion de imagen y video.

El repositorio tiene un tamano de 0.0 GB, 28 descargas y 0 likes en el momento de la consulta, y expone los pesos compilados en formato binario especifico de Ambarella (`.bin`), no pesos PyTorch estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de estimacion de pose 2D (whole-body) con destilacion de conocimiento en dos etapas; detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 3x256x192) |
| Tipos de cuantizacion | Activaciones en fp16 (sufijo `act16` en los ficheros); tipo de peso no disponible |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | no disponible |
| Formato de pesos | Binarios `.bin` para dispositivos Ambarella (N1-655, X7, CV7, CV72, CV75); pesos originales PyTorch `.pth` enlazados en la model card |

## Arquitectura y entrenamiento

DWPose emplea una destilacion de conocimiento en dos etapas para mejorar la precision y la eficiencia de los estimadores de pose, de modo que un unico modelo detecta keypoints de cuerpo, cara, manos y pies. La variante Tiny (DWPose-t) es la mas ligera de la familia, que abarca desde Tiny hasta Large para cubrir distintos requisitos de precision y computo. La model card no detalla la topologia exacta de la red ni el numero de parametros.

Como datos de entrenamiento se referencia el dataset COCO, con resolucion de entrada 3x256x192. No se indica el numero de imagenes, la composicion exacta del dataset ni si hubo tecnicas posteriores como RLHF o DPO (no aplicables a este tipo de modelo). La model card enlaza el codigo oficial en GitHub y los pesos originales de DWPose-Tiny (`dw-tt_ucoco.pth`), lo que sugiere el uso de anotaciones UCoco en la variante Tiny.

## Capacidades

- Estimacion de pose humana 2D de cuerpo completo en un unico modelo: body, face, hands y feet keypoints.
- Inferencia sobre imagenes estaticas a resolucion 3x256x192.
- Integracion en frameworks de seguimiento de personas (pose tracking), reconocimiento de gestos e interaccion persona-computadora.
- Uso como componente de condicionamiento de pose (pose conditioning) en pipelines de generacion de imagen y video, por ejemplo para guiar la sintesis de figuras humanas.
- Despliegue en dispositivos de borde Ambarella mediante Cooper SDK 3.0.0 y Cooper Foundry 3.0.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-step ni capacidades multilingues.

## Casos de uso

- Seguimiento de pose humana en tiempo real en camaras de borde: los binarios para N1-655, X7, CV7, CV72 y CV75 permiten ejecutar DWPose-t directamente en SoC Ambarella a 3x256x192, adecuado para vigilancia y conteo de personas sin enviar video a la nube.
- Reconocimiento de gestos para interaccion persona-computadora: los keypoints de cuerpo y manos que produce el modelo permiten clasificar gestos y controlar interfaces sin contacto en quioscos o paneles.
- Analisis deportivo: la extraccion de esqueletos por fotograma sirve para medir angulos articulares, postura y cinematica basica en sesiones de entrenamiento.
- Animacion y captura de movimiento simplificada: los keypoints de cuerpo, cara y manos se pueden mapear a rigs 2D/3D para animar personajes a partir de video.
- Condicionamiento de modelos de generacion de imagen/video: la model card indica explicitamente que DWPose se usa como componente de pose conditioning en workflows de generacion, por ejemplo para controlar la postura de figuras generadas.
- Estimacion de postura ergonomica en planta: con la variante Tiny y fp16 en dispositivos de borde se pueden detectar posturas de trabajo en tiempo real sin infraestructura adicional.
- Preprocesado para modelos de vision posteriores: el esqueleto extraido puede alimentar clasificadores de accion o sistemas de evaluacion de riesgos sin requerir el video crudo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para una entrada 3x256x192 en fp16 cabe holgadamente en cualquier GPU consumer (menos de 1 GB de pesos en el caso de las variantes Tiny, aunque el dato no esta publicado); en CPU es viable para inferencia por lotes.
- GPU recomendadas: no se indican GPU de escritorio en la model card; el despliegue objetivo son los aceleradores Ambarella N1-655, X7, CV7, CV72 y CV75 con Cooper SDK 3.0.0 / Cooper Foundry 3.0. Para desarrollo con los pesos PyTorch originales (`dw-tt_ucoco.pth`) es necesario el codigo de IDEA-Research/DWPose y un entorno PyTorch estandar.
- Cabe en GPU consumer: si (tamano de modelo Tiny y resolucion pequena), aunque no se indica una lista concreta de GPUs soportadas.
- Opciones de despliegue: Cooper SDK/Foundry con los binarios `.bin` para dispositivos Ambarella; codigo oficial de DWPose (IDEA-Research/DWPose) con los pesos `.pth` originales para entornos PyTorch. No se indican exportaciones a ONNX, TensorRT o similares.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWPose-t (Ambarella) | Pose 2D whole-body, Tiny | Cuerpo, cara, manos, pies | 3x256x192 | no disponible | Binarios `.bin` Ambarella en este repositorio |
| DWPose-t (yzd-v / IDEA-Research) | Pose 2D whole-body, Tiny | Cuerpo, cara, manos, pies | 3x256x192 | no disponible en esta informacion | Pesos `.pth` originales enlazados en la model card |
| Otros estimadores de pose whole-body (p. ej. RTMPose, OpenPose) | Pose 2D | Cuerpo / whole-body segun variante | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar metricas numericas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento se apoya en COCO y, para la variante Tiny, en datos tipo UCoco, por lo que puede heredar sesgos de cobertura demografica del dataset.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero pueden generarse keypoints espurios en oclusiones, posturas extremas o escenas con poca luz.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision con resolucion fija 3x256x192, lo que limita la precision en personas pequenas en la imagen.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar que el uso comercial sea libre; debe verificarse antes de produccion.
- Caveat importante: los ficheros publicados son binarios propietarios para los dispositivos Ambarella con Cooper SDK 3.0.0 / Cooper Foundry 3.0; no son directamente cargables en PyTorch. Para otros entornos hay que usar los pesos originales `.pth` del proyecto DWPose.
- Tamano del repositorio 0.0 GB y pocas descargas (28) sugieren una publicacion reciente o de baja difusion; conviene validar la integridad de los binarios antes de desplegarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/DWPose
- Paper: https://arxiv.org/abs/2307.15880
- Codigo oficial DWPose: https://github.com/IDEA-Research/DWPose
- Pesos originales DWPose-Tiny: https://huggingface.co/yzd-v/DWPose/blob/main/dw-tt_ucoco.pth
- Dataset COCO: https://cocodataset.org/#home
- Binario N1-655: https://huggingface.co/Ambarella/DWPose/blob/main/n1-655_dwpose_t_act16.bin
- Binario X7: https://huggingface.co/Ambarella/DWPose/blob/main/x7_dwpose_t_act16.bin
- Binario CV7: https://huggingface.co/Ambarella/DWPose/blob/main/cv7_dwpose_t_act16.bin
- Binario CV72: https://huggingface.co/Ambarella/DWPose/blob/main/cv72_dwpose_t_act16.bin
- Binario CV75: https://huggingface.co/Ambarella/DWPose/blob/main/cv75_dwpose_t_act16.bin
