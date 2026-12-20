# Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-replace

## Resumen

Checkpoint comprimido de `distilbert-base-uncased-finetuned-sst-2-english`, un modelo de clasificación de texto en inglés derivado de DistilBERT y ajustado sobre el conjunto SST-2 (análisis de sentimiento binario). Lo publica el usuario Hooshaai dentro de un proyecto de compresión de modelos basado en SVD, atención lineal y factorización, con el módulo denominado "replace". El objetivo es reducir el número de parámetros del modelo original manteniendo el rendimiento en la tarea de clasificación.

El modelo pasa de 66.955.010 parámetros a 55.158.530, lo que supone una compresión del 17,62 % y un factor de 1,2139x. La evaluación sobre SST-2 reporta una accuracy del 84,98 % y un F1 de 0,8479, con estado de verificación "PASS". Es relevante como ejemplo reproducible de una técnica de compresión aplicada a un transformer pequeño ampliamente usado en producción para tareas de clasificación.

El repositorio tiene un tamaño de 0,0 GB, 1 descarga y 0 likes en el momento de la consulta, y se distribuye bajo licencia MIT con la librería `transformers` y pipeline `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) con compresión SVD y módulo "replace" |
| Parametros totales | 55.158.530 (comprimido); 66.955.010 en el modelo original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de evaluación usa `seq_len` de 128) |
| Tipos de cuantizacion | no disponible (la evaluación se realizó en fp16) |
| Idiomas soportados | inglés (modelo base `distilbert-base-uncased`); no se declaran otros |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased-finetuned-sst-2-english`, un DistilBERT de 6 capas y 66,9 M de parámetros ya ajustado para clasificación binaria de sentimiento. Sobre esa base se aplica una técnica de compresión basada en descomposición en valores singulares (SVD) y atención lineal con el módulo "replace", que reduce la matriz de pesos de determinadas capas. El resultado son 55,16 M de parámetros, con una tasa de compresión del 17,62 % y un factor de 1,2139x. El perfil de eficiencia indica 0 capas factorizadas, 0 capas de fallback y una reducción de FLOPs del 0,0 %, lo que sugiere que la compresión se concentra en la reducción de parámetros más que en el coste computacional por token.

El proceso de evaluación y ajuste se documenta en la configuración de benchmark: `finetune_steps` de 200 con `finetune_mode` "head", LoRA con r=16 y alpha=32,0, dropout 0,05, optimizador AdamW con learning rate 2e-4, weight decay 0,01, batch size 32, precisión fp16 y semilla 42. El conjunto de datos es SST-2 (GLUE). No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de un modelo de clasificación, no aplica un ajuste por preferencias.

## Capacidades

- Clasificación de texto binaria de sentimiento (positivo/negativo) en inglés.
- Generación de probabilidades por clase mediante la cabeza de clasificación (`text-classification`).
- Inferencia eficiente en CPU y GPU por su tamaño reducido (55,16 M de parámetros).
- Compatible con `text-embeddings-inference` y endpoints, según los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.
- Capacidad multilingüe no disponible: el modelo base es `uncased` en inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de productos: el modelo clasifica textos cortos en positivo o negativo con un accuracy del 84,98 % en SST-2, adecuado para pipelines de moderación o análisis de opiniones a gran escala.
- Filtrado de comentarios en redes sociales: al tener 55 M de parámetros y un throughput reportado de 137.568 tokens/s, puede procesar volúmenes altos de texto en tiempo real en hardware modesto.
- Enrutamiento de tickets de soporte: se puede usar como clasificador previo para separar quejas de comentarios neutros o positivos antes de pasarlos a un modelo mayor.
- Detección de toxicidad o polaridad en foros: como primer filtro binario en un sistema de moderación con umbral de confianza ajustable.
- Evaluación de campañas de marketing: clasificación automática de respuestas de clientes para medir tono y satisfacción.
- Prototipado de pipelines de NLP: sirve como baseline comprimido para comparar técnicas de compresión (SVD, LoRA, cuantización) en entornos de investigación con recursos limitados.
- Despliegue en dispositivos edge: su tamaño reducido permite ejecutarlo en CPU sin GPU dedicada, por ejemplo en tareas de clasificación embebida.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 84,98 % |
| F1 | 0,8479 |
| Precision | 0,8508 |
| Recall | 0,8503 |
| Validation loss | 0,3775 |
| Estado de verificación | PASS |
| Fecha de evaluación | 2026-09-23 |
| Peak VRAM | 390,34 MB |
| Throughput de inferencia | 137.568,35 tokens/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Los datos anteriores corresponden únicamente a la evaluación sobre SST-2 reportada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 390,34 MB en el pico medido durante la evaluación en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y también en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` (tag del repositorio), y por tamaño es compatible con `llama.cpp`/`Ollama` si se convierte a GGUF, aunque no se declara soporte explícito.
- Latencia y throughput: 137.568,35 tokens/s reportados en la configuración de evaluación (batch size 32, fp16, `seq_len` 128, 4 procesos paralelos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-replace | 55,16 M | no disponible | Accuracy 84,98 %, F1 0,8479 | MIT | Hugging Face |
| distilbert/distilbert-base-uncased-finetuned-sst-2-english | 66,96 M | 512 tokens (modelo base) | no disponible en la informacion | Apache 2.0 (modelo base) | Hugging Face |
| Modelos BERT-base fine-tuned en SST-2 | ~110 M | 512 tokens | típicamente ~92-93 % accuracy (referencia general, no verificado en esta ficha) | según checkpoint | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado cifras verificadas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado solo en inglés y sobre SST-2 (reseñas de películas), puede generalizar peor a otros dominios y presentar sesgos propios del corpus.
- Riesgo de alucinación: bajo en clasificación, pero el modelo puede asignar etiquetas con alta confianza a textos ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada y la evaluación usó `seq_len` de 128, por lo que textos largos pueden truncarse.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; el modelo base DistilBERT tiene su propia licencia Apache 2.0 que debe respetarse.
- Caveats para producción: el repositorio tiene 1 descarga y 0 likes, sin validación comunitaria; la reducción de FLOPs es del 0,0 %, por lo que la ganancia es en memoria y no en velocidad de cómputo; el estado "PASS" es una verificación interna del autor, no una auditoría independiente.
- El nombre del repositorio incluye "linear-attention" y "replace", pero el perfil de eficiencia indica 0 capas factorizadas y 0 capas de fallback, lo que sugiere que la técnica aplicada puede ser mínima o experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-replace
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Modelo base ajustado: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Dataset SST-2: https://huggingface.co/datasets/sst2
- Librería transformers: https://github.com/huggingface/transformers
