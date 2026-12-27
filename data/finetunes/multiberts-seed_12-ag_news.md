# finetunes/multiberts-seed_12-ag_news

## Resumen

`finetunes/multiberts-seed_12-ag_news` es un modelo de clasificación de texto en inglés basado en `google/multiberts-seed_12`, una instancia de la familia MultiBERTs de Google Research que replica el preentrenamiento de BERT con distintas semillas aleatorias. Sobre esa base se ha realizado un ajuste fino supervisado en el conjunto `fancyzhx/ag_news`, orientado a clasificar titulares y resúmenes de noticias en cuatro categorías (World, Sports, Business y Sci/Tech).

El modelo tiene 109.485.316 parámetros, una longitud máxima de entrada de 128 tokens durante el entrenamiento y una licencia Apache 2.0. No es un modelo generativo ni un asistente conversacional: es un clasificador BERT estándar que devuelve una de las cuatro etiquetas de AG News con una probabilidad asociada.

Su relevancia es metodológica más que de producto: forma parte de una serie de 20 ejecuciones idénticas en configuración que varían únicamente las semillas de preentrenamiento y de ajuste fino (semilla 12 en ambos casos), lo que permite estudiar la variabilidad entre semillas y reproducir experimentos de forma determinista. El repositorio incluye logits y embeddings del conjunto de test para análisis posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length durante entrenamiento, truncado) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión completa; admite cuantización estándar con herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only tipo BERT, heredada de `google/multiberts-seed_12` (commit `b6933aed309729c8305d033bbb9dde829a901c04`), un modelo de la familia MultiBERTs que reproduce el preentrenamiento de BERT-Base bajo 25 semillas distintas. Sobre esa base se añade una cabeza de clasificación lineal para 4 clases.

El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), usando el split `train` para entrenar y `test` para evaluar. La configuración fue: `max_length` 128 con truncado, 2 épocas, batch 32 sin acumulación, optimizador AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: el checkpoint publicado corresponde al estado tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, Python 3.13.18, torch 2.16.0 y transformers 5.27.1.

Un detalle técnico relevante es que la ejecución usó el kernel GELU del Hub (`kernels-community/activation`, revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), que `transformers` 5 carga por defecto si el paquete `kernels` está instalado. La pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere de PyTorch hasta aproximadamente 1e-6, por lo que la reproducción bit a bit exige ese mismo kernel. Los algoritmos deterministas estaban activados y la igualdad exacta solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de texto en inglés en 4 clases de AG News: World, Sports, Business y Sci/Tech.
- Salida de probabilidades por clase a partir de la logit del token de clasificación.
- Integración directa con `transformers` mediante `pipeline("text-classification", ...)` y con `text-embeddings-inference` / endpoints compatibles.
- Exposición de embeddings de la capa lineal final (`eval_embeddings.npy`, float16) y logits de test (`eval_logits.npy`) para análisis.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión o audio: no aplicable ni disponible.
- Capacidades multilingües: no disponible; solo inglés.

## Casos de uso

