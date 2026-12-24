# Hooshaai/bert-comp-gptq-sst2

## Resumen
`bert-comp-gptq-sst2` es un checkpoint de clasificación de sentimiento binaria obtenido a partir de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) y ajustado sobre la partición SST-2 de GLUE. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps ("Compressed & LoRA-Healed Model Zoo"), una librería de compresión de modelos que envuelve el motor `GPTQCompressor` bajo la clave de registro `gptq`.

El modelo se distribuye como ejemplo de referencia del rango `k=32` seleccionado por criterio de Pareto en la evaluación multi-rango (`k=256, 128, 64, 32`). En la práctica, el checkpoint no reduce parámetros: mantiene exactamente 109.483.778 parámetros (`1.000x` de ratio de compresión física, 0,0 % de ahorro) y logra un 90,48 % de precisión en la validación de SST-2 frente al 91,63 % del profesor, es decir, una pérdida de paridad de −1,15 puntos.

Su relevancia es metodológica más que de rendimiento: sirve para reproducir el flujo de compresión, serialización y carga de NeuralOps, y para comparar el efecto de distintos rangos de GPTQ sobre una tarea concreta. La librería es `neuralops` (no `transformers` estándar para la reconstrucción de la topología comprimida), lo que condiciona su integración en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, D=768 |
| Parámetros totales | 109.483.778 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (arquitectura base BERT-Base, 512 tokens posicionales) |
| Tipos de cuantización | GPTQ (motor `GPTQCompressor`, clave `gptq`); checkpoint serializado en rango `k=32` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), más `config.json`, `compression_summary.json` y assets de tokenizador (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

Datos adicionales del repositorio: tamaño del repo 0,2 GB, pesos empaquetados 208,9 MB, pipeline `text-classification`, 44 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
La base es `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones con 109.483.778 parámetros, ajustado posteriormente a clasificación de secuencias con `num_labels=2` sobre GLUE SST-2 (sentimiento positivo/negativo). Sobre esa base se aplica el compresor GPTQ de NeuralOps en cuatro rangos evaluados (`k=256, 128, 64, 32`), sin que ninguno de ellos reduzca el recuento de parámetros.

El protocolo de evaluación del zoo se ejecutó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de SST-2 (872 muestras declaradas en la model card). La política interna descrita por el autor aplica un "healing" LoRA de rango `r=8` (50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la cuantización zero-shot degrada más de 2,0 puntos y el ratio físico supera 1,10x. En este checkpoint, el campo de la ficha indica `LoRA Recovery Applied: False` y la precisión zero-shot coincide con la final (90,48 %), por lo que el healing no intervino en los resultados publicados. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Clasificación binaria de sentimiento en inglés sobre frases cortas (etiquetas 0 = negativo, 1 = positivo), heredada del ajuste en SST-2.
- Extracción de representaciones contextuales del encoder BERT, reutilizable para otras tareas de secuencia mediante fine-tuning.
- Inferencia batch sobre tokens con el tokenizador `bert-base-uncased` estándar.
- Compatibilidad con el cargador propio de la librería: `load_surgeried_model` del módulo `neuralops.hub`.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés, ya que el vocabulario y el ajuste son `uncased` en inglés.

## Casos de uso
- Análisis de opiniones en inglés sobre reseñas de producto, tweets o comentarios: el clasificador emite una etiqueta de polaridad por frase, adecuado para pipelines de ingestión con alto volumen y coste de cómputo bajo.
- Monitorización de reputación de marca: puntuación automática de menciones públicas en inglés con agregación por ventana temporal; su tamaño (≈209 MB) permite desplegarlo en CPU o en una GPU de gama media.
- Enrutado previo en un sistema de atención al cliente: clasificar si el mensaje es positivo o negativo antes de decidir la cola o el tono de la respuesta generada por otro modelo.
- Filtrado de datasets para entrenamiento: etiquetar corpus en inglés no anotados y descartar o ponderar ejemplos según polaridad, usando la salida del logit para obtener una puntuación continua.
- Referencia de evaluación de técnicas de compresión: el checkpoint permite validar el flujo de `compress_model` con la clave `gptq` y el rango `k=32`, y comparar contra los rangos `k=256/128/64` descritos en la model card.
- Carga y prueba del hub de NeuralOps: útil como caso mínimo para verificar que `load_surgeried_model` reconstruye la topología y carga el state dict en `strict=False` sin errores.
- Puerta de calidad en experimentos académicos: base rápida para comparar variantes cuantizadas frente al profesor de 91,63 % con el mismo split de validación.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Clasificación de sentimiento | GLUE SST-2 (validación) | Accuracy | 90,48 % |

Comparativa de rangos del zoo, extraída de la tabla de la model card (validación SST-2, 872 muestras, RTX 3090):

| Rango (`k`) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy tras healing | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (−0,0 %) | 90,48 % | 90,48 % | −1,15 % |
| 128 | 1,00x | 109.483.778 (−0,0 %) | 90,48 % | 90,48 % | −1,15 % |
| 64 | 1,00x | 109.483.778 (−0,0 %) | 90,48 % | 90,48 % | −1,15 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (−0,0 %) | 90,48 % | 90,48 % | −1,15 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni métricas de latencia o throughput.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: en torno a 0,9 GB para los pesos (109 M de parámetros) más activaciones; el state dict empaquetado ocupa 208,9 MB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; la evaluación del proyecto se realizó en una NVIDIA GeForce RTX 3090 (24 GB). También cabe en RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Consumer GPU: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB en adelante); también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: la vía documentada es la librería `neuralops` (`compress_model` + carga manual del state dict, o `load_surgeried_model`). No se describe integración con vLLM, TGI, llama.cpp ni Ollama, y el artefacto no está en formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-gptq-sst2` (este) | 109.483.778 | No disponible (base BERT-Base) | 90,48 % (declarado por el autor) | MIT | Hugging Face, librería `neuralops` |
| Profesor declarado (`bert-base-uncased` ajustado en SST-2) | 109.483.778 | No disponible | 91,63 % | MIT (base) | Hugging Face |
| `google-bert/bert-base-uncased` (sin ajustar) | 109.483.778 | 512 tokens | No aplica (no clasificador) | Apache 2.0 en la base | Hugging Face |

No se dispone de datos en la información proporcionada para comparar con otras alternativas de la misma categoría (por ejemplo, RoBERTa o DeBERTa ajustados en SST-2), por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias
- El checkpoint no aporta compresión real: ratio físico 1,00x y 0,0 % de reducción de parámetros, por lo que no debe elegirse esperando ahorro de memoria o de cómputo.
- La precisión publicada (90,48 %) no está verificada (`verified: false` en el model-index) y procede de la propia model card.
- Pérdida de paridad de −1,15 puntos frente al profesor de 91,63 %, según los datos del autor.
- Modelo solo en inglés y limitado a clasificación binaria de sentimiento; no genera texto ni responde preguntas.
- El campo de contexto máximo no está documentado en la información disponible; debe asumirse el límite de la arquitectura base BERT-Base.
- Riesgo de alucinación no aplica como tal, pero sí de clasificaciones erróneas en frases con negación, sarcasmo, dominios especializados o textos fuera de la distribución de SST-2 (reseñas de cine).
- La carga requiere la librería `neuralops` y una reconstrucción explícita de la topología antes de cargar el state dict con `strict=False`; no es un `from_pretrained` estándar de `transformers`.
- El sufijo cuantizado `gptq` no implica necesariamente pesos de 4 bits empaquetados: al no haber reducción de parámetros, conviene verificar el formato real de los tensores antes de asumir beneficios de cuantización.
- El identificador del repositorio citado en los ejemplos de la model card (`tahamajs/bert-comp-gptq-sst2`) no coincide con el ID del repositorio (`Hooshaai/bert-comp-gptq-sst2`); si se copian los fragmentos de código, hay que sustituirlo.
- Licencia MIT declarada, con enlace a la licencia del repositorio NeuralOps; revisar las condiciones de la licencia de la base (`google-bert/bert-base-uncased`) si se redistribuye el modelo.
- Sin soporte documentado de tool calling, agentes ni despliegue en servidores de inferencia estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-gptq-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor GPTQ: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/gptq.py
- Dataset GLUE (configuración SST-2): https://huggingface.co/datasets/nyu-mll/glue
