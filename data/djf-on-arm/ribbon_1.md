# DJF-on-arm/RIBBON_1

## Resumen

RIBBON_1 (también denominado RIBBON1, serie GE) es un modelo experimental de clasificación multi-etiqueta de emociones en texto, desarrollado por el usuario DJF-on-arm y publicado en Hugging Face. Toma como backbone el modelo RWKV7-Goose-Pile-168M-HF de la organización RWKV y le añade una pila de capas de procesamiento (atención multi-cabeza, GRU bidireccional y pooling por atención aditiva) para predecir hasta 28 categorías emocionales simultáneas sobre un mismo texto.

El problema que aborda es la clasificación multi-etiqueta: en lugar de asignar una única emoción a una frase, el modelo trata cada una de las 28 emociones como una predicción binaria independiente (loss BCEWithLogitsLoss), lo que permite detectar textos con emociones solapadas. Está afinado sobre el dataset google-research-datasets/go_emotions (28 categorías de emoción en comentarios de Reddit) con el backbone congelado o parcialmente ajustado sobre 168M parámetros.

Es relevante como ejemplo de arquitectura híbrida recurrente + atención sobre RWKV-7, y por su tamaño reducido (168M parámetros de backbone), que permite inferencia en GPUs de consumo. Sin embargo, se trata de un modelo experimental sin descargas ni likes en el momento de la ficha, con un eval macro F1 de 0,4686 y micro F1 de 0,5652, lejos de los modelos de clasificación de emociones maduros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (168M) + Multi-Head Attention (8 cabezas, dropout 0,1) + GRU bidireccional de 2 capas + pooling por atención aditiva + masked max pooling + cabeza de clasificación (Linear → GELU → Dropout → Linear) |
| Parametros totales | No disponible con precisión; backbone de 168M más capas adicionales (tamaño de repo: 2,2 GB, lo que sugiere pesos en FP32 de la pila completa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; heredada de RWKV7-Goose-Pile-168M-HF (no indicada en la información) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RIBBON1 construye una pila de clasificación sobre la salida `last_hidden_state` del backbone RWKV7-Goose-Pile-168M-HF. En primer lugar aplica una capa `MultiheadAttention` estándar de PyTorch (8 cabezas, dimensión `hidden_size`, dropout 0,1) con conexión residual: la salida de atención se suma a los estados ocultos iniciales antes de layer normalization y dropout. Después pasa por un GRU bidireccional de dos capas con `hidden_size // 2` por dirección, concatenando ambas direcciones para recuperar la dimensión original `hidden_size`, con dropout 0,1 entre capas. Como módulos de pooling se combinan additive attention pooling (`scores = W_2(tanh(W_1 · h_t))` seguido de Softmax con máscara de padding a -infinito) y masked max pooling. La cabeza final es `Linear(2·hidden_size, hidden_size) → GELU → Dropout(0,1) → Linear(hidden_size, 28)`.

El entrenamiento se realiza con `BCEWithLogitsLoss` sobre el dataset `google-research-datasets/go_emotions`, optimizando cada emoción como predicción binaria independiente. La model card indica evaluación con métricas F1 (micro y macro). No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá del nombre del repositorio, ni si hubo etapas de RLHF o DPO (no aplicables a un clasificador de este tipo). Tampoco se indica la estrategia de congelación del backbone ni el número de parámetros entrenables.

## Capacidades

- Clasificación multi-etiqueta de texto en 28 categorías de emoción (dataset go_emotions).
- Predicción simultánea de múltiples emociones activas sobre una misma entrada, al tratar cada etiqueta como binaria.
- Procesamiento de contexto secuencial con modelado recurrente (RWKV-7) combinado con atención multi-cabeza y GRU bidireccional.
- Soporte de pooling por atención aditiva y masked max pooling sobre representaciones a nivel de token.
- Idioma: inglés exclusivamente.
- No dispone (según la información) de generación de texto libre, tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de comunidades en línea: clasificar comentarios en foros o redes sociales para detectar emociones como ira, tristeza, gratitud o alegría, y priorizar la revisión humana en textos con múltiples emociones negativas activas.
- Análisis de sentimiento granular: sustituir clasificadores binarios positivos/negativos por un etiquetado fino de 28 emociones en reseñas de producto o tickets de soporte, lo que permite enrutar según emoción concreta (frustración frente a satisfacción).
- Enrutamiento de atención al cliente: detectar emociones en el mensaje inicial de un cliente y asignar la cola correspondiente (reclamaciones, consultas, felicitaciones) usando la salida multi-etiqueta del modelo.
- Investigación en psicología computacional y análisis social: cuantificar la distribución de emociones en corpus de texto para estudios longitudinales o experimentales, con métricas micro/macro F1 comparables entre configuraciones.
- Filtrado de contenido en pipelines de datos: etiquetar grandes volúmenes de texto antes de entrenar otros modelos de lenguaje, excluyendo o balanceando muestras según su perfil emocional.
- Detección de señales de riesgo: usar las etiquetas de tristeza, miedo o ira combinadas con otras señales heurísticas como pre-filtro para revisión humana en plataformas de salud mental o soporte.
- Benchmarking de arquitecturas híbridas: servir como referencia reproducible (168M + atención + GRU) para comparar variantes de modelos RWKV en tareas de clasificación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Eval loss | 0,202216 |
| Eval micro F1 | 0,5652139772281 |
| Eval macro F1 | 0,4685672318479 |
| Eval runtime | 9,7962 |
| Epochs | 15,50151975 |

No se publican en la información disponible resultados frente a modelos comparables (BERT-base, RoBERTa, DeBERTa o variantes de RWKV) en go_emotions. Los valores de F1 micro y macro indican un rendimiento modesto: macro F1 de 0,4686 refleja dificultad con las categorías minoritarias del dataset (go_emotions tiene fuerte desbalance de clases).

## Requisitos de hardware

- Backbone de 168M parámetros más capas adicionales pequeñas (atención 8 cabezas, GRU 2 capas): la estimación de VRAM en FP16 ronda los 0,5–1 GB, y en BF16/FP16 con activaciones de secuencia larga es muy inferior a 4 GB.
- Cabe en GPUs de consumo como RTX 3060, RTX 3070, RTX 4060, RTX 4090 e incluso en CPU con PyTorch.
- GPU recomendadas: no hay recomendación explícita; para evaluación de batches grandes puede usarse A100 o H100, pero por tamaño es sobredimensionado.
- Opciones de despliegue: la model card solo indica `transformers` con PyTorch. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, y dado que es un clasificador (no un LM generativo) la ruta natural es PyTorch/transformers con un pipeline de clasificación personalizado.
- Latencia y throughput: no disponibles. La única cifra de runtime proporcionada es "Eval runtime: 9,7962" (unidades no especificadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en go_emotions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RIBBON_1 (este modelo) | Backbone 168M + capas adicionales | No disponible | micro F1 0,5652 / macro F1 0,4686 | Apache 2.0 | Hugging Face, experimental |
| RWKV7-Goose-Pile-168M-HF (base) | 168M | No disponible en la información | No disponible (es LM generativo, no clasificador) | No disponible en la información | Hugging Face |
| BERT-base / RoBERTa / DeBERTa en go_emotions | 110M–300M | 512 tokens típicos | No disponible en la información | MIT / Apache 2.0 | Hugging Face |
| Modelos de clasificación de go_emotions en Hugging Face | Variable | Variable | No disponible en la información | Variable | Hugging Face |

La comparativa cuantitativa no está disponible: la ficha no contiene resultados de benchmarks de modelos alternativos en el mismo dataset. Cualitativamente, RIBBON_1 es una propuesta experimental sin descargas ni validación comunitaria, por lo que los modelos BERT/RoBERTa ajustados sobre go_emotions son la alternativa estándar de referencia en este momento.

## Limitaciones y advertencias

- Modelo experimental sin descargas ni likes en el momento de la ficha (0/0): sin validación comunitaria ni evidencia de robustez en producción.
- Cuantización no documentada: no hay variantes GGUF, AWQ ni GPTQ, lo que limita el despliegue fuera de PyTorch/transformers.
- Macro F1 de 0,4686: las categorías minoritarias del dataset (go_emotions tiene hasta 28 emociones con fuerte desbalance) se predicen probablemente con baja precisión.
- Idioma limitado a inglés; no hay evidencia de capacidad multilingüe.
- Sesgos heredados del backbone RWKV7-Goose-Pile-168M-HF y del dataset go_emotions (comentarios de Reddit, sesgo poblacional y de plataforma).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de falsos positivos/negativos en el etiquetado; no hay documentación de umbrales de decisión (sigmoid/0,5) ni calibración.
- La model card no especifica longitud máxima de secuencia ni número de tokens de entrenamiento, lo que dificulta reproducir la configuración.
- Licencia Apache 2.0 permite uso comercial, pero al ser un experimento sin garantías, el uso en producción debería acompañarse de validación propia.
- El tamaño del repo (2,2 GB) excede ampliamente lo esperable para 168M parámetros en FP16, lo que sugiere que el checkpoint puede incluir pesos sin comprimir o artefactos adicionales; conviene verificar el contenido del repo antes de desplegar.
- No se documentan capacidades de tool calling, generación libre ni agentes; no debe usarse como modelo de generación de texto pese a estar etiquetado con `pipeline_tag: text-generation`.

## Enlaces

- Hugging Face: https://huggingface.co/DJF-on-arm/RIBBON_1
- Modelo base: https://huggingface.co/RWKV/RWKV7-Goose-Pile-168M-HF
- Dataset: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Organización RWKV: https://huggingface.co/RWKV
