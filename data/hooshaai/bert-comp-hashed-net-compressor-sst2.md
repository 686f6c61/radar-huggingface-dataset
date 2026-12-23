# Hooshaai/bert-comp-hashed-net-compressor-sst2

## Resumen

`bert-comp-hashed-net-compressor-sst2` es un checkpoint experimental de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) afinado para clasificación de sentimiento en GLUE SST-2 y procesado con el compresor `hashed_net_compressor` de la librería NeuralOps. Lo publica el usuario Hooshaai dentro de un "compressor zoo" cuyo objetivo es evaluar técnicas de compresión de pesos (parameter sharing mediante proyecciones hash pseudoaleatorias, con curación opcional por LoRA) sobre modelos transformer estándar.

El detalle relevante es que el checkpoint empaquetado corresponde al rango `k=32` seleccionado en la frontera de Pareto, pero la compresión física resultante es de 1,00x (0,0 % de parámetros eliminados): el modelo conserva exactamente los 109.483.778 parámetros del BERT-base original y reporta la misma precisión que el profesor de referencia, 91,63 % en la partición de validación de SST-2 (872 muestras). Es, por tanto, una pieza de investigación sobre metodología de compresión más que un modelo desplegable con ventajas de eficiencia demostradas.

Su interés ahora es acotado pero legítimo: sirve como referencia reproducible de una tubería de compresión (configuración, telemetría por rango y script de reconstrucción) para quien evalúe técnicas de compresión de BERT, y como ejemplo de clasificador de sentimiento binario en inglés con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional, 12 capas, D=768), con topología de compresión `hashed_net_compressor` |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite 512 tokens, dato no declarado en la ficha) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica `pytorch_model.bin` en precisión completa; no se declaran variantes GGUF, AWQ, GPTQ ni int8) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |
| Tamano del repositorio | 0,2 GB |
| Libreria | neuralops |
| Pipeline | text-classification |
| Rango de compresion (`k`) | 32 (checkpoint empaquetado) |
| Ratio de compresion fisica | 1,00x (0,0 % de reduccion) |
| LoRA healing aplicado | No (segun la ficha) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder BERT-base sin cambios estructurales: 12 capas, 768 dimensiones ocultas, 109.483.778 parámetros, inicializado desde `google-bert/bert-base-uncased` y adaptado a clasificación binaria de secuencias (`num_labels=2`) mediante una cabeza de clasificación. Sobre esa base se aplica el compresor `hashed_net_compressor` (familia `hashed_net_factory`, marcada como experimental en NeuralOps), que comprime matrices de pesos en una tabla compartida de parámetros mediante proyecciones hash pseudoaleatorias.

El entrenamiento declarado es el ajuste fino sobre GLUE SST-2, con evaluación en la partición de validación de 872 muestras. La ficha describe una evaluación multi-rango en `k = 256, 128, 64, 32` ejecutada físicamente en una NVIDIA GeForce RTX 3090 (24 GB), con una política de curación: si la compresión zero-shot degrada la precisión más de 2,0 puntos porcentuales con una reducción superior a 1,10x, se aplica LoRA de curación con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En los cuatro rangos evaluados no se produjo reducción de parámetros (todos con ratio 1,00x y 109.483.778 parámetros) ni degradación de precisión, por lo que la curación LoRA no llegó a activarse en el checkpoint empaquetado (`LoRA Recovery Applied: False`).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2, ni si hubo RLHF o DPO. Tampoco se describen innovaciones de inferencia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto corto, según el ejemplo de inferencia de la ficha.
- Codificación contextual bidireccional de secuencias en inglés mediante el tokenizador `bert-base-uncased`.
- Reconstrucción programática de la topología comprimida mediante la API de NeuralOps (`compress_model` con `hashed_net_compressor` y `rank=32`) y carga de pesos con `load_state_dict(..., strict=False)`.
- Carga en una línea a través de la API `neuralops.hub.load_surgeried_model` (referenciada en la ficha, truncada en la información disponible).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido: es un clasificador de secuencia, no un modelo generativo.
- Capacidades multilingües: limitadas al inglés (`language: en`).

## Casos de uso

