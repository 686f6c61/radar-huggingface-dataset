# ClementP/ChoroidSegmentationModule

## Resumen

ChoroidSegmentationModule es un módulo de segmentación binaria del tejido coroideo en imágenes OCT (tomografía de coherencia óptica) de tipo B-scan, desarrollado por el usuario ClementP en el contexto del proyecto OcularRigidity. El modelo identifica la región comprendida entre la membrana de Bruch y la interfaz coroides-esclera, que constituye la primera etapa de un pipeline de tres fases: segmentación del coroideo, registro de vídeo y análisis de pulsatilidad. Se distribuye como un módulo de PyTorch construido sobre `segmentation_models_pytorch` y `pytorch_model_hub_mixin`, lo que permite cargarlo mediante `from_pretrained` con una revisión explícita.

El repositorio alberga varias versiones del modelo en ramas separadas. La rama `main` contiene el modelo legacy (U-Net con encoder SE-ResNet50), entrenado únicamente con el dataset público OIMHS y pensado para reproducibilidad. La versión actual es `version-4.0.0`, un SegFormer con encoder MiT-B2 entrenado con un conjunto anotado internamente (Zeiss PLEX Elite y Heidelberg Spectralis) más OIMHS. La versión `version-3.0.0` emplea UPerNet con encoder ConvNeXt-Tiny y la `version-2.0.0` también usa SegFormer MiT-B2.

El modelo resuelve un problema concreto de imagen médica oftalmológica: la delimitación automática y reproducible del coroideo en exploraciones OCT, una tarea propensa a variabilidad interobservador cuando se realiza manualmente. Con 35.100.929 parámetros y un peso de repositorio de 0,6 GB, es un modelo compacto orientado a investigación, no a uso clínico. Su relevancia radica en que sirve como componente base para el análisis de pulsatilidad coroidea, una técnica emergente para evaluar la hemodinámica ocular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer con encoder MiT-B2 (version-4.0.0); UPerNet con ConvNeXt-Tiny (version-3.0.0); U-Net con SE-ResNet50 (main legacy) |
| Parametros totales | 35.100.929 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 1024 × 1024 en entrenamiento legacy) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La versión actual (`version-4.0.0`) emplea una arquitectura SegFormer con encoder MiT-B2, un transformer jerárquico diseñado para segmentación semántica que combina atención con ventanas de distinto tamaño y un decodificador ligero. La versión `version-3.0.0` usa UPerNet con encoder ConvNeXt-Tiny, y la legacy en `main` es una U-Net con encoder SE-ResNet50 inicializado con pesos de ImageNet, implementada con `segmentation_models_pytorch`. La entrada es un B-scan en escala de grises de un canal, normalizado como `(x / 255 - 0.5) / 0.5`, y la salida es un canal de logits donde el coroideo corresponde a `logit > 0`.

En cuanto a los datos, el modelo legacy se entrenó exclusivamente con OIMHS (Heidelberg Spectralis, pacientes con agujero macular, etiqueta de coroideo), con partición 80/20 por paciente y semilla 42, redimensionando los B-scans de 496 × 512 a 1024 × 1024 para aproximar el tamaño de píxel del PLEX Elite. Las versiones 3.0.0 y 4.0.0 se entrenaron con un conjunto anotado internamente (Zeiss PLEX Elite y Heidelberg Spectralis) más OIMHS. El aumento de datos en el modelo legacy incluye volteo horizontal, escalado de 0,8–1,2 (lateral) y 0,75–1,25 (axial), rotación de ±5°, ruido gaussiano y variaciones de brillo y contraste. La función de pérdida combina Dice y entropía cruzada, con términos adicionales de suavidad de espesor (0,05) y detección de huecos (0,05). El optimizador es AdamW con tasa de aprendizaje 1e-4, weight decay 1e-5, tamaño de lote 16 y parada temprana sobre el Dice de validación. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones como decodificación especulativa.

## Capacidades

- Segmentación binaria del coroideo en B-scans OCT, delimitando la región entre la membrana de Bruch y la interfaz coroides-esclera.
- Procesamiento de imágenes en escala de grises de un canal con normalización específica `(x / 255 - 0.5) / 0.5`.
- Salida de logits por píxel que permiten umbralizar la máscara de segmentación.
- Integración como primera etapa de un pipeline de análisis de pulsatilidad coroidea (OcularRigidity).
- Extracción de características del encoder que consume el modelo de registro `ClementP/OCTVideoRegistration`, con emparejamiento obligatorio entre versiones.
- Soporte de carga mediante `from_pretrained` con revisión explícita de rama.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento (etiquetas think), al ser un modelo puramente de visión.

## Casos de uso

