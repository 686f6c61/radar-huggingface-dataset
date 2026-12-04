# 1aurent/vit_base_patch16_224.maco

## Resumen

`vit_base_patch16_224.maco` es un codificador Vision Transformer (ViT-B/16) especializado en radiografías de tórax, publicado en Hugging Face por el usuario 1aurent como conversión al formato `timm` del modelo original MaCo desarrollado por Huang, Li, Zhou y colaboradores (Instituto de Tecnología Avanzada de Shenzhen, SIAT). El modelo actúa como backbone de extracción de características: recibe una imagen de 224 x 224 píxeles y devuelve un vector de 768 dimensiones que representa la imagen, útil para tareas posteriores de clasificación, recuperación o segmentación en imagen médica.

MaCo (Masked Contrastive learning) pre-entrena conjuntamente un codificador de imagen ViT-B/16 y un codificador de texto BERT sobre el dataset MIMIC-CXR v2, alineando representaciones de radiografías con sus informes radiológicos mediante aprendizaje contrastivo con ponderación por correlación y reconstrucción de parches enmascarada al estilo MAE. El resultado es un encoder que captura semántica clínica de la imagen torácica, más allá de la apariencia visual genérica.

El modelo es relevante para la comunidad de imagen médica porque ofrece un backbone pre-entrenado específico de dominio, con licencia MIT y solo 85,8 M de parámetros, lo que permite ajustarlo o usarlo como extractor en hardware modesto. No es un modelo generativo ni un clasificador de extremo a extremo: es una pieza base para construir sistemas de diagnóstico asistido, búsqueda de casos similares o etiquetado automático de estudios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), backbone de extracción de características |
| Parametros totales | 85.798.656 (85,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224 x 224 x 3, parches de 16 x 16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía timm/PyTorch pero no documentada) |
| Idiomas soportados | no disponible (modelo de visión; el texto asociado en pre-entrenamiento son informes en inglés de MIMIC-CXR) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `timm`) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estándar: 12 capas de transformer, dimensión oculta 768, 12 cabezas de atención y 85,8 M de parámetros, con parches de 16 x 16 sobre imágenes de 224 x 224. La innovación no está en la arquitectura de imagen sino en el procedimiento de pre-entrenamiento MaCo: se entrena simultáneamente un encoder de imagen ViT-B/16 y un encoder de texto BERT sobre pares radiografía-informe de MIMIC-CXR v2, combinando una pérdida de reconstrucción de parches enmascarados (estilo MAE) con una pérdida contrastiva imagen-texto ponderada por correlación. Esa ponderación por granularidad permite alinear regiones de la imagen con frases concretas del informe, en lugar de alinear solo la imagen completa con el informe completo.

El dataset de pre-entrenamiento es MIMIC-CXR v2, un corpus de radiografías de tórax con informes asociados de acceso restringido (PhysioNet). El modelo publicado aquí es únicamente el encoder de imagen, sin la cabeza de clasificación ni el encoder de texto; el autor de la conversión no documenta fine-tuning posterior ni datos adicionales. El framework original es MaCo (repositorio SZUHvern/MaCo) y el artículo de referencia es Huang et al., Nature Communications 2024.

## Capacidades

- Extracción de características de radiografías de tórax: genera un embedding de 768 dimensiones por imagen, apto para clasificación lineal, clustering, recuperación o segmentación con cabezas adicionales.
- Clasificación de imágenes médicas mediante fine-tuning: el tag `image-classification` indica que el backbone está pensado para adaptarse a tareas de etiquetado (por ejemplo, detección de neumonía, derrame pleural, cardiomegalia).
- Alineación imagen-informe heredada del pre-entrenamiento: los embeddings capturan semántica clínica, lo que facilita tareas de recuperación imagen-texto si se combinan con un encoder de texto compatible.
- Procesamiento por lotes: al ser un ViT estándar en `timm`, admite batches y ejecución en GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un encoder de visión, no un modelo de lenguaje.
- Capacidades multilingües: no aplica; el modelo no procesa texto.

## Casos de uso

