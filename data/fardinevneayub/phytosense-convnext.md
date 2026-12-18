# Fardinevneayub/PhytoSense-ConvNeXt

## Resumen

PhytoSense-ConvNeXt es un clasificador de imagenes basado en ConvNeXt-Tiny (256x256 RGB) afinado para el diagnostico automatico de enfermedades foliares en cultivos. Lo desarrolla el usuario Fardinevneayub y se distribuye en Hugging Face bajo licencia MIT con la libreria `timm`. El modelo resuelve una tarea concreta de vision por computador: clasificar imagenes de hojas en clases de patologia vegetal, entrenado sobre una combinacion de los conjuntos PlantVillage y PlantDoc.

El autor declara una precision de validacion del 99,26 % en la tarea de clasificacion de enfermedades foliares. El repositorio ocupa aproximadamente 0,1 GB e incluye los pesos en un fichero `plant_disease_mvp.pth` y el mapeo de clases en `classes.json`. La model card asocia el modelo a una aplicacion web de demostracion en Streamlit y a un pipeline clinico en GitHub que anade capas de explicabilidad (Grad-CAM), estimacion de incertidumbre y reglas agronomicas.

Es relevante ahora porque ejemplifica el patron de modelos pequenos de vision especializados en un dominio vertical (agritech) que se pueden desplegar en GPU de consumo o incluso en CPU, con codigo abierto y licencia permisiva, y con un enfasis explicito en explicabilidad y deteccion de fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (`convnext_tiny` de `timm`) |
| Parametros totales | no disponible (ConvNeXt-Tiny tiene del orden de 28 M de parametros en su configuracion estandar, dato no declarado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 256x256 RGB) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`; no se declaran variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes); etiquetas de clase en `classes.json` |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pth`) y mapeo de clases en JSON (`classes.json`) |

## Arquitectura y entrenamiento

El backbone es ConvNeXt-Tiny, una red convolucional moderna de la familia ConvNeXt que sustituye los bloques clasicos de ResNet por disenos inspirados en transformers (convoluciones depthwise de kernel grande, normalizacion LayerNorm y activacion GELU). El modelo se carga con `timm.create_model("convnext_tiny", pretrained=False, num_classes=len(class_names))` y se le inyectan los pesos afinados del repositorio. La entrada es una imagen RGB de 256x256.

El entrenamiento se realizo sobre una combinacion de los datasets PlantVillage y PlantDoc, orientada a clasificacion de enfermedades foliares. La model card no detalla el numero de imagenes, la composicion exacta del dataset, el numero de epocas, la funcion de perdida ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se documenta si hubo una fase de preentrenamiento adicional ni que pesos preentrenados de partida se usaron. La model card menciona capas adicionales en la aplicacion de produccion (no en el modelo en si): puntuacion de confianza XAI basada en alineacion Grad-CAM con lesiones segmentadas, incertidumbre epistemica con 4x Test-Time Augmentation y scoring de fuera de distribucion basado en energia, y un motor de decision agronomica con simulacion de progresion necrotica a 7 dias, comprobacion de lavado por lluvia con Open-Meteo y calculo de dosis de pulverizacion.

## Capacidades

