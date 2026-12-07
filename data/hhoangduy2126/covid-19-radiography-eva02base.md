# hhoangduy2126/covid-19-radiography-eva02base

## Resumen

El modelo `covid-19-radiography-eva02base` es un clasificador de imágenes de radiografía de tórax desarrollado por el usuario de Hugging Face hhoangduy2126. Se trata de un fine-tuning del backbone `eva02_base_patch14_224` de la librería `timm`, adaptado para la tarea de clasificación en cuatro clases de imágenes de rayos X de tórax: COVID-19, opacidad pulmonar, normal y neumonía viral. El modelo parte de pesos preentrenados de EVA-02, una familia de vision transformers con atención bidireccional y entrenamiento a gran escala, y se ha ajustado sobre el conjunto de datos público COVID-19 Radiography Database.

La relevancia del modelo es acotada y experimental: se publica con fines de investigación en imagen médica, cuenta con cero descargas y cero likes en el momento de la ficha, y no dispone de documentación sobre sesgos, validación clínica externa ni limitaciones de despliegue. Aun así, sus métricas reportadas en el conjunto de test (exactitud de 0,9637 y macro-F1 de 0,9704) lo sitúan como un punto de partida razonable para tareas de clasificación de patologías torácicas en entornos controlados.

El modelo tiene 85.761.796 parámetros, un tamaño de repositorio de 0,3 GB y una ventana de entrada fija de 224x224 píxeles RGB. No es un modelo generativo ni multimodal: es un clasificador de imágenes puro, por lo que su uso se limita a inferencia de etiquetas sobre radiografías preprocesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer EVA-02 (`eva02_base_patch14_224`), fine-tuning con `timm` |
| Parametros totales | 85.761.796 |
| Parametros activos | no aplicTallennettuna (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224x224 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de imágenes (4 clases) |
| Etiquetas | COVID, Lung_Opacity, Normal, Viral Pneumonia |
| Resolución de entrada | 224x224 RGB |
| Normalización | mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225] |
| Dataset de entrenamiento | tawsifurrahman/covid19-radiography-database |
| Fecha de creación | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo se basa en EVA-02, una arquitectura de vision transformer que combina atención bidireccional con un esquema de preentrenamiento a gran escala sobre datos de imagen. El backbone `eva02_base_patch14_224` procesa parches de 14x14 píxeles sobre imágenes de 224x224 y produce una representación global que se proyecta a las cuatro clases del problema. El fine-tuning se realizó en dos etapas: primero un calentamiento de la cabeza de clasificación durante 2 épocas con tasa de aprendizaje 0,001, y después un ajuste completo de hasta 8 épocas con tasa 3e-05, programador CosineAnnealingLR y paciencia de 3 épocas.

El entrenamiento utilizó tamaño de lote 32 sin acumulación de gradientes, `label_smoothing=0.05`, `drop_path_rate=0.2` y pesos de clase para compensar el desbalance del dataset (la clase Normal tiene 1529 muestras frente a las 201 de Viral Pneumonia). No se documenta el número total de tokens ni la composición exacta del dataset más allá de la referencia al COVID-19 Radiography Database. No hay evidencia de RLHF, DPO ni técnicas de decodificación especulativa, ya que no es un modelo generativo. La innovación técnica principal es el uso del backbone EVA-02 preentrenado y el esquema de dos etapas con pesos de clase.

## Capacidades

- Clasificación de radiografías de tórax en cuatro categorías: COVID-19, opacidad pulmonar, normal y neumonía viral.
- Inferencia sobre imágenes RGB de 224x224 con normalización ImageNet estándar.
- Integración directa con la librería `timm` mediante `timm.create_model` y `timm.data.resolve_model_data_config`.
- Exportación a safetensors para despliegue en PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- No se documentan capacidades de segmentación, detección ni explicabilidad integrada (aunque la model card incluye visualizaciones Grad-CAM generadas externamente).

## Casos de uso

