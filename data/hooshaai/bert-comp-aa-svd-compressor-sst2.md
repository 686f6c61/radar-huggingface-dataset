# Hooshaai/bert-comp-aa-svd-compressor-sst2

## Resumen

`bert-comp-aa-svd-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y comprimido físicamente mediante el compresor `aa_svd_compressor` (`AASVDCompressor`, Activation-Aware SVD) de la librería NeuralOps, desarrollada por Hooshaai (el código de la librería se aloja en el repositorio `tahamajs/NeuralOps`). El modelo resuelve un problema de eficiencia: reducir el número de parámetros de un encoder BERT de clasificación de sentimiento sin reentrenar desde cero, aplicando descomposición SVD sensible a activaciones sobre las matrices de peso.

El checkpoint publicado corresponde al rango `k=256`, con 100.058.882 parámetros frente a los 109.483.778 del BERT-base original (reducción del 8,61 %, ratio de compresión físico de 1,094x). La precisión declarada en validación de SST-2 es del 90,14 %, frente al 91,63 % del modelo profesor, lo que supone una pérdida de paridad de 1,49 puntos porcentuales. En este rango no se aplicó recuperación con LoRA.

Su relevancia práctica es doble: por un lado, sirve como referencia reproducible de compresión de modelos de clasificación con un impacto medido en precisión; por otro, documenta una evaluación multi-rango (`k=256, 128, 64, 32`) que muestra dónde deja de ser viable la compresión agresiva en BERT-base. El modelo es únicamente de clasificación de texto en inglés y su licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta 768) con compresión Activation-Aware SVD |
| Parametros totales | 100.058.882 (comprimido, k=256); base sin comprimir: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es un state dict en PyTorch (`pytorch_model.bin`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch) |
| Tarea | Clasificación de texto (sentimiento binario, 2 etiquetas) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de ajuste | GLUE SST-2 (`nyu-mll/glue`, configuración `sst2`) |
| Librería | `neuralops` |
| Tamano del repositorio | 0,2 GB (pesos serializados: 191,0 MB) |
| Rango de compresion | `k=256` (ratio físico 1,09x, reducción del 8,6 %) |
| LoRA healing aplicado | No (en el rango k=256) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder BERT-base con 12 capas y dimensión oculta de 768, inicializado desde `google-bert/bert-base-uncased` y ajustado para clasificación de secuencias con dos etiquetas (negativo/positivo) sobre GLUE SST-2. Sobre ese modelo se aplica `AASVDCompressor`, un operador de compresión basado en SVD sensible a activaciones (Activation-Aware SVD): en lugar de truncar las matrices de peso por su norma, pondera los factores singulares según la importancia de las activaciones observadas, de modo que el truncamiento a rango `k` minimiza la perturbación funcional de la capa.

El procedimiento de NeuralOps evalúa físicamente cada rango en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, se activa un ajuste LoRA de recuperación con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=256` publicado no fue necesario aplicar LoRA: la precisión zero-shot (90,14 %) coincide con la final. En rangos más agresivos, el ajuste LoRA no logró recuperar la precisión: `k=128` pasó de 84,98 % zero-shot a 69,95 % tras LoRA, y `k=64` de 71,79 % a 49,08 %. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binario en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos cortos, típicos de reseñas.
- Generación de logits y predicción de clase mediante `BertForSequenceClassification`; no es un modelo generativo.
- Inferencia sobre secuencias tokenizadas con el vocabulario `bert-base-uncased` (tokenizador estándar incluido en el repositorio).
- Compatibilidad con el pipeline `text-classification` de Hugging Face.
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstruyendo la topología comprimida con `compress_model` antes de cargar el state dict.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o servicios: el modelo clasifica textos cortos en inglés con una precisión declarada del 90,14 % en SST-2, suficiente para monitorización de opiniones a escala con un coste de inferencia reducido respecto al BERT-base completo.
- Moderación de comentarios y detección de tono negativo: al ser un encoder pequeño (100 M de parámetros) y con licencia MIT, puede desplegarse en servicios de moderación que necesitan baja latencia y no requieren generación de texto.
- Clasificación por lotes en pipelines de datos: el formato de state dict en PyTorch permite integrarlo en jobs de procesamiento offline para etiquetar grandes volúmenes de reseñas o tickets sin GPU de gran memoria.
- Componente de un sistema de enrutamiento de tickets de soporte: la salida binaria de sentimiento puede alimentar reglas de priorización (por ejemplo, escalar tickets negativos) junto a otros clasificadores especializados.
- Referencia para investigación en compresión de modelos: el repositorio incluye `compression_summary.json` con la telemetría de los rangos `k=256, 128, 64, 32`, lo que permite reproducir y comparar curvas de Pareto de compresión SVD en BERT-base.
- Validación de técnicas de recuperación con LoRA: los resultados publicados (degradación severa en `k=128` y `k=64` pese al ajuste LoRA) sirven como caso de estudio para evaluar cuándo el ajuste LoRA no compensa una compresión demasiado agresiva.
- Base para destilación o cuantización posterior: al ser un checkpoint compatible con `BertForSequenceClassification`, puede cargarse y cuantizarse o destilarse hacia modelos más pequeños manteniendo la interfaz estándar de transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Dataset / Split | Metrica | Valor |
|---|---|---|---|
| bert-comp-aa-svd-compressor-sst2 (k=256) | GLUE SST-2, validation | Accuracy | 90,14 % |
| Profesor BERT-base SST-2 (referencia del autor) | GLUE SST-2, validation | Accuracy | 91,63 % |
| Diferencia de paridad | GLUE SST-2, validation | Accuracy | -1,49 pp |