- Clasificación de sentimiento en reseñas o comentarios en inglés: el modelo devuelve directamente la polaridad binaria (0/1) sobre texto corto, que es exactamente la tarea para la que se ajustó en GLUE SST-2 con un 91,63 % de precisión declarada en validación.
- Filtrado previo en pipelines de moderación de contenido: como clasificador ligero de polaridad, puede actuar como primera etapa para priorizar o descartar comentarios antes de un modelo mayor, siempre que el dominio se parezca al de SST-2 (reseñas de cine).
- Enrutado de tickets de soporte en inglés: separar mensajes con tono negativo para escalado humano frente a mensajes neutros o positivos, usando la salida de logits del clasificador.
- Línea base reproducible para investigación en compresión: el repositorio incluye `compression_summary.json` con telemetría de los rangos 256, 128, 64 y 32, lo que permite reproducir la evaluación de Pareto y comparar futuros compresores contra un profesor de 91,63 % de precisión.
- Validación de tuberías de despliegue de NeuralOps: el script de la ficha reconstruye la topología comprimida y carga los pesos con `strict=False`, útil para verificar que un pipeline de compresión y carga funciona de extremo a extremo antes de aplicarlo a modelos mayores.
- Extracción de representaciones para tareas auxiliares en inglés: al conservar la arquitectura y los pesos de BERT-base, los estados ocultos pueden reutilizarse como codificador congelado en clasificación de texto o recuperación, aunque la ficha no documenta evaluaciones en esas tareas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | GLUE SST-2 (config `sst2`) | validation (872 muestras) | 91,63 |

Evaluación multi-rango declarada por el autor (RTX 3090, 24 GB):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 32 (empaquetado) | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,2 GB en disco (unos 209 MB de pesos según la ficha), por lo que la inferencia en FP32 requiere aproximadamente 0,4-0,5 GB de memoria, incluyendo activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; la evaluación del autor se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB), muy por encima de lo necesario.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: la ficha solo documenta la carga mediante PyTorch y la librería `neuralops` (con `transformers.AutoTokenizer` y `BertForSequenceClassification`). No se declaran exportaciones a GGUF, vLLM, TGI, Ollama ni llama.cpp, y el formato `pytorch_model.bin` con topología comprimida no es directamente compatible con esos motores sin reconstruir el modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La ficha menciona un presupuesto de 45 segundos para la curación LoRA, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-hashed-net-compressor-sst2` (este) | 109.483.778 | no disponible | 91,63 % (declarado, no verificado) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` | 109.483.778 | 512 tokens (dato del modelo base, no declarado en la ficha) | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| Clasificadores BERT afinados en SST-2 de terceros | ~110 M | 512 tokens (tipico en BERT-base) | no disponible en la informacion proporcionada | variable | Hugging Face |

La comparación relevante es que este checkpoint no reduce parámetros respecto a `bert-base-uncased` (ratio 1,00x) y declara la misma precisión que su profesor, por lo que su ventaja frente a un BERT-base afinado convencional no está demostrada en la información disponible; su valor diferencial es la trazabilidad de la tubería de compresión de NeuralOps. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no logra ninguna compresión física: 1,00x de ratio y 0,0 % de reducción de parámetros en los cuatro rangos evaluados, por lo que no aporta ahorro de memoria ni de cómputo frente al BERT-base original.
- Los resultados de 91,63 % de accuracy están declarados por el autor con `verified: false`; no hay verificación independiente.
- El modelo está marcado como `experimental` en la taxonomía de NeuralOps y la librería `neuralops` no es un estándar de despliegue ampliamente adoptado; la carga requiere reconstruir la topología comprimida antes de aplicar `load_state_dict(..., strict=False)`, lo que puede ocultar discrepancias de pesos.
- La ficha contiene referencias a un repositorio (`tahamajs/bert-comp-hashed-net-compressor-sst2`) distinto del ID publicado (`Hooshaai/bert-comp-hashed-net-compressor-sst2`), lo que puede provocar errores al copiar los scripts de ejemplo.
- Ámbito muy restringido: clasificación binaria de sentimiento en inglés, afinada en reseñas de cine (SST-2); el rendimiento fuera de dominio (otros géneros textuales, jerga, dominios técnicos) no está documentado.
- Riesgo de sesgo y alucinación: al ser un clasificador, no genera texto, pero puede heredar los sesgos de `bert-base-uncased` y del corpus SST-2; no se documentan análisis de sesgo ni de calibración.
- Sin soporte multilingüe declarado (`language: en`) ni contexto documentado en la ficha.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y las condiciones del repositorio NeuralOps deben respetarse por separado.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita su integración en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-hashed-net-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/hashed_net_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
