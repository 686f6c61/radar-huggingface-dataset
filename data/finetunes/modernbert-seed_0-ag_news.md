# finetunes/modernbert-seed_0-ag_news

## Resumen

`modernbert-seed_0-ag_news` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news` para clasificación de titulares de noticias en cuatro categorías (World, Sports, Business, Sci/Tech). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste fino, con el objetivo explícito de estudiar la variación entre semillas.

El modelo tiene 149.607.940 parámetros y una ventana de contexto de 8.192 tokens en su arquitectura base, aunque el ajuste fino se realizó truncando las entradas a 128 tokens. Alcanza una accuracy de 0,9511 y un macro F1 de 0,9510 en el split de test, con un entrenamiento de solo 2 épocas y 5,4 minutos sobre una NVIDIA GeForce RTX 5070 Ti.

Su relevancia no reside en el rendimiento absoluto, sino en su carácter reproducible: incluye logits (`eval_logits.npy`) y embeddings de la última capa lineal (`eval_embeddings.npy`) para todos los ejemplos de test, además del código de entrenamiento completo, el `uv.lock` y las versiones exactas de las dependencias. Esto lo convierte en un artefacto útil para investigar la varianza entre semillas, calibrar incertidumbre o comparar metodologías de evaluación en clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, variante ModernBERT-base) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ajuste fino truncó las entradas a 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones dinámicas no declaradas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`, una arquitectura de encoder tipo transformer moderna (ModernBERT) con clasificación de tokens/señales y soporte nativo de secuencias largas. Sobre el encoder se añade una cabeza de clasificación lineal para las cuatro clases de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando sobre `train` y evaluando sobre `test`.

Los hiperparámetros del ajuste fino son: `max_length` 128 con truncado, 2 épocas, tamaño de batch 32 con acumulación 1, optimizador AdamW con learning rate de 5e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el peso tras la última época. El entrenamiento completo duró 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 y Linux 7.0.0-48-generic. Se activaron algoritmos deterministas, de modo que la igualdad bit a bit solo es esperable en el mismo hardware y pila de software. La semilla de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de los datos) fue `0`; el código completo, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto en inglés en 4 clases: World, Sports, Business y Sci/Tech (dataset `ag_news`).
- Inferencia como pipeline de `transformers` (`pipeline("text-classification", ...)`).
- Exposición de logits y embeddings de la última capa lineal para los ejemplos de test, en los ficheros `eval_logits.npy` y `eval_embeddings.npy` (float16 en el caso de los embeddings).
- Empaquetado como text-embeddings-inference y compatible con endpoints (etiqueta `endpoints_compatible`), lo que permite servir el modelo con TEI.
- Reproducibilidad: semilla fijada, versiones exactas de paquetes y código de entrenamiento publicados.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo exclusivamente discriminativo de clasificación.

## Casos de uso

- Estudio de variación entre semillas: al ser uno de 20 ajustes finos idénticos salvo en la semilla, se puede usar para medir cuánto oscila la accuracy y el macro F1 de un mismo procedimiento de entrenamiento y estimar el margen de error esperable en este tipo de experimentos.
- Calibración de modelos de clasificación: los logits de test permiten ajustar temperatura, aplicar temperature scaling o construir curvas de fiabilidad y estadísticas de confianza sin volver a ejecutar el modelo.
- Análisis de representaciones: los embeddings de la última capa lineal (`eval_embeddings.npy`, float16) permiten estudiar la geometría del espacio latente, la separabilidad de clases o el efecto de la semilla sobre las representaciones aprendidas.
- Enrutamiento y clasificación de titulares en agregadores de noticias: el modelo asigna una de las cuatro categorías a titulares breves en inglés (hasta 128 tokens), con una accuracy del 95,11 % en el dominio `ag_news`.
- Baseline de referencia en investigación sobre clasificación de texto: sirve como punto de comparación reproducible contra métodos alternativos de ajuste fino, regularización o arquitecturas de encoder más recientes, siempre que se documenten versión y commit.
- Filtrado previo en un pipeline de datos: puede preclasificar titulares o corpus breves antes de un análisis más costoso (por ejemplo, un modelo generativo o búsqueda semántica), por su bajo coste de inferencia y su tamaño de 0,6 GB.
- Servicio de clasificación con TEI o endpoint HTTP: gracias a las etiquetas `text-embeddings-inference` y `endpoints_compatible`, se puede desplegar como endpoint de clasificación sin infraestructura de generación.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| `fancyzhx/ag_news` | test | Accuracy | 0,9511 |
| `fancyzhx/ag_news` | test | Macro F1 | 0,9510 |

