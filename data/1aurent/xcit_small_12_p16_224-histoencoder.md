# 1aurent/xcit_small_12_p16_224.histoencoder

## Resumen

xcit_small_12_p16_224.histoencoder es un backbone de extracción de características basado en XCiT (Cross-Covariance Image Transformer) especializado en histopatología de próstata. Lo publica el usuario 1aurent en Hugging Face como conversión al formato nativo de timm del modelo HistoEncoder original de Jonathan Poupard (repositorio jopo666/HistoEncoder), y está pensado para servir como extractor de embeddings de parches de tejido en pipelines de patología digital.

El modelo parte de la arquitectura XCiT small de 25,9 millones de parámetros, con parches de 16x16 píxeles, dimensión de embedding de 384 y resolución de entrada de 224x224 (aunque admite cualquier tamaño divisible por 16 gracias a la codificación posicional de Fourier). Se ha preentrenado con DINO, un método de aprendizaje autosupervisado, sobre 48 millones de parches de tejido prostático, lo que lo convierte en un modelo fundacional de dominio específico en lugar de un clasificador de propósito general.

Su relevancia actual radica en que los modelos fundacionales de patología digital permiten reutilizar representaciones visuales robustas para múltiples tareas downstream (detección de cáncer, graduación de Gleason, segmentación de tejido) con poco etiquetado adicional. La licencia Apache-2.0 y la integración directa con timm facilitan su adopción en entornos de investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XCiT (Cross-Covariance Image Transformer), backbone sin cabeza de clasificación (num_classes=0) |
| Parametros totales | 25.878.960 (25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada 224x224, admite cualquier tamaño divisible por 16 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas como timm/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB), cargable con timm vía hf-hub |

## Arquitectura y entrenamiento

XCiT sustituye la autoatención global de los transformers de visión por una atención sobre la matriz de covarianza cruzada entre tokens (canales) y patches, lo que reduce la complejidad de O(N²) a O(N·d) y permite procesar imágenes de alta resolución de forma más eficiente. La variante small usada aquí tiene 12 bloques, dimensión de embedding 384, patch size 16x16x3 y codificación posicional de Fourier, que hace que el modelo sea agnóstico al tamaño de entrada siempre que sea múltiplo de 16.

El preentrenamiento es autosupervisado con DINO sobre 48 millones de parches de tejido prostático, según indica la model card. No se especifican en la información disponible el número exacto de épocas, la composición detallada del dataset (fuentes de imágenes, balance de clases o centros de origen) ni si hubo fases posteriores de ajuste supervisado. El modelo resultante es un extractor de features sin cabeza de clasificación, pensado para generar embeddings de 384 dimensiones por imagen o parche.

## Capacidades

- Extracción de embeddings visuales de parches de histopatología de próstata (salida de 384 dimensiones por imagen).
- Aprendizaje autosupervisado de dominio específico, lo que favorece la transferencia a tareas de patología con pocos datos etiquetados.
- Procesamiento de imágenes de resolución variable (cualquier tamaño divisible por 16) gracias a la codificación posicional de Fourier.
- Integración nativa con timm: creación del modelo, transformaciones de datos y extracción de features en pocas líneas de código.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual de extracción de características.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la extracción de features.

## Casos de uso