- Clasificación de patologías torácicas: se congela el encoder y se entrena una cabeza lineal o MLP sobre un dataset etiquetado (por ejemplo, NIH ChestX-ray14 o CheXpert) para detectar hallazgos como neumonía o derrame; el pre-entrenamiento en MIMIC-CXR reduce la necesidad de datos anotados.
- Recuperación de casos similares: se indexan los embeddings de 768 dimensiones de una base de radiografías y se buscan los vecinos más cercanos para apoyar la lectura de un nuevo estudio, útil en sistemas de segunda opinión.
- Pre-etiquetado asistido: se usa el modelo como extractor en un pipeline de etiquetado débil que prioriza estudios para revisión humana, reduciendo la carga del radiólogo.
- Segmentación de estructuras: se conecta el backbone a un decodificador tipo U-Net para segmentar pulmones, corazón o lesiones, aprovechando las características pre-entrenadas en dominio médico.
- Investigación en representaciones médicas: sirve como baseline para comparar estrategias de pre-entrenamiento (MAE, CLIP genérico, modelos específicos de radiología) en experimentos controlados.
- Despliegue en hardware modesto: con 85,8 M de parámetros, cabe en una GPU de consumo para inferencia por lotes en entornos de investigación o clínicas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MIMIC-CXR, CheXpert, NIH ChestX-ray14 ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB de pesos más activaciones; en la práctica, menos de 2 GB para batch pequeño.
- VRAM estimada en FP16: alrededor de 0,2 GB de pesos; inferior a 1,5 GB con batch moderado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: `timm` con PyTorch (vía `timm.create_model`), exportación a ONNX o TorchScript, y serving con TorchServe o Triton. No hay soporte documentado para llama.cpp, Ollama o vLLM, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un ViT-B/16, se espera un throughput alto en GPU (cientos de imágenes por segundo en A100 con batch grande), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Pre-entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_base_patch16_224.maco | 85,8 M | Imagen 224 x 224 | MIMIC-CXR v2 (imagen + informe) | MIT | Hugging Face (timm) |
| ViT-B/16 ImageNet (timm) | 85,8 M | Imagen 224 x 224 | ImageNet-1k / 21k | Apache 2.0 | Hugging Face (timm) |
| RadImageNet ViT-B/16 | ~85 M | Imagen 224 x 224 | RadImageNet (imagen médica, sin informes) | Uso académico | Repositorio propio |
| BiomedCLIP (ViT-B/16) | ~86 M (imagen) | Imagen 224 x 224 | PMC-15M (imagen-texto biomédico) | MIT | Hugging Face |

La comparación se basa en características públicas de los modelos citados; no hay datos de benchmarks de este modelo que permitan una comparación numérica directa. La ventaja diferencial de MaCo es el pre-entrenamiento específico en radiografía de tórax con alineación granular a informes, frente a ImageNet (genérico) o RadImageNet (sin texto). BiomedCLIP cubre imagen biomédica general, no radiología torácica específica.

## Limitaciones y advertencias

- Dominio restringido: el modelo está pre-entrenado solo en radiografías de tórax de MIMIC-CXR; su uso en otras modalidades (TC, RM, mamografía) o en imágenes naturales no está validado y probablemente rinda por debajo de un backbone genérico.
- Sesgos del dataset: MIMIC-CXR procede de un único centro hospitalario (Beth Israel Deaconess Medical Center) y su población tiene características demográficas concretas; los embeddings pueden reflejar sesgos de edad, sexo, etnia o prevalencia de patologías.
- Riesgo de alucinación: no aplica directamente porque no genera texto, pero un clasificador construido sobre este encoder puede producir falsos positivos o negativos con consecuencias clínicas; nunca debe usarse como diagnóstico autónomo.
- Sin cabeza de clasificación: el repositorio solo contiene el encoder; para una tarea concreta hay que añadir y entrenar una cabeza, lo que requiere datos etiquetados y validación.
- Licencia MIT: permite uso comercial, pero el pre-entrenamiento usó MIMIC-CXR, cuyo acceso está sujeto a un acuerdo de uso de PhysioNet; conviene revisar las condiciones de MIMIC-CXR antes de explotar comercialmente el modelo derivado.
- Sin datos de benchmarks ni validación clínica publicada en esta ficha: no hay evidencia numérica de rendimiento en tareas downstream en la información disponible.
- El modelo se publicó con fecha 2026-11-30 y tiene 23 descargas y 0 likes; es un artefacto poco validado por la comunidad, lo que aconseja pruebas propias antes de producción.
- No procesa texto: no puede ingerir informes ni instrucciones; cualquier pipeline imagen-texto requiere un encoder de texto separado.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/vit_base_patch16_224.maco
- Repositorio original MaCo: https://github.com/SZUHvern/MaCo
- Artículo (Nature Communications 2024): https://www.nature.com/articles/s41467-024-51749-0
- DOI: https://doi.org/10.1038/s41467-024-51749-0
- Dataset MIMIC-CXR v2: https://physionet.org/content/mimic-cxr-jpg/2.0.0/
- Licencia original: https://github.com/SZUHvern/MaCo/blob/main/LICENSE
- Figura del método: https://raw.githubusercontent.com/SZUHvern/MaCo/main/figure/Figure.png
