# 1aurent/vit_base_patch8_224.lemon

## Resumen

LEMON es un modelo fundacional de vision (ViT) especializado en morfología nuclear a nivel de célula individual para patología computacional. Lo desarrollan Loïc Chadoutaud, Alice Blondel, Hana Feki, Jacqueline Fontugne, Emmanuel Barillot y Thomas Walter, y esta versión concreta (`vit_base_patch8_224.lemon`) es un port a la librería `timm` publicado por el usuario `1aurent` en Hugging Face. El modelo se entrenó con MoCo v3 (aprendizaje autosupervisado contrastivo) sobre aproximadamente 10 millones de imágenes de núcleos individuales de 40x40 píxeles extraídas de unas 10.000 láminas TCGA.

El problema que resuelve es la representación compacta y transferible de morfología nuclear: en lugar de entrenar un clasificador desde cero para cada tarea de patología (detección de mitosis, grading, subtipado tumoral), se extraen embeddings del backbone y se entrena una cabeza ligera encima. Es relevante porque los modelos fundacionales específicos de dominio permiten reutilizar representaciones en cohortes y tareas distintas con pocos datos etiquetados, algo crítico en patología computacional donde las anotaciones son caras.

Arquitectura ViT-Base con parches de 8x8 sobre entradas de 40x40 píxeles y 85,2 millones de parámetros. La salida es un vector de características por imagen, por lo que el pipeline declarado es `feature-extraction`, no generación ni clasificación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base), entrenamiento autosupervisado MoCo v3 |
| Parametros totales | 85.224.960 (85,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 40 x 40 x 3 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía timm/PyTorch pero no documentada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,3 GB), cargable con `timm` |

## Arquitectura y entrenamiento

El backbone es un ViT-Base estándar adaptado a imágenes pequeñas: parches de 8x8 sobre entradas de 40x40 píxeles (25 parches por imagen) y 3 canales RGB. El entrenamiento es autosupervisado con MoCo v3, una variante de aprendizaje contrastivo con momentum encoder y cola de negativos, sobre aproximadamente 10 millones de recortes de núcleos individuales de 40x40 píxeles procedentes de unas 10.000 láminas TCGA. No se documenta en la model card el uso de RLHF, DPO ni ajuste supervisado posterior; el modelo se distribuye como backbone de extracción de características.

La innovación principal es el dominio: en lugar de un ViT genérico entrenado en ImageNet, LEMON se preentrena sobre morfología nuclear a resolución de célula única, lo que produce representaciones más discriminativas para tareas de patología que un backbone genérico. El paper asociado (arXiv:2603.25802) describe el modelo fundacional completo; esta ficha corresponde únicamente al checkpoint ViT-Base portado a `timm`.

## Capacidades

- Extracción de embeddings de imágenes de núcleos celulares (salida vectorial por imagen).
- Representaciones útiles como backbone para clasificación, clustering y recuperación de morfología nuclear.
- Transferencia a tareas de patología computacional: subtipado tumoral, grading, detección de mitosis y análisis de morfología.
- Aprendizaje autosupervisado: no requiere etiquetas para producir características.
- Integración nativa con `timm` (`timm.create_model`), incluidas las transformaciones de normalización y redimensionado resueltas por `resolve_model_data_config`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta texto, audio ni visión general: la entrada está restringida a recortes de 40x40 píxeles de núcleos.

## Casos de uso

- Clasificación de subtipos tumorales: extraer embeddings de recortes nucleares de una cohorte y entrenar una regresión logística o un MLP ligero encima; el backbone preentrenado en TCGA reduce la necesidad de datos etiquetados.
- Detección de mitosis: usar los embeddings como entrada a un clasificador binario mitosis/no mitosis en imágenes de 40x40, aprovechando que el modelo se entrenó precisamente sobre morfología nuclear.
- Recuperación de núcleos similares: indexar embeddings y hacer búsqueda por similitud para encontrar casos morfológicamente parecidos en una base de datos de patología.
- Control de calidad de segmentación: detectar recortes anómalos o mal segmentados comparando su embedding con la distribución de referencia de la cohorte.
- Clustering no supervisado de morfología: agrupar núcleos por fenotipo para descubrir subpoblaciones celulares sin etiquetas.
- Preentrenamiento para tareas downstream con pocos datos: inicializar un clasificador de grading o de respuesta a tratamiento cuando solo se dispone de cientos de anotaciones.
- Extracción de características en pipelines de investigación: generar representaciones por lote para análisis estadístico o modelos de supervivencia en estudios de patología computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni equivalentes de patología (por ejemplo, AUC en tareas downstream); solo referencia el paper arXiv:2603.25802, cuyos resultados no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (85,2 M de parámetros, ~0,34 GB de pesos); el consumo real depende del tamaño de lote y de las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este backbone y solo se justifican para procesar lotes grandes.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `timm` con PyTorch (vía `timm.create_model` desde el hub), exportación a ONNX o TorchScript para servir en producción; no hay soporte documentado para vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de entradas de 40x40 con 25 parches, el coste por imagen es bajo y el throughput vendrá limitado por el preprocesado y la E/S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LEMON ViT-Base (este) | 85,2 M | 40x40 px, parche 8x8 | MoCo v3, ~10 M núcleos TCGA | MIT | Hugging Face (`1aurent/vit_base_patch8_224.lemon`) |
| LEMON original (`aliceblondel/LEMON`) | no disponible | no disponible | MoCo v3 sobre TCGA | MIT | Hugging Face (`lemon_vitb8.pth.tar`) |
| ViT-Base ImageNet (timm) | ~86 M | 224x224 px, parche 16x16 | Supervisado ImageNet | Apache 2.0 / MIT según checkpoint | Amplia |

La comparación con backbones genéricos de ImageNet es la referencia natural: LEMON está especializado en morfología nuclear y entradas pequeñas, mientras que un ViT-Base de ImageNet ofrece representaciones generales pero menos adaptadas al dominio. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en recortes de núcleos de 40x40 píxeles; no es adecuado para imágenes de campo completo ni para visión general.
- No procesa texto ni audio; no soporta generación, razonamiento ni agentes.
- Riesgo de sesgo de dominio: entrenado sobre láminas TCGA, puede generalizar peor a otras fuentes (distintos escáneres, tinciones o laboratorios) sin validación previa.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero los embeddings pueden producir agrupaciones engañosas si la segmentación de entrada es deficiente.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos TCGA subyacentes y del paper original para atribución.
- No hay información publicada sobre cuantización, latencia ni benchmarks downstream; validar el rendimiento en la tarea concreta antes de producción.
- El número de descargas (67) y likes (0) indica adopción temprana; no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/vit_base_patch8_224.lemon
- Modelo original LEMON: https://huggingface.co/aliceblondel/LEMON
- Paper LEMON: https://arxiv.org/abs/2603.25802
- Repositorio HistoSSLscaling (imagen de ejemplo): https://github.com/owkin/HistoSSLscaling
- Librería timm: https://github.com/huggingface/pytorch-image-models