- Segmentación automática de coroideo en estudios de investigación oftalmológica: el modelo genera máscaras binarias sobre B-scans OCT que pueden usarse para medir espesor coroideo de forma reproducible en cohortes grandes, reduciendo la variabilidad interobservador frente a la anotación manual.
- Primera etapa del pipeline OcularRigidity: se carga `version-4.0.0` junto con el modelo de registro `reg_segformer_mit_b2_bmlines` para alimentar el análisis de pulsatilidad coroidea a partir de vídeos OCT, donde la segmentación delimita la región de interés que luego se registra entre fotogramas.
- Extracción de características para modelos aguas abajo: el encoder de la versión 4.0.0 expone características que el modelo de registro `ClementP/OCTVideoRegistration` consume directamente, lo que permite construir pipelines de registro y segmentación acoplados.
- Evaluación comparativa de arquitecturas de segmentación médica: al ofrecer tres arquitecturas distintas (SegFormer, UPerNet, U-Net) sobre el mismo dominio, sirve para comparar el rendimiento de encoders transformer frente a CNN en imágenes OCT.
- Reproducción de experimentos académicos: la rama `main` conserva el modelo legacy entrenado solo con OIMHS para reproducir resultados publicados y comparar con nuevas versiones sobre el mismo dataset público.
- Preetiquetado asistido para anotadores: las máscaras generadas pueden servir como propuesta inicial que un especialista revise y corrija, acelerando la creación de nuevos conjuntos anotados de coroideo.
- Análisis de espesor coroideo en pacientes con agujero macular: dado que el modelo legacy se entrenó con OIMHS (pacientes con agujero macular), es adecuado para estudiar el espesor coroideo en esa población concreta.

## Benchmarks y rendimiento

| Modelo / version | Metrica | Valor | Conjunto de evaluacion |
|---|---|---|---|
| main (U-Net SE-ResNet50) | Dice de validacion | 0,986 | Solo pacientes de validacion de OIMHS |
| version-2.0.0 | no disponible | no disponible | no disponible |
| version-3.0.0 | no disponible | no disponible | no disponible |
| version-4.0.0 | no disponible | no disponible | no disponible |

El autor advierte que el Dice de 0,986 del modelo legacy no es comparable con las puntuaciones de versiones posteriores, que se miden sobre una partición mixta de datos internos más OIMHS. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35,1 millones de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 140 MB; en fp16 alrededor de 70 MB. La VRAM real depende del tamaño de entrada (1024 × 1024 en el entrenamiento legacy) y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia por lotes pequeños; se recomiendan A100, H100 o RTX 4090 para procesar lotes grandes o entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, dado el reducido número de parámetros.
- Opciones de despliegue: el modelo se carga como módulo de PyTorch mediante `from_pretrained` con `revision` explícita; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChoroidSegmentationModule (version-4.0.0) | 35,1 M | B-scan 1024 × 1024 (entrenamiento legacy) | no disponible | no disponible | Hugging Face, rama version-4.0.0 |
| ChoroidSegmentationModule (main legacy) | 35,1 M | B-scan 1024 × 1024 | Dice 0,986 en validacion OIMHS | no disponible | Hugging Face, rama main |
| Otros modelos de segmentacion de coroideo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de segmentación de coroideo con los que establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Uso exclusivo en investigación: el autor indica explícitamente "Research use only" y advierte que no es un dispositivo médico.
- Licencia no disponible: no se especifica la licencia, por lo que no puede confirmarse si se permite el uso comercial; debe consultarse al autor antes de cualquier uso en producción.
- El modelo legacy (`main`) nunca vio imágenes de Zeiss PLEX Elite en entrenamiento y se evaluó solo en OIMHS, por lo que su generalización a otros dispositivos no está validada.
- El Dice de 0,986 del modelo legacy corresponde únicamente a pacientes de validación de OIMHS y no es comparable con las métricas de versiones posteriores, medidas sobre una partición mixta.
- Es obligatorio cargar con una `revision` explícita: sin ella se obtienen los pesos de `main` (modelo legacy), no la versión actual.
- El emparejamiento con el modelo de registro es estricto: `version-4.0.0` debe usarse con `reg_segformer_mit_b2_bmlines` y `version-3.0.0` con `reg_upernet_convnext_t_bmlines`; mezclar versiones produce resultados incorrectos.
- No se documentan sesgos conocidos, riesgo de alucinación (no aplica a segmentación) ni limitaciones idiomáticas, al ser un modelo de imagen.
- El modelo está especializado en imágenes OCT de retina y coroideo; no es aplicable a otras modalidades de imagen ni a tareas de texto.
- No se dispone de información sobre el rendimiento de las versiones 2.0.0, 3.0.0 y 4.0.0 en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClementP/ChoroidSegmentationModule
- Rama version-4.0.0: https://huggingface.co/ClementP/ChoroidSegmentationModule/tree/version-4.0.0
- Rama version-3.0.0: https://huggingface.co/ClementP/ChoroidSegmentationModule/tree/version-3.0.0
- Rama version-2.0.0: https://huggingface.co/ClementP/ChoroidSegmentationModule/tree/version-2.0.0
- Modelo de registro OCTVideoRegistration: https://huggingface.co/ClementP/OCTVideoRegistration
- Dataset OIMHS (paper): https://www.nature.com/articles/s41597-023-02675-1
- DOI del dataset OIMHS: https://doi.org/10.1038/s41597-023-02675-1
