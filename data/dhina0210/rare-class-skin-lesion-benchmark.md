# dhina0210/rare-class-skin-lesion-benchmark

## Resumen

El repositorio `dhina0210/rare-class-skin-lesion-benchmark` no es un modelo de lenguaje, sino un benchmark de clasificación de imágenes dermatológicas publicado por el usuario dhina0210. Contiene un clasificador EfficientNet-B0 ajustado para distinguir siete categorías de lesiones cutáneas dermatoscópicas (akiec, bcc, bkl, df, mel, nv, vasc) y, sobre todo, una comparación sistemática de cinco estrategias para mitigar el desequilibrio de clases: datos originales, aumento convencional, pérdida ponderada por clase, aumento con GAN y aumento con modelos de difusión.

Su relevancia radica en el protocolo de evaluación: emplea `StratifiedGroupKFold` con aislamiento a nivel de paciente para evitar fugas de información entre entrenamiento y validación, un problema frecuente en benchmarks dermatológicos. El objetivo declarado es medir el coste real de las técnicas de aumento generativo en la clase minoritaria `df` (dermatofibroma), que representa solo el 1,15 % de los casos en HAM10000 (115 imágenes).

El modelo se distribuye como checkpoint de PyTorch (`best_model.pt`) para `timm`, con entrada de 128×128 píxeles y licencia MIT. Incluye una puerta de derivación por incertidumbre (umbral T = 0,70) que marca explícitamente las predicciones de baja confianza para revisión clínica. El autor declara que es un prototipo académico y no un dispositivo médico certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, vía `timm`) |
| Parametros totales | no disponible (EfficientNet-B0 estándar ronda 5,3 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 128×128 RGB) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en FP32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas diagnósticas en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`, `state_dict` compatible con `timm`) |

## Arquitectura y entrenamiento

El clasificador es un EfficientNet-B0 preentrenado y ajustado con 7 clases de salida. La entrada se redimensiona a 128×128 y se normaliza con las medias y desviaciones estándar de ImageNet. El entrenamiento se realizó sobre los conjuntos HAM10000 (`kmader/skin-cancer-mnist-ham10000`) y DermaMNIST (`medmnist/dermamnist`), con particionado `StratifiedGroupKFold` que agrupa por paciente para impedir fugas entre pliegues.

La contribución principal es metodológica: se comparan cinco regímenes de tratamiento del desequilibrio bajo un protocolo de evaluación idéntico y libre de fugas. Se incluyen pérdidas sensibles al coste (ponderación por clase) y dos estrategias de aumento sintético (GAN y difusión) orientadas a la clase `df`. El checkpoint publicado corresponde a la variante calibrada, e incorpora una puerta de derivación por incertidumbre con umbral T = 0,70: por debajo de esa confianza la predicción se marca como incierta y se recomienda biopsia o revisión experta. No se documentan detalles sobre número de épocas, optimizador, resolución de entrenamiento distinta de la de inferencia ni composición exacta del conjunto sintético.

## Capacidades

- Clasificación de imágenes dermatoscópicas en 7 categorías diagnósticas: `akiec`, `bcc`, `bkl`, `df`, `mel`, `nv`, `vasc`.
- Salida de probabilidades por clase mediante `softmax`, con etiqueta predicha e índice de confianza.
- Puerta de derivación por incertidumbre: predicciones con confianza inferior al 70 % se marcan como `UNCERTAIN -> REFER FOR BIOPSY/EXPERT REVIEW`.
- Evaluación comparativa de cinco estrategias de desequilibrio de clases bajo protocolo sin fugas.
- Soporte de aumento sintético mediante GAN y modelos de difusión (documentado como parte del benchmark, no como capacidad de inferencia del checkpoint).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general fuera del dominio dermatoscópico.

## Casos de uso

- Investigación sobre desequilibrio de clases en imagen médica: el repositorio sirve como línea base reproducible para comparar pérdidas ponderadas frente a aumento generativo en la clase `df`, con particionado por paciente ya implementado.
- Evaluación de técnicas de aumento sintético: permite medir si el aumento con GAN o difusión mejora la sensibilidad en clases raras sin degradar la precisión global, usando las cinco configuraciones documentadas.
- Prototipado de sistemas de triaje con derivación: la puerta de incertidumbre a T = 0,70 se puede integrar en un flujo que envíe los casos dudosos a revisión experta en lugar de emitir un diagnóstico automático.
- Docencia y formación en visión médica: el código de inferencia con `timm` y la tabla de clases sirven para ilustrar pipelines de clasificación dermatológica con normalización ImageNet y entrada de 128×128.
- Auditoría de fugas de datos: el uso de `StratifiedGroupKFold` documentado permite estudiar cómo cambian las métricas al pasar de particionado aleatorio a particionado por paciente.
- Comparación de arquitecturas ligeras: EfficientNet-B0 con entrada de 128×128 es un punto de partida de bajo coste computacional para experimentos en GPU de consumo.
- Investigación sobre calibración y abstención: el umbral de confianza permite estudiar curvas de cobertura-precisión y el coste de derivar casos inciertos.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados bajo protocolo libre de fugas con aislamiento por paciente:

| Estrategia | Accuracy | Precision | Recall | F1 | Balanced accuracy |
|---|---|---|---|---|---|
| Datos originales | 0,82 | 0,72 | 0,65 | 0,67 | 0,65 |
| Aumento convencional | 0,84 | 0,74 | 0,69 | 0,71 | 0,69 |
| Ponderación por clase | 0,81 | 0,70 | 0,72 | 0,70 | 0,72 |
| Aumento con GAN | 0,83 | 0,73 | 0,71 | 0,71 | 0,71 |
| Aumento con difusión | 0,83 | 0,74 | 0,72 | 0,72 | 0,72 |

No se proporcionan resultados desagregados por clase, matrices de confusión ni intervalos de confianza. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para EfficientNet-B0 con entrada de 128×128 y lote pequeño; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con `timm`; exportación a ONNX o TorchScript no documentada pero viable; no se publican artefactos para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rare-class-skin-lesion-benchmark | EfficientNet-B0 | no disponible | imagen 128×128 | MIT | Hugging Face |
| EfficientNet-B0 (ImageNet, `timm`) | EfficientNet-B0 | ~5,3 M | imagen variable | Apache 2.0 | `timm` |
| ResNet-50 (ImageNet) | ResNet | ~25,6 M | imagen 224×224 | BSD-3 | `torchvision` |
| ViT-B/16 (ImageNet) | Vision Transformer | ~86 M | imagen 224×224 | Apache 2.0 | `timm`, `torchvision` |

La comparación con alternativas dermatológicas específicas (por ejemplo, clasificadores sobre HAM10000 publicados en la literatura) no está disponible en la información proporcionada. Los parámetros de los modelos de referencia son valores estándar de sus arquitecturas, no datos de la model card.

## Limitaciones y advertencias

- El autor declara explícitamente que es un prototipo académico y no un dispositivo médico certificado; no debe usarse para diagnóstico autónomo, triaje de pacientes ni planificación de tratamiento.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el artefacto es mínimo; conviene verificar la disponibilidad de `best_model.pt` antes de integrarlo.
- El rendimiento se reporta de forma agregada; no hay métricas por clase, por lo que el comportamiento en la clase minoritaria `df` no se puede evaluar directamente a partir de la tabla.
- El conjunto de datos subyacente (HAM10000) tiene sesgos de adquisición conocidos (población, dispositivos dermatoscópicos, distribución geográfica) que se heredan en el modelo.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de falsos positivos y negativos con alta confianza; la puerta de derivación a T = 0,70 mitiga parcialmente este riesgo sin eliminarlo.
- La resolución de entrada es 128×128, inferior a la habitual en dermatología (224×224 o superior), lo que puede limitar la discriminación de estructuras finas.
- No se documentan sesgos demográficos por tono de piel, edad o sexo, ni análisis de subgrupos.
- La licencia MIT permite uso comercial, pero ello no exime de las responsabilidades regulatorias aplicables a software médico.
- No hay información sobre calibración más allá del umbral fijo, ni sobre el rendimiento del clasificador cuando se aplica a imágenes fuera de la distribución de HAM10000 o DermaMNIST.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhina0210/rare-class-skin-lesion-benchmark
- Dataset HAM10000: https://huggingface.co/datasets/kmader/skin-cancer-mnist-ham10000
- Dataset DermaMNIST: https://huggingface.co/datasets/medmnist/dermamnist
- `timm` (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- PyTorch: https://pytorch.org/
- Licencia MIT: https://opensource.org/licenses/MIT
