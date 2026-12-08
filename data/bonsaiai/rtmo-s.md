# bonsaiai/RTMO-s

## Resumen

RTMO-s es un modelo de deteccion de keypoints (pose estimation) de una sola etapa desarrollado originalmente por el equipo de MMPose (OpenMMLab) y publicado en Hugging Face bajo el identificador Xenova/RTMO-s. El repositorio que nos ocupa, bonsaiai/RTMO-s, no es el modelo original, sino una conversion cuantizada del mismo realizada por bonsaiai para ejecutarse sobre unidades de procesamiento neuronal (NPU) especificas: la NPU AMD Ryzen AI (arquitectura XDNA2, Strix Point y posteriores), el Apple Neural Engine (a traves de Core AI) y la CPU mediante paquetes Core ML.

El modelo resuelve una tarea concreta: detectar a todas las personas presentes en una imagen y estimar sus 17 keypoints del esqueleto COCO en una sola pasada, sin necesidad de un detector de personas independiente. Con solo 9,9 millones de parametros y una entrada de imagen redimensionada a 640x640 pixeles, esta pensado para inferencia en el borde (edge), donde el coste computacional y el consumo energetico son criticos.

Su relevancia actual radica en que demuestra el patron de despliegue de modelos de vision en NPUs de consumo: el repositorio no contiene pesos en formato transformers, GGUF ni ONNX, sino exportaciones especificas para cada acelerador (IRON para AMD, Core AI para Apple, Core ML para CPU), lo que permite ejecutar el modelo sin conversion previa en portatiles y equipos de sobremesa con NPU integrada. Es, por tanto, un artefacto de despliegue mas que un modelo entrenable o reutilizable en pipelines convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMO (Real-Time Multi-person Pose estimation), detector de una etapa basado en transformer/CNN segun el modelo base Xenova/RTMO-s; no se detalla en la informacion disponible |
| Parametros totales | 9,9 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | cuantizacion para NPU (exportaciones IRON, Core AI y Core ML); el detalle numerico exacto no esta disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | exportaciones propietarias de bonsaiai: `.amd-npu2` (IRON), `.coreai`, `.mlpackage` (Core ML); no incluye safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

RTMO (Real-Time Multi-person Pose estimation) es una arquitectura de una sola etapa que combina la deteccion de personas y la estimacion de keypoints en un unico paso, eliminando la necesidad de un detector de personas separado como ocurre en los enfoques top-down clasicos. El modelo procesa la imagen completa redimensionada a 640x640 y devuelve directamente las instancias de persona junto con sus 17 keypoints COCO. La variante "s" (small) del modelo base cuenta con 9,9 millones de parametros, lo que la situa en el rango de modelos ligeros aptos para inferencia en tiempo real.

Los detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes, la composicion de los datos y si se emplearon tecnicas de ajuste fino adicionales no estan disponibles en la informacion proporcionada; se remite a la model card del modelo base Xenova/RTMO-s y al repositorio de MMPose para esos datos. La innovacion tecnica destacable de este repositorio concreto no esta en el entrenamiento, sino en la conversion: bonsaiai exporta los pesos originales a formatos nativos de NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine, Core ML para CPU), con compilacion anticipada por chip en el caso de Apple (`coreai-<chip>` para M1 a M5 y sus variantes) y compilacion en el primer uso cuando no existe carpeta especifica para el chip.

## Capacidades

- Deteccion de personas en imagen y estimacion de 17 keypoints COCO por persona en una sola pasada, sin detector de personas auxiliar.
- Estimacion de pose multi-persona en tiempo real, adecuada para fotogramas de video y aplicaciones de baja latencia.
- Ejecucion en NPU de consumo: AMD Ryzen AI (XDNA2), Apple Neural Engine (Core AI) y CPU via Core ML.
- Descarga selectiva por parte del runtime bonsaiai: solo se descargan los artefactos que la NPU de la maquina puede ejecutar (aproximadamente 0,06 GB por maquina).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision para keypoint detection.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Analisis de forma deportiva en tiempo real: el modelo estima los keypoints del esqueleto de deportistas en cada fotograma a 640x640, lo que permite calcular angulos articulares y detectar posturas incorrectas en aplicaciones de entrenamiento que corren en un portatil con NPU AMD o un Mac con Neural Engine, sin enviar video a la nube.
- Control por gestos y seguimiento corporal en aplicaciones de escritorio: al ejecutarse sobre la NPU integrada, el modelo puede procesar la camara web de forma continua con bajo consumo energetico, habilitando interfaces sin raton o experiencias interactivas en museos y expositores.
- Monitorizacion de ergonomia en puestos de trabajo: integrado en una herramienta de escritorio, detecta la postura del trabajador frente al ordenador y alerta de malas posiciones sostenidas, aprovechando la inferencia local para preservar la privacidad del video.
- Preprocesado para animacion y motion capture de bajo coste: los 17 keypoints por persona sirven como entrada para rigging 2D o retargeting de animaciones en estudios pequenos, ejecutandose en el mismo equipo de edicion sin GPU dedicada.
- Analisis de aforo y comportamiento en retail: el modelo detecta personas y su pose en imagenes de camaras fijas para estimar orientacion y actividad (por ejemplo, si un cliente esta mirando un estante), desplegado en dispositivos de borde con NPU para evitar transmitir video.
- Investigacion en vision por computador: sirve como referencia ligera (9,9 M de parametros) para experimentos de pose estimation en entornos con recursos limitados, y como ejemplo de pipeline de cuantizacion y exportacion a NPU para estudiar el impacto de la conversion en la precision de los keypoints.
- Aplicaciones de realidad aumentada en macOS: al compilarse para el Apple Neural Engine via Core AI, puede integrarse en apps de RA que superpongan elementos sobre el cuerpo del usuario en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio bonsaiai/RTMO-s remite explicitamente a la model card del modelo base Xenova/RTMO-s para conocer "que hace el modelo y con que calidad", pero no incluye metricas propias (AP de keypoints, latencia ni throughput) de las exportaciones cuantizadas.

