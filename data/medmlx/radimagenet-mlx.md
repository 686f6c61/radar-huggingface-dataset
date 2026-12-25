# MedMLX/radimagenet-mlx

## Resumen

MedMLX/radimagenet-mlx es un repositorio de conversión de los cuatro modelos preentrenados de RadImageNet (ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2) al formato nativo MLX de Apple, empaquetados en safetensors con pesos en float32. RadImageNet es un conjunto de datos y modelos de imagen radiológica desarrollado por Xueyan Mei y colaboradores en el BioMedical Engineering and Imaging Institute del Icahn School of Medicine at Mount Sinai, publicado en Radiology: Artificial Intelligence en 2022. El repositorio no entrena modelos nuevos: redistribuye los pesos originales en Keras convertidos para su ejecución en Apple Silicon.

La tarea principal es la extracción de características de imagen (image-feature-extraction) sobre estudios radiológicos. Los cuatro backbones se distribuyen sin cabezales de clasificación (`notop`) y devuelven características espaciales y pooled, lo que permite usarlos como extractores de características congelados para tareas downstream como clasificación, recuperación o segmentación. El repo ocupa 0,4 GB y cuenta con 132 descargas en el momento de la consulta, con licencia MIT heredada del proyecto original.

Su relevancia actual reside en que habilita la inferencia de modelos radiológicos preentrenados en hardware Apple Silicon sin depender de CUDA ni de TensorFlow/Keras, mediante la librería MLX y el CLI/MCP de MedMLX. Está orientado a investigación y educación, no a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (cuatro backbones: ResNet50, DenseNet121, InceptionV3, InceptionResNetV2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224 × 224 en la validación) |
| Tipos de cuantizacion | no disponible; pesos almacenados en float32 |
| Idiomas soportados | no disponible (modelo de imagen, no textual) |
| Licencia | MIT (heredada del proyecto upstream RadImageNet) |
| Formato de pesos | safetensors (MLX) con configuración de grafo declarativa |

## Arquitectura y entrenamiento

El repositorio contiene cuatro arquitecturas convolucionales clásicas: ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2, correspondientes a los archivos `RadImageNet-ResNet50_notop.safetensors`, `RadImageNet-DenseNet121_notop.safetensors`, `RadImageNet-InceptionV3_notop.safetensors` y `RadImageNet-IRV2_notop.safetensors`. Cada archivo incluye los pesos en float32 y una configuración de grafo declarativa; se omiten los cabezales de clasificación y la salida son características espaciales y pooled.

El entrenamiento original de RadImageNet (preentrenamiento sobre imágenes radiológicas y transferencia a tareas downstream) es obra de Xueyan Mei y colaboradores, y está documentado en el paper de Radiology: Artificial Intelligence (2022) y en el repositorio BMEII-AI/RadImageNet. Este repositorio de MedMLX no aporta datos de entrenamiento propios: solo repaqueta los pesos publicados por el proyecto original. La validación reportada compara, sobre entradas sintéticas de 224 × 224, las salidas espaciales y pooled de los cuatro modelos convertidos frente a los modelos Keras originales, y confirma que las salidas MLX convertidas son idénticas a las obtenidas cargando el HDF5 original en MLX. No se reportan datos de RLHF, DPO ni ajuste por instrucciones, al no ser modelos generativos de texto.

## Capacidades

