# inference-optimization/Qwen3.6-35B-A3B-NVFP4-REAP25

## Resumen

Qwen3.6-35B-A3B-NVFP4-REAP25 es una variante podada del modelo Qwen3.6-35B-A3B en su version cuantizada NVFP4 (W4A4), publicada por el usuario inference-optimization. El modelo aplica la tecnica REAP (router-weighted expert importance, descrita en el paper arXiv:2510.02761) para eliminar el 25% de los expertos enrutados de cada capa MoE del backbone, pasando de 256 a 192 expertos por capa. El checkpoint resultante conserva la cuantizacion NVFP4 original y mantiene intacta la capa MTP (multi-token prediction) del modelo base.

La arquitectura es un transformer MoE (Qwen3_5MoeForConditionalGeneration) con 40 capas MoE en el backbone, 8 expertos activos por token y una capa MTP adicional. El checkpoint final declara 27.048.875.376 parametros reales en safetensors, aunque el nombre comercial hace referencia a 35B (parametros del modelo base sin podar). El objetivo de esta variante es reducir el coste de inferencia y el tamano del checkpoint manteniendo la mayor parte de la calidad del modelo original, algo relevante para despliegues en produccion con restricciones de VRAM.

La informacion disponible no incluye datos sobre el proceso de entrenamiento original, idiomas soportados, licencia ni resultados de benchmarks. La model card se limita a describir el proceso de poda y a remitir a la documentacion de LLM Compressor para los detalles del algoritmo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForConditionalGeneration), 40 capas MoE en backbone + 1 capa MTP |
| Parametros totales | 27.048.875.376 (segun safetensors del checkpoint podado) |
| Parametros activos | 8 expertos por token (sobre 192 expertos retenidos por capa tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), formato compressed-tensors 8-bit |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors), mas archivo model_mtp.safetensors |
| Expertos por capa | 256 en el modelo base, 192 tras la poda (25% de reduccion) |
| Datos de calibracion | RazorCal (2048 muestras, longitud maxima 2048) |
| Algoritmo de poda | REAP (router-weighted expert importance, arXiv:2510.02761) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 40 capas MoE en el backbone, cada una con 256 expertos enrutados y 8 expertos activos por token, mas una capa MTP que se mantiene sin modificar. Sobre este checkpoint se aplico primero una cuantizacion NVFP4 (W4A4, pesos y activaciones en 4 bits con formato NVFP4) y despues una poda estructural de expertos mediante REAP. El proceso de poda calculo la importancia de cada experto ponderando su saliencia por el peso del router, acumulando estadisticas sobre el corpus de calibracion RazorCal (2048 muestras de hasta 2048 tokens) con LLM Compressor en una pasada de solo reporte, y elimino los 64 expertos de menor puntuacion en cada capa del backbone.

La innovacion principal de esta variante no esta en el entrenamiento sino en la compresion: combina cuantizacion de 4 bits (NVFP4) con poda de expertos guiada por router, sin reentrenamiento posterior segun la model card. La capa MTP se conserva intacta, lo que permite mantener las capacidades de decodificacion especulativa del modelo base si el runtime las aprovecha. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Qwen3.6-35B-A3B.
- Generacion de codigo y matematicas (capacidad esperada del modelo base, no verificada en esta variante).
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base (no confirmado en la model card).
- Capacidades de agente y razonamiento multi-turno, sujetas a la ventana de contexto del modelo base (no disponible).
- Decodificacion especulativa mediante la capa MTP conservada sin cambios.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en produccion con VRAM limitada: la poda del 25% de expertos y la cuantizacion NVFP4 reducen el checkpoint a 20,5 GB, lo que facilita servir el modelo en GPUs de 24-48 GB frente al modelo base sin podar.
- Inferencia de alto throughput en vLLM: al ser un checkpoint compatible con compressed-tensors y con soporte de LLM Compressor, puede integrarse en pipelines de serving con vLLM para cargas concurrentes de generacion de texto.
- Servicio de agentes con tool calling: si el modelo base conserva esa capacidad, esta variante puede usarse como motor de agentes en backends con presupuesto de memoria ajustado.
- Generacion de codigo asistida en IDE o CI/CD: el formato safetensors y la cuantizacion W4A4 permiten integrarlo en servidores de inferencia dedicados con latencia reducida respecto al modelo en BF16.
- Experimentacion en investigacion sobre poda de MoE: el checkpoint sirve como referencia reproducible para estudiar el impacto de REAP al 25% de sparsity sobre calidad y throughput.
- Evaluacion comparativa de tecnicas de compresion: util para medir la degradacion de calidad de NVFP4 + REAP frente al modelo base en tareas de razonamiento y generacion.
- Prototipado de asistentes conversacionales multi-turno en entornos con una sola GPU consumer de gama alta, gracias al menor footprint del checkpoint podado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,5 GB solo para pesos en NVFP4; con overhead de activaciones y cache KV se recomienda al menos 24 GB para contextos cortos y 48 GB o mas para contextos largos.
- GPU recomendadas: NVIDIA H100, A100 80GB, L40S o RTX 6000 Ada para produccion; RTX 4090 (24 GB) para inferencia en una sola GPU con contextos moderados.
- Cabe en GPU consumer: si, en RTX 4090, RTX 5090 o GPUs con 24 GB o mas, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: vLLM (soporte de compressed-tensors y NVFP4), LLM Compressor para recalibracion o repoda, y potencialmente TensorRT-LLM si soporta NVFP4. llama.cpp y Ollama no soportan NVFP4 de forma nativa, por lo que requeririan reconversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos por capa | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NVFP4-REAP25 (este) | 27,05B (podado) | 192 (8 activos) | no disponible | NVFP4 W4A4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B-NVFP4 (base) | ~35B | 256 (8 activos) | no disponible | NVFP4 W4A4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (original) | ~35B | 256 (8 activos) | no disponible | BF16/FP16 | no disponible | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que la informacion disponible no incluye especificaciones de alternativas de otros fabricantes ni resultados de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La poda elimina el 25% de los expertos sin reentrenamiento posterior, lo que puede degradar la calidad en dominios poco representados en el corpus de calibracion RazorCal.
- El corpus de calibracion es limitado (2048 muestras de 2048 tokens), por lo que la seleccion de expertos a podar puede no reflejar todos los dominios de uso.
- La cuantizacion NVFP4 W4A4 introduce perdida de precision adicional respecto al modelo en BF16.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen3.6-35B-A3B.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en esta variante.
- Idiomas soportados no confirmados; el comportamiento multilingue puede diferir del modelo base.
- Longitud de contexto no documentada en la model card.
- El checkpoint requiere runtimes con soporte de compressed-tensors y NVFP4 (vLLM principalmente); no es directamente compatible con llama.cpp u Ollama sin conversion.
- Modelo con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- [Hugging Face: inference-optimization/Qwen3.6-35B-A3B-NVFP4-REAP25](https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4-REAP25)
- [Modelo base: inference-optimization/Qwen3.6-35B-A3B-NVFP4](https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4)
- [Paper REAP (arXiv:2510.02761)](https://arxiv.org/abs/2510.02761)
- [Dataset de calibracion RazorCal](https://huggingface.co/datasets/inference-optimization/RazorCal)
- [Documentacion de poda de expertos RAZOR en LLM Compressor](https://github.com/vllm-project/llm-compressor/tree/main/examples/razor_expert_pruning)
- [Repositorio LLM Compressor](https://github.com/vllm-project/llm-compressor)
