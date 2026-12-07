# fc28/CM-Oculomics-weights

## Resumen

CM-Oculomics es un clasificador de imagen médica basado en un backbone DINOv2 ViT-L/14 fine-tuneado para predecir la respuesta al tratamiento con ranibizumab en pacientes con retinopatía diabética proliferativa. El modelo recibe una fotografía de fondo de ojo en color previa al tratamiento y devuelve una puntuación entre 0 y 1 que indica la probabilidad de neovascularización persistente o recurrente tras seis inyecciones mensuales consecutivas y al menos 12 meses de seguimiento. Lo desarrolla el autor fc28 a partir de datos clínicos del Longhua Hospital de Shanghái.

La relevancia del modelo reside en su enfoque: no diagnostica retinopatía diabética de forma transversal, sino que intenta predecir la evolución del paciente a partir de una única imagen pretratamiento, un problema con muy pocos conjuntos de datos públicos etiquetados con seguimiento terapéutico. El checkpoint publicado (`dino_deploy.pth`) es un único modelo de los varios evaluados en el estudio (también se probaron ensembles y validación cruzada).

El modelo es de uso exclusivamente investigador: la puntuación no está calibrada y no se ha evaluado el efecto de utilizarla para guiar decisiones terapéuticas. El repositorio ocupa 2,4 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 (Vision Transformer, backbone de Meta AI) con cabeza de clasificación binaria |
| Parámetros totales | no disponible (ViT-L/14 de DINOv2 ronda los 300 M, dato no confirmado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 × 224 píxeles) |
| Tipos de cuantización | no disponible (checkpoint en PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch), archivo `dino_deploy.pth` |

## Arquitectura y entrenamiento

El modelo parte de DINOv2 ViT-L/14, un transformer de visión preentrenado por Meta AI con aprendizaje autosupervisado, y le añade una cabeza de clasificación para una tarea binaria. La entrada es una fotografía de fondo de ojo en color redimensionada a 224 × 224 píxeles con normalización ImageNet. Antes del entrenamiento se enmascaró el texto que aparecía fuera del campo retiniano para evitar atajos espurios.

El fine-tuning se realizó con datos del Longhua Hospital de Shanghái: los folds 1–4 aportaron 639 imágenes, de las cuales 57 correspondían a neovascularización persistente o recurrente (clase 1) y el resto a regresión documentada (clase 0). El fold 0, con 166 imágenes, se reservó para early stopping. La cohorte clínica estaba formada por ojos con retinopatía diabética proliferativa y neovascularización visible antes de la primera inyección. La model card distingue explícitamente estas etiquetas de seguimiento terapéutico de las de las siete cohortes retinianas públicas, que solo contienen grados transversales proliferativo/no proliferativo y carecen de etiquetas de evolución. El estudio también evaluó ensembles y ejecuciones de validación cruzada, pero el archivo público contiene un único checkpoint.

## Capacidades

