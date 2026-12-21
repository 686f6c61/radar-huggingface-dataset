# Hooshaai/bert-comp-uniql-compressor-sst2

## Resumen

`bert-comp-uniql-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109,48 M de parámetros) y ajustado sobre GLUE SST-2. El autor, Hooshaai, lo publica como parte del "Compressor Zoo" de la librería NeuralOps, aplicando el compresor `uniql_compressor` (`UniQLCompressor`), que combina truncado SVD conjunto con cuantización uniforme a int8 sobre las matrices U, S y Vt almacenadas en módulos `UniQLinear`.

El checkpoint serializado corresponde al rango k=256, con 24.549.122 parámetros efectivos, una reducción del 77,58 % y una ratio de compresión física de 4,46x, más un adaptador LoRA de curación (r=8, 50 pasos, lr=2e-4) aplicado tras la compresión. La precisión final declarada en SST-2 validation es 75,80 %, frente al 91,63 % del profesor sin comprimir, lo que supone una pérdida de paridad de 15,83 puntos.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible para estudiar el compromiso entre compresión física real de pesos, curación con LoRA y degradación de precisión en tareas de clasificación, con telemetría completa publicada para los rangos k=256, 128, 64 y 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), con capas lineales sustituidas por `UniQLinear` (SVD truncado + cuantización int8) |
| Parametros totales | 24.549.122 en el checkpoint comprimido (base original: 109.483.778; reducción del 77,58 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | Buffers U, S, Vt en int8 (cuantización uniforme integrada en `UniQLCompressor`); no se declaran otros formatos |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder Transformer de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, preentrenado y después ajustado en GLUE SST-2. Sobre ese checkpoint se aplica `uniql_compressor`, un compresor de la familia `low_rank` de NeuralOps que instala módulos `UniQLinear` reales: en lugar de reescribir los pesos comprimidos en matrices densas, almacena los factores U, S y Vt cuantizados a int8. El recuento de parámetros y la huella de memoria bajan aproximadamente según el factor SVD `(out + in) * r / (out * in)`, lo que produce la reducción física del 77,6 % declarada.

El pipeline de evaluación se ejecutó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica una curación LoRA dirigida con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. El checkpoint publicado corresponde a k=256 con curación aplicada (`LoRA Recovery Applied: True`). Para k=128, 64 y 32 la curación no recupera el rendimiento y en varios casos lo empeora respecto al zero-shot.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) en inglés sobre textos de una frase, orientada a GLUE SST-2.
- Generación de logits de clasificación con `BertForSequenceClassification` (num_labels=2) y extracción de la predicción mediante `argmax`.
- Inferencia en CPU o GPU tras reconstruir la topología comprimida con `compress_model` y cargar el state dict con `strict=False`.
- Integración con la API universal de NeuralOps Hub (`load_surgeried_model`) para carga en una línea de modelo y tokenizador.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador encoder puro.
- Capacidad multilingüe limitada al inglés, heredada del vocabulario `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por texto y puede desplegarse en un servicio de clasificación por lotes con un footprint de pesos de 87,7 MB, adecuado para entornos con memoria limitada.
- Filtrado previo en pipelines de moderación o triaje de tickets: clasificar mensajes como positivos o negativos antes de enrutarlos a un humano o a un modelo mayor, aprovechando la reducción de parámetros para ejecutar en CPU.
- Evaluación comparativa de técnicas de compresión: el repositorio publica telemetría de los rangos k=256, 128, 64 y 32, lo que permite reproducir curvas de paridad frente al profesor de 91,63 % y estudiar el efecto de la curación LoRA.
- Docencia e investigación en compresión de modelos: sirve como ejemplo ejecutable de SVD truncado con cuantización int8 y curación LoRA de bajo rango sobre un Transformer estándar.
- Benchmark interno de latencia y memoria: al ser un BERT-base comprimido a ~24,5 M de parámetros, es útil para medir el ahorro real de memoria y el coste de reconstrucción de la topología `UniQLinear` en RTX 3090 o GPUs consumer.
- Prototipado de clasificadores de sentimiento en entornos con restricciones de licencia permisiva: la licencia MIT facilita su incorporación en productos comerciales internos, siempre que se acepte la pérdida de precisión frente al profesor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| bert-comp-uniql-compressor-sst2 (k=256, curado con LoRA) | GLUE SST-2 | validation | Accuracy | 75,80 % |
| Profesor `bert-base-uncased` fine-tuned SST-2 | GLUE SST-2 | validation | Accuracy | 91,63 % |

