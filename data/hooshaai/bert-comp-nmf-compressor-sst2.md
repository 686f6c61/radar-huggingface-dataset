# Hooshaai/bert-comp-nmf-compressor-sst2

## Resumen

`bert-comp-nmf-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y posteriormente comprimido mediante la técnica `nmf_compressor` (descomposición de matrices no negativas aplicada a las magnitudes de las capas lineales) de la librería NeuralOps. El modelo resultante reduce el número de parámetros de 109,48 M a 67,02 M (un 38,8 % menos, ratio físico de compresión de 1,63x) manteniendo únicamente las capas lineales en forma factorizada de rango bajo `k=256`.

El autor aplica un proceso de "LoRA healing" (adaptadores LoRA de rango 8, 50 pasos, lr=2e-4) para recuperar parte de la precisión perdida tras la compresión: la precisión zero-shot cae al 69,61 % en la validación de SST-2, y tras el healing alcanza el 81,19 %, frente al 91,63 % del profesor original. Es relevante para desarrolladores interesados en pipelines de compresión de modelos transformer con evaluación multi-rango (k=256, 128, 64 y 32), ya que el repositorio incluye telemetría completa (`compression_summary.json`) y el código de reconstrucción del grafo comprimido.

El modelo está pensado como demostración técnica de la técnica de compresión, no como un clasificador de sentimiento listo para producción, dado el delta de -10,44 puntos frente al profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), capas lineales factorizadas con NMF de rango bajo |
| Parametros totales | 67.016.450 (comprimido; profesor original: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de bert-base-uncased; el autor no la declara) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin` sin cuantización declarada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109,48 M de parámetros) afinado en la tarea de clasificación de sentimiento binaria de GLUE SST-2. Sobre ese checkpoint se aplica `NMFCompressor` (familia `low_rank`), que descompone las magnitudes de las capas lineales en factores no negativos de rango bajo preservando el patrón de signo del peso original. En el rango de exhibición `k=256`, el modelo pasa a tener 67,02 M de parámetros (reducción del 38,79 %, ratio de compresión físico de 1,634x).

Tras la compresión se aplica un proceso de "LoRA healing": adaptadores LoRA de rango `r=8`, 50 pasos de entrenamiento con `lr=2e-4` y un presupuesto de 45 segundos, que se activa cuando la caída de precisión zero-shot supera el 2,0 % con una reducción superior a 1,10x. El repositorio incluye la evaluación multi-rango completa (k=256, 128, 64, 32) realizada físicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) con los 872 ejemplos de validación de SST-2. El checkpoint serializado corresponde al rango k=256.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) sobre texto en inglés, salida de 2 logits.
- Generación de texto: no soportada (es un modelo de clasificación, no causal).
- Razonamiento, matemáticas, código: no disponibles en esta variante.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: solo inglés (vocabulario `bert-base-uncased`).
- Capacidad especial: checkpoint comprimido con topología factorizada de rango bajo que requiere reconstruir el grafo mediante `compress_model` antes de cargar los pesos.

## Casos de uso

- **Demostración de compresión de modelos transformer**: el repositorio sirve para reproducir el pipeline `compress_model` con `nmf_compressor` a distintos rangos (k=256, 128, 64, 32) y comparar la curva precisión/compresión sobre SST-2, útil como referencia para investigar técnicas de compresión low-rank.
- **Investigación en "LoRA healing"**: permite estudiar cómo adaptadores LoRA de rango 8 y 50 pasos recuperan precisión tras una compresión agresiva, con telemetría completa en `compression_summary.json`.
- **Prototipado de clasificación de sentimiento en inglés con presupuesto de memoria reducido**: el checkpoint de 67 M de parámetros (289,9 MB) permite ejecutar inferencia de sentimiento binaria en entornos con poca VRAM o CPU, aceptando una precisión inferior (81,19 % frente al 91,63 % del profesor).
- **Benchmark de pipelines de despliegue**: sirve para validar integraciones con la API `neuralops.hub.load_surgeried_model` y comparar el coste de reconstrucción del grafo comprimido frente a cargar un BERT estándar.
- **Evaluación de trade-offs de compresión en producción**: útil para decidir si un ratio de 1,63x con -10,44 puntos de precisión es aceptable en una tarea concreta antes de aplicar la técnica a modelos mayores.
- **Base para fine-tuning ligero sobre datos propios**: al ser un checkpoint comprimido y con adaptadores LoRA, se puede partir de él para ajustar tareas de clasificación binaria en inglés con menos parámetros entrenables.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados físicamente en RTX 3090:

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Precisión zero-shot | Precisión con LoRA healing | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,63x | 67.016.450 (-38,8 %) | 69,61 % | 81,19 % | -10,44 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 51,61 % | 75,92 % | -15,71 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 50,92 % | 78,56 % | -13,07 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,92 % | 76,95 % | -14,68 % |

Precisión del profesor (`bert-base-uncased` afinado en SST-2): 91,63 %.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para los pesos en fp32 (289,9 MB de checkpoint) más el estado de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es ejecutable en CPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4090, GTX 1660 o incluso en CPU.
- Opciones de despliegue: la carga requiere reconstruir la topología con `neuralops.core.compression_pipeline.compress_model` antes de `load_state_dict`; también existe la API `neuralops.hub.load_surgeried_model`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-nmf-compressor-sst2` (k=256) | 67,02 M | No disponible | 81,19 % | MIT | Hugging Face (repo 0,3 GB) |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 tokens (estándar BERT) | 91,63 % | Apache 2.0 | Hugging Face |
| `bert-base-uncased` sin comprimir | 109,48 M | 512 tokens (estándar BERT) | No disponible (requiere fine-tuning) | Apache 2.0 | Hugging Face |

Nota: el contexto de 512 tokens corresponde al estándar de BERT; el autor del checkpoint comprimido no lo declara explícitamente.

## Limitaciones y advertencias

- Caída de precisión de 10,44 puntos frente al profesor (81,19 % vs 91,63 %) en SST-2; no es adecuado para producción sin validación adicional.
- El checkpoint no se carga con `AutoModel` estándar: requiere reconstruir la topología comprimida con `compress_model` antes de `load_state_dict`, lo que añade una dependencia de la librería NeuralOps.
- Solo inglés; no hay soporte multilingüe.
- Solo clasificación binaria de sentimiento; no es un modelo generativo ni de propósito general.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en entradas fuera de distribución o con sarcasmo/negaciones complejas.
- Sesgos heredados de `bert-base-uncased` y del dataset SST-2 (reseñas de películas), no evaluados por el autor.
- Licencia MIT del repositorio, pero el modelo base `bert-base-uncased` es Apache 2.0; conviene revisar la compatibilidad en uso comercial.
- Los resultados de benchmarks están marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.
- El repositorio tiene 54 descargas y 0 likes; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-nmf-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación `NMFCompressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/nmf_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
