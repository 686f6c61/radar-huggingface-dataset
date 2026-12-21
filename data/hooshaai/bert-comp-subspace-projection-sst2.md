# Hooshaai/bert-comp-subspace-projection-sst2

## Resumen

`bert-comp-subspace-projection-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por el usuario Hooshaai dentro del proyecto NeuralOps (Compressed & LoRA-Healed Model Zoo). El modelo no es un BERT entrenado desde cero, sino la versión base fine-tuneada en GLUE SST-2 y posteriormente comprimida mediante el motor `SubspaceProjectionCompressor` (familia SVD) de la librería NeuralOps, con un rango de proyección `k=64`, seguido de un proceso de recuperación con LoRA (`r=8`, 50 pasos, `lr=2e-4`).

El resultado físico es un checkpoint de 35.165.954 parámetros frente a los 109.483.778 del BERT-base original, lo que supone una reducción del 67,88 % y un ratio de compresión de 3,113x. La precisión declarada en GLUE SST-2 (split de validación, 872 muestras) es del 76,15 %, frente al 91,63 % del modelo profesor sin comprimir, es decir, una pérdida de paridad de 15,48 puntos porcentuales.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible de una técnica de compresión física de pesos (proyección en subespacios de baja dimensión) combinada con curación LoRA, evaluada en varios rangos (`k=256, 128, 64, 32`) sobre una GPU de consumo (RTX 3090 de 24 GB). El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta D=768), comprimido mediante proyección en subespacios (SVD) y curación LoRA |
| Parametros totales | 35.165.954 (checkpoint comprimido en k=64); base original 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es un state dict de PyTorch (`pytorch_model.bin`) con factores de bajo rango y adaptadores LoRA integrados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch), junto con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con D=768 y 109.483.778 parámetros, fine-tuneado para clasificación binaria de sentimiento sobre GLUE SST-2. Sobre ese checkpoint se aplica `SubspaceProjectionCompressor`, un compresor de la familia SVD que proyecta los pesos en un subespacio de rango `k`, reduciendo físicamente el número de parámetros del modelo. En el rango publicado (`k=64`) el modelo pasa a 35.165.954 parámetros.

Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica una curación LoRA dirigida con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En el rango k=64, la precisión zero-shot era del 51,38 % y tras la curación LoRA sube al 76,15 %. El autor documenta también la evaluación en los rangos k=256, 128 y 32, con precisiones curadas de 50,92 %, 50,92 % y 62,04 % respectivamente, lo que muestra un comportamiento no monótono entre rangos.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el único dataset declarado es `nyu-mll/glue` (configuración `sst2`).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos cortos tipo reseña.
- Inferencia de texto con tokenizador `bert-base-uncased` (vocabulario estándar de BERT en minúsculas).
- Ejecución en CPU o GPU con PyTorch mediante reconstrucción del grafo comprimido y carga del state dict.
- Carga simplificada a través de la API `load_surgeried_model` de NeuralOps Hub.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo asigna una etiqueta binaria de sentimiento a cada texto; su tamaño reducido (35 M de parámetros) permite desplegarlo en entornos con recursos limitados para filtrar opiniones negativas antes de escalarlas a revisión humana.
- Moderación básica de comentarios: como clasificador rápido de polaridad, puede preetiquetar grandes volúmenes de comentarios en inglés y priorizar los negativos para revisión, aunque la precisión del 76,15 % exige umbrales conservadores.
- Enrutamiento de tickets de soporte: en un pipeline de atención al cliente, el modelo puede separar mensajes positivos de negativos para dirigirlos a colas distintas, siempre que el dominio del texto se parezca al de SST-2.
- Benchmark de técnicas de compresión: sirve como referencia reproducible para comparar `subspace_projection` frente a otras técnicas de compresión (cuantización, pruning, destilación) sobre una tarea estándar de GLUE.
- Investigación sobre curación LoRA: el repositorio incluye `compression_summary.json` con telemetría de los rangos k=256, 128, 64 y 32, útil para estudiar la relación entre ratio de compresión y recuperación de precisión.
- Prototipado educativo de despliegue de modelos comprimidos: el script de reconstrucción con `compress_model` y `load_state_dict(strict=False)` documenta el flujo completo de comprimir, serializar y recargar un transformer.
- Evaluación en entornos de borde: con 67,2 MB de pesos, el checkpoint es apto para pruebas de inferencia en dispositivos con poca memoria, aunque su precisión degradada lo desaconseja para producción sin validación adicional.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Modelo / rango | Ratio físico | Parámetros comprimidos (reducción) | Precisión zero-shot | Precisión curada (LoRA) | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| BERT-base profesor | 1,00x | 109.483.778 (0 %) | — | 91,63 % | 0,00 % |
| k=256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 50,92 % | -40,71 % |
| k=128 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 50,92 % | -40,71 % |
| k=64 (publicado) | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 76,15 % | -15,48 % |
| k=32 | 3,67x | 29.857.538 (-72,7 %) | 50,00 % | 62,04 % | -29,59 % |

Evaluación sobre GLUE SST-2, split de validación (872 muestras), realizada en una NVIDIA GeForce RTX 3090 de 24 GB. La métrica declarada en el model-index es accuracy = 76,15 para el checkpoint publicado (k=64).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,2 MB en `pytorch_model.bin`; en FP32 ocupa aproximadamente 140 MB de pesos, y con activaciones para secuencias de 512 tokens el consumo se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor evaluó en una RTX 3090 de 24 GB, pero el modelo cabe holgadamente en GPUs de consumo como GTX 1660, RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con más de 2 GB de VRAM, y también en CPU.
- Opciones de despliegue: PyTorch con la librería NeuralOps (`compress_model` + `load_state_dict`) o la API `load_surgeried_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/bert-comp-subspace-projection-sst2` (k=64) | 35.165.954 | No disponible (base: 512 tokens) | 76,15 % (declarado) | MIT | Hugging Face, librería NeuralOps |
| `google-bert/bert-base-uncased` fine-tuneado en SST-2 (profesor) | 109.483.778 | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, transformers |

La comparación con DistilBERT se incluye por categoría (clasificador de sentimiento en inglés de tamaño reducido), pero no se dispone de datos de benchmarks de ese modelo en la información proporcionada para establecer una comparación numérica.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 15,48 puntos porcentuales respecto al profesor (76,15 % frente a 91,63 %) en el mejor rango; en k=256 y k=128 la precisión curada cae al 50,92 %, cerca del azar, lo que indica que la curación LoRA no es fiable en todos los rangos.
- Comportamiento no monótono: la precisión curada en k=256 y k=128 es inferior a la de k=64, lo que sugiere inestabilidad del proceso de curación; no debe asumirse que un rango mayor implique mejor rendimiento.
- Resultados no verificados: el campo `verified` del model-index es `false`; las cifras proceden del autor y no han sido auditadas de forma independiente.
- Sesgos: no se documentan análisis de sesgo; al derivar de `bert-base-uncased` y de SST-2 (reseñas de películas), hereda los sesgos de dominio y de vocabulario del corpus original.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de clasificaciones erróneas fuera del dominio de reseñas de películas; el modelo no está pensado para textos técnicos, legales o multilingües.
- Idioma: solo inglés; no se declara soporte para castellano ni otros idiomas.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, cuyos términos deben respetarse igualmente.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir el grafo comprimido con `compress_model` antes de aplicar el state dict; no es un checkpoint estándar de `transformers` cargable directamente con `from_pretrained`.
- Advertencia de trazabilidad: el README cita el repositorio `tahamajs/bert-comp-subspace-projection-sst2` mientras que el ID publicado es `Hooshaai/bert-comp-subspace-projection-sst2`; conviene verificar la correspondencia de artefactos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-subspace-projection-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/subspace_projection.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
