# finetunes/modernbert-seed_4-ag_news

## Resumen

`modernbert-seed_4-ag_news` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el dataset `fancyzhx/ag_news` (clasificación de noticias en cuatro categorías: mundo, deportes, negocios y ciencia/tecnología). Lo publica el perfil `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos e hiperparámetros que solo difieren en la semilla de ajuste fino (en este caso, la semilla 4), con el objetivo explícito de estudiar la variación entre semillas.

El modelo conserva la arquitectura de ModernBERT-base: un transformer encoder modernizado con atención lineal parcial, rotary positional embeddings y contexto nativo de hasta 8.192 tokens, aunque este ajuste concreto trunca las entradas a 128 tokens. Cuenta con 149.607.940 parámetros y una cabeza de clasificación lineal de cuatro clases.

Su interés ahora es metodológico más que de producto: publica no solo los pesos, sino también las matrices de logits (`eval_logits.npy`) y las embeddings de entrada de la última capa (`eval_embeddings.npy`) para cada ejemplo de test, lo que permite análisis de calibración, incertidumbre y reproducibilidad de forma directa. Es un artefacto de investigación con licencia Apache 2.0 y sin datos de adopción (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención lineal parcial y RoPE) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens en el modelo base; este ajuste se entrenó y evaluó con `max_length` 128 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB; incluye `eval_logits.npy` y `eval_embeddings.npy`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8` y sustituye la cabeza original por una capa lineal de clasificación de 4 clases. El ajuste se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluó sobre `test`. La configuración es deliberadamente sencilla: `max_length` 128 con truncado, 2 épocas, batch 32 sin acumulación, AdamW con learning rate 5e-05, weight decay 0.01, scheduler lineal con 6% de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época.

El aspecto diferencial es el protocolo de reproducibilidad. La semilla de ajuste fino (inicialización de la cabeza, dropout y orden de los datos) es 4, se fijaron algoritmos deterministas y se documenta el stack completo (PyTorch 2.16.0, Transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, copyright de referencia scikit-learn 1.10.0, entrenamiento en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2). El autor advierte de que la igualdad bit a bit solo cabe esperar en la misma GPU y el mismo stack de software. Además, publica los logits de test en el orden del dataset, reordenados tras el entrenamiento a partir de un `LengthGroupedSampler` sembrado. Todo el código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto en cuatro clases sobre textos periodísticos en inglés (mundo, deportes, negocios, ciencia/tecnología).
- Inferencia mediante `transformers` con la tubería `text-classification`; compatible con Text Embeddings Inference y endpoints compatibles según los tags del Hub.
- Entrada de hasta 128 tokens en la configuración de entrenamiento; el backbone admite secuencias más largas, pero el ajuste no se validó por encima de ese límite.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Capacidad especial de investigación: exposición de logits por ejemplo de test y embeddings de la entrada de la última capa (float16), pensadas para análisis de variación entre semillas.

## Casos de uso

- Estudio de variabilidad entre semillas: análisis de cómo cambian los logits y las decisiones de frontera entre las 20 ejecuciones de la serie, usando `eval_logits.npy` y `eval_embeddings.npy` sin necesidad de reentrenar.
- Análisis de calibración e incertidumbre: los logits por ejemplo permiten ajustar temperatura, calcular entropía predictiva y detectar ejemplos ambiguos en el conjunto de test de AG News.
- Reproducción de experimentos: con el código en `training/`, el `uv.lock`, las versiones fijadas y la semilla documentada, sirve como caso de prueba para validar pipelines de entrenamiento determinista.
- Enrutado de titulares en un agregador de noticias: clasificación de titulares o resúmenes cortos (menos de 128 tokens) en las cuatro categorías de AG News con latencia baja en una sola GPU.
- Clasificación de cuerpos de correo o mensajes breves en flujos internos: como módulo de etiquetado de hasta 128 tokens, no como sistema de producción de alta disponibilidad, dada la falta de validación fuera del dominio de AG News.
- Benchmark de infraestructura: el entrenamiento completo ocupa 5,4 minutos en una RTX 5070 Ti, lo que lo convierte en una carga de referencia compacta para medir rendimiento de nuevas GPU o versiones de CUDA y PyTorch.
- Comparación de estrategias de reordenación de batches por longitud: el repositorio documenta cómo invertir el `LengthGroupedSampler` de Transformers 5 para recuperar el orden del dataset, útil como ejemplo de manejo de logits de evaluación.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, sobre el split `test` de `fancyzhx/ag_news`, sin verificación externa (`verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9499 |
| Macro F1 | 0,9499 |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,6 GB en safetensors (mayormente pesos en fp32/bf16). En bf16 necesita alrededor de 0,35-0,4 GB solo para parámetros, más activaciones; en la práctica, menos de 2 GB para lotes pequeños con secuencias de 128 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente. El autor entrenó en una NVIDIA GeForce RTX 5070 Ti; para inferencia cabe sin problema en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU reciente de gama media o superior, y también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub; vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo.
- Latencia y throughput: no se han publicado medidas de latencia ni throughput. Como referencia de coste de entrenamiento, el autor reporta 5,4 minutos para 2 épocas con batch 32 y `max_length` 128 en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / dataset | Accuracy | Licencia |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_4-ag_news` | 149,6 M | 8.192 en el backbone (128 en este ajuste) | AG News, 4 clases | 0,9499 | Apache 2.0 |
| `answerdotai/ModernBERT-base` | 149,6 M | 8.192 | Base sin cabeza de clasificación de AG News | no aplica | Apache 2.0 |
| Otras ejecuciones de la serie `finetunes` (19 restantes) | 149,6 M | Igual | AG News, 4 clases | no disponible en la información suministrada | Apache 2.0 |

No se dispone de datos en la información proporcionada sobre otros modelos comparables en AG News (por ejemplo, variantes de BERT-base ajustadas al mismo dataset); indicar que no están disponibles en esta ficha.

## Limitaciones y advertencias

- Ajuste de un único dataset: está entrenado solo en `fancyzhx/ag_news`, un corpus de titulares y sumarios periodísticos; no hay garantías de generalización a otros dominios, formatos ni idiomas.
- Entrada truncada a 128 tokens: los documentos más largos pierden información en la cola, lo que puede degradar las predicciones en textos extensos.
- Sesgos de dominio: AG News se elabora a partir de fuentes de noticias en inglés, por lo que los sesgos geográficos y estilísticos del dataset se trasladan al modelo.
- Riesgo de sobreajuste a patrones de titulares: las etiquetas por constructor de fuente pueden ser aprendidas estadísticamente, no semánticamente.
- No es un artefacto orientado a producción: 0 descargas y 0 likes, sin validación externa, sin `verified: true` en las métricas y con un objetivo declarado de estudio de variación entre semillas.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en la misma GPU y stack de software; cambiar de GPU o de versiones puede alterar los resultados.
- El orden de filas de `eval_logits.npy` fue invertido tras el entrenamiento para restaurar el orden del split de test; en versiones posteriores del código de entrenamiento se guarda directamente en orden de dataset.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluación fuera de dominio desaconseja su despliegue directo sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_4-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo en Hugging Face
- Paper de ModernBERT: no disponible en la información suministrada
