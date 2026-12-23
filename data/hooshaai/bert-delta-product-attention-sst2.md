# Hooshaai/bert-delta-product-attention-sst2

## Resumen

`Hooshaai/bert-delta-product-attention-sst2` es un modelo de clasificación de texto en inglés derivado de `bert-base-uncased` en el que las 12 capas de atención multi-cabeza estándar se han sustituido por el mecanismo `delta_product_attention`, una atención subcuadrática implementada en la librería NeuralOps. Lo desarrolla Hooshaai (Mohammad Taha Majlesi) y se publica con licencia MIT y código personalizado (`trust_remote_code`).

El modelo se ha destilado sobre la tarea SST-2 del benchmark GLUE (análisis de sentimiento binario) mediante un protocolo de destilación en dos etapas con caché offline de representaciones, ejecutado en una RTX 3090. Su relevancia es fundamentalmente experimental: sirve como banco de pruebas reproducible para evaluar si una atención subcuadrática puede sustituir a la atención estándar de BERT sin reentrenar desde cero.

El resultado publicado es, sin embargo, muy limitado: la precisión en la partición de validación de SST-2 (872 muestras) es del 49,08 %, idéntica a la del estudiante antes de la destilación y muy por debajo del 91,63 % del profesor. El modelo no es, por tanto, apto para uso en producción tal como está.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atención `delta_product_attention` subcuadrática en lugar de MHA estándar |
| Parametros totales | ~110 M (heredados de `bert-base-uncased`; no se indica recuento exacto en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor estándar de BERT-base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (repo de 0,5 GB); no se indica si hay safetensors o GGUF |

## Arquitectura y entrenamiento

La arquitectura parte de `google-bert/bert-base-uncased` y reemplaza los 12 bloques de Multi-Head Attention por `delta_product_attention`, un mecanismo de atención subcuadrática de la librería NeuralOps. El modelo se carga con `trust_remote_code=True` o mediante la API de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`), lo que implica que la implementación de la atención viaja con el código del repositorio.

El entrenamiento consiste en una destilación de conocimiento sobre GLUE SST-2 con el protocolo "NeuralOps 2-Stage Cached Representation Distillation": etapa 1 de alineamiento de representaciones ocultas (coseno + MSE de subespacio) y etapa 2 de KL sobre logits de secuencia más entropía cruzada de la tarea. Se ejecutó en una RTX 3090 de 24 GB (clúster HPC Sharif), con 10 pasos de destilación, 69,5 s de duración, 1178,4 tokens/s de throughput y un pico de VRAM de 13 512 MB. El protocolo presume de "Zero Teacher VRAM" gracias al almacenamiento en caché offline de las representaciones del profesor. No se detallan el número de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) en inglés, con salida de logits de dos clases.
- Codificación de secuencias en inglés hasta 512 tokens (límite estándar de BERT-base).
- Atención subcuadrática experimental como sustituto de la atención estándar, útil para estudiar eficiencia computacional.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no disponible: solo inglés.
- El rendimiento efectivo en la tarea es equivalente al azar (49,08 % de precisión en un problema binario), por lo que las capacidades prácticas de clasificación son nulas en el estado publicado.

## Casos de uso

- Investigación sobre atención subcuadrática: el modelo sirve como punto de partida reproducible para comparar `delta_product_attention` frente a MHA estándar en un backbone BERT-base con el mismo presupuesto de parámetros.
- Reproducción de experimentos de destilación: el protocolo de dos etapas con caché offline de representaciones y los telemetraje de hardware (VRAM, throughput, pasos) permiten replicar el pipeline en una GPU de consumo.
- Banco de pruebas para integración con NeuralOps: validar la carga de pesos "quirúrgicos" mediante `load_surgeried_model` y el flujo `trust_remote_code` en Hugging Face Transformers.
- Estudio de fallos de destilación: el caso (precisión sin mejora tras 10 pasos de KD) es un ejemplo documentado de destilación insuficiente que puede usarse para analizar curvas de pérdida y currículos de alineamiento.
- Evaluación de eficiencia de atención: medir latencia y memoria de `delta_product_attention` frente a MHA en secuencias de hasta 512 tokens, aunque no se publican cifras de inferencia.
- Docencia y formación: ejemplo práctico de sustitución de bloques de atención en un transformer preentrenado y de publicación de modelos con código personalizado en el Hub.
- No se recomienda su uso en atención al cliente, análisis de sentimiento en producción ni ningún escenario donde se requiera precisión real, dado el 49,08 % de acierto.

## Benchmarks y rendimiento

Evaluación publicada en la partición de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (BERT-base) | Estudiante pre-KD | Modelo destilado | Delta vs pre-KD |
|---|---:|---:|---:|---:|
| Precision SST-2 | 91,63 % | 49,08 % | 49,08 % | +0,00 % |
| Perdida de validacion | 0,2428 | No disponible | 0,7012 | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en fp32 para el checkpoint completo (repo de 0,5 GB); en fp16/bf16 aproximadamente 0,25 GB, más overhead de activaciones para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; el entrenamiento de destilación se realizó en una RTX 3090 de 24 GB con un pico de 13 512 MB.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` o la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no se especifica (no hay GGUF publicado).
- Latencia y throughput: durante la destilación se registraron 1178,4 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/bert-delta-product-attention-sst2 | ~110 M | 512 | 49,08 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | ~110 M | 512 | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| Modelos BERT-base afinados en SST-2 habituales | ~110 M | 512 | ~92-94 % (valores típicos de la literatura, no verificados en esta ficha) | Variable | Hugging Face |

La comparativa se limita al profesor y a los BERT-base afinados en SST-2; no se dispone de datos de otros modelos con atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión de 49,08 % en SST-2, equivalente a clasificación aleatoria en un problema binario; el modelo no ha aprendido la tarea tras 10 pasos de destilación.
- La pérdida de validación destilada (0,7012) es casi tres veces la del profesor (0,2428), lo que confirma el fallo de ajuste.
- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto limitada a 512 tokens (valor estándar de BERT-base, no confirmado explícitamente en la model card).
- Requiere `trust_remote_code=True` o la librería NeuralOps, lo que implica ejecutar código personalizado del autor; conviene auditar el repositorio antes de usarlo.
- No se documentan sesgos, pero al derivar de `bert-base-uncased` y entrenarse solo en SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación no aplica directamente (es un clasificador, no un generador), pero sí hay riesgo de predicciones sin sentido dadas las métricas.
- Licencia MIT: permite uso comercial, aunque el estado del modelo lo desaconseja.
- No se publican formatos de cuantización ni pesos GGUF, lo que limita el despliegue en entornos ligeros.
- Los enlaces de la model card apuntan a `tahamajs/bert-delta-product-attention-sst2` en lugar de `Hooshaai/bert-delta-product-attention-sst2`; conviene verificar cuál es el identificador canónico antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-delta-product-attention-sst2
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
