# Hooshaai/bert-comp-tt-compressor-sst2

## Resumen

`bert-comp-tt-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y comprimido física­mente con el motor `TTCompressor` (descomposición tensorial en tren) de la librería NeuralOps, publicado por el usuario Hooshaai. El problema que aborda es el de reducir el coste de almacenamiento y cómputo de un encoder BERT estándar (109,48 M de parámetros) mediante compresión estructural, midiendo explí­citamente el compromiso entre ratio de compresión y precisión downstream.

El checkpoint empaquetado corresponde al rango de Pareto `k=256`, que reduce los parámetros a 63,87 M (−41,66 %) para un ratio de compresión físico de 1,714x. Sobre esa base comprimida se aplicó una curación con LoRA (`r=8`, 50 pasos) que eleva la precisión en validación de SST-2 del 71,44 % en zero-shot al 75,69 % final, frente al 91,63 % del modelo profesor original.

Su relevancia es principalmente metodológica: sirve como referencia reproducible de un pipeline de compresión + recuperación de precisión con telemetría multi-rango (`k=256, 128, 64, 32`), útil para equipos que quieran evaluar técnicas de descomposición tensorial antes de adoptarlas en producción. No es un modelo de propósito general listo para desplegar en tareas de alta exigencia: la caída de 15,94 puntos respecto al profesor limita su uso a escenarios donde el ahorro de recursos prime sobre la precisión máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base-uncased: 12 capas, dimensión oculta 768) con capas lineal/Conv1D sustituidas por TTLinearLayer o, en su defecto, SVDLinearLayer |
| Parametros totales | 63.870.722 tras compresión (modelo base original: 109.483.778) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el artefacto es un state dict de PyTorch con factores de bajo rango y adaptadores LoRA integrados) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); tokenizador en formato estándar de BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, afinado previamente en GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese modelo se aplica el compresor `tt_compressor` (clase `TTCompressor`, familia `tensor_decomp`), que reemplaza cada capa `Linear`/`Conv1D` por una `TTLinearLayer` (descomposición en tren tensorial) cuando la descomposición cumple el presupuesto de error; si no lo cumple, recurre a `SVDLinearLayer` y, si ninguna de las dos encaja en el presupuesto, deja la capa sin tocar.

El checkpoint publicado corresponde al rango `k=256` con curación LoRA activada. Según la model card, cuando la compresión zero-shot degrada más de 2,0 puntos de precisión con una reducción superior a 1,10x se aplica un LoRA de rango `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y presupuesto de 45 segundos. La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se dispone de información sobre el volumen de tokens adicionales empleados en la curación ni sobre el dataset completo de entrenamiento del modelo base.

## Capacidades

- Clasificación de texto binaria de sentimiento (positivo/negativo) en inglés, con 2 etiquetas de salida.
- Encoder BERT estándar: produce representaciones contextuales utilizables para tareas derivadas, aunque el checkpoint está ajustado específicamente a clasificación de secuencia.
- Inferencia local en PyTorch con `transformers` y `neuralops`.
- Reconstrucción de la topología comprimida mediante `compress_model` antes de cargar los pesos.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.
- No se ha documentado modo de razonamiento ni capacidades multilingües más allá del inglés.

## Casos de uso

- Clasificación de sentimiento en entornos con memoria limitada: el checkpoint de 121,9 MB permite servir un clasificador binario en dispositivos con poca VRAM o incluso en CPU, a cambio de una precisión inferior a la del BERT-base completo.
- Filtrado de reseñas a gran escala: útil como primera etapa de triaje en pipelines donde se procesan millones de textos y el coste por inferencia pesa más que la precisión absoluta (75,69 % frente al 91,63 % del profesor).
- Investigación en compresión de modelos: sirve como referencia reproducible del compromiso ratio/precisión del `tt_compressor` en los rangos `k=256, 128, 64 y 32`, con resultados publicados para comparar frente a otras técnicas.
- Banchmark interno de pipelines de despliegue: al ser un state dict reconstruible con `compress_model`, permite validar flujos de carga, empaquetado y serialización de modelos comprimidos antes de aplicar la técnica a checkpoints propios.
- Docencia y experimentación educativa: ilustra de forma concreta la descomposición tensorial en tren, la curación con LoRA y el análisis de Pareto en un caso de tamaño manejable.
- Prototipado de clasificadores de opinión en inglés en entornos sin GPU dedicada: con 121,9 MB de pesos puede ejecutarse en portátiles y máquinas de desarrollo estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint publicado, k=256 con LoRA) | 75.69 % |