- Triaje asistido en radiología de tórax: el modelo puede preetiquetar radiografías como COVID, opacidad pulmonar, normal o neumonía viral antes de la revisión de un radiólogo, reduciendo el tiempo de priorización en entornos con alta carga asistencial. Es adecuado por su exactitud reportada de 0,9637 en test, aunque requiere validación local.
- Investigación en imagen médica: sirve como baseline reproducible para experimentos de clasificación de patologías torácicas, dado que parte de un backbone EVA-02 documentado y un pipeline de entrenamiento en dos etapas con hiperparámetros explícitos.
- Filtrado de datasets de radiografías: puede usarse para etiquetar automáticamente grandes volúmenes de imágenes de rayos X y separar las categorías de interés antes de un análisis más profundo o de un reentrenamiento.
- Docencia y demostraciones de visión por computador aplicada a medicina: el modelo es ligero (0,3 GB) y se carga con pocas líneas de `timm`, lo que facilita su uso en talleres y prácticas.
- Prototipado de sistemas de alerta temprana: en un pipeline de adquisición de imagen, el modelo puede generar una señal de alerta cuando la predicción es COVID o neumonía viral con alta confianza, para derivar el caso a revisión prioritaria.
- Comparación de arquitecturas en estudios de ablación: al estar basado en EVA-02 base, permite comparar frente a otros backbones (ResNet, ViT, ConvNeXt) en la misma tarea y dataset con métricas por clase ya publicadas.
- Validación de pipelines de preprocesado: sus requisitos de normalización y resolución fijos lo convierten en un banco de pruebas para verificar que el preprocesado de imágenes médicas es correcto antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor en la model card sobre el conjunto de test del COVID-19 Radiography Database. No se han publicado comparaciones con otros modelos en la información disponible.

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| COVID | 0,9906 | 0,9832 | 0,9869 | 535 |
| Lung_Opacity | 0,9424 | 0,9424 | 0,9424 | 902 |
| Normal | 0,9629 | 0,9673 | 0,9651 | 1529 |
| Viral Pneumonia | 0,9949 | 0,9801 | 0,9875 | 201 |

| Métrica global | Valor |
|---|---|
| Mejor macro-F1 de validación | 0,9598 |
| Exactitud en test | 0,9637 |
| Macro-F1 en test | 0,9704 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB para los pesos (85,7 M de parámetros) más overhead de activaciones, en torno a 0,5-1 GB en total para lotes pequeños.
- VRAM estimada en FP16: aproximadamente 0,2 GB para pesos, con overhead de activaciones de menos de 0,5 GB para lotes de 1 a 8 imágenes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha diseñado para funcionar en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores. Para lotes grandes, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM, e incluso en CPU para inferencia individual con latencia de decenas a cientos de milisegundos.
- Opciones de despliegue: PyTorch nativo con `timm`, exportación a TorchScript, ONNX Runtime, o servidores de inferencia como TorchServe o Triton. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. En una GPU moderna, un vision transformer base a 224x224 suele procesar decenas o cientos de imágenes por segundo, pero no hay medición publicada para este modelo concreto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. A continuación se indican alternativas genéricas de la misma categoría, sin datos de rendimiento verificados para este modelo concreto:

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| covid-19-radiography-eva02base (este modelo) | 85,7 M | 224x224 RGB | Apache 2.0 | Hugging Face, 0 descargas |
| Backbone EVA-02 base sin fine-tuning | ~86 M | 224x224 RGB | Apache 2.0 (según `timm`) | Hugging Face / `timm` |
| Otros clasificadores de radiografía de tórax en Hugging Face | no disponible | no disponible | variable | Hugging Face |

No se han publicado comparaciones directas con ResNet-50, ViT-B/16 ni ConvNeXt en la información disponible.

## Limitaciones y advertencias

- Modelo sin validación clínica externa: las métricas reportadas provienen de un único conjunto de test derivado del mismo dataset de entrenamiento, sin validación en cohortes independientes ni en otros centros hospitalarios.
- Riesgo de sobreajuste al dataset: el COVID-19 Radiography Database es un conjunto público con características de adquisición concretas; el rendimiento puede degradarse en imágenes con otros equipos, protocolos o poblaciones.
- Sesgos desconocidos: no se documenta análisis de sesgo por sexo, edad, etnia ni por subgrupos de pacientes, lo que impide evaluar equidad del modelo.
- Riesgo de falsos negativos en COVID y neumonía viral: aunque el recall es alto en test (0,9832 y 0,9801), un fallo en producción sobre un paciente enfermo tiene consecuencias clínicas graves; el modelo no debe usarse como único criterio diagnóstico.
- Limitación de entrada: solo acepta imágenes RGB de 224x224; no procesa DICOM directamente ni imágenes de mayor resolución sin redimensionado, lo que puede perder detalle relevante.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; la responsabilidad legal y clínica del despliegue recae en el usuario.
- Sin documentación de cuantización: no se ofrecen versiones GGUF, ONNX ni INT8 verificadas, por lo que el despliegue en entornos de bajos recursos requiere conversión manual.
- Modelo con cero descargas y cero likes: no hay evidencia de uso en producción ni de revisión por la comunidad; debe tratarse como un artefacto experimental.
- No es un modelo generativo ni conversacional: no puede explicar sus predicciones de forma nativa; cualquier explicabilidad requiere técnicas externas como Grad-CAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhoangduy2126/covid-19-radiography-eva02base
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
- Librería `timm`: https://github.com/huggingface/pytorch-image-models
- Documentación de EVA-02 en `timm`: https://huggingface.co/docs/timm/index
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