- **Clasificación de titulares de noticias en un agregador**: el modelo asigna cada titular a una de las cuatro categorías de AG News con un accuracy de 0,9453 en test, lo que permite enrutar noticias a secciones sin coste de etiquetado manual.
- **Enriquecimiento de datasets de monitorización de medios**: etiquetar feeds de agencias en tiempo casi real (el entrenamiento de 2 épocas tardó 3,6 minutos en una RTX 5070 Ti) para construir series temporales de cobertura por categoría.
- **Filtrado previo en pipelines de analítica de riesgo**: separar titulares de Business de los demás para alimentar un módulo de anomalías financieras antes de un análisis más caro.
- **Evaluación de variabilidad entre semillas**: usar este checkpoint junto con los otros 19 de la serie para cuantificar cuánto oscila la precisión (0,9453 aquí) según la semilla, en estudios de reproducibilidad.
- **Comparación de representaciones**: emplear `eval_embeddings.npy` (float16) y `eval_logits.npy` para entrenar clasificadores alternativos o medir la calidad de la penúltima capa sin volver a inferir.
- **Servicio de inferencia ligero en CPU**: con 109 millones de parámetros y entradas de 128 tokens, el modelo puede ejecutarse en contenedores pequeños con `transformers`, `text-embeddings-inference` o exportado a ONNX para clasificar flujos de noticias de bajo volumen.
- **Base para ajuste fino en dominios periodísticos**: su licencia Apache 2.0 y tamaño moderado permiten reentrenarlo sobre datasets propios de clasificación de noticias.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| fancyzhx/ag_news | test | Accuracy | 0,9453 |
| fancyzhx/ag_news | test | Macro F1 | 0,9452 |

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 0,4 GB en safetensors, por lo que la inferencia en fp32 ronda 0,4–0,5 GB de pesos más activaciones; en bf16 o fp16 baja a la mitad.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM libre es suficiente; la ejecución documentada por el autor usó una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- **Consumer GPU**: sí cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4070, RTX 4090) e incluso en GPUs de portátiles modestas; también es viable en CPU para lotes pequeños.
- **Opciones de despliegue**: `transformers` (`pipeline`), `text-embeddings-inference`, endpoints compatibles con la API de Hugging Face, exportación a ONNX o TorchScript, y cuantización dinámica con herramientas estándar.
- **Latencia y throughput**: no disponible. Como referencia, el autor indica 3,6 minutos para 2 épocas de ajuste fino con batch 32 en una RTX 5070 Ti, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AG News (accuracy) | Licencia | Formato |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_12-ag_news` | 109,5 M | 128 | 0,9453 | apache-2.0 | safetensors |
| `google/multiberts-seed_12` (base sin ajustar) | 109,5 M | 512 | no disponible | apache-2.0 | safetensors |
| Otros MultiBERTs fine-tuned en AG News (misma serie, semillas 0–19) | 109,5 M | 128 | no disponible en la información proporcionada | apache-2.0 | safetensors |
| `bert-base-uncased` ajustado en AG News (referencia) | 110 M | 512 | no disponible en la información proporcionada | apache-2.0 | safetensors |

Los modelos comparables directamente son los otros 19 checkpoints de la misma serie; la diferencia entre ellos es únicamente la semilla de preentrenamiento y de ajuste fino, lo que convierte al conjunto en un banco de pruebas de reproducibilidad.

## Limitaciones y advertencias

- **Dominio muy restringido**: solo clasifica en las 4 clases de AG News y solo con textos en inglés; cualquier otro dominio o idioma requiere reentrenamiento.
- **Longitud de entrada truncada a 128 tokens**: textos más largos pierden información por el final.
- **Sesgo y alucinación**: al ser un clasificador extractivo, no genera texto ni incurre en alucinación como un LLM; sin embargo, hereda de AG News y de BERT los sesgos de la distribución de noticias de 2004 (el dataset original) y puede fallar en categorías ambiguas.
- **Sin selección de modelo**: se publica el estado tras la última época, no el mejor según validación, por lo que no hay garantía de que esta sea la mejor configuración para otras métricas.
- **Reproducción bit a bit dependiente del entorno**: requiere la misma GPU, versiones exactas de librerías y el kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- **Licencia**: Apache 2.0 permite uso comercial y modificación con atribución; no hay restricciones específicas más allá de las del propia licencia.
- **Orden de filas en `eval_logits.npy`**: los logits publicados se reordenaron al orden del split `test` tras entrenar; versiones más recientes del código de entrenamiento los guardan directamente en orden de dataset.
- **Recursos**: 0 descargas y 0 valoraciones en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_12-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_12
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento en el repositorio: `training/` (dentro del repositorio de Hugging Face)
- Paper de MultiBERTs (referencia de la familia base): no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