Evaluación multi-rango publicada en la model card (split de validación de SST-2, 872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision tras LoRA | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 (publicado) | 1,71x | 63.870.722 (−41,7 %) | 71,44 % | 75,69 % | −15,94 |
| 128 | 2,48x | 44.209.922 (−59,6 %) | 67,89 % | 72,59 % | −19,04 |
| 64 | 3,19x | 34.379.522 (−68,6 %) | 50,92 % | 50,92 % | −40,71 |
| 32 | 3,72x | 29.464.322 (−73,1 %) | 49,08 % | 50,92 % | −40,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para lotes pequeños en precisión completa (63,87 M de parámetros en `float32` ≈ 256 MB de pesos, más activaciones y tokenizador); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU de consumo es suficiente; la propia model card reporta las evaluaciones en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo no la requiere.
- Cabe sobradamente en GPUs consumer (GTX 1660, RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos depende de `neuralops` y de la reconstrucción previa de la topología comprimida. La ruta oficial es cargar el modelo base con `transformers`, aplicar `compress_model` con `tt_compressor` y `rank=256`, y cargar el `pytorch_model.bin` con `load_state_dict(strict=False)`.
- Latencia y throughput: no disponibles en la información proporcionada. El presupuesto de 45 segundos mencionado en la model card corresponde a la etapa de curación con LoRA, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | no disponible | 91,63 % (referencia del autor) | Apache 2.0 (no indicada en la información) | Hugging Face |
| `bert-comp-tt-compressor-sst2` (k=256) | 63.870.722 | no disponible | 75,69 % | MIT | Hugging Face |
| `bert-comp-tt-compressor-sst2` (k=128) | 44.209.922 | no disponible | 72,59 % | MIT | No publicado como checkpoint, solo telemetría en la model card |
| `bert-comp-tt-compressor-sst2` (k=64 / k=32) | 34.379.522 / 29.464.322 | no disponible | 50,92 % | MIT | No publicados como checkpoint |

No se dispone de información sobre otros modelos comparables fuera de la familia NeuralOps.

## Limitaciones y advertencias

- Caída de precisión significativa: 75,69 % frente al 91,63 % del modelo base afinado, es decir, 15,94 puntos porcentuales menos. No es adecuado para tareas donde la precisión sea crítica.
- Solo inglés: la model card declara `language: en`; no hay evidencia de rendimiento en otros idiomas.
- Sesgos y alucinaciones: no se ha publicado análisis de sesgos; al ser un clasificador binario no genera texto, pero puede heredar sesgos del dataset SST-2 y del modelo base.
- Limitación de formato: los pesos requieren reconstruir primero la topología con `neuralops` (`compress_model` con `tt_compressor` y `rank=256`) y cargar con `strict=False`; no es un checkpoint estándar de `transformers` que se pueda cargar directamente con `AutoModel`.
- Los rangos `k=64` y `k=32` degradan la precisión hasta ~50,92 %, cerca del azar en una tarea binaria, por lo que no son utilizables en producción.
- La precisión declarada en el `model-index` tiene `verified: false`: es un dato del autor, no validado de forma independiente.
- La licencia MIT del repositorio no cubre necesariamente el modelo base `google-bert/bert-base-uncased`, cuyos términos deben revisarse por separado antes de un uso comercial.
- No hay datos de latencia, throughput ni contexto máximo en la información disponible; cualquier decisión de despliegue debería ir precedida de una prueba propia.
- El número de descargas (38) y de «likes» (0) refleja un uso muy escaso: no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-tt-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/tt_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
