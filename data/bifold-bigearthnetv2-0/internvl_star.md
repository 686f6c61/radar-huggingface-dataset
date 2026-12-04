# BIFOLD-BigEarthNetv2-0/InternVL_Star

## Resumen

InternVL\* es un conjunto de adaptadores LoRA y proyecciones multimodales que especializan el modelo vision-language InternVL3-1B (OpenGVLab) en el dominio de la observación de la Tierra. Lo desarrolla el grupo Remote Sensing Image Analysis (RSiM) de la TU Berlin, en el marco del proyecto BIFOLD, y se publica junto al artículo *BigEarthNet.txt: A Large-Scale Multi-Sensor Image-Text Dataset and Benchmark for Earth Observation* (WACV 2027). El modelo resuelve la tarea de razonamiento visual sobre imágenes de satélite co-registradas de Sentinel-1 (SAR) y Sentinel-2 (multiespectral), un escenario donde los VLM genéricos rinden mal porque están entrenados sobre fotografías RGB naturales.

La relevancia del modelo es doble: por un lado, demuestra que un VLM de tan solo 1B de parámetros puede adaptarse eficazmente a dominios remotos mediante fine-tuning selectivo; por otro, introduce un benchmark estandarizado (BigEarthNet.txt) con cinco tareas distintas sobre el mismo corpus de imágenes. La arquitectura subyacente es un transformer multimodal con un codificador visual y un LLM decodificador; InternVL\* sustituye la entrada visual RGB por proyecciones específicas para las 12 bandas de Sentinel-2 y los canales VV/VH de Sentinel-1.

El repositorio es deliberadamente ligero (0,1 GB) porque solo contiene los pesos fine-tuned (adaptadores LoRA y proyecciones S1/S2), no el modelo base completo. Esto reduce drásticamente el coste de almacenamiento y distribución, pero implica que el usuario debe descargar InternVL3-1B por separado y usar el código del repositorio de GitHub para cargar el modelo, ya que la arquitectura es personalizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en InternVL3-1B, con proyecciones S1/S2 personalizadas y adaptadores LoRA |
| Parámetros totales | ~1B (modelo base InternVL3-1B) + adaptadores LoRA (tamaño exacto no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos safetensors en precisión original) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors |
| Modalidad de entrada | Imágenes Sentinel-1 (SAR, VV/VH) y Sentinel-2 (12 bandas multiespectrales) co-registradas |
| Tareas soportadas | VQA binaria, MCQ, captioning, detección por expresión referencial (point y reference) |
| Modelo base | OpenGVLab/InternVL3-1B |
| Dataset de entrenamiento | BIFOLD-BigEarthNetv2-0/BigEarthNet.txt |

## Arquitectura y entrenamiento

InternVL\* parte de InternVL3-1B, un VLM que combina un codificador visual con un LLM decodificador de ~1B parámetros. La adaptación al dominio de teledetección se realiza mediante dos mecanismos: (1) proyecciones específicas que transforman las bandas de Sentinel-1 (SAR) y Sentinel-2 (multiespectral) al espacio de embeddings del modelo, y (2) adaptadores LoRA insertados en las capas del transformer. Durante el fine-tuning solo se entrenan los adaptadores LoRA y las proyecciones S1/S2; el resto de pesos del modelo base permanece congelado.

El entrenamiento se realiza sobre el dataset BigEarthNet.txt, un corpus a gran escala de imágenes de satélite co-registradas con anotaciones textuales. El modelo se especializa en cinco tareas diferenciadas, cada una con su propio checkpoint: VQA binaria (sí/no), MCQ (opción múltiple), captioning, detección por expresión referencial basada en puntos y basada en referencias. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es la integración de modalidades SAR y multiespectrales en un VLM estándar mediante proyecciones aprendidas, lo que permite al modelo razonar sobre información que no está presente en imágenes RGB convencionales (humedad del suelo, estructura de la vegetación, retrodispersión radar). El uso de LoRA reduce el coste computacional del fine-tuning y permite distribuir checkpoints de pequeño tamaño.

## Capacidades

- Generación de texto descriptivo (captioning) sobre imágenes de satélite Sentinel-1 y Sentinel-2.
- Respuesta a preguntas visuales binarias (sí/no) sobre contenido de imágenes de teledetección.
- Respuesta a preguntas de opción múltiple (MCQ) sobre escenas de satélite.
- Detección de expresiones referenciales mediante puntos (point-based referring expression detection).
- Detección de expresiones referenciales mediante referencias (reference-based referring expression detection).
- Razonamiento multimodal sobre imágenes SAR y multiespectrales co-registradas.
- Procesamiento de 12 bandas Sentinel-2 y canales VV/VH de Sentinel-1.
- Capacidades multilingües: solo inglés.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso agéntico.
- No se ha documentado modo thinking, visión RGB convencional ni audio.

## Casos de uso

- **Monitorización agrícola automatizada**: el modelo puede generar descripciones textuales de parcelas agrícolas a partir de imágenes Sentinel-2, identificando tipos de cultivo y estados fenológicos. Es adecuado porque las proyecciones S2 están entrenadas específicamente sobre las 12 bandas multiespectrales, capturando información más allá del RGB visible.

