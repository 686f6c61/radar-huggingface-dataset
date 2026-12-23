# Hooshaai/bert-comp-residual-svd-compressor-sst2

## Resumen

`bert-comp-residual-svd-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`, 109,48 M de parámetros) ajustado a clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el motor `residual_svd_compressor` de la librería NeuralOps. El autor del repositorio es Hooshaai, y la implementación y licencia MIT proceden del proyecto NeuralOps (`tahamajs/NeuralOps`). El modelo resuelve un problema de eficiencia en inferencia: reduce el tamaño físico del encoder en un 37,6 % (de 109,48 M a 68,34 M de parámetros, ratio de compresión 1,60x) manteniendo una precisión de 80,39 % en la partición de validación de SST-2 tras aplicar un proceso de recuperación con LoRA.

La técnica empleada es una adaptación de bajo rango residual espectral (Res-SVD / Spectral Residual LoRA) que aproxima las matrices de pesos del transformer con factores de rango `k=256`, seguida de un ajuste LoRA (`r=8`, 50 pasos, `lr=2e-4`) para recuperar la precisión perdida por la compresión. El repositorio incluye además telemetría de una evaluación multi-rango (`k=256, 128, 64, 32`) que permite trazar la curva de Pareto entre ratio de compresión y precisión.

Es relevante ahora porque ejemplifica una tendencia práctica en despliegue de modelos: compresión física de pesos con recuperación selectiva mediante adaptadores de bajo rango, aplicada a un encoder pequeño y ampliamente desplegado como BERT-Base, con artefactos listos para cargar en PyTorch y métricas reproducibles de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimensión oculta D=768), comprimido con `ResidualSVDCompressor` (SVD residual de bajo rango) |
| Parametros totales | 68.343.554 (comprimido, `k=256`); base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-Base usa 512 tokens, pero no se declara en la ficha) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 según el estado guardado, no especificado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en formato `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimensión oculta 768 con 109.483.778 parámetros. Sobre ese checkpoint ajustado a SST-2 se aplica el compresor `ResidualSVDCompressor` de NeuralOps, que aproxima las matrices de pesos mediante descomposición en valores singulares con un componente residual de bajo rango. En el rango de exhibición `k=256`, el resultado son 68.343.554 parámetros, lo que supone una reducción del 37,58 % y un ratio de compresión físico de 1,602x.

El proceso de recuperación aplica LoRA con rango `r=8` durante 50 pasos con tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos, activado automáticamente cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en una tarea de clasificación de sentimiento no aplica).

## Capacidades

- Clasificación de sentimiento binaria en inglés (SST-2): salida de dos clases (0 = negativo, 1 = positivo).
- Codificación de texto en inglés mediante el vocabulario estándar de `bert-base-uncased`.
- Inferencia con pesos comprimidos y adaptadores LoRA integrados en el state dict.
- Reconstrucción del grafo comprimido mediante la API de NeuralOps (`compress_model` con `method: "residual_svd_compressor"` y `rank: 256`).
- Carga directa desde el Hub mediante `neuralops.hub.load_surgeried_model`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador de secuencia.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos cortos en inglés con 80,39 % de precisión en SST-2, adecuado para pipelines de moderación o agregación de opiniones donde el coste por inferencia importa más que la precisión máxima.
- Clasificación de comentarios en redes sociales a escala: al ocupar 68,34 M de parámetros (frente a 109,48 M del BERT-Base original), reduce el consumo de memoria y el coste de despliegue en entornos con muchas réplicas.
- Filtrado previo en pipelines de atención al cliente: se puede usar como primera etapa para etiquetar tickets o mensajes como positivos o negativos antes de enrutarlos a un modelo mayor o a un agente humano.
- Evaluación comparativa de técnicas de compresión: el repositorio incluye telemetría multi-rango (`k=256, 128, 64, 32`) que permite reproducir la curva de Pareto y comparar `ResidualSVDCompressor` con otras técnicas de pruning o cuantización.
- Despliegue en hardware con VRAM limitada: el checkpoint de 130,5 MB en disco cabe en GPUs de consumo y en CPU, útil para entornos edge o contenedores con presupuesto de memoria reducido.
- Investigación en adaptación de bajo rango: sirve como referencia reproducible para estudiar la interacción entre compresión SVD y recuperación LoRA en encoders pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Precisión zero-shot | Precisión con LoRA | Diferencia vs. profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,60x | 68.343.554 (-37,6 %) | 60,32 % | 80,39 % | -11,24 % |
| 128 | 2,32x | 47.109.890 (-57,0 %) | 52,75 % | 77,52 % | -14,11 % |
| 64 | 3,00x | 36.493.058 (-66,7 %) | 51,03 % | 75,23 % | -16,40 % |
| 32 | 3,51x | 31.184.642 (-71,5 %) | 51,15 % | 71,33 % | -20,30 % |

Métrica principal del checkpoint publicado: GLUE SST-2 validation accuracy = 80,39 % (split de validación, 872 muestras). Línea base del profesor (BERT-Base sin comprimir ajustado a SST-2): 91,63 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 130,5 MB en disco; en float32 ocupa aproximadamente 273 MB de pesos, y en float16 unos 137 MB, más activaciones y buffers de tokenización. Cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) es suficiente; también funciona en CPU. La evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo no requiere esa capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU.
- Opciones de despliegue: PyTorch con `transformers` más la librería `neuralops` para reconstruir el grafo comprimido; carga directa con `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el formato `pytorch_model.bin` y la dependencia de NeuralOps limitan esas opciones).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-residual-svd-compressor-sst2` (k=256) | 68,34 M (comprimido) | no disponible | 80,39 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` ajustado a SST-2 (profesor) | 109,48 M | 512 tokens (estándar BERT) | 91,63 % | Apache 2.0 | Hugging Face, transformers estándar |
| BERT-Base comprimido con pruning o cuantización estándar | variable | 512 tokens (estándar BERT) | no disponible | variable | variable |

La comparativa se limita al modelo profesor porque la información proporcionada no incluye resultados de otros modelos comprimidos comparables. El checkpoint publicado sacrifica 11,24 puntos de precisión frente al profesor a cambio de un 37,6 % menos de parámetros y un 1,60x de compresión física.

## Limitaciones y advertencias

- Precisión reducida: 80,39 % frente al 91,63 % del profesor, una pérdida de 11,24 puntos que puede ser inaceptable en aplicaciones sensibles a la exactitud.
- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; no se declara soporte multilingüe.
- Tarea única: es un clasificador binario de sentimiento; no sirve para generación, razonamiento, código ni otras tareas.
- Dependencia de NeuralOps: la carga requiere reconstruir el grafo comprimido con la librería `neuralops` antes de aplicar el state dict; no es un checkpoint estándar de `transformers` cargable con `from_pretrained` directamente.
- Sesgos: no se documentan análisis de sesgo; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus de reseñas de películas y del preentrenamiento en inglés.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0 y la librería NeuralOps se distribuye bajo MIT; conviene revisar ambas.
- Verificación: las métricas están marcadas como `verified: false` en el model-index; no han sido verificadas de forma independiente.
- Estado del repositorio: 46 descargas y 0 likes en el momento de la consulta; es un modelo de exhibición de la zoo de NeuralOps, no un modelo ampliamente validado en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-residual-svd-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/residual_svd_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
