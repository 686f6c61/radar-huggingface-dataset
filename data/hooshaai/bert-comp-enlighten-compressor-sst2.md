# Hooshaai/bert-comp-enlighten-compressor-sst2

## Resumen

`bert-comp-enlighten-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` fine-tuneado en GLUE SST-2 y posteriormente comprimido mediante el motor `enlighten_compressor` de la librería NeuralOps. El modelo pertenece al "Compressed & LoRA-Healed Model Zoo" del autor Hooshaai y aplica una combinación de descomposición SVD de bajo rango y dispersión estructurada 2:4 (alineada con fotónica) para reducir el número de parámetros del backbone BERT de 109,5 M a 45,8 M, lo que supone una reducción del 58,2 % y una ratio de compresión física de 2,39x con rango `k=128`.

El checkpoint incluye adaptadores LoRA de "curación" (healing) entrenados tras la compresión para recuperar precisión en la tarea de clasificación de sentimiento binaria (0 = negativo, 1 = positivo). El resultado declarado por el autor es una accuracy de 71,90 % en el split de validación de GLUE SST-2, frente al 91,63 % del profesor original sin comprimir, lo que sitúa la paridad en -19,73 puntos porcentuales.

Es relevante ahora como ejemplo reproducible de una técnica de compresión física de modelos transformer con recuperación mediante LoRA de bajo rango, empaquetada con telemetría de evaluación multi-rango (`k=256, 128, 64, 32`) y pensada para servir de referencia en pipelines de despliegue de modelos ligeros en entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), comprimido con `enlighten_compressor` (SVD de bajo rango + dispersión 2:4) |
| Parametros totales | 45.782.786 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base soporta 512 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` sin cuantización declarada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109,5 M de parámetros) fine-tuneado en GLUE SST-2. Sobre ese checkpoint se aplica el compresor `ENLightenCompressor` de NeuralOps, que combina descomposición SVD de bajo rango con dispersión estructurada 2:4 (denominada "photonic-aligned" en la model card). El rango seleccionado para el checkpoint publicado es `k=128`, lo que produce 45.782.786 parámetros y una ratio de compresión física de 2,391x.

La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). Cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica curación LoRA con `r=8`, 50 pasos y `lr=2e-4` en un presupuesto de 45 segundos. El checkpoint empaquetado corresponde al rango `k=128` con curación LoRA aplicada.

## Capacidades

- Clasificación de sentimiento binaria en inglés (SST-2): etiquetas 0 = negativo, 1 = positivo.
- Inferencia con el tokenizer estándar `bert-base-uncased` (vocabulario sin distinguir mayúsculas).
- Reconstrucción del grafo comprimido mediante la API `compress_model` de NeuralOps antes de cargar el state dict.
- Integración con la librería `neuralops` y con `transformers` (`BertForSequenceClassification`).
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo devuelve una etiqueta binaria de sentimiento por cada texto; su tamaño reducido (45,8 M de parámetros) permite desplegarlo en CPU o en GPU consumer para volúmenes medios de tráfico.
- Filtrado previo en pipelines de moderación de contenido: usar la salida de sentimiento como señal auxiliar para priorizar reseñas negativas antes de una revisión humana.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible de la técnica `enlighten_compressor` con telemetría multi-rango (`k=256, 128, 64, 32`) para comparar curvas de Pareto entre compresión y accuracy.
- Benchmarking de técnicas de curación LoRA: el par zero-shot (52,41 %) frente a curación LoRA (71,90 %) en `k=128` permite medir la eficacia de la recuperación con `r=8` y 50 pasos.
- Prototipado de servicios de análisis de opinión en entornos con VRAM limitada: al ocupar 0,1 GB en el repositorio, cabe en GPUs de gama baja o incluso en inferencia en CPU.
- Evaluación de pipelines NeuralOps en producción: el checkpoint incluye `compression_summary.json` con telemetría de todos los rangos evaluados, útil para validar la integración de la librería en un flujo de despliegue.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 71,90 % |

Evaluación multi-rango reportada en la model card (RTX 3090, 872 muestras de validación):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 56,08 % | -35,55 % |
| 128 (checkpoint publicado) | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 71,90 % | -19,73 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 50,92 % | -40,71 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,11 % | 69,15 % | -22,48 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,1 GB en disco; con 45,8 M de parámetros en fp32 la huella en memoria ronda los 180-200 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), pero el tamaño permite ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la model card solo documenta la carga mediante `transformers` + `neuralops` (`compress_model` y `load_state_dict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la naturaleza del checkpoint (state dict comprimido con factores de bajo rango) exige reconstruir primero la topología con NeuralOps antes de cargar los pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-enlighten-compressor-sst2` (este) | 45,8 M (comprimido) | no disponible | 71,90 % (autor, no verificado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens (estandar BERT) | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a las alternativas mencionadas en la model card (el propio profesor BERT-base y la familia DistilBERT citada como compatible con el compresor). No se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- La accuracy declarada (71,90 %) es sustancialmente inferior a la del profesor (91,63 %); la paridad es de -19,73 puntos porcentuales, por lo que el modelo no es adecuado para producción sensible a la precisión.
- Los resultados de benchmarks están marcados como `verified: false` en el `model-index`; no han sido verificados por un tercero.
- La evaluación multi-rango muestra comportamientos no monótonos: `k=256` con LoRA (56,08 %) rinde peor que `k=128` (71,90 %) y `k=32` (69,15 %), lo que sugiere que la curación LoRA no es estable entre rangos.
- El modelo solo soporta inglés y una única tarea (clasificación de sentimiento binaria en SST-2); no generaliza a otras tareas sin reentrenamiento.
- El checkpoint no se carga con `from_pretrained` estándar: requiere reconstruir la topología comprimida con `compress_model` de NeuralOps antes de `load_state_dict(..., strict=False)`, lo que añade una dependencia de la librería.
- La licencia MIT se aplica al código de NeuralOps enlazado (`github.com/tahamajs/NeuralOps/blob/main/LICENSE`); conviene verificar la compatibilidad con la licencia Apache 2.0 del modelo base BERT.
- No se documentan sesgos específicos del checkpoint; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-enlighten-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/enlighten_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
