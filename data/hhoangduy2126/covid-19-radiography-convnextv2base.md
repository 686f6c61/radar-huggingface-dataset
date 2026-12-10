# hhoangduy2126/covid-19-radiography-convnextv2base

## Resumen

El modelo `covid-19-radiography-convnextv2base` es un clasificador de imágenes de radiografía de tórax desarrollado por el usuario hhoangduy2126 en el marco de la asignatura de Inteligencia Artificial (INT3401) de la Universidad de Tecnología de la Universidad Nacional de Vietnam en Hanói (VNU-UET). Se trata de un ajuste fino del backbone convolucional ConvNeXt V2 Base preentrenado con el método FCMAE sobre ImageNet-22K y afinado sobre ImageNet-1K, adaptado para distinguir cuatro clases diagnósticas en radiografías de tórax: COVID, Lung_Opacity (opacidad pulmonar no COVID), Normal y Viral Pneumonia.

El modelo resuelve una tarea de clasificación de imagen médica de cuatro clases, con entrada RGB de 224 × 224 píxeles normalizada según los parámetros de ImageNet. Con 87,7 millones de parámetros y un tamaño de repositorio de 0,7 GB, es un modelo compacto orientado a inferencia eficiente, no a generación de texto ni a razonamiento multimodal. Su relevancia es limitada: se trata de un proyecto académico con 22 descargas y sin likes, no de un modelo de producción validado clínicamente.

