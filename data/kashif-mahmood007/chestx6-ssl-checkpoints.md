# Kashif-Mahmood007/chestx6-ssl-checkpoints

## Resumen

ChestX6-SSL-Benchmark Checkpoints es un repositorio de checkpoints de PyTorch (6,9 GB) publicado por Kashif Mahmood y colaboradores que acompaña al manuscrito "A Deployment Risk Score Framework for Self-Supervised Chest X-Ray Classification: Calibrated Multi-Objective Evaluation Under Annotation Scarcity and Distribution Shift". No es un modelo generativo, sino un conjunto de clasificadores de imagen para radiografías de tórax en seis clases (Covid-19, Emphysema, Normal, Pneumonia-Bacterial, Pneumonia-Viral y Tuberculosis), orientado a reproducibilidad y a análisis de calibración bajo escasez de etiquetas y cambio de distribución.

El repositorio incluye cinco líneas base supervisadas (ResNet50 desde cero, ResNet50 con pesos de ImageNet, EfficientNet-B0, MobileViT-XS y ViT-S/16 desde cero), encoders preentrenados con SimCLR y con un esquema tipo MAE, y modelos ajustados finamente para presupuestos de etiquetado del 10 %, 20 % y 100 % con tres semillas aleatorias (42, 123 y 456). La relevancia actual es metodológica: sirve para estudiar cómo se comportan y calibran clasificadores médicos con pocas anotaciones y para evaluar sensibilidad a la independencia del conjunto de evaluación.

