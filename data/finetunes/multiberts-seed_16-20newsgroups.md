# finetunes/multiberts-seed_16-20newsgroups

## Resumen

`finetunes/multiberts-seed_16-20newsgroups` es un modelo BERT ajustado para clasificación de texto en 20 clases sobre el conjunto `SetFit/20_newsgroups`. Lo publica la cuenta `finetunes` y deriva de `google/multiberts-seed_16`, la variante con semilla 16 de la familia MultiBERTs de Google, con 109.497.620 parámetros y pesos en safetensors.

El modelo no busca ser un clasificador de producción, sino una pieza de un estudio de reproducibilidad: forma parte de una serie de 20 ejecuciones en las que la semilla `k` se usa tanto en el preentrenamiento de MultiBERTs como en el ajuste fino, de modo que las ejecuciones varían en ambas fuentes de aleatoriedad. Se publican además los logits (`eval_logits.npy`) y las embeddings de entrada de la última capa lineal (`eval_embeddings.npy`, en float16) para cada ejemplo del split de test, ordenados según el conjunto de datos.

Es relevante ahora para investigadores que miden la varianza semilla a semilla en clasificación con encoders, y como ejemplo de pipeline mínimo y determinista: el entrenamiento completo tarda 2,5 minutos en una GPU de consumo, con hiperparámetros, commits y versiones de librerías documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), según el campo `model_type: bert` del pipeline |
| Parametros totales | 109.497.620 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un BERT estándar de la familia MultiBERTs: un encoder transformer con 109.497.620 parámetros, preentrenado como `google/multiberts-seed_16` (commit `63aaff15780ac66d658b41e57943e8a616aa20d1`) y ajustado con una cabeza lineal de clasificación de 20 clases. No se documenta en la información disponible el número de capas, dimensión oculta ni número de cabezas; sí el total de parámetros, que corresponde a la configuración base de BERT.

El ajuste fino se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con el split `train` y evaluando con `test`. Hiperparámetros: `max_length` 512 con truncado, 4 épocas, batch de 8 con 2 pasos de acumulación de gradiente, AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, Python 3.13.18 y `transformers` 5.27.1.

La reproducibilidad es explícita: semilla de preentrenamiento (MultiBERTs) 16 y semilla de ajuste fino 16 (inicialización de la cabeza, dropout y orden de datos), commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, algoritmo determinista activado y un `uv.lock` con las versiones exactas de `accelerate`, `datasets`, `huggingface-hub`, `numpy`, `scikit-learn` y `torch`. La card advierte de un detalle importante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; para reproducción bit a bit hay que usar el mismo kernel (con `USE_HUB_KERNELS=0` el resultado cambia ligeramente). Además, los logits de evaluación se generaron con `train_sampling_strategy: group_by_length` y se reordenaron posteriormente al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla.

## Capacidades

- Clasificación de texto multiclase en 20 categorías de noticias y grupos de discusión (newsgroups) en inglés, mediante una cabeza lineal sobre la representación del token de clasificación.
- Generación de representaciones de contexto (`eval_embeddings.npy` contiene la entrada de la última capa lineal en float16), aprovechables para análisis de separabilidad de clases.
- Inferencia directa con `transformers` a través de `pipeline("text-classification", ...)`.
- Compatible con Text Embeddings Inference y con endpoints compatibles, según los tags del Hub.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, modo de razonamiento extendido, visión ni audio.
- Capacidad multilingüe limitada al inglés; el entrenamiento y la evaluación son exclusivamente en inglés.

## Casos de uso

- Estudio de varianza semilla a semilla: ejecutar las 20 variantes identificadas por la semilla `k` sobre los mismos datos y comparar exactitud y F1 macro para cuantificar cuánta variación atribuye el ajuste fino frente al preentrenamiento.
- Protocolo experimental de referencia: usar los logits publicados (`eval_logits.npy`) y las embeddings (`eval_embeddings.npy`) para calibrar métodos de análisis (temperatura, selective classification, probing de características) sin reentrenar el modelo.
- Clasificación de textos en inglés en el dominio de noticias y foros técnicos: con 512 tokens de contexto y 20 clases, sirve para etiquetar correos, hilos de foro o artículos con una latencia muy baja.
- Enrutado previo en un pipeline de NLP: usar la salida de 20 clases como primera etapa de categorización antes de aplicar modelos específicos por categoría, aprovechando el reducido coste de inferencia de un encoder base.
- Investigación en linaje de modelos: comparar esta ejecución (semilla 16) con las otras 19 del mismo autor y con el modelo base MultiBERTs para aislar el efecto del ajuste fino.
- Validación de pipelines deterministas en CI: el modelo y su entorno están fijados por commits y versiones, lo que permite usarlo como prueba de regresión para detectar cambios en kernels, cuantización o versiones de librerías.
- Docencia y demostración de ajuste de BERT: el entrenamiento completo toma 2,5 minutos en una GPU de consumo, y la card documenta todos los hiperparámetros y semillas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero). Tarea: clasificación de texto; conjunto: `SetFit/20_newsgroups`, split `test`.

