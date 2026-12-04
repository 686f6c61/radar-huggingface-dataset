# Harshil-Dalvaigari/dinov3-vitb16-rsna-pneumonia

## Resumen

DINOv3 ViT-B/16 para detección de neumonía es un clasificador de imagen binario obtenido mediante ajuste fino completo del modelo auto-supervisado facebook/dinov3-vitb16-pretrain-lvd1689m sobre radiografías de tórax del RSNA Pneumonia Detection Challenge. Lo publica el usuario Harshil-Dalvaigari en Hugging Face y su propósito es estimar la probabilidad de neumonía a partir de una radiografía de tórax en escala de grises de 224 × 224 píxeles.

El modelo parte de un Vision Transformer de 86 millones de parámetros preentrenado por Meta con DINOv3 sobre 1.689 millones de imágenes, y añade una cabeza lineal que combina el token CLS y la media de los tokens de parche. La relevancia es acotada: se trata de una prueba de concepto de ajuste fino en dominio médico, sin métricas publicadas, sin demo y con cero descargas en el momento de la consulta, por lo que debe tratarse como un artefacto experimental y no como una herramienta clínica.

Arquitectura transformer de visión, contexto de imagen fijo de 224 × 224, licencia DINOv3 (no comercial en su redacción habitual) y pesos en formato PyTorch. El repositorio ocupa 0,3 GB, coherente con un ViT-B/16 en precisión de 32 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) con cabeza lineal de clasificación sobre token CLS y media de tokens de parche |
| Parametros totales | 86 millones (ViT-B/16 de DINOv3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224 × 224 píxeles |
| Tipos de cuantizacion | no disponible (pesos PyTorch; no se documentan versiones GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | DINOv3 License (license_name: dinov3-license, license_link: LICENSE.md) |
| Formato de pesos | PyTorch (repositorio de 0,3 GB; no se detalla si es safetensors o pickle) |

## Arquitectura y entrenamiento

La base es un ViT-B/16 de DINOv3: parches de 16 × 16, 12 bloques transformer, dimensión oculta de 768 y 12 cabezas de atención, preentrenado de forma auto-supervisada por Meta sobre el corpus LVD-1689M (1.689 millones de imágenes). El autor indica un ajuste fino completo (todos los parámetros) sobre el conjunto de radiografías del RSNA Pneumonia Detection Challenge, con una cabeza lineal que concatena o combina el token CLS con la media de los tokens de parche para producir una probabilidad escalar de neumonía.

No se documentan hiperparámetros de entrenamiento, número de épocas, resolución de aumento de datos, composición exacta del split, ni si hubo calibración posterior. Tampoco se especifica si el ajuste se hizo sobre las cajas delimitadoras del dataset convertidas a etiquetas de imagen completa o sobre las etiquetas originales de la competición. La entrada es una única imagen en escala de grises reescalada a 224 × 224, sin información de metadatos clínicos.

## Capacidades

- Clasificación binaria de imagen: devuelve la probabilidad de neumonía para una radiografía de tórax en escala de grises.
- Extracción de características visuales: al derivar de DINOv3, los pesos pueden servir como inicialización para otras tareas de imagen médica mediante fine-tuning o evaluación lineal.
- Procesamiento de una sola imagen por inferencia, sin soporte de vídeo, series ni volúmenes 3D.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades de generación de texto, código, matemáticas ni agentes.
- No dispone de modo thinking, visión general, audio ni multimodalidad texto-imagen.
- Capacidades multilingües: no aplica, no procesa texto.

## Casos de uso

- Triaje preliminar en investigación: usar la probabilidad de salida como señal de priorización en un estudio retrospectivo sobre radiografías de tórax, siempre con revisión radiológica humana y sin valor diagnóstico.
- Baseline para comparativas académicas: servir de punto de partida frente a otros clasificadores de neumonía (ResNet, EfficientNet, ViT preentrenados en ImageNet) en un mismo split del RSNA.
- Inicialización para fine-tuning en dominios cercanos: reutilizar los pesos como punto de partida para detección de derrame pleural, neumotórax o consolidaciones, aprovechando las representaciones de DINOv3.
- Extracción de embeddings para búsqueda de casos similares: usar las características del token CLS para indexar radiografías y recuperar estudios morfológicamente parecidos en un visor de investigación.
- Prototipado de pipelines de imagen médica: integrar el modelo en un flujo de preprocesado (redimensionado a 224 × 224, normalización en escala de grises) para validar la infraestructura antes de sustituirlo por un modelo validado.
- Docencia y demostración de transferencia de aprendizaje: ilustrar cómo un backbone auto-supervisado generalista se adapta a una tarea médica con una cabeza lineal y ajuste fino completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye AUC-ROC, exactitud, sensibilidad, especificidad ni F1 sobre el conjunto de validación o test del RSNA Pneumonia Detection Challenge.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,4-0,6 GB incluyendo pesos y activaciones de una imagen de 224 × 224; en FP16 baja a unos 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo, TorchScript/ONNX tras exportación manual, FastAPI o TorchServe para servicio HTTP. No hay pesos GGUF ni Ollama publicados; llama.cpp no aplica a un ViT de clasificación sin conversión adicional.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-B/16 RSNA pneumonia (este) | 86 M | Imagen 224 × 224 | Clasificación binaria de neumonía | DINOv3 License | Hugging Face, 0 descargas |
| facebook/dinov3-vitb16-pretrain-lvd1689m | 86 M | Imagen 224 × 224 (variable según config) | Backbone auto-supervisado generalista | DINOv3 License | Hugging Face, modelo base |
| torchxrayvision (CheXpert/DenseNet) | ~7-8 M por tarea | Imagen 224 × 224 | Múltiples patologías torácicas | Apache 2.0 / GPL según pesos | Hugging Face y GitHub, ampliamente usado |
| RadImageNet ResNet-50 | ~25 M | Imagen 224 × 224 | Backbone médico para fine-tuning | Uso académico | Distribución propia |

La comparativa es orientativa: no hay métricas publicadas de este modelo que permitan contrastar rendimiento con las alternativas citadas.

## Limitaciones y advertencias

- Ausencia total de métricas: no se reportan AUC, sensibilidad ni especificidad, por lo que no es posible evaluar su utilidad clínica ni compararlo con la literatura.
- Riesgo de sobreajuste al dataset RSNA: el ajuste se hizo sobre un único conjunto con características de adquisición concretas; la generalización a otros equipos, protocolos y poblaciones no está demostrada.
- Sesgos demográficos y de adquisición: el RSNA no es representativo de todas las poblaciones; el modelo puede comportarse peor en subgrupos infrarrepresentados.
- Riesgo de alucinación trasladado al dominio visual: puede producir probabilidades altas o bajas con exceso de confianza en imágenes fuera de distribución (otras modalidades, artefactos, imágenes invertidas).
- Entrada rígida: solo acepta imagen 224 × 224 en escala de grises; no procesa DICOM con ventanas múltiples ni metadatos clínicos.
- Licencia DINOv3: restringe el uso comercial en su redacción habitual; es imprescindible revisar LICENSE.md antes de cualquier despliegue productivo.
- Sin validación regulatoria: no es un producto sanitario, no cuenta con marcado CE ni aprobación FDA, y no debe usarse para decisiones clínicas.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin demo ni issues, lo que reduce la confianza en su mantenimiento.
- Fecha de creación futura en los metadatos (2026-12-01), lo que sugiere posibles inconsistencias en la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harshil-Dalvaigari/dinov3-vitb16-rsna-pneumonia
- Modelo base DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Repositorio oficial de DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- RSNA Pneumonia Detection Challenge: https://www.rsna.org/rsnai/ai-image-challenge/rsna-pneumonia-detection-challenge-2018
- Referencia del dataset (Shih et al., Radiology: AI, 2019): https://pubs.rsna.org/doi/10.1148/ryai.2019180081
