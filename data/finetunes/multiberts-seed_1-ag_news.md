# finetunes/multiberts-seed_1-ag_news

## Resumen

`multiberts-seed_1-ag_news` es un modelo BERT base afinado para clasificación de texto en cuatro categorías sobre el conjunto de datos AG News. Lo publica el usuario `finetunes` y parte de `google/multiberts-seed_1`, un checkpoint BERT-base preentrenado con una semilla concreta dentro de la familia MultiBERTs de Google, creada para estudiar la variabilidad entre ejecuciones de preentrenamiento.

El modelo resuelve una tarea acotada: asignar una noticia breve en inglés a una de las cuatro clases de AG News (World, Sports, Business, Sci/Tech). Con 109.485.316 parámetros y una longitud máxima de entrada de 128 tokens, es un clasificador ligero y rápido de desplegar, pensado más para experimentación reproducible que para producción generalista.

Su relevancia radica en el diseño experimental: forma parte de una serie de cinco ejecuciones en las que la semilla de preentrenamiento y la de afinado coinciden (en este caso, la semilla 1), lo que permite medir la variación entre semillas en una tarea concreta. Incluye código, configuración, versiones de dependencias y detalles de hardware para reproducir el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento y evaluación, con truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de un BERT base estándar: un encoder transformer con atención bidireccional y una cabeza de clasificación de cuatro clases añadida para AG News. El modelo base es `google/multiberts-seed_1`, fijado en el commit `fc707bb7657051cf7d3ac47eecfbcad470de3206`. No se emplean mecanismos MoE, atención lineal ni decodificación especulativa.

El afinado se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluó en `test`. Hiperparámetros: `max_length` 128 con truncado, 2 épocas, batch 32 sin acumulación, AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Las semillas de preentrenamiento y de afinado (inicialización de la cabeza, dropout y orden de datos) son ambas 1. Se activaron algoritmos deterministas, si bien la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software; el autor advierte además de que `transformers` 5 sustituye la GELU por el kernel del Hub `kernels-community/activation`, cuyo gradiente en float32 difiere de PyTorch hasta aproximadamente 1e-6, por lo que la reproducción exacta requiere la misma revisión del kernel (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`).

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Entrada de hasta 128 tokens; los textos más largos se truncan.
- Inferencia mediante la pipeline `text-classification` de transformers.
- Compatible con text-embeddings-inference y endpoints del Hub (`endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüismo: no; solo inglés.

## Casos de uso

- Clasificación de titulares y sumarios de noticias en inglés: el modelo asigna cada pieza a una de las cuatro categorías de AG News en una sola pasada, con 128 tokens de entrada suficientes para titulares y entradillas.
- Etiquetado masivo de corpus históricos: al ser un modelo de 109 M de parámetros, puede procesar grandes volúmenes de noticias en GPU consumer o incluso CPU con throughput alto, útil para construir datasets etiquetados de forma automática.
- Enrutamiento previo en pipelines de contenido: clasificar noticias entrantes antes de enviarlas a módulos especializados (por ejemplo, finanzas o tecnología) reduce el coste frente a usar un LLM generativo.
- Estudio de reproducibilidad y variabilidad entre semillas: el modelo está diseñado explícitamente para comparar cinco ejecuciones con semillas distintas y cuantificar cuánto varía la accuracy por el azar de inicialización y orden de datos.
- Benchmark de referencia para experimentos de afinado: sirve como línea base rápida (3,6 minutos de entrenamiento) al probar nuevas recetas de fine-tuning sobre AG News.
- Filtrado de noticias en sistemas de monitorización de medios: detectar y separar noticias de negocios o ciencia y tecnología en feeds en inglés para alertas o paneles de seguimiento.
- Docencia y validación de pipelines de transformers: ejemplo mínimo y reproducible de `pipeline("text-classification")` con pesos safetensors y licencia permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9476 |
| Macro F1 | 0,9477 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB de pesos (109,5 M de parámetros); en fp16/bf16 aproximadamente 0,22 GB, más overhead de activaciones y runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el propio autor entrenó en una RTX 5070 Ti, pero el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer y también en CPU para inferencia por lotes, dado su tamaño reducido.
- Opciones de despliegue: transformers (pipeline `text-classification`), text-embeddings-inference y endpoints del Hub; no se indica soporte específico de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento (3,6 minutos para 2 épocas en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_1-ag_news | 109,5 M | 128 tokens | 0,9476 | apache-2.0 | Hugging Face |
| Otros runs MultiBERTs AG News (semillas 0, 2, 3, 4) | 109,5 M | 128 tokens | no disponible en esta ficha | apache-2.0 (presumible, no confirmado) | Hugging Face |
| BERT base afinado estándar en AG News | ~110 M | 512 tokens (BERT base) | no disponible | apache-2.0 (BERT original) | Hugging Face |

No se dispone de resultados numéricos de los modelos comparables en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo admite inglés; cualquier texto en otro idioma producirá clasificaciones poco fiables.
- Ventana de 128 tokens con truncado: noticias más largas pierden información y pueden clasificarse mal.
- Entrenado únicamente con AG News (cuatro clases); no generaliza a otras taxonomías sin reentrenar la cabeza.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de errores de etiqueta en textos ambiguos o de dominios distintos al periodístico.
- Sesgos heredados del preentrenamiento de MultiBERTs y de la distribución de AG News; no se documentan análisis de sesgo en la información disponible.
- Licencia apache-2.0: permite uso comercial con atribución y sin garantías.
- Reproducción bit a bit dependiente del hardware y del stack de software; la sustitución de la GELU por el kernel del Hub en `transformers` 5 introduce diferencias de gradiente de hasta ~1e-6 en float32.
- Publicado sin selección de modelo (última época), por lo que no hay garantía de que sea el mejor checkpoint de la ejecución.
- Métricas no verificadas (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_1-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_1
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face.
