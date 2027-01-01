# MedMLX/radimagenet-mlx

## Resumen

RadImageNet MLX es un paquete de pesos convertidos a formato MLX de los cuatro encoders preentrenados de RadImageNet (ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2), desarrollados originalmente por Xueyan Mei y colegas en el BioMedical Engineering and Imaging Institute del Icahn School of Medicine at Mount Sinai. El modelo resuelve el problema de la extracción de características de imagen médica (radiología) sin necesidad de reentrenar desde cero, aprovechando el preentrenamiento especializado en dominios radiológicos.

Esta conversión, realizada por MedMLX, repaqueta los pesos originales en safetensors nativos para Apple Silicon y los integra en la librería medmlx, permitiendo ejecutar inferencia de visión por computador en GPU integradas de Apple mediante el framework MLX. El pipeline es `image-feature-extraction`: los archivos omiten las cabezas de clasificación y devuelven características espaciales y pooled.

Es relevante porque facilita la investigación en imagen médica en hardware Apple Silicon sin depender de GPUs NVIDIA ni de infraestructura cloud, con una licencia MIT permisiva y un tamaño de repositorio de 0,4 GB. No obstante, está orientado a investigación y educación, no a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (cuatro backbones: ResNet50, DenseNet121, InceptionV3, InceptionResNetV2) |
| Parametros totales | no disponible (no se especifica el desglose por backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada típica 224×224 píxeles) |
| Tipos de cuantizacion | pesos en float32 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | MIT (con aviso de copyright de BMEII-AI, Mount Sinai) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Se trata de cuatro redes convolucionales clásicas (ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2) preentrenadas por el proyecto RadImageNet sobre un gran conjunto de imágenes radiológicas (TC, RM y ecografía, según la publicación original de Radiology: Artificial Intelligence, 2022). Los archivos convertidos contienen pesos float32 y una configuración declarativa del grafo, con la cabeza de clasificación eliminada, de modo que proporcionan directamente características espaciales y pooled para transferencia de aprendizaje.

La conversión a MLX no modifica los pesos del proyecto original; únicamente los repaqueta para ejecutarse en Apple Silicon mediante la librería medmlx. La validación documentada compara las salidas espaciales y pooled de los cuatro modelos convertidos frente a los modelos Keras originales sobre entradas sintéticas de 224×224, con tolerancias numéricas registradas y coincidencia exacta respecto a las salidas MLX cargadas desde HDF5. No se documenta si hubo técnicas adicionales de ajuste fino tras el preentrenamiento original.

## Capacidades

- Extracción de características de imagen médica (radiología) mediante backbones convolucionales preentrenados.
- Salida de características espaciales (mapas de activación) y características pooled (vector global) por imagen.
- Cuatro arquitecturas seleccionables mediante identificadores distintos: `radimagenet-resnet50`, `radimagenet-densenet121`, `radimagenet-inceptionv3` y `radimagenet-inceptionresnetv2`.
- Ejecución nativa en Apple Silicon mediante MLX.
- Uso como extractor base para transferencia de aprendizaje en tareas de clasificación, segmentación o detección posteriores (los modelos no incluyen cabeza de clasificación).
- Integración con CLI y servidor MCP de MedMLX (`medmlx run ...`).
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni modo think.

## Casos de uso

- Transferencia de aprendizaje en clasificación de patologías radiológicas: congelar el backbone y entrenar una cabeza lineal sobre las características pooled para tareas como clasificación de nódulos pulmonares en TC o detección de lesiones en RM.
- Búsqueda por similitud de estudios radiológicos: usar las características pooled como embeddings para recuperar imágenes similares de una base de datos de radiólogos mediante vecino más cercano.
- Preprocesamiento para segmentación: emplear las características espaciales como entrada de redes de segmentación (por ejemplo, decodificadores U-Net) en pipelines de imagen médica.
- Investigación en dispositivos Apple Silicon: prototipado rápido de pipelines de visión médica en portátiles Mac sin acceso a GPUs NVIDIA.
- Extracción de características por lotes en entornos de investigación: procesar volúmenes de estudios retrospectivos con la CLI de MedMLX para construir datasets de embeddings.
- Educación y docencia en visión por computador aplicada a radiología: demostrar cómo funciona el preentrenamiento en dominio radiológico con pesos abiertos y licencia permisiva.
- Integración en herramientas MCP para asistentes de investigación: exponer la extracción de características como herramienta invocable desde un servidor MCP de MedMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validación numérica frente a los modelos Keras originales sobre entradas sintéticas de 224×224, sin métricas de precisión clínica ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,4 GB; cada backbone individual es menor. Al cargarse en memoria para inferencia típica (imagen 224×224, batch pequeño) el uso de memoria unificada es reducido, aunque no se publican cifras exactas.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3 o superiores) con soporte MLX. No está diseñado para GPUs NVIDIA.
- Cabe en consumer GPU: sí, en las GPU integradas de Apple Silicon; no se documenta compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: librería `radimagenet-mlx` (Python), CLI de MedMLX, servidor MCP de MedMLX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadImageNet MLX (este) | no disponible (4 backbones CNN) | imagen 224×224 | sin benchmarks publicados | MIT | Hugging Face / MLX |
| RadImageNet original (Keras) | mismas 4 arquitecturas | imagen 224×224 | pesos de referencia sin métricas en esta ficha | MIT | GitHub BMEII-AI / archivo Google Drive |
| Otros backbones estándar (ImageNet) | no disponible | imagen 224×224 | no aplica en esta ficha | según proveedor | no disponible |
| Modelos de visión médica alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto únicamente de investigación y educación; la validación numérica frente a los originales no establece precisión clínica ni aptitud para uso clínico.
- No incluye cabeza de clasificación: no es un modelo listo para predicción directa, requiere construir una cabeza o pipeline posterior.
- Sesgos conocidos: no disponibles; los pesos provienen de un dataset radiológico concreto y pueden no generalizar a otras modalidades, poblaciones o equipos.
- Riesgo de alucinación: no aplica a generación de texto; el riesgo es de baja calidad de características en dominios fuera del entrenamiento.
- Restricciones de licencia: MIT, pero es obligatorio conservar el aviso de copyright de BMEII-AI (Mount Sinai) al redistribuir los pesos.
- La conversión está ligada a MLX y Apple Silicon; no hay versiones para otros frameworks en este repositorio.
- No se documentan tipos de cuantización distintos de float32, lo que limita optimizaciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/radimagenet-mlx
- Página del modelo MedMLX: https://medmlx.org/models/radimagenet-mlx/
- Primeros pasos MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de la conversión: https://github.com/MedMLX/radimagenet-mlx
- Repositorio MedMLX: https://github.com/MedMLX/medmlx
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio original RadImageNet: https://github.com/BMEII-AI/RadImageNet
- Paper original RadImageNet: https://doi.org/10.1148/ryai.210315
- Archivo de pesos original: https://drive.google.com/file/d/1UgYviv2K6QPM1SCexqqab5-yTgwoAFEc/view
- Archivos del repositorio: https://huggingface.co/MedMLX/radimagenet-mlx/tree/main
