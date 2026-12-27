# LibreYOLO/LibreYOLO26s-seg

## Resumen

LibreYOLO26s-seg es un modelo de segmentación de instancias en tiempo real desarrollado por LibreYOLO, perteneciente a la familia LibreYOLO26. Se trata de la variante de tamano "small" (s) de la rama de segmentación, entrenada para detectar y segmentar las 80 clases del conjunto de datos COCO con una entrada fija de 640 x 640 píxeles. Su propósito es ofrecer una alternativa de código abierto con licencia Apache 2.0 a los modelos YOLO tradicionales, manteniendo un equilibrio entre precisión y latencia.

El modelo cuenta con 9,74 millones de parámetros y 31,6 GFLOPs, y alcanza un Mask mAP 50:95 de 43,48 sobre COCO val2017. Se distribuye como un checkpoint de 39,6 MB en formato `.pt` (PyTorch) y se integra a través de la librería `libreyolo`, disponible desde la versión 1.10.0. Es relevante ahora porque cubre un hueco en el ecosistema: un modelo de segmentación de instancias rápido, pequeno y con licencia permisiva, adecuado para despliegues en producción en GPUs de gama media o inferior.

A diferencia de los modelos de lenguaje, no procesa texto ni mantiene un contexto conversacional: su dominio es exclusivamente la visión por computador, con una ventana de entrada de 640 x 640 píxeles y sin soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo detector YOLO con backbone HGNetv2 y cabeza de segmentación de instancias |
| Parametros totales | 9,74 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen fija de 640 x 640 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin modulo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), 39,6 MB |

## Arquitectura y entrenamiento

LibreYOLO26s-seg es una red de segmentación de instancias de tipo YOLO. El backbone es HGNetv2, inicializado desde el checkpoint de Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez parte de pesos de ImageNet de PaddleClas. Sobre esa base se construye una cabeza de segmentación de instancias que opera sobre una entrada fija de 640 x 640 píxeles para predecir máscaras de las 80 clases de COCO.

El entrenamiento se realizó en cuatro fases encadenadas: 1) inicialización del backbone con el checkpoint de D-FINE (Objects365); 2) entrenamiento del detector completo sobre Objects365 v2, que produce `LibreYOLO26s-obj365`; 3) ajuste fino sobre COCO train2017, que produce `LibreYOLO26s`; 4) ajuste fino del detector para segmentación de instancias sobre COCO train2017, que da lugar a este modelo. No se documenta en la información disponible el uso de RLHF/DPO ni técnicas de razonamiento, al no tratarse de un modelo de lenguaje.

## Capacidades

- Segmentación de instancias en tiempo real, con salida de máscaras por objeto.
- Detección de las 80 clases de COCO (categorías de uso cotidiano: personas, vehículos, animales, utensilios, etc.).
- Entrada de imagen de 640 x 640 píxeles con inferencia de baja latencia (4,84 ms en T4 según la model card).
- Integración directa con la librería `libreyolo` mediante `model("image.jpg", save=True)` para guardar resultados visuales.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades de modelos multimodales.

## Casos de uso

- Segmentación de objetos en tiempo real en vídeo: el modelo procesa cuadros a 640 x 640 con 4,84 ms en T4, lo que permite su uso en pipelines de detección y segmentación por frame en aplicaciones de vigilancia, tráfico o robótica.
- Recuento y seguimiento de individuos en escenas: al segmentar personas como instancias separadas, facilita el análisis de ocupación y la estimación de flujo de personas en espacios públicos o comercios.
- Automatización en líneas de producción industrial: la segmentación de instancias permite delimitar piezas y detectar defectos o anomalías sobre objetos concretos en cinta transportadora.
- Análisis de imágenes en agricultura de precisión: la segmentación de cultivos y malezas como instancias permite calcular superficies y aplicar tratamientos localizados.
- Preprocesado para sistemas de conducción asistida: la segmentación de vehículos, peatones y señales en 640 x 640 sirve como etapa previa para modelos de planificación de trayectorias.
- Uso en placas embebidas o dispositivos de borde: con 9,74 M de parámetros y 31,6 GFLOPs, puede desplegarse en GPUs de gama media o en dispositivos edge para tareas de inspección visual sin conexión.
- Etiquetado automático de datasets de visión: generar máscaras iniciales que luego se revisan manualmente para acelerar la creación de nuevos conjuntos de datos.

## Benchmarks y rendimiento

Datos declarados por el autor (verificados: no).

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| **LibreYOLO26s-seg** | **43,5** | **9,74** | **31,6** | **4,84** |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

Conjunto de evaluación: COCO val2017. El valor exacto declarado para este modelo es 43,48 de Mask mAP 50:95 (redondeado a 43,5 en la tabla comparativa de la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 9,74 M de parámetros y una entrada de 640 x 640, el consumo es reducido y no debería superar la franja de las consumer GPUs actuales.
- GPUs recomendadas: la model card reporta latencia de 4,84 ms en una NVIDIA T4, por lo que una T4 es suficiente para uso en producción con holgura.
- Cabe en consumer GPU: sí, el reducido número de parámetros (9,74 M) y FLOPs (31,6 G) permiten su ejecución en GPUs de consumo; no se detallan modelos concretos en la información disponible.
- Opciones de despliegue: la librería oficial `libreyolo` (instalación vía `pip install -U libreyolo`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: 4,84 ms por inferencia en NVIDIA T4 para la entrada de 640 x 640.

## Comparativa con modelos similares

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 | Apache 2.0 |
| **LibreYOLO26s-seg** | **43,5** | **9,74** | **31,6** | **4,84** | Apache 2.0 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 | Apache 2.0 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 | Apache 2.0 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 | Apache 2.0 |

No se han publicado en la información disponible comparativas con modelos externos a la familia LibreYOLO26 (por ejemplo, otras familias YOLO o modelos de segmentación de instancias de terceros).

## Limitaciones y advertencias

- El modelo está limitado a las 80 clases de COCO; no detecta ni segmenta categorías fuera de ese conjunto.
- La entrada es fija a 640 x 640 píxeles, lo que puede penalizar la precisión en objetos muy pequenos o en escenas de muy alta resolución.
- El resultado de Mask mAP 50:95 (43,48) está marcado como no verificado (`verified: false`) en el model-index; conviene reproducirlo antes de usarlo como referencia en producción.
- No se documentan sesgos específicos ni riesgos de alucinación, pero al ser un modelo de visión entrenado sobre COCO, hereda los sesgos de composición y anotación de ese dataset.
- No dispone de soporte multilingüe ni de módulo de lenguaje, por lo que no puede generar descripciones textuales ni responder preguntas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se respeten las atribuciones indicadas en el fichero NOTICE del repositorio.
- El repositorio en Hugging Face aparece con 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo recién publicado (creado el 2026-12-24), por lo que puede carecer de validación comunitaria.
- Requiere la librería `libreyolo` en versión 1.10.0 o superior; no se documentan formatos alternativos de exportación (ONNX, TensorRT, GGUF) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-seg
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (libreyolo26): https://github.com/LibreYOLO/libreyolo26
- Documentación de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección completa de modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint base D-FINE (Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
