# Hooshaai/bert-comp-smoothquant-sst2

## Resumen

`bert-comp-smoothquant-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y publicado por el usuario Hooshaai dentro del proyecto NeuralOps (model zoo de compresión). El modelo aplica el compresor `SmoothQuantCompressor` (cuantización W8A8 con soporte de compressed-tensors) sobre la arquitectura BERT-Base de 12 capas y dimensión oculta 768, con 109.483.778 parámetros totales.

El checkpoint se serializa en el rango de Pareto seleccionado `k=32`, aunque el informe del autor indica que la ratio de compresión física es de 1,00x (0,0 % de parámetros eliminados), por lo que el interés principal del repositorio es metodológico: demuestra un flujo de compresión y evaluación multi-rango (k=256, 128, 64, 32) con métricas de paridad frente al modelo profesor. La precisión declarada en la validación de GLUE SST-2 es de 91,74 %, frente al 91,63 % del profesor.

Es relevante para desarrolladores que evalúan pipelines de compresión de modelos pequeños de clasificación de texto, porque documenta el procedimiento completo (compresión, posible LoRA healing, telemetría y artefactos) en un caso reproducible con BERT-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimensión oculta 768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estándar: 512 tokens según el modelo base, no confirmado en la ficha) |
| Tipos de cuantizacion | SmoothQuant W8A8 (cuantización de pesos y activaciones a 8 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch; no se ofrece GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 109.483.778 parámetros, y se afina para clasificación binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Posteriormente se aplica el compresor `smoothquant` de la librería NeuralOps, que implementa cuantización W8A8 con soporte de compressed-tensors. El checkpoint publicado corresponde al rango `k=32` del barrido de Pareto (k=256, 128, 64, 32), con `LoRA Recovery Applied: False` en ese rango.

La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). Según la model card, cuando la compresión zero-shot degrada la precisión más de 2,0 % junto con una reducción superior a 1,10x, NeuralOps aplica LoRA healing dirigido (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s). En este checkpoint la ratio de compresión física es 1,00x y la reducción de parámetros es 0,0 %, por lo que no se activó el healing y la precisión final coincide con la zero-shot (91,74 %).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos de una sola frase o párrafo corto.
- Generación de logits por secuencia mediante `BertForSequenceClassification`, apta para integrarse en pipelines de inferencia por lotes.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés, heredada del vocabulario `bert-base-uncased`.
- Compatible con el flujo de carga de NeuralOps (`load_surgeried_model`) y con la reconstrucción manual mediante `compress_model` y `load_state_dict`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés con un pipeline estándar de `transformers`, cargando primero la topología comprimida con `compress_model` y después los pesos serializados. Es adecuado por su tamaño reducido y su precisión declarada del 91,74 % en SST-2.
- Moderación de comentarios en foros y redes: se puede desplegar en CPU o GPU de gama media para etiquetar grandes volúmenes de mensajes en inglés, aprovechando la cuantización W8A8 para reducir el coste de inferencia.
- Monitorización de opinión pública en redes sociales: clasificación por lotes de publicaciones en inglés para construir series temporales de polaridad, con latencias bajas propias de un modelo de 109 M de parámetros.
- Enrutado previo en pipelines de atención al cliente: usar la predicción de sentimiento como señal para derivar conversaciones negativas a agentes humanos o a un modelo generativo de mayor tamaño.
- Evaluación comparativa de técnicas de compresión: el repositorio incluye telemetría multi-rango (`compression_summary.json`) que permite reproducir el barrido k=256/128/64/32 y comparar ratios de compresión frente a precisión.
- Investigación académica sobre cuantización W8A8: sirve como referencia reproducible de SmoothQuant aplicado a BERT-Base con métricas de paridad frente al profesor (91,63 % → 91,74 %).
- Filtrado de datos de entrenamiento: etiquetar automáticamente corpus en inglés para construir conjuntos de datos de sentimiento o para depurar datasets antes de entrenar modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 91,74 % |
| Profesor `bert-base-uncased` fine-tuned SST-2 (referencia del autor) | Accuracy | 91,63 % |
| Paridad frente al profesor | Delta | +0,11 % |

Barrido multi-rango declarado en la model card:

| Rango (k) | Ratio físico | Parámetros comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 440 MB para los pesos (109 M × 4 bytes) más overhead de activaciones y tokenizador; en cuantización W8A8 el peso efectivo baja a unos 110 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060 o incluso iGPU con memoria compartida.
- Cabe en GPU de consumo y también en CPU para inferencia por lotes, dado el tamaño del modelo.
- Opciones de despliegue: el flujo documentado usa `transformers` + `neuralops` (reconstrucción con `compress_model` y carga de `pytorch_model.bin`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de clasificación BERT, las alternativas habituales serían TorchServe, FastAPI con `transformers` o `optimum`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-smoothquant-sst2` (este) | 109.483.778 | no disponible | 91,74 % (declarado) | MIT | Hugging Face, librería `neuralops` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 109.483.778 | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` |
| `roberta-base` fine-tuned SST-2 | ~125 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face, `transformers` |

La comparativa se limita a los datos disponibles; no se han incluido cifras de benchmarks de los modelos alternativos que no aparezcan en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint declara una ratio de compresión física de 1,00x (0,0 % de parámetros eliminados): no ofrece ahorro real de memoria ni de cómputo frente al BERT-Base original, pese a estar etiquetado como comprimido.
- La precisión de 91,74 % está marcada como `verified: false` en el model-index; no ha sido verificada de forma independiente.
- Solo soporta inglés; cualquier texto en otro idioma producirá predicciones poco fiables.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio muy distinto a SST-2 (reseñas de películas).
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0; conviene revisar ambas condiciones al redistribuir.
- El formato de pesos es `pytorch_model.bin` (pickle de PyTorch), lo que requiere `torch.load` y no es compatible directamente con ecosistemas como llama.cpp u Ollama.
- La carga requiere reconstruir la topología con `neuralops` antes de aplicar el state dict; no es un `from_pretrained` estándar de `transformers`, lo que añade una dependencia externa al pipeline de producción.
- El repositorio tiene 43 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos específicos más allá de los heredados de BERT-Base y del corpus SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-smoothquant-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor SmoothQuant: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/smoothquant.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
