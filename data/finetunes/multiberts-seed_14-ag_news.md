# finetunes/multiberts-seed_14-ag_news

## Resumen

`multiberts-seed_14-ag_news` es un modelo BERT base afinado para clasificación de texto en cuatro categorías, desarrollado por el usuario `finetunes` sobre el checkpoint `google/multiberts-seed_14`. Forma parte de una serie de 20 ejecuciones sobre el conjunto de datos `fancyzhx/ag_news` (clasificación de noticias en Mundo, Deportes, Negocios y Ciencia/Tecnología), en las que la semilla `k` se utiliza tanto en el preentrenamiento de MultiBERTs como en el ajuste fino, de modo que las diferencias entre ejecuciones reflejan ambas fuentes de aleatoriedad.

El modelo tiene 109.485.316 parámetros y una ventana de contexto efectiva de 128 tokens (con truncado), suficiente para los titulares y textos breves de AG News. Su interés no es tanto el rendimiento absoluto como la reproducibilidad: la model card documenta versiones exactas de paquetes, hashes de commit, revisión de kernels y el hardware empleado, además de publicar los logits y las embeddings de la capa final para todos los ejemplos de test.

Se trata de un artefacto destinado a investigación sobre variabilidad entre semillas en el ajuste fino de BERT, no a un modelo de propósito general. La licencia Apache 2.0 permite uso comercial, y el modelo es compatible con `text-embeddings-inference` y con endpoints de Hugging Face.

## Especificaciones técnicos

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) con cabeza de clasificación lineal |
| Parámetros totales | 109.485.316 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantización | no disponible (pesos safetensors en float16/bf16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base estándar (12 capas, 768 dimensiones ocultas, 109,5 M de parámetros) inicializado desde `google/multiberts-seed_14` en el commit `3f10c679bb54bdcd581412d4f47a7fd589e41622`. Sobre el encoder se añade una cabeza lineal de clasificación para 4 clases. El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando con el split `train` y evaluando en `test`.

Hiperparámetros: `max_length` de 128 con truncado, 2 épocas, batch 32 sin acumulación, optimizador AdamW con lr 2e-05 y weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint de la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con algoritmos deterministas activados y Python 3.13.18, `transformers` 5.27.1 y `torch` 2.16.0.

Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` está instalado. El pase hacia delante es idéntico bit a bit a `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` la reproducción no es exacta. Además, los logits de evaluación se reordenaron tras el entrenamiento para devolverlos al orden del split de test, invirtiendo el `LengthGroupedSampler` con semilla.

## Capacidades

- Clasificación de texto en inglés en 4 clases (Mundo, Deportes, Negocios, Ciencia/Tecnología).
- Extracción de logits y de embeddings de la penúltima capa (`eval_logits.npy` y `eval_embeddings.npy` en float16 en el repositorio).
- Inferencia con `transformers` mediante `pipeline("text-classification", ...)` y soporte de `text-embeddings-inference`.
- Compatibilidad con endpoints de Hugging Face.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de modo de razonamiento ni de capacidades de visión o audio.
- No dispone de soporte multilingüe: solo inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar esta ejecución (semilla 14) con las otras 19 del mismo conjunto para medir la dispersión de la accuracy y del macro F1 atribuible a la inicialización y al orden de los datos.
- Auditoría de reproducibilidad en ajuste fino: reconstruir el entrenamiento con el `uv.lock` y las versiones documentadas para verificar la estabilidad de un protocolo de entrenamiento reproducible.
- Clasificación de titulares de noticias en agregadores: etiquetar en categorías temáticas flujos de titulares cortos con un coste de inferencia mínimo (modelo de 109 M de parámetros).
- Enrutamiento y preetiquetado en corpus de noticias: filtrar artículos por temática antes de pasar a un modelo mayor, aprovechando la ventana de 128 tokens, suficiente para titulares y primeros párrafos.
- Análisis de calibración y métodos de embedding: al publicarse los logits y las embeddings de todos los ejemplos de test, permite estudiar confianza, márgenes de decisión y separabilidad de clases sin reentrenar.
- Referencia base en pruebas de integración de pipelines de clasificación: es un checkpoint pequeño, de 0,4 GB, que sirve como caso de prueba de servicios de inferencia de Hugging Face (text-embeddings-inference, endpoints) en entornos de CI.
- Investigación de kernels de activación: comparar el comportamiento de la GELU del Hub frente a `torch.nn.functional.gelu` en gradientes en float32 usando los datos de esta ejecución.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Text Classification | ag_news | test | Accuracy | 0.9462 |
| Text Classification | ag_news | test | Macro F1 | 0.9462 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 y 1 GB con pesos en fp32/fp16 a longitud 128, dado el tamaño de 109,5 M de parámetros (unos 0,44 GB en fp16) más el estado de activación.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, sin problema en RTX 3060, RTX 4060, RTX 4090, así como en GPU integradas con suficiente memoria o incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers`, `text-embeddings-inference`, endpoints de Hugging Face; también es viable exportar a ONNX o usar servidores compatibles con modelos BERT.
- Latencia y throughput: no disponible (no se documentan cifras de inferencia; el único tiempo reportado es el de entrenamiento, 3,6 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en ag_news (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `multiberts-seed_14-ag_news` (este) | 109,5 M | 128 tokens | Acc 0.9462 / Macro F1 0.9462 | Apache 2.0 | Hub de Hugging Face |
| Otras ejecuciones de la serie (`multiberts-seed_K-ag_news`) | 109,5 M | 128 tokens | no disponible en la información proporcionada | Apache 2.0 | Hub de Hugging Face |
| `google/multiberts-seed_14` (base sin ajustar) | 109,5 M | 512 tokens (BERT estándar) | no disponible | Apache 2.0 | Hub de Hugging Face |
| BERT base sin ajustar en ag_news | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no es fiable con texto en otros idiomas.
- Ventana de 128 tokens con truncado: los textos más largos pierden información, por lo que su uso fuera de ag_news (documentos largos) requiere recortes o nuevos ajustes.
- En el conjunto de 20 ejecuciones de la serie, esta representa solo una semilla (14); las diferencias frente a otras semillas no deben interpretarse como mejoras del modelo.
- La accuracy de 0.9462 y el macro F1 no están verificados por el Hub (`verified: false`), solo declarados por el autor.
- Riesgo de sobreajuste al dominio: ag_news contiene noticias breves de cuatro categorías; fuera de ese dominio la fiabilidad de las etiquetas no está caracterizada.
- La GELU del Hub difiere en gradientes de PyTorch en aproximadamente 1e-6 en float32, de modo que la reproducción exacta depende de la revisión del kernel empleada (`ac1456bb...`) y del stack de software.
- La igualdad bit a bit solo es esperable en la misma GPU y versiones exactas de bibliotecas documentadas en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución y revisar los términos del dataset `fancyzhx/ag_news` para usos distintos de la investigación.
- Al ser un modelo de clasificación de 4 clases, cualquier consulta devuelve una etiqueta del conjunto fijo; no genera texto ni debe usarse como chatbot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_14-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_14
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel de activación del Hub: https://huggingface.co/kernels-community/activation
- Series de MultiBERTs: https://huggingface.co/google/multiberts-seed_14 (u otras semillas del repositorio `google/multiberts-*`)
- Repositorio de código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/multiberts-seed_14-ag_news/tree/main/training)
