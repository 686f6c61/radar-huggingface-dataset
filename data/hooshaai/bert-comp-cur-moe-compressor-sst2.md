# Hooshaai/bert-comp-cur-moe-compressor-sst2

## Resumen

`bert-comp-cur-moe-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768), comprimido físicamente mediante el motor `cur_moe_compressor` de la librería NeuralOps y ajustado sobre GLUE SST-2. El autor es Hooshaai (la model card referencia el repositorio `tahamajs/NeuralOps`), y el modelo se publica bajo licencia MIT con pesos en formato PyTorch (`pytorch_model.bin`).

El interés de esta ficha no reside en su rendimiento —la precisión declarada en validación SST-2 es del 80,39 %, frente al 91,63 % del profesor sin comprimir—, sino en que documenta un experimento reproducible de compresión de modelos: reduce el número de parámetros un 5,69 % (ratio de compresión físico 1,06x, de 109,48 M a 103,25 M) manteniendo la precisión zero-shot. La model card incluye además una evaluación Pareto multi-rango (k = 256, 128, 64 y 32) que muestra el compromiso entre tasa de compresión y degradación de precisión.

Es relevante como referencia metodológica para quienes investigan compresión low-rank, destilación estructural y recuperación mediante LoRA en modelos Transformer pequeños, no como un clasificador de sentimiento listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (Transformer encoder), 12 capas, dimensión oculta 768 |
| Parametros totales | 103.250.882 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base soporta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en precisión completa (`pytorch_model.bin`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder Transformer de 12 capas y 768 dimensiones de oculta, y se somete a una compresión estructural mediante el compresor `cur_moe_compressor` (familia `low_rank`, clase `cur_moe_factory`) de NeuralOps. La compresión se aplica en el rango de exhibición k = 32, lo que produce una reducción del 5,69 % de parámetros y un ratio de compresión físico de 1,06x. Según la model card, en este rango no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`), de modo que la precisión final de 80,39 % coincide con la evaluación zero-shot.

El procedimiento de evaluación descrito en la model card se ejecutó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). La política de recuperación aplicada en otros rangos es la siguiente: cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un ajuste LoRA dirigido con r = 8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni el uso de RLHF o DPO; el ajuste se realizó sobre GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) mediante `BertForSequenceClassification` con `num_labels=2`.
- Razonamiento y generación de texto: no disponibles; es un modelo exclusivamente de clasificación (encoder sin cabeza generativa).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés, ya que el vocabulario y el ajuste provienen de `bert-base-uncased` y de SST-2.
- Capacidades especiales: no se declaran modo de razonamiento, visión ni audio. El checkpoint incluye factores de bajo rango y buffers de cuantización integrados en el state dict, según la model card.

## Casos de uso

- Investigación en compresión de modelos: sirve como punto de partida reproducible para comparar el compresor `cur_moe_compressor` con otras técnicas (poda, cuantización, destilación) sobre un mismo profesor y un mismo conjunto de evaluación (SST-2).
- Análisis del compromiso precisión-compresión: la tabla Pareto multi-rango (k = 256, 128, 64, 32) permite estudiar cómo varía la precisión al aumentar la tasa de compresión y cuándo la recuperación LoRA compensa la degradación.
- Clasificación de sentimiento en prototipos: con 80,39 % de precisión en SST-2, puede usarse en demos o validaciones internas de pipelines de análisis de opiniones en inglés donde no se exija un umbral de producción.
- Evaluación de pipelines de recuperación LoRA: el checkpoint permite reproducir el flujo de compresión y ajuste descrito en la model card (r = 8, 50 pasos, lr = 2e-4) para validar la infraestructura NeuralOps.
- Integración en entornos de investigación con recursos limitados: al tener 103,25 M de parámetros y un repositorio de 0,2 GB, cabe en GPU de consumo y permite experimentar con compresión sin acceso a clústeres.
- Referencia docente: útil para explicar en cursos o talleres cómo se serializa un modelo comprimido (state dict con factores low-rank) y cómo se reconstruye la topología antes de cargar los pesos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| bert-comp-cur-moe-compressor-sst2 (k=32) | GLUE SST-2, validación | Accuracy | 80,39 % |
| Profesor `bert-base-uncased` ajustado en SST-2 (referencia del autor) | GLUE SST-2, validación | Accuracy | 91,63 % |

Evaluación Pareto multi-rango declarada por el autor (validación SST-2, 872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,40x | 78.026.498 (-28,7 %) | 61,24 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 1,67x | 65.582.850 (-40,1 %) | 61,81 % | 54,47 % (LoRA) | -37,16 % |
| 64 | 1,70x | 64.542.978 (-41,0 %) | 53,67 % | 75,00 % (LoRA) | -16,63 % |
| 32 (checkpoint publicado) | 1,06x | 103.250.882 (-5,7 %) | 80,39 % | 80,39 % | -11,24 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-0,5 GB en fp32 (103,25 M de parámetros) y aproximadamente 0,2-0,25 GB en fp16/bf16, sin contar activaciones; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor evaluó el modelo en una NVIDIA GeForce RTX 3090 (24 GB), aunque no es necesaria para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: la model card documenta la carga mediante `transformers` (`BertForSequenceClassification`) más `neuralops.core.compression_pipeline.compress_model` y la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `pytorch_model.bin` con topología comprimida personalizada dificulta el uso directo de servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-cur-moe-compressor-sst2 (k=32) | 103,25 M | No disponible | 80,39 % (validación, declarado por el autor) | MIT | Hugging Face (Hooshaai) |
| `google-bert/bert-base-uncased` ajustado en SST-2 (profesor del autor) | 109,48 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face (Google) |
| Variantes comprimidas del mismo zoo NeuralOps (k=64, 128, 256) | 64,54 M - 78,03 M | No disponible | 53,67 % - 75,00 % (con LoRA) | MIT | No se indica publicación separada |

No se dispone de datos de otros modelos comparables (por ejemplo, DistilBERT o TinyBERT ajustados en SST-2) en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Degradación de precisión: el checkpoint publicado pierde 11,24 puntos de accuracy frente al profesor del autor (80,39 % frente a 91,63 %), lo que lo hace poco adecuado para producción sin un ajuste adicional.
- Compresión modesta: el ratio de 1,06x (-5,7 % de parámetros) ofrece una ganancia de memoria y cómputo muy limitada en comparación con otras técnicas de compresión.
- Los rangos más agresivos del zoo (k = 64, 128, 256) muestran precisiones entre 50,92 % y 75,00 %, por debajo del azar en algunos casos, lo que sugiere que el procedimiento de recuperación LoRA no estabiliza la compresión en todos los rangos.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar el state dict con `strict=False`; no es un checkpoint estándar de `transformers` y puede fallar en servidores de inferencia convencionales.
- Idioma: solo inglés; el tokenizador `bert-base-uncased` no está optimizado para otros idiomas.
- Sesgos: no se documentan análisis de sesgo; al estar ajustado en SST-2 (reseñas de cine), puede generalizar mal a otros dominios o registros.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en entradas ambiguas o fuera de dominio.
- Licencia MIT: permite uso comercial, pero la model card enlaza la licencia al repositorio `tahamajs/NeuralOps`; conviene verificar las condiciones de la librería subyacente antes de un despliegue comercial.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- La model card cita el repositorio `tahamajs/bert-comp-cur-moe-compressor-sst2`, mientras que el ID del modelo en Hugging Face es `Hooshaai/bert-comp-cur-moe-compressor-sst2`; esta discrepancia puede afectar a los scripts de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-cur-moe-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cur_moe_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
