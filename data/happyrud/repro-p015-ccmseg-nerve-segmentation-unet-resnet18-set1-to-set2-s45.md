# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s45

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes entrenado de forma independiente para la tarea de segmentación de nervios en microscopía confocal corneal (CCM). Es una reproducción del trabajo de Qiao, Cao y Hou, publicado en Scientific Data (2026), que presenta el conjunto de datos CCM-Seg. El autor del repositorio, happyRud, no es el autor original del paper: se trata de una replicación externa que entrena un U-Net con encoder ResNet-18 desde cero sobre el split Set1 y evalúa sobre Set2.

El modelo resuelve un problema concreto de imagen médica: identificar y delimitar fibras nerviosas en imágenes de córnea obtenidas por microscopía confocal, una tarea relevante para el diagnóstico y seguimiento de neuropatías como la queratopatía neurotrófica o la neuropatía diabética. La relevancia de este checkpoint radica en que el paper original no publica pesos oficiales, de modo que esta reproducción ofrece un punto de partida verificable para quien necesite un modelo funcional de segmentación sobre CCM-Seg.

Técnicamente es una red U-Net con backbone ResNet-18, 14,3 millones de parámetros, entrada monocanal de 384×384 píxeles y salida de una sola clase con umbral sigmoide estricto. El entrenamiento se realizó en FP32 sobre una GPU V100, con 20 épocas y una pérdida combinada de Dice y soft-clDice. El repositorio es pequeño (0,1 GB) y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.333.521 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 384×384 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de segmentación de imágenes) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un U-Net estándar con encoder ResNet-18 inicializado con pesos de ImageNet, adaptado a una única entrada (in_channels=1, imagen en escala de grises) y una única clase de salida (classes=1, nervio frente a fondo). La entrada de inferencia es de 384×384 píxeles, escalada al rango [0,1], y la binarización se realiza con un umbral sigmoide estricto mayor que 0,5.

El entrenamiento se llevó a cabo sobre el split Set1 del dataset CCM-Seg (revisión 18779434, licencia CC BY 4.0), dividido a nivel de participante con una ratio de validación de 0,1 y semilla de split 42. Se usaron 20 épocas, batch de 8, optimizador Adam con tasa de aprendizaje 0,001 y precisión FP32. La función de pérdida combina Dice y soft-clDice con pesos iguales. El checkpoint seleccionado minimiza la pérdida de validación. La ejecución se realizó con PyTorch 2.6.0, Lightning 2.6.6 y segmentation-models-pytorch 0.5.0 sobre una GPU V100. El autor eligió las semillas de entrenamiento 42 a 46 porque las cinco semillas del paper original no estaban disponibles. Este checkpoint concreto corresponde a la semilla 45.

## Capacidades

- Segmentación semántica binaria de fibras nerviosas en imágenes de microscopía confocal corneal.
- Trabajo con imágenes monocanal (escala de grises) de 384×384 píxeles.
- Inferencia directa con umbral sigmoide estricto para obtener la máscara de nervio.
- Carga reproducible mediante safetensors y segmentation-models-pytorch con `strict=True`.
- Evaluación a nivel de participante con intervalos de confianza por bootstrap.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades.

## Casos de uso

- Segmentación de nervios en estudios de neuropatía diabética: el modelo permite obtener máscaras automáticas de fibras nerviosas en imágenes CCM para calcular métricas morfológicas como densidad o longitud de fibra, reduciendo la anotación manual en cohortes grandes.
- Reproducción y validación de resultados científicos: sirve como referencia para replicar el benchmark clDice del paper CCM-Seg sobre Set2, ya que el paper no publica checkpoint oficial y este repositorio cubre ese hueco.
- Preprocesado en pipelines de investigación clínica: al ser un U-Net ligero de 14,3 M de parámetros, puede integrarse como primer paso de un pipeline que después aplique análisis morfológico o clasificación clínica sobre las máscaras generadas.
- Docencia y formación en imagen médica: el checkpoint y el código de carga en la model card permiten montar prácticas reproducibles de segmentación con segmentation-models-pytorch sin depender de pesos propietarios.
- Comparación de arquitecturas: al ser un ResNet-18 U-Net con un protocolo de entrenamiento documentado (20 épocas, Adam 0,001, Dice + soft-clDice), sirve como baseline para probar encoders o pérdidas alternativas sobre el mismo split.
- Auditoría de robustez entre conjuntos: el diseño Set1 → Set2 permite estudiar la generalización entre centros o condiciones de captura distintas, útil para trabajos sobre dominio shift en microscopía corneal.

