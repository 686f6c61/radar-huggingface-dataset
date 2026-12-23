# Hooshaai/bert-comp-wanda-sst2

## Resumen

`Hooshaai/bert-comp-wanda-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) y ajustado sobre la tarea SST-2 del benchmark GLUE. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps Compressor Zoo, una librería de compresión de modelos que aplica técnicas de poda y recuperación con LoRA sobre modelos preentrenados.

El checkpoint se genera con el motor `WandaCompressor` (pruning por pesos y activaciones, que poda pesos según el producto de su magnitud y la norma de las activaciones de entrada) en el rango seleccionado `k=32`. Un dato relevante para evaluar su utilidad: el repositorio declara una ratio de compresión física de 1,00x con 0,0 % de reducción de parámetros, es decir, el checkpoint empaquetado conserva el mismo número de parámetros que el modelo base y la poda no produce ahorro físico en esta configuración.

Su interés práctico es limitado pero concreto: sirve como referencia reproducible de la metodología de compresión de NeuralOps sobre una tarea estándar (SST-2) y como ejemplo de integración con la API `neuralops.hub`. La precisión declarada en validación es 87,84 %, frente al 91,63 % del modelo profesor, una pérdida de paridad de 3,79 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, dimensión oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-Base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones de ocultación, con 109.483.778 parámetros. Sobre ese modelo base se realiza un ajuste fino para clasificación de sentimiento binaria (2 etiquetas) en GLUE SST-2 y, posteriormente, se aplica compresión mediante el compresor `wanda` de NeuralOps, que poda pesos en función del producto entre la magnitud del peso y la norma de las activaciones de entrada.

El proceso de evaluación descrito en la model card cubre cuatro rangos (`k=256, 128, 64 y 32`) medidos físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). La política de recuperación con LoRA se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x; en este caso, el checkpoint se marca con `LoRA Recovery Applied: False`. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) sobre textos cortos tipo reseña.
- Generación de logits y predicciones mediante `BertForSequenceClassification` con `num_labels=2`.
- Integración con la API de Hub de NeuralOps mediante `load_surgeried_model`, que carga modelo y tokenizador en una línea.
- Compatibilidad con el ecosistema Hugging Face Transformers para tokenización y carga del modelo base.
- No dispone de capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe: solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas breves en inglés en positivo o negativo; su tamaño (109 M de parámetros) permite ejecutarlo en CPU o en GPU de gama baja con latencia baja.
- Moderación de comentarios en foros y plataformas: filtrado automático de mensajes con tono negativo para priorizar revisión humana, aprovechando la ventana de contexto del BERT-Base para comentarios de hasta varios cientos de tokens.
- Monitorización de opinión en redes sociales: procesamiento por lotes de tuits o publicaciones en inglés para calcular la proporción de sentimiento positivo y negativo por periodo.
- Clasificación de encuestas abiertas: etiquetado automático de respuestas de texto libre en encuestas de satisfacción, con la salvedad de que el modelo está ajustado específicamente en SST-2 y puede requerir reentrenamiento para dominios muy distintos.
- Referencia metodológica para compresión de modelos: el repositorio sirve para reproducir el pipeline de poda Wanda de NeuralOps, comparar el rango `k=32` frente a `k=256, 128 y 64` y validar la política de recuperación con LoRA en un caso conocido.
- Integración en pipelines de CI/CD de evaluación de modelos: el script de carga y predicción permite incluir una comprobación de regresión de precisión en SST-2 como test automático al actualizar checkpoints comprimidos.
- Base para experimentos de destilación o poda adicional: al mantener la arquitectura BERT-Base completa, puede usarse como punto de partida para aplicar compresores alternativos del zoo de NeuralOps y comparar ratios de compresión reales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| bert-comp-wanda-sst2 (k=32) | GLUE SST-2, validation | Accuracy | 87,84 % |
| Modelo profesor (BERT-Base SST-2) | GLUE SST-2, validation | Accuracy | 91,63 % |

Evaluación multi-rango declarada por el autor (RTX 3090, 872 muestras de validación):

| Rango (k) | Ratio físico | Parámetros comprimidos | Reducción | Accuracy zero-shot | Accuracy con LoRA | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 | 0,0 % | 87,84 % | 87,84 % | -3,79 % |
| 128 | 1,00x | 109.483.778 | 0,0 % | 87,84 % | 87,84 % | -3,79 % |
| 64 | 1,00x | 109.483.778 | 0,0 % | 87,84 % | 87,84 % | -3,79 % |
| 32 (checkpoint empaquetado) | 1,00x | 109.483.778 | 0,0 % | 87,84 % | 87,84 % | -3,79 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB de pesos en precisión completa (el repositorio ocupa 0,5 GB); con cuantización a 8 bits o 16 bits se reduce a unos 110-220 MB, aunque el repositorio no distribuye versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor validó la evaluación en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobredimensionado para esa tarjeta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU.
- Opciones de despliegue: inferencia directa con `transformers` (`BertForSequenceClassification`) y `torch`; la carga requiere reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el state dict. No se documenta soporte para vLLM, TGI, llama.cpp, Ollama ni ONNX en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor menciona un presupuesto de 45 segundos para el ajuste LoRA de recuperación, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-wanda-sst2 (k=32) | 109.483.778 | no disponible (BERT-Base: 512 tokens) | 87,84 % (declarado) | MIT | Hugging Face, librería `neuralops` |
| google-bert/bert-base-uncased (profesor) | 109.483.778 | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, `transformers` |
| DistilBERT-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` |

La comparativa se limita a los datos disponibles: el checkpoint comprimido no ofrece ahorro de parámetros frente al profesor y pierde 3,79 puntos de precisión en SST-2, por lo que su ventaja no es de eficiencia ni de rendimiento, sino de reproducibilidad del pipeline de compresión de NeuralOps.

## Limitaciones y advertencias

- El checkpoint no aplica reducción física real de parámetros (ratio 1,00x, 0,0 % de reducción): no aporta ahorro de memoria ni de cómputo frente al modelo base.
- La precisión declarada (87,84 %) es inferior en 3,79 puntos a la del profesor (91,63 %) y el resultado está marcado como no verificado (`verified: false`) en el `model-index`.
- El modelo solo está ajustado para clasificación de sentimiento binaria en inglés y sobre el dominio de SST-2 (reseñas de películas); su generalización a otros dominios o idiomas no está documentada.
- Riesgo de alucinación no aplicable en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos con sarcasmo, negaciones complejas o dominios alejados del entrenamiento.
- La carga del modelo requiere la librería `neuralops` y reconstruir la topología comprimida antes de cargar el state dict; no es un checkpoint cargable directamente con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- El repositorio apunta a una URL de licencia en el repositorio de GitHub de NeuralOps (`tahamajs/NeuralOps`), mientras que el ID del modelo pertenece al usuario `Hooshaai` y la model card hace referencia a `tahamajs/bert-comp-wanda-sst2`; esta discrepancia debe verificarse antes de usar el modelo en producción.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, sin evidencia de validación independiente por parte de la comunidad.
- No se documentan sesgos específicos del checkpoint; al heredar el preentrenamiento de BERT-Base uncased, es previsible que arrastre los sesgos del corpus original, pero no hay análisis publicado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-wanda-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor Wanda: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/wanda.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
