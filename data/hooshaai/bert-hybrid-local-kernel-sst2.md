# Hooshaai/bert-hybrid-local-kernel-sst2

## Resumen

`Hooshaai/bert-hybrid-local-kernel-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 millones de parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `hybrid_local_kernel` de la librería NeuralOps. El objetivo es reducir la complejidad operativa de la atención de O(N²) a O(N) u O(N log N) manteniendo una precisión razonable en la tarea SST-2 del benchmark GLUE. Lo desarrolla Mohammad Taha Majlesi bajo la organización Hoosha AI, y se distribuye con licencia MIT.

Su relevancia radica en que demuestra un flujo de destilación de representaciones en caché (sin asignar VRAM al modelo profesor) ejecutado íntegramente en una RTX 3090 de 24 GB en 53,2 segundos y 173 pasos de optimización, alcanzando un 80,85 % de accuracy en la partición de validación de SST-2 (872 muestras) frente al 91,63 % del BERT base original. El repositorio almacena únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo los pesos congelados del BERT base en tiempo de carga mediante código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atención `hybrid_local_kernel` subcuadrática |
| Parametros totales | 110 millones (heredados de `bert-base-uncased`); el repositorio solo almacena los pesos de atención y la cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card; el BERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | Pesos serializados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB); tamaño total del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax estándar de las 12 capas por el mecanismo `hybrid_local_kernel`, que combina atención local con un kernel que reduce la complejidad efectiva a O(N) u O(N log N). La serialización es modular: solo se publican los pesos de atención entrenados y la cabeza de clasificación (`attention_only_fp16`), mientras que el código remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados del BERT base desde el Hub y aplica los parámetros destilados al vuelo.

El entrenamiento emplea el protocolo NeuralOps Cached Representation Distillation, que alinea representaciones del profesor de forma offline para evitar reservar VRAM para el modelo profesor. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (Ampere, Tensor Cores activos) durante 53,2 segundos, con 173 pasos de optimización en dos fases: alineación de subespacio oculto (etapa 1) y KL de logits más entropía cruzada de la tarea (etapa 2). El pico de VRAM fue de 10 983 MB y el throughput efectivo de 26 642,3 tokens/s. No se detallan el número de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Inferencia de secuencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Carga modular mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `load_surgeried_model`.
- Atención subcuadrática con escalado O(N) u O(N log N) para secuencias largas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de producto: el modelo clasifica textos cortos en inglés en positivo o negativo; su ventana de 512 tokens de BERT base permite procesar reseñas de varias frases sin truncar.
- Moderación de comentarios en foros y redes: filtrado binario de tono negativo en flujos de texto en inglés, con despliegue ligero gracias a los ~55 MB de pesos de atención.
- Clasificación de tickets de soporte: etiquetado automático de quejas frente a consultas neutras o positivas en pipelines de atención al cliente.
- Investigación en atención eficiente: banco de pruebas para comparar `hybrid_local_kernel` frente a atención cuadrática en tareas GLUE, con métricas reproducibles (80,85 % de accuracy en SST-2).
- Destilación y experimentación académica: ejemplo funcional del protocolo Cached Representation Distillation ejecutado en una sola GPU consumer de 24 GB.
- Preprocesado de datasets para entrenamiento: etiquetado rápido de grandes corpus en inglés con un modelo de 110 M de parámetros y huella de memoria reducida.
- Evaluación comparativa de mecanismos de atención: referencia para medir la degradación de precisión al sustituir softmax por kernels locales en arquitecturas BERT.

## Benchmarks y rendimiento

Evaluación en la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hybrid_local_kernel`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 51,03 % | 80,85 % | +29,82 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,4659 | Convergida |

Telemetría de entrenamiento (clúster Sharif HPC, RTX 3090 24 GB): 53,2 s de duración, 173 pasos de optimización, 26 642,3 tokens/s de throughput efectivo y 10 983 MB de VRAM pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ronda los 110 M de parámetros en FP16 (~220 MB de pesos) más activaciones; con los ~55 MB de pesos de atención descargados, la huella en disco es mínima.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento documentado usó una RTX 3090 de 24 GB con 10 983 MB de pico.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores con VRAM suficiente para el BERT base.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (26 642,3 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-hybrid-local-kernel-sst2` | 110 M (solo atención y cabeza publicadas) | No disponible (BERT base: 512) | 80,85 % | MIT | Hugging Face (`Hooshaai`) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| Modelos BERT afinados en SST-2 de la comunidad | ~110 M | 512 | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- La accuracy cae 10,78 puntos porcentuales respecto al profesor (80,85 % frente a 91,63 %), por lo que el modelo destilado es claramente inferior en calidad de clasificación.
- El estudiante pre-destilación obtenía un 51,03 % (prácticamente azar), lo que indica que el mecanismo `hybrid_local_kernel` no funciona sin el proceso de destilación.
- Solo soporta inglés y la tarea binaria SST-2; no es un modelo de propósito general.
- Requiere `trust_remote_code=True` y la librería NeuralOps, con código remoto que inicializa pesos desde `bert-base-uncased`; esto implica dependencia de terceros y riesgo de ejecución de código no auditado.
- Los pesos publicados (~55 MB) no son autocontenidos: sin el BERT base subyacente no se puede reconstruir el modelo.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí de errores de etiquetado en dominios distintos de SST-2.
- No se documentan sesgos específicos, aunque hereda los del corpus de entrenamiento de `bert-base-uncased` y de SST-2 (reseñas de películas).
- La licencia MIT permite uso comercial, pero la dependencia de `bert-base-uncased` (Apache 2.0) y del código NeuralOps debe verificarse para producción.
- El repositorio tiene 44 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-hybrid-local-kernel-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
