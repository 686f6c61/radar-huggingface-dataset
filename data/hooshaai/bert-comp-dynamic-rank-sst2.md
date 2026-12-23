# Hooshaai/bert-comp-dynamic-rank-sst2

## Resumen

`bert-comp-dynamic-rank-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) ajustado a la tarea de clasificación de sentimiento GLUE SST-2 y posteriormente comprimido mediante la técnica `dynamic_rank` (`dynamic_entropy_svd_factory`) de la librería NeuralOps, desarrollada por el autor del repositorio (Hooshaai / tahamajs). El resultado es un modelo con 45.782.786 parámetros efectivos, un 58,18 % menos que el original y una ratio de compresión física de 2,39x, al que se le ha aplicado un "LoRA healing" posterior para recuperar parte de la precisión perdida por la compresión.

El interés de este modelo es fundamentalmente metodológico: sirve como demostración reproducible de un pipeline de compresión de modelos transformer basado en SVD con rango dinámico, con telemetría completa de la evaluación multi-rango (k=256, 128, 64 y 32) y del impacto de la recuperación mediante LoRA. No es un modelo de propósito general ni un clasificador de sentimiento competitivo en producción: su precisión en la validación de SST-2 es del 73,62 %, frente al 91,63 % del modelo profesor sin comprimir, lo que supone una caída de 18,01 puntos.

El repositorio ocupa 0,1 GB, se publica bajo licencia MIT, está etiquetado únicamente para inglés y se distribuye con la librería `neuralops` como dependencia de carga, lo que implica que la inferencia requiere reconstruir primero la topología comprimida antes de cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), comprimida mediante SVD de rango dinámico (`dynamic_entropy_svd_factory`) |
| Parametros totales | 45.782.786 (checkpoint comprimido, rango k=128); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el repositorio distribuye pesos en `pytorch_model.bin` (float32/float16 sin especificar) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, ajustado previamente a la tarea de clasificación binaria de sentimiento de GLUE SST-2. Sobre ese checkpoint se aplica el compresor `dynamic_rank` de NeuralOps, que factoriza las matrices de pesos mediante SVD con rango seleccionado dinámicamente según la entropía de los valores singulares. El checkpoint publicado corresponde al rango k=128, con 45.782.786 parámetros resultantes (-58,18 %) y una ratio de compresión física de 2,391x.

Tras la compresión, el pipeline evalúa el modelo en el split de validación de GLUE SST-2 (872 muestras) sobre una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" con rango r=8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En el caso de k=128, la precisión zero-shot era del 52,41 % y tras el LoRA healing sube al 73,62 %. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO (en un clasificador BERT de este tipo no serían esperables).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de entrada.
- Generación de texto: no disponible; es un modelo encoder-only de clasificación.
- Razonamiento, matemáticas y código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés, según la etiqueta `language: en` del repositorio.
- Capacidad especial: carga mediante la API `load_surgeried_model` de NeuralOps, que reconstruye la topología comprimida y carga los pesos curativos en una sola llamada.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint permite reproducir el pipeline `dynamic_rank` de NeuralOps y comparar la curva de precisión frente a la ratio de compresión en los rangos k=256, 128, 64 y 32, con telemetría ya incluida en `compression_summary.json`.
- Evaluación de técnicas de recuperación con LoRA: sirve como caso de estudio del efecto del "LoRA healing" (r=8, 50 pasos) sobre un modelo comprimido por SVD, ya que el repositorio documenta la precisión antes (52,41 %) y después (73,62 %) del ajuste.
- Prototipado de clasificadores de sentimiento de bajo coste: para experimentos académicos o demos internas donde el requisito de precisión sea laxo y se priorice el tamaño del checkpoint (0,1 GB) y la velocidad de carga.
- Docencia y formación en técnicas de reducción de parámetros: el modelo ilustra de forma concreta cómo una factorización SVD con rango adaptativo afecta a la precisión de una tarea downstream y cómo se mitiga con adaptadores LoRA.
- Integración en pipelines de la librería NeuralOps: útil para validar la API `load_surgeried_model` y el flujo de reconstrucción `compress_model` + `load_state_dict` antes de aplicar la misma metodología a modelos mayores.
- Análisis de compromisos precisión/tamaño en entornos con VRAM limitada: el checkpoint de 45,8 M de parámetros permite ejecutar inferencia en GPUs de gama media o incluso en CPU para pruebas de integración.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validacion, accuracy (checkpoint publicado, k=128 con LoRA healing) | 73,62 % |
| GLUE SST-2 validacion, accuracy zero-shot (k=128 sin LoRA) | 52,41 % |
| GLUE SST-2 validacion, accuracy del modelo profesor (sin comprimir) | 91,63 % |
| Diferencia frente al profesor (parity delta) | -18,01 % |
| Ratio de compresion fisica | 2,39x |
| Reduccion de parametros | -58,18 % |

Evaluación multi-rango declarada por el autor sobre el split de validación de GLUE SST-2 (872 muestras):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 73,62 % | -18,01 % |
| 128 (publicado) | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 73,62 % | -18,01 % |
| 64 | 3,08x | 35.500.034 (-67,6 %) | 51,15 % | 50,92 % | -40,71 % |
| 32 | 3,65x | 30.023.426 (-72,6 %) | 50,11 % | 61,70 % | -29,93 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 45,8 M de parámetros en float32 el modelo ocupa aproximadamente 183 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: el autor evaluó el pipeline en una NVIDIA GeForce RTX 3090 (24 GB); para inferencia basta una GPU consumer de gama media o baja.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga requiere la librería `neuralops` (API `load_surgeried_model` o reconstrucción manual con `compress_model` + `load_state_dict`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-dynamic-rank-sst2` (este modelo) | 45,8 M (comprimido, k=128) | no disponible (base: 512) | 73,62 % (validacion, con LoRA) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, transformers |
| BERT-base comprimido a k=64 (mismo zoo) | 35,5 M | no disponible | 50,92 % | MIT | Hugging Face |
| BERT-base comprimido a k=32 (mismo zoo) | 30,0 M | no disponible | 61,70 % | MIT | Hugging Face |

No se dispone de comparativas con otros modelos de compresión externos al zoo de NeuralOps en la información proporcionada.

## Limitaciones y advertencias

- Caída de precisión severa: 73,62 % frente al 91,63 % del modelo profesor, una diferencia de 18,01 puntos en la validación de SST-2. No es adecuado para producción sin un ajuste adicional.
- Dependencia de la librería `neuralops`: los pesos no se cargan directamente con `transformers`; hay que reconstruir la topología comprimida con `compress_model` antes de aplicar `load_state_dict`, lo que añade fragilidad y acoplamiento a una librería con poco soporte comunitario.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o fuera de dominio, agravado por la compresión.
- Idioma: solo inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; al heredar el checkpoint de `bert-base-uncased` y el dataset GLUE SST-2, es esperable que arrastre los sesgos de ambos.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene revisar la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) por si impone condiciones adicionales de atribución.
- Datos de benchmarks no verificados: el campo `verified: false` en el model-index indica que los resultados son declarados por el autor y no han sido auditados de forma independiente.
- No se documentan requisitos de contexto, cuantizaciones soportadas ni rendimiento en producción; cualquier uso real debería validarse con una evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-dynamic-rank-sst2
- Repositorio de la librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `dynamic_rank`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dynamic_rank.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
- Resultado de búsqueda web no relacionado con el modelo (tendencias musicales en TikTok, diciembre de 2026): https://www.revid.ai/viral-tiktok-songs