- Extracción de características espaciales y pooled de imágenes radiológicas (CT, RM y otras modalidades del dataset RadImageNet).
- Uso como backbone congelado para tareas downstream: clasificación, recuperación por similitud y aprendizaje por transferencia.
- Cuatro variantes de backbone seleccionables por ID de modelo (`radimagenet-resnet50`, `radimagenet-densenet121`, `radimagenet-inceptionv3`, `radimagenet-inceptionresnetv2`).
- Ejecución en Apple Silicon mediante MLX, con descarga de pesos bajo demanda en una revisión fijada.
- Integración con el CLI de MedMLX y su servidor MCP.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Extracción de características para clasificación de patologías: usar uno de los cuatro backbones como extractor congelado y entrenar un clasificador ligero encima con los datos propios del hospital o centro de investigación.
- Recuperación de estudios similares (image retrieval): generar embeddings pooled de cada estudio y construir un índice vectorial para recuperar casos análogos por similitud coseno.
- Preprocesado para segmentación: emplear las características espaciales como entrada de una cabeza de segmentación o de un modelo de segmentación ligero.
- Investigación en transferencia de dominio radiológica: comparar el rendimiento de ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2 sobre el mismo conjunto de validación para elegir el backbone más adecuado.
- Prototipado en portátiles Apple Silicon: ejecutar inferencia local sin GPU NVIDIA ni CUDA, útil para demos, docencia y validación rápida de pipelines.
- Integración en flujos MCP: exponer la extracción de características como herramienta en un servidor MCP de MedMLX para que un agente o asistente de investigación la invoque sobre imágenes locales.
- Análisis exploratorio de características: visualizar mapas de características espaciales de cortes axiales de CT para inspección cualitativa en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La validación reportada se limita a comprobaciones numéricas de equivalencia entre los modelos convertidos a MLX y los modelos Keras originales sobre entradas sintéticas de 224 × 224; no se aportan métricas de precisión clínica ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB y los pesos están en float32, por lo que cada backbone individual debe caber holgadamente en memoria unificada de un Mac Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (serie M). No se documentan requisitos para GPU NVIDIA; el formato es MLX, no CUDA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el backbone seleccionado (el tamaño exacto por backbone no está detallado).
- Opciones de despliegue: librería `radimagenet-mlx` (>=0.5.1) con Python 3.13, CLI de MedMLX (`medmlx run ...`), servidor MCP de MedMLX y descarga de pesos con `huggingface-hub` (`hf download MedMLX/radimagenet-mlx --revision cde460d351d8f3654a8f3bdf7f5ce27abe6eed04`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/radimagenet-mlx | ResNet50 / DenseNet121 / InceptionV3 / InceptionResNetV2 (MLX) | no disponible | no disponible (visión) | MIT | Hugging Face (MLX) |
| RadImageNet original (BMEII-AI) | Mismos cuatro backbones en Keras | no disponible | no disponible (visión) | MIT | GitHub + archivo de modelos en Google Drive |
| Modelos ImageNet estándar (torchvision/keras) | ResNet50, DenseNet121, etc. | no disponible | no disponible (visión) | Variable según modelo | Amplia |

La comparativa se limita a los backbones de referencia del proyecto original y a los equivalentes de ImageNet; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Los propios autores indican que las comprobaciones de validación no establecen precisión clínica ni idoneidad para uso clínico. El modelo está destinado a investigación y educación.
- Es un extractor de características sin cabezal de clasificación: no produce etiquetas diagnósticas por sí mismo.
- No es un modelo de texto: no soporta generación, tool calling ni capacidades multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre el dataset RadImageNet, su comportamiento fuera de las modalidades y distribuciones cubiertas por ese dataset no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las características extraídas pueden no ser representativas en imágenes fuera de dominio.
- Restricciones de licencia: MIT, con la obligación de conservar el aviso de copyright de BMEII-AI y la licencia al redistribuir los pesos (referenciados en `SOURCE_LICENSE`).
- Los pesos se descargan bajo una revisión fijada (`cde460d351d8f3654a8f3bdf7f5ce27abe6eed04`); fijar la revisión en producción para evitar cambios inesperados.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay soporte CUDA en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/radimagenet-mlx
- Archivos del repo: https://huggingface.co/MedMLX/radimagenet-mlx/tree/main
- Página del modelo en MedMLX: https://medmlx.org/models/radimagenet-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de la conversión: https://github.com/MedMLX/radimagenet-mlx
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original RadImageNet (BMEII-AI): https://github.com/BMEII-AI/RadImageNet
- Paper original (Radiology: Artificial Intelligence, 2022): https://doi.org/10.1148/ryai.210315
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Archivo de modelos originales: https://drive.google.com/file/d/1UgYviv2K6QPM1SCexqqab5-yTgwoAFEc/view