Evaluación multi-rango publicada por el autor (RTX 3090, 872 muestras de validación de SST-2):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 (publicado) | 1,09x | 100.058.882 (-8,6 %) | 90,14 % | 90,14 % | -1,49 pp |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 84,98 % | 69,95 % | -21,68 pp |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 71,79 % | 49,08 % | -42,55 pp |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 47,82 % | 50,92 % | -40,71 pp |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 100 M de parámetros en fp32, los pesos ocupan aproximadamente 0,4 GB; el pico de memoria de inferencia con batches pequeños se sitúa típicamente por debajo de 1 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: el autor evaluó la compresión en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes.
- Cabe en GPU consumer: sí, con amplio margen; el tamaño del repositorio es de 0,2 GB y los pesos serializados de 191,0 MB.
- Opciones de despliegue: carga mediante `transformers` reconstruyendo la topología con `compress_model` de NeuralOps y cargando `pytorch_model.bin` con `strict=False`; también mediante la API `load_surgeried_model` de NeuralOps. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, ya que el checkpoint no está en formatos GGUF ni safetensors estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE SST-2 (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-aa-svd-compressor-sst2 (k=256) | 100.058.882 (comprimido) | No disponible (base: 512 tokens) | 90,14 % (declarado por el autor) | MIT | Hugging Face, librería `neuralops` |
| google-bert/bert-base-uncased (profesor SST-2) | 109.483.778 | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` |
| BERT-base sin comprimir (referencia de parámetros) | 109.483.778 | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita al propio modelo base y al profesor declarado por el autor; no se dispone de datos de otros compresores o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está ajustado y evaluado para clasificación de sentimiento binario en inglés sobre SST-2; no es un modelo generativo ni multilingüe.
- La precisión declarada (90,14 %) procede del model-index del autor y figura como no verificada (`verified: false`); no hay evaluación independiente.
- La compresión a `k=256` introduce una pérdida de 1,49 puntos porcentuales frente al profesor (91,63 %); en rangos más agresivos la degradación es severa (por debajo del 70 % en `k=128` y `k=64`), por lo que no conviene reducir más el rango sin revalidar la tarea.
- El ajuste LoRA de recuperación empeoró la precisión en los rangos `k=128` y `k=64` según los datos del autor; no debe asumirse que LoRA healing compense compresiones agresivas.
- La carga requiere reconstruir la topología comprimida con NeuralOps (`compress_model`) antes de aplicar el state dict con `strict=False`; no es un checkpoint plug-and-play con `AutoModel` estándar.
- No se documentan sesgos específicos, tasas de alucinación (no aplica a un clasificador), ni compatibilidad con formatos de despliegue habituales como GGUF o vLLM.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0; conviene revisar las condiciones de ambos al redistribuir.
- El repositorio tiene un uso muy bajo (39 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de mantenimiento continuado más allá de la actualización de diciembre de 2026.
- El README cita el repositorio `tahamajs/bert-comp-aa-svd-compressor-sst2` mientras que el ID del modelo es `Hooshaai/bert-comp-aa-svd-compressor-sst2`; hay que verificar la ruta correcta antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-aa-svd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor AASVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/aa_svd_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
