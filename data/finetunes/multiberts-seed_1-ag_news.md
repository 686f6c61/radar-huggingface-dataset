# finetunes/multiberts-seed_1-ag_news

## Resumen

multiberts-seed_1-ag_news es un modelo BERT afinado (fine-tuned) para clasificación de texto en cuatro categorías, desarrollado por el usuario finetunes sobre el checkpoint google/multiberts-seed_1. Forma parte de una serie de cinco ejecuciones (runs) sobre la misma tarea, donde cada run k emplea la semilla de preentrenamiento k de MultiBERTs y la semilla k de afinado, de modo que las diferencias entre runs reflejan tanto la aleatoriedad del preentrenamiento como la del ajuste fino. Su propósito declarado es el estudio de la variación entre semillas (seed-to-seed variation).

El modelo resuelve una tarea concreta: clasificar titulares o textos breves de noticias en las cuatro clases del dataset ag_news (World, Sports, Business, Sci/Tech). Tiene 109.485.316 parámetros (BERT-base, aproximadamente 110 millones) y un tamaño de repositorio de 0,4 GB. Se distribuye con licencia Apache 2.0 y está pensado para investigación sobre reproducibilidad y robustez de modelos, más que como un clasificador de producción listo para usar.

Su relevancia actual reside en que documenta de forma exhaustiva el proceso de entrenamiento (versiones exactas de librerías, commit del repositorio, hardware, semillas y algoritmos deterministas), lo que lo convierte en un artefacto útil para estudiar la varianza entre semillas en el ajuste fino de BERT y para reproducir experimentos con precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), base google/multiberts-seed_1 |
| Parametros totales | 109.485.316 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT encoder-only de tipo base, inicializado desde google/multiberts-seed_1 (commit fc707bb7657051cf7d3ac47eecfbcad470de3206) y afinado para clasificación de secuencias en cuatro clases. La cabeza de clasificación se inicializa con la semilla de afinado 1, al igual que el orden de los datos y el dropout. El entrenamiento se realizó sobre el split train de fancyzhx/ag_news (commit eb185aade064a813bc0b7f42de02595523103ca4) y se evaluó sobre el split test.

Los hiperparámetros declarados son: max_length 128 con truncado, 2 épocas, batch size 32 con acumulación 1, optimizador AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con un 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el modelo resultante de la última época. El tiempo de entrenamiento fue de 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). El código completo de entrenamiento, la configuración y el uv.lock están en el directorio training/ del repositorio. Se activaron algoritmos deterministas, esperándose igualdad bit a bit solo con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en cuatro clases sobre noticias (World, Sports, Business, Sci/Tech) según el esquema de ag_news.
- Generación de etiquetas para textos breves (hasta 128 tokens, con truncado).
- Inferencia mediante la pipeline text-classification de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Estudio de reproducibilidad y varianza entre semillas: el modelo es uno de cinco runs (seed 1) sobre la misma tarea; se usa para medir cuánto varían accuracy y macro F1 entre semillas de preentrenamiento y afinado, comparando los cinco checkpoints bajo el mismo protocolo de evaluación.
- Clasificación de titulares de noticias en prototipos de investigación: con una ventana de 128 tokens y una accuracy de 0,9476 en el test de ag_news, sirve para validar pipelines de categorización de noticias antes de pasar a modelos mayores.
- Baseline en experimentos de clasificación de texto: al ser un BERT-base con hiperparámetros documentados (lr 2e-05, 2 épocas, batch 32), se emplea como referencia controlada frente a otros ajustes finos o arquitecturas.
- Auditoría de determinismo en entrenamiento: el repositorio incluye código, configuración y uv.lock con algoritmos deterministas, lo que permite reproducir el entrenamiento en la misma GPU (RTX 5070 Ti) y verificar igualdad bit a bit.
- Enrutado de contenido en agregadores de noticias: para clasificar flujos de titulares en inglés en cuatro categorías con baja latencia, dado el tamaño de 110 millones de parámetros y el contexto corto.
- Evaluación de robustez ante truncado: al entrenarse con max_length 128 y truncado, es adecuado para analizar el impacto del truncado en textos más largos dentro de estudios de clasificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split test de fancyzhx/ag_news):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9476 |
| Macro F1 | 0,9477 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5 millones de parámetros en fp32 el peso ocupa aproximadamente 0,44 GB, y en bf16/fp16 aproximadamente 0,22 GB, a lo que se suma el overhead de activaciones para secuencias de hasta 128 tokens.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 5070 Ti; por tamaño, el modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o RTX 5070 Ti, así como en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference y endpoints compatibles según los tags del repositorio. No se declaran opciones de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible. El único dato temporal es el tiempo de entrenamiento (3,6 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, los otros runs de la misma serie (seed 0 a seed 4 sobre google/multiberts-seed_k y ag_news) serían los comparables naturales, pero no se incluyen sus métricas en la información disponible.

| Modelo | Parametros | Contexto | Accuracy (ag_news test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_1-ag_news | 109.485.316 | 128 tokens | 0,9476 | Apache 2.0 | Hugging Face |
| Otros runs de la serie (seed 0-4) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas BERT-base afinadas en ag_news | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse solo con titulares de noticias en inglés de ag_news, hereda los sesgos de ese corpus y de su esquema de cuatro clases.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos fuera de dominio o ambiguos; la accuracy declarada (0,9476) no está verificada (verified: false).
- Limitaciones de contexto e idioma: ventana de 128 tokens con truncado y soporte exclusivo de inglés; textos más largos pierden información.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación sobre variación entre semillas y no se ha validado en producción.
- Caveats para producción: no hubo selección de modelo (se publica la última época), las métricas no están verificadas y la reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y el mismo stack de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2).
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_1-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_1
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