## Requisitos de hardware

- VRAM/memoria en ejecucion: aproximadamente 0,55 GB en la NPU AMD Ryzen AI (XDNA2) y 0,28 GB en el Apple Neural Engine; en CPU el consumo no se especifica.
- Memoria minima de maquina: 8 GB para las rutas AMD XDNA2 y Apple Neural Engine.
- GPUs: no aplica; el modelo esta disenado para NPU y CPU, no para GPU dedicada. No se mencionan A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: si, en portatiles y equipos con AMD Ryzen AI (Strix Point o posterior) y en cualquier Mac con Core AI (macOS 27 o posterior, chips M1 a M5 y variantes c/s/d).
- Opciones de despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-image pose -m RTMO-s`). No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni ONNX Runtime.
- Descarga por maquina: aproximadamente 0,06 GB (solo los artefactos que la NPU local ejecuta).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Enfoque | Licencia | Despliegue en NPU |
|---|---|---|---|---|---|
| bonsaiai/RTMO-s (este) | 9,9 M | 640x640 | Una etapa, multi-persona | Apache 2.0 | Si (AMD XDNA2, Apple ANE, CPU) |
| Xenova/RTMO-s (base) | 9,9 M | 640x640 | Una etapa, multi-persona | Apache 2.0 | No (pesos originales) |
| Otros modelos de pose de una etapa (p. ej. YOLO-Pose, RTMPose) | no disponible | no disponible | Una etapa | no disponible | no disponible |

La comparacion cuantitativa de precision y latencia con alternativas no esta disponible en la informacion proporcionada. La diferencia principal de este repositorio frente al modelo base es el empaquetado para NPU, no el modelo en si.

## Limitaciones y advertencias

- El repositorio contiene unicamente artefactos para el runtime bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y su `config.json` no es una configuracion de transformers. No puede cargarse con herramientas estandar.
- La cuantizacion para NPU puede degradar la precision de los keypoints respecto al modelo original en fp32; no se han publicado metricas que cuantifiquen esa perdida.
- La entrada se fuerza a 640x640, lo que puede distorsionar la geometria de imagenes con relaciones de aspecto muy alejadas de 1:1 y afectar a la precision en personas muy alargadas o muy pequenas en el encuadre.
- Modelo entrenado sobre el esquema de 17 keypoints COCO; no cubre keypoints de manos, cara detallada ni esqueletos con otra topologia.
- Rendimiento en Windows a traves de XRT para AMD XDNA2 marcado como "no comprobado todavia" en la model card; solo Linux esta verificado para esa ruta.
- Apple Neural Engine requiere macOS 27 o posterior; Macs con chips sin carpeta `coreai-<chip>` deben compilar en el primer uso, lo que anade latencia inicial.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de vision entrenado con datos COCO, es previsible que herede sesgos de representacion del dataset original, pero no se documentan.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir detecciones falsas de personas o keypoints mal localizados en escenas ocluidas o con poca luz.
- Licencia Apache 2.0 permite uso comercial, pero los artefactos derivados de la cuantizacion se distribuyen bajo la misma licencia del modelo original; conviene revisar la licencia de MMPose referenciada en la model card.
- Dependencia total del proyecto bonsaiai (repositorio en GitHub de shibukawa): si el runtime deja de mantenerse, los artefactos quedan inutilizables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/RTMO-s
- Modelo base: https://huggingface.co/Xenova/RTMO-s
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia de MMPose (modelo original): https://github.com/open-mmlab/mmpose/blob/main/LICENSE
- Repositorio MMPose (OpenMMLab): https://github.com/open-mmlab/mmpose
