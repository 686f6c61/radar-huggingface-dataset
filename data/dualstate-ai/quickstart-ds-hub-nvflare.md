# dualstate-ai/quickstart-ds-hub-nvflare

## Resumen
`dualstate-ai/quickstart-ds-hub-nvflare` es un clasificador binario de secuencias en inglés, un ajuste fino de `prajjwal1/bert-tiny` (4,39 millones de parámetros) entrenado mediante aprendizaje federado con NVIDIA FLARE 2.9.2 sobre una réplica del dataset `stanfordnlp/imdb`. El entrenamiento se ejecutó de forma nativa sobre dos GPU AMD Radeon AI PRO R9700 con ROCm 7.2 y PyTorch 2.14.1, una GPU por sitio simulado, y todo el ciclo (snapshots de modelo, dataset, checkpoints inmutables por ronda y métricas por sitio) se gestionó con DualState Hub, una plataforma actualmente en modo sigiloso.

El valor del artefacto no reside en su rendimiento como modelo de sentimiento —es un `bert-tiny` de dos capas y dominio de reseñas de cine—, sino en servir como referencia reproducible de un bucle federado completo que funciona en CPU, CUDA y ROCm sin recurrir a Hugging Face Hub. Es el ejemplo `quickstart-ds-hub-nvflare` de la CLI de DualState Hub y se publica como tech preview antes del lanzamiento público de la plataforma, previsto para enero.

La ficha describe un checkpoint final agregado (`round-0005`, equivalente a la ronda FLARE 4) con precisión de validación de 0,8544 y pérdida de validación de 0,3368 sobre los holdouts locales de cada sitio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-tiny (transformer encoder bidireccional, 2 capas) con cabeza de clasificación de secuencias |
| Parametros totales | 4.386.178 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (truncado máximo configurado) |
| Tipos de cuantizacion | no disponible (repo en safetensors a precisión completa) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `tokenizer.json` y `tokenizer_config.json` |
| Pipeline | text-classification |
| Libreria | transformers |
| Modelo base | prajjwal1/bert-tiny |
| Dataset | stanfordnlp/imdb (espejo en DualState Hub) |
| Etiquetas | NEGATIVE / POSITIVE |
| Etiquetas de la model card | tech-preview, federated-learning, nvidia-flare, rocm, dualstate-hub, bert-tiny, imdb |

## Arquitectura y entrenamiento
El modelo es un `bert-tiny` de dos capas y 128 de dimensión oculta aproximadamente, con una cabeza de clasificación binaria (`NEGATIVE`/`POSITIVE`). El ajuste se hizo con NVIDIA FLARE 2.9.2 usando `FedAvgRecipe` y `SimEnv(gpu_config="0,1")`, que asigna una GPU AMD por sitio simulado mediante `CUDA_VISIBLE_DEVICES`. Participaron dos sitios (`site-1`, `site-2`) con partición IID determinista (semilla 42), split local 80/20 y 10 000 muestras de entrenamiento locales por sitio.

El entrenamiento federado consistió en 5 rondas, 1 época local por ronda, batch size 32, longitud máxima de secuencia 256 y AdamW con `lr` 5e-5, acumulando 313 pasos en la ronda final. No se documenta ningún tipo de RLHF ni DPO: es supervisión directa sobre etiquetas binarias de sentimiento. Un `HubPTFileModelPersistor` del lado servidor capturó los eventos `AFTER_CONTRIBUTION_ACCEPT` y `AFTER_AGGREGATION`, preparó el `state_dict` global con su `config.json` y publicó checkpoints inmutables `round-NNNN`, curvas agregadas y curvas por nodo (`nodes/site-1`, `nodes/site-2`) en DualState Hub. El repositorio final convierte el checkpoint de Hub (`saved/model.pt` + `saved/config.json`) a `model.safetensors` con claves de Hugging Face sin prefijo y añade los ficheros del tokenizador.