La arquitectura es puramente de visión por computador (ConvNet moderna), por lo que no dispone de ventana de contexto, capacidades de tool calling ni soporte multilingüe en el sentido de los modelos de lenguaje. Los pesos se distribuyen en formato safetensors y ONNX (opset 17, con batch dinámico), lo que permite su despliegue tanto en PyTorch/timm como en navegador mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 Base (ConvNet moderna con Global Response Normalization), checkpoint `convnextv2_base.fcmae_ft_in22k_in1k` de timm |
| Parametros totales | 87.696.900 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; solo se ofrecen pesos FP32 safetensors y ONNX) |
| Idiomas soportados | No aplica (clasificación de imagen); etiquetas de clase en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (opset 17, batch dinámico) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `convnextv2_base.fcmae_ft_in22k_in1k` de la librería timm, una ConvNet moderna que incorpora Global Response Normalization (GRN) y que fue preentrenada de forma autosupervisada con el método FCMAE (Fully Convolutional Masked Autoencoder) sobre ImageNet-22K, para después afinarse sobre ImageNet-1K. Sobre esa base se sustituye la cabeza de clasificación por una de cuatro clases y se ajusta con el dataset COVID-19 Radiography Database (tawsifurrahman), con imágenes RGB de 224 × 224 normalizadas con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`.

El entrenamiento se realizó en dos fases: una primera de warmup de la cabeza clasificadora con el backbone congelado durante 2 épocas y learning rate 0,001, seguida de un ajuste fino completo de hasta 8 épocas con learning rate 3e-05, scheduler CosineAnnealingLR y early stopping con paciencia 3. Se empleó batch efectivo de 32 (16 por GPU con acumulación de gradiente de 2 pasos), precisión mixta FP16 AMP, label smoothing de 0,05 y ponderación de clases para compensar el desbalanceo del dataset. No se documenta el número exacto de tokens ni de imágenes de entrenamiento, ni el uso de RLHF o DPO (no aplicables a un clasificador de imagen).

## Capacidades

- Clasificación de radiografías de tórax en cuatro clases: COVID, Lung_Opacity, Normal y Viral Pneumonia.
- Extracción de características visuales mediante backbone ConvNeXt V2 Base, reutilizable para otras tareas de visión (transfer learning).
- Inferencia en PyTorch mediante timm con `timm.create_model("hf-hub:...")` y pipeline de preprocesado automático.
- Inferencia multiplataforma mediante ONNX Runtime (opset 17) con soporte de batch dinámico.
- Ejecución en navegador a través del modelo ONNX (según indica el autor, orientado a demos web estáticas).
- Explicabilidad mediante Grad-CAM sobre las capas convolucionales profundas (el autor publica visualizaciones).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, matemáticas ni audio.
- No dispone de capacidades multilingües ni de modo "thinking"; las etiquetas de salida están en inglés.

## Casos de uso

- Triaje asistido en radiología de tórax: el modelo puede preclasificar radiografías en las cuatro categorías para priorizar la revisión por parte de un radiólogo, aprovechando su Macro-F1 de 0,9710 en el conjunto de test del autor. Debe usarse solo como apoyo, nunca como diagnóstico autónomo.
- Investigación en imagen médica: sirve como baseline reproducible para comparar arquitecturas convolucionales (ConvNeXt V2 frente a ResNet, EfficientNet, ViT) en la tarea de clasificación de COVID-19 y neumonía en radiografías.
- Docencia y proyectos académicos: es un ejemplo completo de pipeline de ajuste fino con dos fases, AMP, label smoothing y ponderación de clases, útil para enseñar buenas prácticas de entrenamiento en visión.
- Despliegue en aplicaciones web ligeras: gracias al modelo ONNX con batch dinámico, puede integrarse en una demo de navegador que clasifique una radiografía subida por el usuario sin backend GPU, con latencia de decenas de milisegundos en CPU.
- Sistemas de preprocesado en pipelines hospitalarios: puede actuar como filtro previo que etiquete estudios normales frente a sospechosos de opacidad o neumonía viral, reduciendo la carga de revisión manual en volúmenes grandes.
- Transfer learning a otras modalidades de imagen médica: el backbone ConvNeXt V2 Base puede reutilizarse como extractor de características para tareas relacionadas (detección de tuberculosis, neumotórax u otras patologías) con un conjunto de datos distinto.
- Validación de técnicas de explicabilidad: las visualizaciones Grad-CAM publicadas permiten estudiar si el modelo atiende a regiones pulmonares plausibles o a artefactos de la imagen, un paso necesario antes de cualquier uso clínico.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test de 3.167 imágenes del COVID-19 Radiography Database:

| Metrica | Valor |
|---|---|
| Validation Macro-F1 (mejor) | 0,9644 |
| Test Accuracy | 0,9621 (96,21 %) |
| Test Macro-F1 | 0,9710 |

Desglose por clase en test:

| Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| COVID | 0,9981 | 0,9850 | 0,9915 | 535 |
| Lung_Opacity | 0,9389 | 0,9368 | 0,9378 | 902 |
| Normal | 0,9597 | 0,9647 | 0,9622 | 1529 |
| Viral Pneumonia | 0,9901 | 0,9950 | 0,9926 | 201 |

No se han publicado comparaciones con otros modelos en la información disponible; los resultados corresponden únicamente al conjunto de test del propio autor y no han sido replicados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB para los pesos (87,7 M de parámetros × 4 bytes), más activaciones; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- VRAM estimada en FP16: aproximadamente 0,18 GB para los pesos, con activaciones mínimas para batch pequeño.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput se puede usar A100, H100, L4 o RTX 4090; para desarrollo, RTX 3060, RTX 4060 o incluso CPU.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU para inferencia por imagen.
- Opciones de despliegue: PyTorch con timm, ONNX Runtime (CPU o GPU), TensorRT a partir del ONNX, o servicios de inferencia ligeros como TorchServe o BentoML. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo ConvNeXt V2 Base a 224 × 224 se espera del orden de milisegundos por imagen en GPU moderna y decenas de milisegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| covid-19-radiography-convnextv2base (este) | 87,7 M | 224 × 224 px | Clasificación 4 clases de radiografía de tórax | Apache 2.0 | Hugging Face (22 descargas) |
| ConvNeXt V2 Base (checkpoint base de timm) | 88,6 M aprox. | 224 × 224 px | Clasificación ImageNet-1K (1.000 clases) | Apache 2.0 (timm) | Hugging Face / timm |
| ResNet-50 preentrenado | 25,6 M | 224 × 224 px | Clasificación ImageNet-1K | BSD-3 / Apache 2.0 según checkpoint | Amplia |
| EfficientNet-B0 preentrenado | 5,3 M | 224 × 224 px | Clasificación ImageNet-1K | Apache 2.0 | Amplia |

No se han encontrado en la información disponible modelos comparables específicos para clasificación COVID-19 en radiografía con métricas publicadas que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo académico: desarrollado como proyecto de asignatura, sin validación clínica externa ni revisión por pares; no debe usarse para diagnóstico médico.
- Los resultados (Accuracy 0,9621, Macro-F1 0,9710) proceden de un único conjunto de test del propio autor, sin validación cruzada ni test externo independiente; el rendimiento real en otros hospitales o equipos de rayos X puede degradarse.
- Riesgo de sobreajuste al dataset COVID-19 Radiography Database: posibles diferencias de distribución (marca de equipo, población, protocolo) pueden provocar caídas de rendimiento en dominios distintos.
- Sesgos potenciales: el dataset puede no representar de forma equilibrada edad, sexo, etnia o gravedad de la enfermedad; la clase Viral Pneumonia tiene solo 201 muestras de test, lo que hace sus métricas menos robustas.
- Confusión documentada entre Lung_Opacity y Normal (F1 de 0,9378 y 0,9622 respectivamente), que son las clases con mayor solapamiento visual.
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes; cualquier uso que requiera interacción conversacional o razonamiento multi-paso queda fuera de su alcance.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías y declara explícitamente que los resultados son solo de referencia.
- No se documentan cuantizaciones ni versiones optimizadas más allá de ONNX; el despliegue en entornos con requisitos estrictos de latencia requeriría conversión adicional (TensorRT, cuantización INT8) no validada por el autor.
- El modelo no incluye calibración de incertidumbre ni detección de imágenes fuera de distribución; una radiografía no torácica o de baja calidad puede producir predicciones con alta confianza espuria.
- Advertencia del propio autor: los resultados "no sustituyen el diagnóstico clínico de un médico especialista".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhoangduy2126/covid-19-radiography-convnextv2base
- Dataset COVID-19 Radiography Database: https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
- Librería timm: https://github.com/huggingface/pytorch-image-models
- Checkpoint base `convnextv2_base.fcmae_ft_in22k_in1k` en timm: https://huggingface.co/timm/convnextv2_base.fcmae_ft_in22k_in1k
- Paper ConvNeXt V2 (FCMAE y GRN): https://arxiv.org/abs/2301.00808
- Universidad de Tecnología VNU-UET: https://uet.vnu.edu.vn