- Detección de cáncer de próstata en biopsias digitalizadas: los embeddings del modelo pueden alimentar un clasificador ligero (regresión logística, MLP) entrenado con pocas muestras etiquetadas para distinguir tejido tumoral de benigno, aprovechando el preentrenamiento sobre 48 M de parches prostáticos.
- Graduación de Gleason asistida: usando los embeddings como entrada a un cabezal de clasificación ordinal, se puede estimar el grado histológico de los parches y agregar las predicciones a nivel de portaobjetos.
- Segmentación de tejido y control de calidad de portaobjetos: los vectores de características permiten agrupar parches por morfología (tejido, fondo, artefactos) mediante clustering no supervisado, útil para filtrar regiones antes de análisis posteriores.
- Búsqueda por similitud de casos (retrieval): indexar los embeddings de miles de parches en una base vectorial (FAISS, Milvus) para recuperar casos histológicamente similares y apoyar la revisión de patólogos.
- Preentrenamiento de modelos whole-slide image (WSI): los embeddings actúan como features de parche para modelos de atención múltiple (MIL) que predicen a nivel de portaobjetos completo, un patrón habitual en patología computacional.
- Investigación en modelos fundacionales: servir como baseline de dominio específico en estudios comparativos de representaciones autosupervisadas frente a otros encoders de patología (por ejemplo, modelos de HistoSSLscaling o UNI).
- Despliegue en pipelines de investigación clínica: al ser un modelo de 25,9 M de parámetros y licencia Apache-2.0, puede ejecutarse en GPUs de gama media o incluso en CPU para lotes pequeños, integrándose en flujos de preprocesado de imágenes médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de tareas downstream (AUC, F1, precisión de graduación) ni comparaciones numéricas con otros encoders de patología.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 25,9 M de parámetros ocupan aproximadamente 104 MB de pesos; el pico de memoria depende del tamaño de lote y de la resolución de entrada. Con lotes pequeños (8-32 imágenes de 224x224) cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en lotes moderados; para procesar miles de parches por segundo se recomienda una RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1660, RTX 3060, RTX 4060 y superiores; también es viable en CPU para volúmenes pequeños.
- Opciones de despliegue: timm (carga directa desde el hub), exportación a ONNX o TorchScript para serving, y frameworks de inferencia como TorchServe o Triton. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xcit_small_12_p16_224.histoencoder | 25,9 M | 224x224 (cualquier tamaño divisible por 16) | Extracción de features en histopatología de próstata | Apache-2.0 | Hugging Face (timm) |
| HistoEncoder prostate_small (original) | 25,9 M (misma arquitectura) | 224x224 | Extracción de features en histopatología de próstata | Apache-2.0 | pip (histoencoder), GitHub |
| XCiT small base (ImageNet) | 26,2 M | 224x224 | Clasificación/features de propósito general | Apache-2.0 | timm |
| Otros encoders de patología (p. ej. modelos de HistoSSLscaling) | no disponible | no disponible | Features de histopatología general | no disponible | Hugging Face / GitHub |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La principal diferencia del modelo frente a un XCiT small de ImageNet es el preentrenamiento DINO sobre tejido prostático, que debería mejorar la transferencia en tareas de ese dominio.

## Limitaciones y advertencias

- Modelo de dominio específico: el preentrenamiento se limita a tejido prostático; su uso en otros órganos o modalidades de imagen requiere validación adicional.
- No es un clasificador: la salida son embeddings de 384 dimensiones; cualquier tarea predictiva requiere entrenar un cabezal o un modelo downstream.
- Riesgo de sesgo por la composición del dataset de entrenamiento: no se detalla en la información disponible la procedencia de los 48 M de parches, por lo que pueden existir sesgos de centro, tinción o población.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de representaciones poco fiables en regiones fuera de distribución (artefactos, tejido necrótico, imágenes de baja calidad).
- No procesa texto ni lenguaje, por lo que no hay limitaciones idiomáticas que considerar, pero tampoco capacidades multilingües.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías clínicas; no debe usarse como dispositivo médico sin las validaciones regulatorias correspondientes.
- La model card no documenta procesos de calibración, evaluación clínica ni métricas de robustez, lo que limita su uso directo en producción sanitaria.
- El repositorio tiene pocas descargas (60) y ningún like en el momento de la consulta, lo que sugiere una adopción todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1aurent/xcit_small_12_p16_224.histoencoder
- Paper HistoEncoder: https://arxiv.org/abs/2411.11458
- Paper XCiT: https://arxiv.org/abs/2106.09681
- Repositorio original HistoEncoder: https://github.com/jopo666/HistoEncoder
- Licencia Apache-2.0 del proyecto original: https://github.com/jopo666/HistoEncoder/blob/main/LICENSE
- DOI de la publicación: https://doi.org/10.1016/j.jpi.2026.100715