Un aviso importante del propio autor: los checkpoints etiquetados como MAE solo tienen preentrenada la capa de patch embedding; los bloques transformer, el token de clase, el embedding posicional y la normalización final quedaron inicializados aleatoriamente. No representan, por tanto, un preentrenamiento MAE completo de un encoder ViT. El uso es exclusivamente de investigación; no son dispositivos médicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN y ViT: ResNet50, EfficientNet-B0, MobileViT-XS, ViT-S/16; encoders SSL SimCLR (ResNet50) y MAE-style (ViT-S/16) |
| Parametros totales | no disponible (no se detalla por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch: `.pt` (supervisados y fine-tuned, con clave `model_state`) y `.pth` (encoders SSL) |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de clasificación de imagen para radiografía de tórax. Las líneas base supervisadas incluyen ResNet50 entrenada desde cero (control de arquitectura), ResNet50 con pesos de ImageNet, EfficientNet-B0, MobileViT-XS y ViT-S/16 desde cero, esta última como control emparejado en arquitectura para el brazo MAE. Los brazos auto-supervisados son un encoder SimCLR sobre ResNet50 y un encoder tipo MAE sobre ViT-S/16, ambos preentrenados sobre ChestX6 y con variantes preentrenadas solo con la partición de entrenamiento (`ssl_trainonly_data/`) para el análisis de sensibilidad de independencia de la evaluación.

Detalles técnicos relevantes documentados por el autor: en el código de preentrenamiento del paper, los patch embeddings visibles se pasaban directamente al decodificador, de modo que los bloques transformer del ViT no participaron en el forward de preentrenamiento ni se actualizaron; los checkpoints `mae_vits16` tienen por tanto la capa de patch embedding preentrenada y el resto del encoder inicializado aleatoriamente. En SimCLR, la pérdida NT-Xent se calculó dentro de micro-lotes de 64 imágenes (126 negativos por ancla), no sobre el lote efectivo de 256. Existe una implementación corregida en el repositorio de GitHub, no usada para los resultados del paper.

El conjunto de datos es ChestX6, con 18.036 imágenes recolectadas y 17.988 únicas tras eliminar 48 duplicados exactos (auditoría MD5), divididas 70/10/20 con semilla 42 y estratificación. La evaluación externa usa ChestMNIST (versión 28×28, etiquetas binarias, derivada de NIH ChestX-ray14) a través de MedMNIST, solo como conjunto de test. SimCLR y MAE se preentrenaron una vez; solo el fine-tuning se repitió por semilla.

## Capacidades

- Clasificación de imagen en seis clases de radiografía de tórax: Covid-19, Emphysema, Normal, Pneumonia-Bacterial, Pneumonia-Viral y Tuberculosis.
- Extracción de características mediante encoders preentrenados con aprendizaje auto-supervisado (SimCLR sobre ResNet50, MAE-style sobre ViT-S/16).
- Evaluación de calibración y de riesgo de despliegue mediante el marco propuesto en el manuscrito.
- Análisis de sensibilidad con presupuestos de etiquetado del 10 %, 20 % y 100 % y tres semillas (42, 123, 456).
- Evaluación de independencia del conjunto de evaluación mediante encoders preentrenados solo con la partición de entrenamiento.
- Evaluación externa sobre ChestMNIST (28×28, etiquetas binarias).
- No dispone de generación de texto, tool calling, capacidades de agente, visión general ni multilingüismo: es un clasificador de imagen especializado.

## Casos de uso

- Reproducción de experimentos del paper: cargar los checkpoints con la revisión fijada (`1764b2409e06a91e81eda0f8bfe0c8ae4e199a38`) y reproducir las métricas de clasificación y calibración por presupuesto de etiquetas y semilla.
- Estudio de aprendizaje con pocas etiquetas: comparar el rendimiento de SimCLR y MAE-style frente a las líneas base supervisadas en los regímenes del 10 % y 20 % de datos etiquetados.
- Investigación en calibración de modelos médicos: usar los checkpoints fine-tuned para analizar curvas de fiabilidad, error de calibración esperado y el marco de "deployment risk score" propuesto.
- Análisis de cambio de distribución: evaluar los modelos sobre ChestMNIST (28×28) como conjunto externo para medir la degradación fuera de dominio.
- Auditoría de independencia de evaluación: repetir la evaluación con los encoders de `ssl_trainonly_data/` para cuantificar el efecto de preentrenar solo con la partición de entrenamiento.
- Línea base para nuevos métodos SSL en radiografía de tórax: emplear los encoders `.pth` como inicialización o como referencia de comparación en experimentos propios.
- Docencia e investigación metodológica: ilustrar el impacto de errores de implementación en SSL (por ejemplo, el caso del MAE con solo patch embeddings preentrenados y el cálculo de NT-Xent por micro-lote).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la estructura del repositorio y los detalles de entrenamiento, pero no incluye tablas de métricas (exactitud, AUC, ECE u otras) en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint concreto (ResNet50, EfficientNet-B0, MobileViT-XS o ViT-S/16) y de la resolución de entrada.
- GPU recomendadas: no disponible. Los modelos son de tamaño moderado (ResNet50, EfficientNet-B0, MobileViT-XS, ViT-S/16), por lo que en principio son compatibles con GPU de consumo, pero no se documentan requisitos concretos.
- Cabe en GPU de consumo: previsiblemente sí para los checkpoints individuales, aunque el repositorio completo ocupa 6,9 GB; no se especifica VRAM mínima.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(path)["model_state"]`) y `timm`/`torchvision`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChestX6-SSL-Benchmark (este repositorio) | Clasificador de imagen (CNN/ViT, SSL y supervisado) | no disponible por checkpoint | no aplica | no disponible en la información proporcionada | MIT | Hugging Face (repo de 6,9 GB) |
| ResNet50 (ImageNet, torchvision/timm) | Clasificador de imagen genérico | ~25,6 M (dato estándar de la arquitectura) | no aplica | no comparable directamente (dominio distinto) | BSD-3-Clause (torchvision) | Amplia |
| EfficientNet-B0 (ImageNet, torchvision/timm) | Clasificador de imagen genérico | ~5,3 M (dato estándar de la arquitectura) | no aplica | no comparable directamente (dominio distinto) | Apache-2.0 / BSD según implementación | Amplia |
| ViT-S/16 (ImageNet, timm) | Clasificador de imagen genérico | ~22 M (dato estándar de la arquitectura) | no aplica | no comparable directamente (dominio distinto) | Apache-2.0 (timm) | Amplia |

Nota: los parámetros de las alternativas son valores estándar de las arquitecturas, no datos extraídos de la información proporcionada sobre este repositorio. No se dispone de comparativas de rendimiento específicas en el dominio de radiografía de tórax dentro de la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: los modelos no son dispositivos médicos, no han sido validados para uso clínico y no deben emplearse para informar diagnósticos ni tratamientos.
- Los checkpoints `mae_vits16` no representan un preentrenamiento MAE completo: solo la capa de patch embedding está preentrenada; los bloques transformer, el token de clase, el embedding posicional y la normalización final están inicializados aleatoriamente. Cualquier conclusión sobre MAE basada en estos pesos debe interpretarse con cautela.
- En SimCLR, la pérdida NT-Xent se calculó por micro-lotes de 64 imágenes (126 negativos por ancla), no sobre el lote efectivo de 256, lo que afecta a la comparabilidad con implementaciones estándar.
- El repositorio no incluye imágenes; los datos de origen (Kaggle y otros) están sujetos a las condiciones de sus proveedores, con una tabla de licencias en `data/README.md` del repositorio de GitHub.
- El conjunto ChestX6 es una compilación de fuentes públicas; la evaluación externa con ChestMNIST (28×28, etiquetas binarias) no equivale a una validación clínica ni a una evaluación multiclase fuera de dominio.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y negativos en la clasificación; no se documentan métricas de calibración en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada; cabe esperar sesgos derivados de las fuentes de datos y de la composición del conjunto (por ejemplo, Tuberculosis representa el 17,6 %).
- Restricciones de licencia: MIT para los checkpoints, pero las licencias de los datos de origen pueden imponer restricciones adicionales para uso comercial o redistribución.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Kashif-Mahmood007/chestx6-ssl-checkpoints
- DOI: https://doi.org/10.57967/hf/10799
- Dataset Covid-19, Normal, Pneumonia-Bacterial, Pneumonia-Viral, Emphysema: https://www.kaggle.com/datasets/minhnhat232/dataset-covid-bacterial-viral-normal-emphysema
- Dataset Tuberculosis: https://www.kaggle.com/datasets/tawsifurrahman/tuberculosis-tb-chest-xray-dataset
- Repositorio de GitHub con implementación corregida y tabla de licencias de datos: no disponible (la model card lo menciona como `scripts/` y `data/README.md`, pero no se proporciona la URL)
- Manuscrito asociado: no disponible (se cita el título, sin enlace en la información proporcionada)