## Benchmarks y rendimiento

| Fuente | clDice medio en Set2 | Intervalo de confianza 95% |
|---|---:|---|
| Paper, cinco ejecuciones | 0,9154 ± 0,0048 SD | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 45 | 0,918966 | [0,914362, 0,923393] |

La diferencia para esta semilla respecto a la media del paper es de +0,003566. Se evaluaron las 200 imágenes de Set2 de 54 participantes, cada una una sola vez. El intervalo de confianza se calculó con 2.000 réplicas de bootstrap a nivel de participante y recoge la variabilidad de muestreo del test condicionada a esta semilla. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB en FP32 para un modelo de 14,3 M de parámetros con entrada 384×384; no se documenta una cifra exacta.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor entrenó en una V100, pero la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en GPUs de gama baja con suficiente VRAM para el batch elegido.
- Opciones de despliegue: PyTorch con segmentation-models-pytorch y safetensors es la vía documentada; no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (estas dos últimas no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (U-Net ResNet-18, semilla 45) | 14,3 M | 384×384 monocanal | clDice 0,918966 en Set2 | No disponible | Pesos en safetensors en Hugging Face |
| Checkpoint oficial del paper CCM-Seg | No disponible | No disponible | No disponible (no publicado) | No disponible | No disponible |
| Otros U-Net con encoder ResNet en segmentation-models-pytorch | Varía (ResNet-18: ~14 M) | Configurable | No evaluado en CCM-Seg | Licencia de la librería | Disponible como arquitectura, sin pesos específicos de CCM |

No se dispone de datos de benchmarks de alternativas comparables sobre el mismo conjunto CCM-Seg en la información proporcionada.

## Limitaciones y advertencias

- No hay checkpoint oficial del paper con el que comparar directamente; la comparación se hace contra la media de cinco ejecuciones reportada en el paper, no contra pesos públicos.
- Las semillas de entrenamiento del paper no estaban disponibles; esta reproducción usa semillas 42 a 46, por lo que la variabilidad entre ejecuciones no es directamente equiparable.
- El hardware y el software difieren del paper (V100, PyTorch 2.6.0, Lightning 2.6.6, segmentation-models-pytorch 0.5.0), lo que puede introducir diferencias numéricas.
- El intervalo de confianza reportado recoge solo la variabilidad de muestreo del test condicionada a esta semilla; no refleja la variabilidad entre semillas de entrenamiento.
- La licencia del modelo no está disponible y el repositorio original de GitHub no especificaba licencia de software en la revisión fijada; conviene verificar antes de cualquier uso comercial.
- El modelo está entrenado únicamente para segmentación de nervios en microscopía confocal corneal; no es un modelo de propósito general y no debe usarse fuera de ese dominio.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la máscara: el umbral sigmoide estricto mayor que 0,5 puede ser sensible a variaciones de contraste o calidad de imagen no representadas en Set1.
- No se documentan sesgos demográficos ni de adquisición más allá de la composición del dataset CCM-Seg; la generalización a otros equipos de microscopía o poblaciones no está validada.
- Los datos de entrenamiento son CCM-Seg revisión 18779434 bajo CC BY 4.0; el uso del modelo derivado debe respetar las condiciones de esa licencia de datos.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s45
- Paper de referencia (Qiao, Cao y Hou, Scientific Data 13, 1051, 2026): https://doi.org/10.1038/s41597-026-07418-6
- Código de los autores: https://github.com/qlnfm/CCM-Seg (commit b1581f375a0cffd97293e93885bad108f4619da5)
- Dataset CCM-Seg (revisión 18779434, CC BY 4.0): no se proporciona URL directa en la información disponible.