- Clasificación binaria de imágenes de fondo de ojo: devuelve una puntuación de clase 1 (neovascularización persistente o recurrente) entre 0 y 1.
- Predicción de respuesta al tratamiento con ranibizumab a partir de una imagen pretratamiento, con horizonte de seis inyecciones mensuales y 12 meses de seguimiento.
- Procesamiento de imágenes RGB de fondo de ojo con normalización ImageNet y redimensionado a 224 × 224.
- Integración como extractor de características o clasificador en pipelines de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en oftalmología traslacional: evaluar si una fotografía pretratamiento contiene señal predictiva de respuesta a anti-VEGF, comparando el modelo con cohortes retrospectivas propias.
- Selección de cohortes para ensayos clínicos: usar la puntuación como variable de estratificación exploratoria para equilibrar grupos de respondedores y no respondedores antes de la aleatorización.
- Análisis de hipótesis biológicas: correlacionar la puntuación del modelo con biomarcadores o características de imagen (área de neovascularización, hemorragias) para generar hipótesis sobre mecanismos de resistencia al tratamiento.
- Validación externa y reproducibilidad: el checkpoint y el código de inferencia publicados permiten replicar el pipeline sobre las siete cohortes retinianas públicas, aunque estas carezcan de etiquetas de seguimiento.
- Docencia y formación en imagen médica: servir como ejemplo reproducible de fine-tuning de DINOv2 sobre datos clínicos pequeños y desbalanceados (57 positivos de 639 imágenes).
- Benchmarking de backbones: comparar DINOv2 ViT-L/14 frente a alternativas como RETFound en tareas de pronóstico terapéutico, teniendo en cuenta que los pesos de RETFound tienen licencia CC BY-NC 4.0 y no se distribuyen con este repositorio.
- Prototipado de herramientas de apoyo a la decisión: construir una demo interactiva (ya existe una en Hugging Face Spaces) para explorar el comportamiento del modelo antes de plantear estudios prospectivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como AUC, sensibilidad, especificidad ni comparaciones cuantitativas con RETFound u otros modelos; solo remite al registro de evaluación y procedencia del repositorio de GitHub para consultar los resultados del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: un ViT-L/14 en precisión FP32 requiere del orden de 1,2–1,5 GB de VRAM para pesos, más memoria para activaciones; en FP16 se reduce a aproximadamente 0,6–0,8 GB (estimación basada en el tamaño típico del backbone, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16; para entrenamiento o fine-tuning se recomiendan A100, H100 o RTX 4090 por el mayor tamaño de lote posible.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, incluso en FP32.
- Opciones de despliegue: PyTorch nativo (carga directa del `.pth`), exportación a ONNX o TorchScript para servir con Triton o similar; no hay versiones GGUF ni soporte directo en Ollama o llama.cpp al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un ViT-L/14 a 224 × 224 en una GPU moderna se espera latencia de decenas de milisegundos por imagen, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CM-Oculomics | DINOv2 ViT-L/14 | Pronóstico de respuesta a ranibizumab (binario) | Imagen 224 × 224 | Apache-2.0 | Pesos en Hugging Face, código en GitHub |
| RETFound | ViT-L/16 | Diagnóstico y pronóstico retiniano general | Imagen de fondo de ojo | CC BY-NC 4.0 | Pesos públicos, uso no comercial |
| DINOv2 base | ViT-L/14 | Extracción de características visuales generales | Imagen 224 × 224 | Apache-2.0 | Pesos públicos de Meta AI |

La comparación cuantitativa de rendimiento entre CM-Oculomics y RETFound no está disponible en la información proporcionada. La diferencia clave es la licencia: CM-Oculomics y DINOv2 son Apache-2.0, mientras que RETFound restringe el uso comercial con CC BY-NC 4.0.

## Limitaciones y advertencias

- La puntuación de salida no está calibrada; no debe interpretarse como probabilidad clínica directamente utilizable.
- El efecto de usar la puntuación para guiar el tratamiento no se ha evaluado; el modelo es exclusivamente para investigación.
- Conjunto de entrenamiento muy pequeño y desbalanceado: 639 imágenes con solo 57 positivos, procedentes de un único hospital (Longhua, Shanghái), lo que limita la generalización a otras poblaciones y equipos de captura.
- Riesgo de sobreajuste a artefactos de imagen del centro de origen pese al enmascarado de texto fuera del campo retiniano.
- Las cohortes públicas de validación solo tienen etiquetas transversales de grado proliferativo, no de evolución terapéutica, por lo que no permiten validar directamente la tarea pronóstica.
- No se han publicado métricas de rendimiento en la model card; cualquier uso requiere una validación local previa.
- Sesgos demográficos y étnicos desconocidos al no documentarse la composición de la cohorte.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero las restricciones regulatorias de software como dispositivo médico (MDR, FDA) siguen aplicando.
- No es un modelo multimodal ni de lenguaje: no procesa texto ni admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fc28/CM-Oculomics-weights
- Demostración interactiva: https://huggingface.co/spaces/fc28/CM-Oculomics
- Código de análisis e inferencia: https://github.com/23008613g/CM-Oculomics-2026/tree/3790868ada71632b3f7f2d34b2410030e06a7e79
- Registro del modelo y evaluación: https://github.com/23008613g/CM-Oculomics-2026/blob/3790868ada71632b3f7f2d34b2410030e06a7e79/MODEL_CARD.md
- Procedencia de la ejecución: https://github.com/23008613g/CM-Oculomics-2026/blob/3790868ada71632b3f7f2d34b2410030e06a7e79/analysis/public_outputs/aggregate/model_provenance.json
- Versión previa del software en Zenodo: https://doi.org/10.5281/zenodo.20537894
