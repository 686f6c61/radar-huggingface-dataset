# Maciiii221/brain-tumor-mri-shift-convnext-tiny

## Resumen

Brain tumor MRI ConvNeXt-Tiny (dataset-shift study) es un clasificador de imagen médica basado en el backbone `convnext_tiny` de la librería timm, publicado por el usuario Maciiii221 en Hugging Face. El modelo clasifica imágenes de resonancia magnética cerebral en tres clases: meningioma (índice 0), glioma (índice 1) y pituitary (índice 2). El repositorio forma parte de un estudio de investigación sobre desplazamiento de dominio (dataset shift) que acompaña el peso con un fichero de umbrales calibrados (`deployment_thresholds.json`) que incluye temperatura, peso de incertidumbre, umbrales de rechazo y umbrales conformales condicionales por clase fijados sobre pacientes de calibración de Figshare.

El autor lo etiqueta explícitamente como `research-only` y advierte en la model card que no es un dispositivo médico ni debe usarse para diagnóstico o atención a pacientes. El repositorio ocupa 0.1 GB y contiene únicamente el state dict de PyTorch (`convnext_tiny_deploy_s42.pt`) y el JSON de umbrales; el preprocesado, la model card completa y los resultados viven en un repositorio de GitHub externo (`btshift`) y en un artículo asociado con preregistro en OSF y archivo en Zenodo.

