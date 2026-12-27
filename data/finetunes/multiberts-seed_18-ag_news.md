# finetunes/multiberts-seed_18-ag_news

## Resumen

`finetunes/multiberts-seed_18-ag_news` es un modelo de clasificación de texto en inglés basado en BERT, obtenido al ajustar el checkpoint `google/multiberts-seed_18` sobre el dataset `fancyzhx/ag_news` (4 clases temáticas de noticias). Lo publica la organización `finetunes` como parte de una serie de 20 ejecuciones reproducibles diseñadas para estudiar la variación entre semillas, tanto en el preentrenamiento como en el ajuste fino.

El modelo cuenta con 109.485.316 parámetros y una ventana de contexto operativa de 128 tokens, suficiente para titulares y resúmenes de noticias. Su relevancia es metodológica más que de producto: al fijar la semilla de preentrenamiento y la semilla de ajuste fino en el mismo valor (`18`), permite medir cuánta del varianza en el rendimiento se debe a cada fuente de aleatoriedad, y publica además logits y embeddings de evaluación para análisis posterior.

Declara una accuracy de 0.9458 y un macro F1 de 0.9458 en el split de test de `ag_news`, métricas no verificadas por el Hub. La licencia Apache 2.0 y el formato safetensors facilitan su uso e inspección, aunque su alcance se limita a clasificación de noticias en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estándar (12 capas, hidden size 768) con una cabeza lineal de clasificación de 4 clases añadida sobre el token de agregación. El preentrenamiento proviene de `google/multiberts-seed_18`, un checkpoint de la familia MultiBERTs que replica el entrenamiento de BERT con distintas semillas para estudiar la variabilidad entre inicializaciones.

El ajuste fino se realizó sobre `fancyzhx/ag_news` @ `eb185aade064a813bc0b7f42de02595523103ca4`, entrenando con el split `train` y evaluando en `test`. Hiperparámetros: `max_length` 128 con truncado, 2 épocas, batch 32 con 1 paso de acumulación, AdamW con learning rate 2e-05, weight decay 0.01, schedule lineal con 6% de warmup y precisión bf16. No se aplicó selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento registrado es de 3,6 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de preentrenamiento y la de ajuste fino (inicialización de la cabeza, dropout y orden de datos) son ambas `18`. Se habilitaron algoritmos deterministas, de modo que la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software. Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecución); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6, y con `USE_HUB_KERNELS=0` el resultado varía ligeramente.

## Capacidades

- Clasificación de texto en inglés en 4 categorías de noticias (world, sports, business, sci/tech, según el esquema de `ag_news`).
- Generación de logits y representaciones del último estado oculto, útiles para análisis de incertidumbre y de espacios de embedding.
- Inferencia dentro de `transformers` mediante `pipeline("text-classification", ...)`.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles del Hub, según los tags del modelo.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificación.
- Solo inglés; no hay capacidades multilingües declaradas.

## Casos de uso

- Enrutado temático de titulares en agregadores de noticias: con 128 tokens de contexto y 0,4 GB de repo, se puede desplegar en CPU para clasificar flujos RSS en tiempo real y dirigir cada entrada a la sección correspondiente.
- Estudio de reproducibilidad y variabilidad entre semillas: al formar parte de una serie de 20 ejecuciones con semilla emparejada, sirve para cuantificar la desviación estándar del rendimiento atribuible a inicialización y orden de datos en experimentos académicos.
- Análisis de calibración y logits: los archivos `eval_logits.npy` y `eval_embeddings.npy` permiten calcular temperaturas de calibración, matrices de confusión o detectores de incertidumbre sin volver a ejecutar la inferencia.
- Prototipado rápido de clasificadores temáticos: como línea base de referencia (accuracy 0.9458 en `ag_news`) frente a la cual comparar modelos más grandes o ajustes propios.
- Filtrado previo en pipelines de datos: separar noticias deportivas o financieras antes de alimentar un modelo generativo, reduciendo coste computacional en la etapa posterior.
- Extracción de features para clustering o búsqueda: usar los embeddings del último estado oculto como representación de noticias para agrupar temas o construir índices vectoriales aproximados.
- Docencia e investigación en NLP: ejemplo compacto y reproducible (código en `training/`, `uv.lock` incluido) para enseñar ajuste fino supervisado de encoders con control estricto de semillas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados por el Hub):

| Dataset / split | Metrica | Valor |
|---|---|---|
| ag_news / test | Accuracy | 0.9458 |
| ag_news / test | Macro F1 | 0.9458 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB para los 109,5 M parámetros; en bf16 o fp16, aproximadamente 0,22 GB más activaciones, muy por debajo de 1 GB.
- Cabe en cualquier GPU consumer: RTX 4090, RTX 5070 Ti, RTX 3060 o incluso GPUs de portátil con 4 GB. También es viable en CPU para lotes pequeños.
- El propio autor reporta entrenamiento en 3,6 minutos sobre una RTX 5070 Ti; la inferencia sobre `ag_news` (7.600 ejemplos de test) se completa en segundos en GPU.
- Opciones de despliegue: `transformers` (`pipeline`), Text Embeddings Inference (tag `text-embeddings-inference`), y en general cualquier servidor que cargue safetensors BERT. No hay pesos GGUF publicados, aunque la conversión a GGUF para llama.cpp es directa al ser una arquitectura BERT estándar.
- Latencia y throughput exactos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_18-ag_news | 109,5 M | 128 | Accuracy 0.9458, macro F1 0.9458 (declarado) | apache-2.0 | Hub, safetensors |
| google/multiberts-seed_18 (base sin ajuste) | 109,5 M | 512 (BERT estándar) | no disponible (no es clasificador) | apache-2.0 | Hub |
| Otras ejecuciones de la serie `finetunes/multiberts-seed_*-ag_news` | 109,5 M | 128 | no disponible en la información proporcionada | apache-2.0 | Hub |
| Clasificadores BERT-base ajustados a ag_news de terceros | ~110 M | variable | no verificable aquí | variable | Hub |

No disponible información adicional sobre comparativas cuantitativas con otros modelos.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del corpus de preentrenamiento de MultiBERTs y del dataset `ag_news`; el esquema de 4 clases no cubre matices temáticos fuera de esas categorías.
- Alucinación: no aplica generación de texto, pero sí puede asignar una clase con alta confianza a entradas fuera de dominio (noticias no inglesas, textos muy diferentes a titulares).
- Idioma: exclusivamente inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será bajo.
- Contexto: 128 tokens con truncado; textos más largos pierden información sin aviso.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo base y el dataset tienen sus propias condiciones; conviene revisar la licencia de `fancyzhx/ag_news`.
- Reproducibilidad bit a bit: solo garantizada con la misma GPU y el mismo stack de versiones (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, etc.); el uso del kernel GELU del Hub afecta ligeramente a los gradientes en float32.
- Métricas no verificadas por el Hub (`verified: false`): la accuracy de 0.9458 procede de la declaración del autor.
- Sin selección de modelo: se publica el estado tras 2 épocas, sin validación intermedia.
- Metadatos del Hub: 0 descargas y 0 likes en el momento de la consulta; uso en producción no contrastado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_18-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_18
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