- **Detección de cambios en la cobertura terrestre**: usando la tarea de VQA binaria, el modelo puede responder preguntas sobre presencia o ausencia de cambios en una escena (por ejemplo, deforestación o urbanización). La combinación de SAR y multiespectral permite operar en condiciones de nubosidad donde las imágenes ópticas fallan.

- **Anotación semiautomática de datasets geoespaciales**: la tarea de captioning permite generar descripciones textuales de imágenes de satélite para construir datasets de entrenamiento a gran escala, reduciendo el coste de anotación manual en proyectos de teledetección.

- **Búsqueda y recuperación de imágenes por descripción**: la tarea de detección por expresión referencial permite localizar objetos o regiones descritas en lenguaje natural (por ejemplo, "zona industrial junto al río") dentro de imágenes de satélite, útil en sistemas de consulta de catálogos de imágenes.

- **Evaluación de modelos de teledetección**: el checkpoint sirve como baseline reproducible para el benchmark BigEarthNet.txt, permitiendo a investigadores comparar sus propios modelos contra un VLM adaptado y estandarizado.

- **Clasificación de uso del suelo asistida por lenguaje**: mediante MCQ, el modelo puede clasificar escenas en categorías predefinidas (bosque, agua, urbano, agrícola) respondiendo a preguntas de opción múltiple, integrándose en pipelines de análisis geoespacial.

- **Análisis de inundaciones y desastres**: la combinación de SAR (insensible a nubes) y multiespectral permite generar descripciones de zonas afectadas por inundaciones, apoyando tareas de respuesta rápida en emergencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo de WACV 2027 para los resultados detallados, pero no incluye tablas de métricas en el repositorio.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de ~1B parámetros más adaptadores LoRA, la inferencia en precisión FP16 requiere aproximadamente 2-3 GB de VRAM solo para los pesos; el codificador visual y las proyecciones S1/S2 añaden overhead adicional no cuantificado en la información disponible.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para inferencia en FP16; se recomienda RTX 3090, RTX 4090, A100 o H100 para mayor throughput.
- **Consumer GPU**: sí, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 (12 GB) o superiores.
- **Opciones de despliegue**: el modelo requiere el código del repositorio de GitHub (rsim-tu-berlin/BigEarthNet.txt-Code) para cargarse, ya que usa una arquitectura personalizada. No se ha documentado compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL\* (este modelo) | ~1B + LoRA | No disponible | Teledetección S1/S2 | MIT | Hugging Face + GitHub |
| InternVL3-1B (base) | ~1B | No disponible | Visión general RGB | MIT | Hugging Face |
| BigEarthNet v2.0 models | No disponible | No disponible | Teledetección | No disponible | Hugging Face (BIFOLD) |
| Otros VLM de teledetección | No disponible | No disponible | Teledetección | No disponible | No disponible |

La comparativa directa con otros VLM de teledetección no está disponible en la información proporcionada. InternVL3-1B es el modelo base y sirve como referencia de partida, pero no está especializado en SAR ni multiespectral. Los modelos de BigEarthNet v2.0 son predecesores del mismo grupo pero no son VLM.

## Limitaciones y advertencias

- **Sesgos de dominio**: el modelo está entrenado exclusivamente sobre el dataset BigEarthNet.txt, que cubre regiones geográficas específicas; su rendimiento puede degradarse en áreas no representadas en el entrenamiento.
- **Riesgo de alucinación**: como todo VLM, puede generar descripciones plausibles pero incorrectas sobre el contenido de las imágenes, especialmente en escenas ambiguas o con cobertura nubosa parcial.
- **Limitación de idioma**: solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- **Dependencia de código externo**: requiere clonar el repositorio de GitHub y disponer de los archivos LMDB y parquet del dataset para funcionar; no es un modelo plug-and-play con transformers estándar.
- **Restricciones de licencia**: licencia MIT, permite uso comercial, pero el modelo base InternVL3-1B tiene su propia licencia que debe verificarse por separado.
- **Contexto no documentado**: no se especifica la longitud máxima de contexto, lo que limita la planificación de pipelines con entradas largas.
- **Sin soporte de tool calling ni agentes**: no se ha documentado capacidad de function calling ni razonamiento multi-paso, lo que limita su uso en pipelines agénticos.
- **Checkpoints fragmentados**: cada tarea tiene su propio checkpoint; no hay un modelo unificado que resuelva todas las tareas simultáneamente.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.

## Enlaces

- [Hugging Face - InternVL_Star](https://huggingface.co/BIFOLD-BigEarthNetv2-0/InternVL_Star)
- [Artículo arXiv 2603.29630](https://arxiv.org/abs/2603.29630)
- [Dataset BigEarthNet.txt](https://huggingface.co/datasets/BIFOLD-BigEarthNetv2-0/BigEarthNet.txt)
- [Código en GitHub](https://github.com/rsim-tu-berlin/BigEarthNet.txt-Code)
- [Sitio web del proyecto](https://txt.bigearth.net/)
- [Modelo base InternVL3-1B](https://huggingface.co/OpenGVLab/InternVL3-1B)
- [Repositorio InternVL en GitHub](https://github.com/OpenGVLab/InternVL)
- [BigEarthNet v2.0](https://bigearth.net/)
- [Grupo RSiM - TU Berlin](https://rsim.berlin/)
- [BIFOLD](https://bifold.berlin/)
- [TU Berlin](https://tu.berlin/)