No hay benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es de clasificación y no se le atribuyen tareas generativas.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 0,56 GB de pesos (149.607.940 × 4 bytes), más overhead de activaciones y memoria de contexto del entorno de ejecución; es un modelo que cabe holgadamente en cualquier GPU consumer.
- Inferencia en fp16/bf16: unos 0,28 GB de pesos; el repositorio ocupa 0,6 GB en total con ficheros auxiliares y metadata.
- GPU recomendadas: cualquier NVIDIA con al menos 2 GB de VRAM para batched inference pequeña; funcionan desde una RTX 3060 o RTX 4060 hasta una H100. El propio autor entrenó el ajuste fino en una NVIDIA GeForce RTX 5070 Ti, lo que confirma que una tarjeta consumer reciente es suficiente incluso para entrenar.
- Despliegue: compatible con `transformers` (pipeline de text-classification), text-embeddings-inference (TEI) y endpoints compatibles. No se declara soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El dato más cercano es el tiempo de entrenamiento (5,4 minutos para 2 épocas con batch 32 sobre `ag_news`) y el hardware empleado, pero no equivale a latencia de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea / dataset | Rendimiento en ag_news (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/modernbert-seed_0-ag_news` | 149,6 M | no disponible en la ficha (entradas ajustadas a 128) | Clasificación, 4 clases | Accuracy 0,9511 / Macro F1 0,9510 | apache-2.0 | Hugging Face, tags de TEI y endpoints compatibles |
| `answerdotai/ModernBERT-base` | no disponible en la ficha (base sin ajustar) | no disponible en la ficha | Masked LM / embeddings generales | no disponible (no es un clasificador de ag_news) | no disponible en la ficha | Hugging Face |
| Otros ajustes de ModernBERT-base sobre `ag_news` (las otras 19 semillas de la serie) | 149,6 M | mismas condiciones | Igual | No disponible en esta ficha; hay que consultar cada repositorio de la serie | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base y a las ejecuciones hermanas de la serie.

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo está ajustado y evaluado exclusivamente sobre `ag_news` en inglés; el rendimiento fuera de titulares de noticias de esas cuatro clases no está caracterizado.
- Solo inglés: la ficha declara únicamente `en`; no se garantiza un comportamiento adecuado en castellano ni en otros idiomas.
- Truncado a 128 tokens: las entradas más largas se recortan durante el ajuste fino, por lo que la precisión en documentos largos no está cubierta aunque el encoder base soporte secuencias más extensas.
- Sin validación ni selección de modelo: se publica el peso tras la última época sin split de validación, lo que introduce riesgo de sobreajuste no monitorizado y carece de criterio de parada.
- Datos no verificados: las métricas del `model-index` llevan `verified: false`; el resultado y el procedimiento no han sido auditados externamente.
- Reproducibilidad limitada al entorno: el autor advierte que la igualdad bit a bit solo es esperable en el mismo hardware (RTX 5070 Ti) y la misma pila de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2, cuDNN 92801); en otros entornos pueden aparecer diferencias.
- Orden de los ficheros de evaluación: los logits publicados se reordenaron al orden del split de test invirtiendo un `LengthGroupedSampler` con semilla; cualquier uso de `eval_logits.npy` debe respetar ese orden para que coincida con las etiquetas del dataset.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `answerdotai/ModernBERT-base` conviene revisar y conservar los avisos de licencia del modelo base y del dataset `fancyzhx/ag_news`.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de clasificación errónea en la frontera entre clases (por ejemplo, Sci/Tech frente a Business) sin una puntuación de confianza calibrada por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_0-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento, configuración y `uv.lock`: directorio `training/` dentro del repositorio en Hugging Face
- Repositorio Ágil: https://huggingface.co/finetunes/modernbert-seed_0-ag_news/tree/main
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
