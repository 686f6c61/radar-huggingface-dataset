# Hooshaai/bert-flash-attention3-fp8-sst2

## Resumen

`bert-flash-attention3-fp8-sst2` es un checkpoint de clasificación de secuencias derivado de `google-bert/bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `flash_attention3_fp8` de la librería NeuralOps. Lo publica la organización Hooshaai (autor Mohammad Taha Majlesi) y está ajustado a la tarea SST-2 del benchmark GLUE, con etiquetas binarias de sentimiento en inglés.

El modelo se distribuye con serialización modular: solo se suben los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga mediante código remoto (`modeling_neuralops_bert.py`). La arquitectura mantiene los 110 millones de parámetros de BERT-Base y una longitud de contexto de 512 tokens.

Su relevancia es experimental: sirve como referencia reproducible de sustitución de atención cuadrática por mecanismos subcuadráticos (complejidad efectiva O(N) u O(N log N)) con destilación de representaciones en caché, ejecutada íntegramente en una RTX 3090 de 24 GB. No es un modelo de propósito general, sino un banco de pruebas para evaluar el impacto de mecanismos de atención alternativos en clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `flash_attention3_fp8` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); pesos publicados ~55 MB (solo atención y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base) |
| Tipos de cuantizacion | FP16 para los pesos de atención; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) más pesos base descargados de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 12 cabezas de atención, dimensión oculta 768) y reemplaza la atención multi-cabeza estándar por el mecanismo `flash_attention3_fp8` de NeuralOps, que reduce la complejidad operativa de O(N²) a O(N) u O(N log N). El entrenamiento se realizó mediante el protocolo NeuralOps Cached Representation Distillation, con alineación de representaciones en dos etapas: primero alineación de subespacio oculto y después destilación por KL sobre logits más entropía cruzada de la tarea. La caché offline de representaciones del profesor evita asignar VRAM al modelo docente durante la destilación.

Los detalles de entrenamiento reportados son: 226 pasos de optimización, 47,4 segundos de duración total, throughput efectivo de 39.076,1 tokens/s y pico de VRAM de 13.512 MB en una NVIDIA GeForce RTX 3090 (Ampere, Tensor Cores activos), ejecutado en el clúster Sharif HPC. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (salida 0 = negativo, 1 = positivo) sobre secuencias de hasta 512 tokens.
- Extracción de representaciones contextuales mediante el encoder BERT subyacente.
- Atención subcuadrática con escalado O(N) u O(N log N), relevante para secuencias largas dentro del límite de 512 tokens.
- Carga modular: reconstrucción automática de los pesos base congelados desde `bert-base-uncased` y aplicación de los pesos de atención destilados.
- Integración con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y con `transformers` mediante `trust_remote_code=True`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia de hasta 512 tokens con una precisión reportada del 92,78 % en SST-2, adecuada para pipelines de moderación o monitorización de opinión.
- Clasificación de tickets de soporte por tono: permite enrutar quejas frente a consultas neutras o positivas en sistemas de atención al cliente, con inferencia ligera (~55 MB de pesos adicionales sobre BERT-Base).
- Filtrado de retroalimentación en plataformas de contenido: detección rápida de mensajes negativos para priorizar revisión humana.
- Investigación en mecanismos de atención eficiente: banco de pruebas reproducible para comparar `flash_attention3_fp8` frente a atención cuadrática estándar en tareas GLUE.
- Evaluación de técnicas de destilación con representaciones en caché: el checkpoint documenta el protocolo completo (226 pasos, 47,4 s en RTX 3090) como referencia para replicar experimentos.
- Componente de un pipeline de extracción de características: usar las representaciones del encoder para tareas posteriores de clasificación o clustering en inglés.
- Benchmarking de despliegue en hardware consumer: validar latencia y throughput de atención subcuadrática en GPUs de gama alta con 24 GB de VRAM.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 91,63 % | 92,78 % | +1,15 % |
| Entropía cruzada de validación | 0,2428 | Sin calibrar | 0,2560 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110 M de parámetros); los pesos adicionales descargados son ~55 MB. Con el tokenizador y overhead de runtime, el consumo real es inferior a 1 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en una RTX 3090 (24 GB) con pico de 13.512 MB.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere código remoto personalizado.
- Latencia y throughput: no se reportan métricas de inferencia. Durante el entrenamiento se alcanzaron 39.076,1 tokens/s en RTX 3090 con 226 pasos en 47,4 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-flash-attention3-fp8-sst2` (este) | 110 M | 512 | 92,78 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (reportado aquí) | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a la arquitectura base y la tarea; no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés; el rendimiento en otros idiomas no está caracterizado.
- Tarea única: es un clasificador binario de sentimiento SST-2; no genera texto ni resuelve tareas fuera de la clasificación de secuencias.
- Contexto limitado a 512 tokens, heredado de BERT-Base; las ventajas de la atención subcuadrática solo se manifiestan dentro de ese límite.
- Requiere `trust_remote_code=True` y la librería NeuralOps, lo que implica ejecutar código remoto del autor y añade una dependencia no estándar frente a un BERT convencional.
- Los pesos publicados son parciales (~55 MB): la carga depende de descargar `bert-base-uncased` desde Hugging Face, por lo que el despliegue offline requiere preparar ambos artefactos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas); no se documenta evaluación fuera de dominio.
- El modelo tiene 45 descargas y 0 likes en el momento de la ficha; es un artefacto experimental con validación comunitaria limitada.
- La exactitud reportada (92,78 %) procede de una única evaluación sobre 872 muestras de validación; no se reportan intervalos de confianza ni evaluación en el split de test.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia de la librería NeuralOps y del modelo base `bert-base-uncased` (Apache 2.0) en despliegues de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-flash-attention3-fp8-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación de Hoosha AI: enlace truncado en la model card, no disponible completo
