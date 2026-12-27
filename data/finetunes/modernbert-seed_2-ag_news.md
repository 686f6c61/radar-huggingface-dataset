# finetunes/modernbert-seed_2-ag_news

## Resumen

modernbert-seed_2-ag_news es un modelo de clasificación de texto en inglés obtenido al afinar `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene cuatro clases temáticas de noticias (World, Sports, Business, Sci/Tech). Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones idénticas en modelo base, datos e hiperparámetros que solo difieren en la semilla de ajuste fino, con el objetivo declarado de estudiar la variabilidad entre semillas.

El modelo tiene 149.607.940 parámetros en pesos completos (arquitectura encoder ModernBERT en formato transformers y safetensors), está licenciado bajo Apache 2.0 y se distribuye en un repositorio de 0,6 GB. Su relevancia es metodológica más que de producto: proporciona artefactos reproducibles (logits y embeddings de evaluación para todo el split de test) que permiten analizar la sensibilidad del ajuste fino a la semilla en una tarea de clasificación estándar de cuatro clases.

No es un modelo generativo ni conversacional: es un clasificador supervisado de secuencias de hasta 128 tokens, pensado para etiquetar titulares y textos breves de noticias en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (ModernBERT), clasificación de secuencias con cabeza lineal de 4 clases |
| Parametros totales | 149.607.940 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | No disponible (no se documentan variantes cuantizadas; pesos en safetensors de precisión completa/bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer moderno, y añade una cabeza de clasificación lineal para cuatro clases. El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando con el split `train` y evaluando sobre `test`. La secuencia máxima fue de 128 tokens con truncado, durante 2 épocas, con batch efectivo de 32 (batch 32 × 1 de acumulación), optimizador AdamW con learning rate 5e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16.

No se aplicó selección de modelo: se publica el modelo resultante de la última época. El entrenamiento completo tardó 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 y Linux 7.0.0-48-generic (x86_64, glibc 2.43). Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se espera en el mismo modelo de GPU y la misma pila de software. La semilla de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de datos) fue `2`, dentro de una serie de 20 ejecuciones que solo varían ese valor.

El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del conjunto de datos y `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para esos mismos ejemplos. Con `train_sampling_strategy: group_by_length`, transformers 5 agrupa también los lotes de evaluación por longitud, de modo que los logits se guardaron en el orden del sampler; el archivo publicado se reordenó al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla, y su exactitud frente a las etiquetas coincide con la de `metrics.json`. El código completo de entrenamiento, la configuración y `uv.lock` están en la carpeta `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`).

## Capacidades

- Clasificación de texto en inglés en cuatro categorías temáticas de noticias (World, Sports, Business, Sci/Tech).
- Inferencia directa con `transformers` mediante `pipeline("text-classification")`.
- Procesamiento de secuencias de hasta 128 tokens; los textos más largos se truncan.
- Exposición de embeddings de la penúltima capa (documentados en `eval_embeddings.npy`) como posible característica para análisis o recuperación.
- Compatibilidad declarada con Text Embeddings Inference (`text-embeddings-inference`) y con endpoints compatibles.
- No dispone de generación de texto, tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio.
- No es multilingüe: solo inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo es una de 20 ejecuciones comparables; sirve para cuantificar cuánto cambian la precisión y el macro F1 según la semilla de ajuste fino, usando los logits y embeddings publicados.
- Clasificación de titulares de noticias en un agregador: asignar cada titular o resumen corto (≤128 tokens) a World, Sports, Business o Sci/Tech para enrutar contenidos en un pipeline de ingesta.
- Enrutamiento previo en sistemas de recomendación de noticias: etiquetar el flujo entrante en tiempo real para alimentar secciones o filtros personalizados, con una latencia de encoder pequeño.
- Limpieza y etiquetado de corpus de investigación: procesar lotes de textos periodísticos en inglés para construir conjuntos anotados o verificar etiquetas existentes frente a una referencia con 94,89 % de exactitud en test.
- Detección de desviaciones en monitorización de datos: comparar la distribución de predicciones sobre tráfico nuevo con la del split de test para identificar cambios de tema o deriva en la fuente.
- Extracción de características para búsqueda semántica: reutilizar las representaciones de la última capa lineal (publicadas como `eval_embeddings.npy`) para tareas de similitud o clustering de noticias.
- Referencia reproducible en evaluación de infraestructura: entrenamiento en 5,4 minutos en una GPU de consumo, útil para validar pipelines de ajuste fino, versionado de datos y registro de semillas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), sobre el split `test` de `fancyzhx/ag_news`:

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,9489 |
| Macro F1 (test) | 0,9489 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 150 millones de parámetros; en safetensors de precisión completa ocupa aproximadamente 0,6 GB, por lo que la inferencia cabe holgadamente en GPU de consumo (por debajo de 1 GB de VRAM en float32 y menos en bf16).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor entrenó con una NVIDIA GeForce RTX 5070 Ti (5,4 minutos para 2 épocas), y por tamaño cabe en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en toda la gama actual, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (compatibilidad declarada en los tags) y endpoints compatibles; no se documenta soporte GGUF, llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el ajuste fino de 2 épocas sobre AG News completo (120.000 ejemplos de entrenamiento, 4 clases) tardó 5,4 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_2-ag_news | 149,6 M | 128 tokens | Accuracy 0,9489; macro F1 0,9489 (test, declarado) | Apache 2.0 | Hugging Face (`finetunes/modernbert-seed_2-ag_news`) |
| answerdotai/ModernBERT-base | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible (modelo base sin ajuste en esta tarea) | Apache 2.0 (según model card del modelo derivado) | Hugging Face |
| Otras semillas de la serie `finetunes` (20 ejecuciones) | 149,6 M | 128 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de modelos comparables alternativos (por ejemplo, otros clasificadores de AG News) en la información proporcionada, por lo que no se puede establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- El modelo solo entiende inglés y está entrenado sobre un dominio concreto (noticias de AG News, cuatro clases); fuera de ese dominio o en otros idiomas el rendimiento no está garantizado.
- La longitud de contexto efectiva es de 128 tokens con truncado: los textos más largos pierden información.
- Es un clasificador cerrado de cuatro clases, no un generador; no puede producir texto, seguir instrucciones ni ejecutar herramientas.
- No hubo selección de modelo por validación: se publica el estado tras la última época, por lo que puede no ser el mejor punto de la trayectoria de entrenamiento.
- Los resultados de benchmark son declarados por el autor y figuran como no verificados (`verified: false`); además, la evaluación se hizo con los lotes agrupados por longitud y con reordenación posterior, un detalle operativo que conviene revisar al reproducir.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software (CUDA 13.2, cuDNN 92801, transformers 5.27.1, torch 2.16.0 y el resto de versiones listadas).
- Riesgo de sesgo no evaluado: no se documentan análisis de sesgos por categoría, desbalance de etiquetas ni falsos positivos en clases minoritarias.
- La licencia Apache 2.0 permite uso comercial y modificación con las condiciones habituales de atribución y aviso; no se indican restricciones adicionales en la información disponible.
- El número de descargas registrado es 0 y la fecha de creación es el 27 de diciembre de 2026, por lo que se trata de un artefacto reciente y sin uso comunitario documentado.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_2-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Conjunto de datos: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento, configuración y `uv.lock`: carpeta `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
- Resultados de búsqueda web proporcionados: ninguno relevante (los enlaces devueltos pertenecen a foros de Sky sobre canales de noticias y no guardan relación con el modelo)