Evaluación multi-rango publicada en la model card (RTX 3090, 872 muestras de validación):

| Rank (k) | Ratio físico | Parámetros comprimidos | Zero-Shot Acc | Acc curada (LoRA) | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 (checkpoint publicado) | 4,46x | 24.549.122 (-77,6 %) | 60,32 % | 75,80 % | -15,83 % |
| 128 | 4,46x | 24.549.122 (-77,6 %) | 55,05 % | 52,87 % | -38,76 % |
| 64 | 4,46x | 24.549.122 (-77,6 %) | 49,89 % | 51,61 % | -40,02 % |
| 32 | 4,46x | 24.549.122 (-77,6 %) | 53,10 % | 47,59 % | -44,04 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 87,7 MB en disco; en memoria, con 24,5 M de parámetros efectivos y buffers int8, el uso en FP32 ronda los 100-150 MB, y en FP16/BF16 algo menos. No se publican mediciones exactas de VRAM.
- GPU recomendadas: el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe holgadamente en cualquier GPU consumer con 2 GB o más (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga requiere la librería `neuralops` para reconstruir la topología `UniQLinear` antes de cargar el state dict; no se declaran exportaciones a vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF ni safetensors no hay ruta directa a esos motores.
- Latencia y throughput: no se publican datos de latencia ni throughput; el autor solo menciona un presupuesto de 45 segundos para la curación LoRA durante la evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-uniql-compressor-sst2 (k=256) | 24,55 M (comprimido) | No disponible | 75,80 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` fine-tuned SST-2 (profesor) | 109,48 M | 512 tokens (base) | 91,63 % | Apache 2.0 (base) | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` (referencia habitual de la tarea) | 109,48 M | 512 tokens (base) | No disponible en la información proporcionada | Apache 2.0 (base) | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 tokens (base) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa se limita a modelos de la misma categoría (clasificadores BERT en SST-2); no se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que las celdas de precisión de los modelos de referencia quedan como no disponibles.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 75,80 % frente al 91,63 % del profesor, una paridad de -15,83 puntos; no es apto para producción que exija calidad cercana al estado del arte en SST-2.
- La curación LoRA solo es efectiva en k=256; en k=128, 64 y 32 la precisión curada es igual o inferior a la zero-shot, lo que indica que el pipeline de recuperación no escala a rangos bajos.
- El checkpoint no se carga con `transformers` de forma directa: requiere reconstruir la topología `UniQLinear` con `neuralops` y cargar el state dict con `strict=False`, lo que añade una dependencia externa y riesgo de desajustes silenciosos.
- Solo inglés; no hay soporte multilingüe ni de otros idiomas.
- Clasificador binario de sentimiento: no genera texto, no razona y no admite tool calling ni agentes.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero sí riesgo de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas), especialmente tras la compresión.
- Licencia MIT declarada por el autor, con enlace al fichero LICENSE del repositorio NeuralOps; conviene verificar que la licencia del modelo base (`bert-base-uncased`, Apache 2.0) y la del checkpoint comprimido son compatibles para el uso comercial previsto.
- El repositorio tiene 50 descargas y 0 likes en el momento de la consulta; el ecosistema de la librería `neuralops` es poco maduro, lo que supone un riesgo de mantenimiento.
- Los resultados de benchmarks están marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-uniql-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `UniQLCompressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/uniql_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