- Clasificacion de imagenes de hojas en clases de enfermedad foliar (pipeline `image-classification`).
- Entrada de imagen RGB a 256x256.
- Integracion con el ecosistema `timm` y PyTorch para carga e inferencia.
- Soporte de explicabilidad a traves de Grad-CAM en el pipeline de la aplicacion de demostracion (no forma parte del checkpoint).
- Estimacion de incertidumbre y deteccion de fuera de distribucion mediante TTA y scoring basado en energia, segun la model card (implementado en la aplicacion, no en el modelo).
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Diagnostico asistido en campo: una aplicacion movil captura una foto de una hoja y el modelo devuelve la clase de patologia; al ser ConvNeXt-Tiny a 256x256, la inferencia es ligera y puede ejecutarse en dispositivos con recursos limitados.
- Triaje en invernadero o cooperativa agricola: procesar lotes de imagenes de hojas recogidas por operarios para priorizar inspecciones y tratamientos, aprovechando la precision declarada del 99,26 % en validacion.
- Integracion en pipelines de vision con `timm`: cargar el checkpoint con `timm.create_model` y `load_state_dict` dentro de un servicio de inferencia existente basado en PyTorch.
- Sistema de alerta temprana con reglas agronomicas: combinar la prediccion de clase con el motor de decision de la aplicacion (progresion necrotica, lavado por lluvia con Open-Meteo, calculo de dosis) para recomendar ventanas de pulverizacion.
- Auditoria y explicabilidad en entornos regulados: usar Grad-CAM y la puntuacion de confianza XAI para justificar la prediccion ante tecnicos agricolas o inspectores.
- Filtrado de imagenes fuera de distribucion: emplear el scoring de energia y TTA para rechazar imagenes que no correspondan a hojas o a condiciones validas antes de emitir un diagnostico.
- Investigacion en agritech: servir como linea base reproducible (MIT, pesos abiertos) para comparar tecnicas de clasificacion de patologias foliares sobre PlantVillage y PlantDoc.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Foliar Disease Classification | PlantVillage & PlantDoc | Validation Accuracy | 99,26 % | No |

No se han publicado resultados de benchmarks adicionales (por ejemplo, matriz de confusion, F1 por clase, resultados en PlantDoc por separado o comparativas con otros modelos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura ConvNeXt-Tiny a 256x256, el checkpoint cabe holgadamente en menos de 1 GB de VRAM en precision FP32, aunque el dato no esta declarado.
- GPU recomendadas: no se especifican; cualquier GPU moderna (por ejemplo, RTX 3060 o superior, A100, H100) es sobrada para un modelo de este tamano.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch con `timm` (documentado en la model card); no se declaran exportaciones a ONNX, TorchScript, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencias de categoria (clasificadores de vision para patologias vegetales basados en backbones tipo ResNet, EfficientNet o ViT afinados sobre PlantVillage), no se han encontrado metricas declaradas en esta ficha que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhytoSense-ConvNeXt | no disponible (ConvNeXt-Tiny) | imagen 256x256 RGB | 99,26 % acc. validacion (PlantVillage & PlantDoc, no verificado) | MIT | Hugging Face, pesos `.pth` |
| Alternativas de clasificacion foliar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precision del 99,26 % es un dato declarado por el autor y marcado como no verificado; no se aportan metricas por clase ni evaluacion separada en PlantDoc, por lo que el rendimiento en imagenes de campo reales (mas ruidosas que PlantVillage) es incierto.
- No se documenta el numero de clases ni el mapeo completo; depende de `classes.json` incluido en el repositorio.
- No se declaran sesgos conocidos, pero un modelo entrenado sobre PlantVillage y PlantDoc puede sobrerrepresentar especies y patologias presentes en esos conjuntos y fallar en cultivos o enfermedades no cubiertos.
- Riesgo de alucinacion en sentido clasico no aplica (no genera texto), pero si existe riesgo de falsos positivos o negativos en clases poco representadas; la model card propone mitigarlo con deteccion de fuera de distribucion en la aplicacion, no en el modelo.
- Las capas de explicabilidad (Grad-CAM, XAI trust score, TTA, scoring de energia) y el motor agronomico descritos pertenecen a la aplicacion de demostracion, no al checkpoint distribuido; no deben asumirse al cargar el modelo directamente.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se declaran restricciones adicionales.
- No se documenta el preprocesamiento exacto (normalizacion, redimensionado, recortes) necesario para reproducir la precision declarada; el usuario debe inferirlo o consultar el codigo en GitHub.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Fardinevneayub/PhytoSense-ConvNeXt
- Aplicacion web (Streamlit): https://phytosense-pathology.streamlit.app/
- Codigo fuente y pipeline: https://github.com/FardinAnnoy27/PhytoSense