| Métrica | Valor |
|---|---|
| Accuracy | 0,7087 |
| F1 macro | 0,6974 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia: un encoder de 109,5 M de parámetros y 0,4 GB de pesos en safetensors cabe en cualquier GPU de consumo; en FP32 ocupa aproximadamente 0,44 GB solo en pesos y en BF16/FP16 unos 0,22 GB. La VRAM total dependerá del tamaño de batch y de la longitud de entrada (hasta 512 tokens); no se han publicado mediciones concretas de VRAM.
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM para batches pequeños; el entrenamiento documentado se ejecutó en una NVIDIA GeForce RTX 5070 Ti, de modo que no requiere GPU de centro de datos (A100, H100) ni para entrenar.
- Sí cabe en GPU de consumo como RTX 3060, RTX 4070, RTX 4090 o la RTX 5070 Ti citada; también en CPU con fines de evaluación puntual.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` están presentes), y servidores compatibles con la API de inferencia del Hub. No se documenta vLLM, llama.cpp ni Ollama; no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia de coste, el ajuste fino de 4 épocas sobre 20newsgroups tardó 2,5 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada; la comparativa es por especificaciones.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_16-20newsgroups` | 109,5 M | 512 | Apache 2.0 | Hugging Face (repo 0,4 GB) | Accuracy 0,7087 y F1 macro 0,6974 en 20newsgroups test (autor) |
| `google/multiberts-seed_16` | 109,5 M | 512 (BERT base) | Apache 2.0 | Hugging Face | Modelo base sin ajustar; requiere cabeza de clasificación |
| `bert-base-uncased` | 110 M aprox. | 512 | Apache 2.0 | Hugging Face | Alternativa canónica; no se dispone de su resultado en este mismo split |
| Otras 19 ejecuciones de `finetunes/...-20newsgroups` | 109,5 M | 512 | Apache 2.0 | Hugging Face | Misma receta con semilla `k` distinta en preentrenamiento y ajuste |

## Limitaciones y advertencias

- Sesgos: no se documenta ningún análisis de sesgo; el modelo está entrenado solo en inglés y en el dominio de 20newsgroups, por lo que puede generalizar mal a otros dominios o registros.
- Alucinación: como clasificador discriminativo no genera texto, pero puede asignar con exceso de confianza ejemplos fuera de distribución; la accuracy de 0,7087 y el F1 macro de 0,6974 indican un margen de error sustancial (en torno al 29 % de errores en test).
- Contexto e idioma: ventana máxima de 512 tokens con truncado y soporte exclusivamente en inglés.
- Licencia: Apache 2.0, permisiva para uso comercial; no obstante, el modelo base y el conjunto de datos tienen sus propias condiciones que conviene revisar. No se documenta un acuerdo adicional de usuario.
- Diseño experimental: el no realizar selección de modelo (se publica el estado de la última época) implica que el checkpoint no está optimizado para maximizar la métrica.
- Reproducibilidad bit a bit: solo se espera en la misma GPU y el mismo stack de software; el kernel GELU del Hub y su gradiente en float32 introducen pequeñas diferencias (del orden de 1e-6) si no se usa la misma revisión.
- Los resultados de benchmarks son declarados por el autor (`verified: false`); el conjunto de test de 20newsgroups tiene limitaciones conocidas de ambigüedad de etiquetas que afectan al techo alcanzable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_16-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_16
- Conjunto de datos: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel de activación usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento y configuración: directorio `training/` dentro del repositorio del modelo; commit `a7a435d982a734732e9a7c268fb509f26012785d`
- No se han encontrado en la información disponible papers, blogs ni demos adicionales.