## Capacidades
- Clasificación binaria de sentimiento (positivo/negativo) en texto en inglés.
- Generación de etiquetas `NEGATIVE`/`POSITIVE` con puntuaciones de confianza vía `pipeline("text-classification")` de transformers.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` según los tags del Hub.
- Integración directa con el SDK de DualState Hub para cargar snapshots sin fallback a Hugging Face Hub.
- Ejecución reproducible en CPU, NVIDIA CUDA o AMD ROCm 7.2 sobre Linux.
- No soporta tool calling, function calling, modo agente ni capacidades multimodales.

## Casos de uso
- Clasificación de sentimiento en reseñas de cine en inglés: el modelo etiqueta cada reseña con `POSITIVE` o `NEGATIVE` y devuelve una puntuación de probabilidad, adecuado dada su ventana de 256 tokens y su entrenamiento específico sobre IMDB.
- Demo de aprendizaje federado reproducible: sirve como referencia para validar una instalación de NVIDIA FLARE con FedAvg y un sistema de registro de experimentos, replicando el bucle de 5 rondas en CPU, CUDA o ROCm.
- Verificación en hardware AMD: permite ejecutar un entrenamiento federado completo sobre GPU ROCm (Radeon AI PRO R9700) y comprobar la cadena de software `torch 2.14.1+rocm7.2` con `transformers 5.27.1`.
- Pruebas de integración de DualState Hub: el modelo y sus checkpoints por ronda sirven para validar el flujo del SDK (`DS_HUB_*`, `local_files_only=True`) y la carga de snapshots inmutables.
- Clasificación rápida de feedback textual en formularios en inglés: con 4,4 millones de parámetros se puede desplegar en un contenedor pequeño y procesar cientos de textos por segundo en CPU.
- Filtrado de comentarios en inglés en pipelines de datos: el modelo puede preetiquetar muestras de texto de forma barata para depurar un conjunto o priorizar revisiones humanas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible en el sentido estricto de suites estándar (MMLU, HumanEval, GSM8K). El autor publica únicamente la progresión de métricas de validación y entrenamiento por ronda federada, calculadas sobre los holdouts locales de cada sitio (no sobre el split de test oficial de IMDB):

| Ronda Hub | Ronda FLARE | Val accuracy | Val loss | Train accuracy | Train loss |
|---|---|---|---|---|---|
| round-0001 | 0 | 0,5052 | 0,6918 | 0,7812 | 0,5238 |
| round-0002 | 1 | 0,8090 | 0,4328 | 0,8125 | 0,5259 |
| round-0003 | 2 | 0,8366 | 0,3809 | 0,8125 | 0,3896 |
| round-0004 | 3 | 0,8544 | 0,3408 | 0,8438 | 0,2952 |
| round-0005 | 4 | 0,8544 | 0,3368 | 0,9062 | 0,1985 |

Advertencias del autor sobre las métricas: la ronda 1 evalúa el clasificador inicial sin entrenar (cerca del azar); los valores por ronda son medias ponderadas por muestra de las métricas locales de cada cliente; y el `round-0005` refleja el modelo global entrante antes del último paso de entrenamiento local, sin evaluación posterior a la agregación.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB a precisión completa; con safetensors a fp32 ocupa unos 17,5 MB de pesos (4,39 M × 4 bytes) más activaciones mínimas. En fp16/bf16, en torno a 9 MB de pesos.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM, desde tarjetas de portátil hasta A100/H100. El caso de referencia se ejecutó en dos AMD Radeon AI PRO R9700 con ROCm 7.2, una por sitio simulado.
- Consumer GPU: cabe sobradamente en cualquier GPU de consumo (RTX 3060, RTX 4090, o incluso en CPU).
- Opciones de despliegue: `transformers` (uso documentado), `text-embeddings-inference` (tag del Hub), y por tamaño, cualquier servidor compatible con safetensors (TGI, vLLM) sin requerir optimizaciones.
- Latencia y throughput: no disponible como cifra medida por el autor. Con 4,39 millones de parámetros y secuencias de hasta 256 tokens, la inferencia en CPU es viable en tiempo real para clasificación por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dualstate-ai/quickstart-ds-hub-nvflare | 4,39 M | 256 tokens | MIT | Hugging Face (repo propio) | Fit federado de bert-tiny; tech preview; solo clasificación de sentimiento en inglés |
| prajjwal1/bert-tiny | 4,39 M | 512 tokens (estándar BERT) | MIT | Hugging Face | Modelo base sin ajuste de tareas; el contexto de 256 es una restricción del fine-tuning, no de la arquitectura |
| distilbert-base-uncased | 66 M | 512 tokens | Apache 2.0 | Hugging Face | Mucho mayor; mejor precisión esperada en tareas generales |
| roberta-base | 125 M | 512 tokens | MIT | Hugging Face | Arquitectura RoBERTa; precisión superior en clasificación de texto general |

La comparativa de rendimiento numérica con estos modelos no está disponible en la información proporcionada: el autor no publica resultados sobre el split de test oficial de IMDB ni comparativas frente a modelos de distinto tamaño.

## Limitaciones y advertencias
- Tech preview: el propio autor indica que es un artefacto de demostración de quickstart, no un resultado de benchmark ni un sistema de sentimiento para producción.
- Modelo muy pequeño (2 capas) con precisión de validación de 0,8544 sobre holdouts locales; el rendimiento real sobre datos de dominio distinto será inferior.
- Dominio limitado a reseñas de cine en inglés; no es multilingüe (solo `en`).
- Entradas truncadas a 256 tokens, lo que descarta parte del texto en reseñas más largas.
- Las métricas publicadas no corresponden al test split oficial de IMDB, sino a holdouts locales de los dos sitios simulados.
- Riesgo de alucinación bajo, al tratarse de un clasificador, pero sí hay riesgo de falsos positivos y negativos en sentimiento ambiguo o irónico.
- Licencia MIT: permite uso comercial sin condiciones adicionales; no obstante, la plataforma DualState Hub está en modo sigiloso y las credenciales del SDK pueden requerir solicitud.
- El repositorio no incluye código de entrenamiento completo dentro de Hugging Face; la reproducibilidad depende de la CLI externa de DualState Hub.

## Enlaces
- Hugging Face: https://huggingface.co/dualstate-ai/quickstart-ds-hub-nvflare
- Modelo base: https://huggingface.co/prajjwal1/bert-tiny
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Ejemplo de código (CLI de DualState Hub): https://github.com/dualstate-ai/DualStateHub-CLI/tree/main/examples/quickstart-ds-hub-nvflare
- Run en DualState Hub: https://hub.dualstate.eu/training/runs/run_01mavpbjgn3tczvzmej7757608
- Checkpoint en DualState Hub: `dualstate-ai/quickstart-ds-hub-nvflare-20261227-1`
- Sitio de DualState: https://www.dualstate.ai/
- Lista de espera de DualState Hub: https://hub.dualstate.ai/waitlist