Por el tamaño del backbone (ConvNeXt-Tiny, en el orden de 28M de parámetros) y la naturaleza del pipeline (clasificación de imagen con umbrales de rechazo conformal), el interés práctico está en el componente metodológico: cómo combinar una CNN moderna con predicción conformal condicional por clase para detectar entradas fuera de distribución en una tarea médica donde el desplazamiento de dominio entre centros y escáneres es habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (timm), red neuronal convolucional |
| Parametros totales | no disponible (backbone ConvNeXt-Tiny, en el orden de 28M; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`); sin GGUF ni safetensors publicados |

## Arquitectura y entrenamiento

El modelo emplea el backbone `convnext_tiny` de timm adaptado a una cabeza de clasificación de tres salidas (0 meningioma, 1 glioma, 2 pituitary). ConvNeXt es una CNN de inspiración transformer (convoluciones depthwise de kernel 7x7, normalización LayerNorm y activación GELU) conocida por ofrecer buena relación rendimiento/coste computacional en clasificación de imágenes.

No se dispone en la información proporcionada del número de épocas, volumen de tokens o imágenes, composición del dataset de entrenamiento, uso de métodos como RLHF (no aplicable a clasificación de imagen) ni detalles del esquema de aumento de datos. Sí se indica que el checkpoint concreto es `convnext_tiny_deploy_s42.pt`, lo que sugiere una semilla fija (42) para el despliegue, y que los umbrales del JSON se ajustaron sobre pacientes de calibración de Figshare. El valor diferencial del trabajo es la incorporación de predicción conformal condicional por clase y umbrales de rechazo para gestionar el desplazamiento de dominio.

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en tres categorías: meningioma, glioma y tumor pituitario.
- Cabeza de tres salidas de clasificación de imagen estándar (pipeline `image-classification`).
- Predicción con umbrales de rechazo y conformal condicional por clase mediante el fichero `deployment_thresholds.json`.
- Carga mediante `timm` y un módulo Python externo (`btshift`) que implementa `load_model`, `load_thresholds` y `predict_patient`.
- Preprocesado de imagen pensado para pacientes individuales (`predict_patient`).
- No dispone de capacidades de generación de texto, visión-lenguaje, tool calling, agentes, razonamiento multi-paso, audio ni multilingüismo.
- El autor lo declara uso exclusivamente de investigación.

## Casos de uso

- Estudio de desplazamiento de dominio en imagen médica: usar el modelo con los umbrales conformales para medir la caída de rendimiento y la tasa de rechazo cuando las imágenes provienen de un centro, escáner o protocolo distinto al del entrenamiento.
- Predicción conformal en clasificación médica: como referencia reproducible para investigar umbrales condicionales por clase en entornos con incertidumbre y necesidad de tasas de error controladas.
- Investigación de abstención y rechazo: evaluar cuándo un clasificador debe abstenerse (`rejection thresholds`) y redirigir el caso a revisión humana, usando la incertidumbre como señal.
- Comparativa de backbones: usar ConvNeXt-Tiny como baseline ligero frente a otras CNN o ViT en tareas de clasificación de tumores cerebrales con el mismo protocolo de Figshare.
- Docencia y prototipado metodológico: reproducir el pipeline completo (`btshift` + state dict + JSON de umbrales) en un entorno de investigación para explicar predicción conformal y desplazamiento de dominio en una tarea aplicada.
- Benchmarking de robustez entre datasets públicos de MRI: emplear el modelo y los umbrales fijados para cuantificar la degradación ante cambio de distribución, siempre en contextos de investigación y nunca en diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub (`docs/MODEL_CARD.md`) y al artículo para obtener el modelo completo, el preprocesado y los resultados, pero los números no se incluyen en la ficha ni en la descripción del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un backbone ConvNeXt-Tiny (~28M parámetros) en FP32 se suele necesitar menos de 1 GB de VRAM para un lote pequeño; en FP16/BF16 aún menos.
- GPUs recomendadas: no disponible. Por el tamaño del backbone, una GPU de consumo media (por ejemplo, RTX 3060 o similares) es suficiente para inferencia; el autor no especifica modelo.
- ¿Cabe en GPU de consumo? Previsiblemente sí, dado el tamaño del backbone y del repositorio (0.1 GB), aunque no se confirma en la documentación disponible.
- Opciones de despliegue: carga directa con `timm` en PyTorch y el módulo `btshift` (repositorio externo). No se publican pesos en GGUF, ONNX, TensorRT ni Safetensors, por lo que las opciones vLLM, llama.cpp, Ollama o TGI no son aplicables (son herramientas para modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados en la model card para comparar con otros modelos. Como referencia del mismo backbone (no de la tarea), `convnext_tiny` de timm es ampliamente usado y está disponible bajo licencia MIT; la diferencia de este modelo es la cabeza de tres clases médicas y los umbrales conformales. Cualquier comparativa con otros clasificadores de tumores cerebrales (por ejemplo, modelos sobre el dataset de Figshare) exigiría los resultados del artículo, no disponibles aquí.

| Modelo | Parametros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| Brain tumor MRI ConvNeXt-Tiny (dataset-shift) | no disponible (backbone ~28M) | no aplica | MIT | Clasificacion MRI cerebral (3 clases) | HF + GitHub externo |
| `convnext_tiny` (timm) | ~28M (no confirmado aquí) | no aplica | MIT | Clasificacion de imagen general | timm / HF |
| Alternativas especificas de clasificacion de tumores cerebrales | no disponible | no disponible | no disponible | Clasificacion MRI cerebral | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente: uso de investigación únicamente, no es un dispositivo médico y no debe usarse para diagnóstico ni para atención a pacientes.
- Los umbrales de calibración conformal se fijaron sobre pacientes de Figshare; su validez fuera de esa distribución no está garantizada y el propio trabajo se centra en estudiar ese desplazamiento.
- El reemplazo del preprocesado en el repositorio de GitHub (`btshift`) hace que la inferencia dependa de código externo no incluido en el repositorio de Hugging Face.
- No se publican pesos en formatos alternativos (ONNX, GGUF, safetensors) ni métricas de rendimiento en la model card.
- No se publican datos de sesgo, demografía de los pacientes, ni evaluación de subgrupos.
- El número de descargas del repositorio es 0 y la documentación es muy escueta, lo que limita la validación independiente.
- Licencia MIT permitiría uso comercial desde el punto de vista legal, pero el autor restringe el uso a investigación; debe respetarse esa restricción y las implicaciones regulatorias de cualquier uso médico.

## Enlaces

- https://huggingface.co/Maciiii221/brain-tumor-mri-shift-convnext-tiny
- https://doi.org/10.17605/OSF.IO/WSJBA (preregistro OSF)
- https://doi.org/10.5281/zenodo.25656648 (archivo Zenodo)
- El repositorio de GitHub con preprocesado y model card completa (`btshift`, `docs/MODEL_CARD.md`) se menciona en la model card, pero su URL no se incluye en la información disponible.
