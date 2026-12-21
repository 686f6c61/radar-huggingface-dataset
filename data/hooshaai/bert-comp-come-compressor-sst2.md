# Hooshaai/bert-comp-come-compressor-sst2

## Resumen

`bert-comp-come-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) y afinado sobre GLUE SST-2. El autor, Hooshaai, lo publica dentro del proyecto NeuralOps como ejemplo de la técnica `come_compressor` (`CoMeCompressor`), un método de compresión de bajo rango que combina "layer shedding" con adaptadores de interpolación de bajo rango entrenables entre capas retenidas no consecutivas.

El checkpoint serializado corresponde al rango Pareto `k=32`, con 97.545.988 parámetros tras la compresión (reducción del 10,90 %, ratio físico 1,122x) y curación posterior mediante LoRA (`r=8`, 50 pasos, `lr=2e-4`). Alcanza un 90,14 % de accuracy en la partición de validación de GLUE SST-2, frente al 91,63 % del modelo profesor sin comprimir (delta de paridad de -1,49 puntos).

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de cuánta precisión se pierde al comprimir un encoder BERT clásico con adaptadores de bajo rango y qué recuperación aporta un ajuste LoRA ligero. No es un modelo de propósito general ni un LLM generativo, sino un clasificador binario de sentimiento con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, dimensión oculta 768; topología comprimida con `come_compressor` (layer shedding + puentes de bajo rango) |
| Parametros totales | 97.545.988 (checkpoint comprimido, `k=32`); base original `bert-base-uncased`: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos serializados en `pytorch_model.bin`, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json` y `compression_summary.json`; tokenizador estándar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer bidireccional de 12 capas y 768 dimensiones ocultas. Sobre ese backbone se aplica el compresor `come_compressor` de la librería NeuralOps (`neuralops/compression/low_rank/come_compressor.py`), que elimina capas ("layer shedding") e inserta adaptadores de interpolación de bajo rango entrenables entre las capas retenidas no consecutivas. Los parámetros de configuración del compresor incluyen `rank` (rango estilo SVD), `target_layers` (número objetivo de capas tras el shedding) y `sparsity` (por defecto 0,10).

El autor evaluó cuatro rangos (`k=256, 128, 64, 32`) sobre la partición de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresión zero-shot degradaba la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplicaba "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s). El checkpoint publicado corresponde a `k=32` con curación LoRA aplicada (`LoRA Recovery Applied: True`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO (en un clasificador BERT no es esperable).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos tipo reseña.
- Inferencia de una sola pasada con `BertForSequenceClassification` (2 etiquetas).
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificación multi-paso.
- Capacidad multilingüe limitada al inglés (`bert-base-uncased`).
- No dispone de modo "thinking" ni de etiquetas think.
- Requiere reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar los pesos serializados.

## Casos de uso

- Clasificación de reseñas de producto o películas en inglés: el modelo asigna una probabilidad de sentimiento positivo/negativo a cada texto; su tamaño reducido (97,5 M de parámetros) permite desplegarlo en CPU para volúmenes moderados.
- Moderación de comentarios en foros anglófonos: filtrado previo de mensajes potencialmente negativos antes de pasar a un revisor humano, aprovechando la baja latencia de un encoder BERT.
- Análisis de encuestas de satisfacción (NPS, CSAT) con respuestas abiertas cortas en inglés: agregación de polaridad por lote para informes periódicos.
- Monitorización de redes sociales en inglés: pipeline de streaming que clasifica menciones de marca en tiempo casi real con un modelo de 186,2 MB.
- Benchmark de compresión de modelos: uso como referencia reproducible para comparar técnicas de pruning, destilación o cuantización frente a `come_compressor` con `k=32`.
- Investigación sobre LoRA healing: base para estudiar cuánto recupera un ajuste LoRA corto tras una compresión agresiva de bajo rango.
- Servicio de clasificación en entornos con recursos limitados: al caber en GPU de consumo (RTX 3090, 24 GB) y en CPU, es apto para dispositivos edge o contenedores pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados):

| Modelo / configuración | Ratio físico | Parámetros comprimidos | Accuracy SST-2 val |
|---|---:|---:|---:|
| Profesor (`bert-base-uncased` afinado) | 1,00x | 109.483.778 | 91,63 % |
| `come_compressor` `k=256` | 1,04x | 104.928.003 (-4,2 %) | 91,40 % |
| `come_compressor` `k=128` + LoRA | 1,12x | 97.619.716 (-10,8 %) | 89,56 % |
| `come_compressor` `k=64` + LoRA | 1,12x | 97.570.564 (-10,9 %) | 89,33 % |
| `come_compressor` `k=32` + LoRA (checkpoint publicado) | 1,12x | 97.545.988 (-10,9 %) | 90,14 % |

Para `k=32`, la accuracy zero-shot fue 84,63 % y tras LoRA healing pasó a 90,14 %, con una paridad frente al profesor de -1,49 puntos. La evaluación se realizó sobre la partición de validación de GLUE SST-2 (872 muestras) en una RTX 3090. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 186,2 MB en `pytorch_model.bin` (FP32), por lo que la inferencia cabe con holgura en cualquier GPU con 1-2 GB libres; en CPU también es viable para lotes pequeños.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 3090, RTX 4090) o profesional (A100, H100) sin necesidad de memoria alta; el autor evaluó en RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM; también en CPU.
- Opciones de despliegue: `transformers` + `neuralops` (reconstrucción obligatoria con `compress_model` antes de cargar pesos); no se publican variantes GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el presupuesto de LoRA healing fue de 45 s, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 val (accuracy) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Hooshaai/bert-comp-come-compressor-sst2` (`k=32`) | 97,5 M | no disponible (base: 512) | 90,14 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor del autor) | 109,5 M | 512 | 91,63 % | Apache-2.0 (base) | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | ~92,7 % (referencia pública) | Apache-2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | ~91,3 % (referencia pública) | Apache-2.0 | Hugging Face |

La comparativa con `textattack/bert-base-uncased-SST-2` y `distilbert-base-uncased-finetuned-sst-2-english` usa cifras de referencia públicas no incluidas en la información proporcionada; conviene verificarlas antes de citarlas. Frente a DistilBERT, el checkpoint de Hooshaai tiene más parámetros (97,5 M frente a 66,9 M) pero menor ratio de compresión efectivo; su interés está en demostrar el método `come_compressor` más que en superar a los clasificadores SST-2 estándar.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y del corpus SST-2 (reseñas de películas), por lo que puede degradarse en dominios distintos (opiniones de productos, redes sociales, textos técnicos).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con confianza alta en textos ambiguos, sarcásticos o fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés; no se especifica la longitud máxima efectiva tras la compresión (el base admite 512 tokens).
- Restricción de licencia: MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache-2.0; conviene revisar ambas.
- Caveat de producción: el checkpoint no se carga con `AutoModelForSequenceClassification.from_pretrained` directamente; es necesario reconstruir la topología comprimida con `neuralops` y cargar el `state_dict` con `strict=False`, lo que añade dependencia de una librería poco extendida.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El repositorio tiene 63 descargas y 0 likes; no hay evidencia de adopción ni mantenimiento continuado.
- El ID del repositorio en el ejemplo de la model card (`tahamajs/bert-comp-come-compressor-sst2`) difiere del ID real (`Hooshaai/bert-comp-come-compressor-sst2`), lo que puede causar errores al copiar el código de ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-come-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/come_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
