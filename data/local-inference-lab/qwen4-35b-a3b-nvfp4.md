# local-inference-lab/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicado por el colectivo local-inference-lab. No se trata de un modelo entrenado desde cero, sino de una destilación con reconocimiento de cuantización (quantization-aware distillation, QAD) realizada en formato mixto NVFP4/MXFP8 con la herramienta ModelOpt de NVIDIA. El objetivo es reducir el peso del modelo de BF16 a aproximadamente 32 GiB sin degradar en exceso la calidad respecto al profesor original.

El modelo base conserva la arquitectura Qwen4 MoE: 40 capas de decodificador, 256 expertos enrutados por capa con 8 activos más 1 compartido, atención híbrida Gated DeltaNet / Qwen Sparse Attention, hiperconexiones residuales de 4 flujos y un codificador de visión. El checkpoint es multimodal (image-text-to-text) y está pensado para servir en entornos con GPUs de memoria limitada.

Es relevante ahora porque demuestra una ruta práctica para desplegar un MoE multimodal de gran tamaño en hardware de inferencia moderno con FP4, aunque el propio autor lo marca explícitamente como un artefacto experimental en progreso, sin evaluación completa de benchmarks downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, 40 capas, 256 expertos enrutados + 1 compartido, hiperconexiones residuales de 4 flujos, 1 capa MTP, codificador de visión |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 8 expertos enrutados + 1 compartido por capa (no se detalla el recuento exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (group_size=16), MXFP8 (group_size=32), W4A16_NVFP4, BF16, FP32 en pesos auxiliares |
| Idiomas soportados | no disponible (el dataset de destilación incluye pools multilingües) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt MIXED_PRECISION, 9 shards, 31,95 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas de decodificador y 256 expertos enrutados por capa (8 activos más 1 compartido). Incorpora atención híbrida que combina Gated DeltaNet con Qwen Sparse Attention, hiperconexiones residuales de 4 flujos, tablas PLE (probabilistic lookup embeddings) de n-gramas en la capa 2, un codificador de visión y una capa MTP (multi-token prediction) para decodificación especulativa. El checkpoint cuantizado mantiene esta arquitectura sin cambios.

El proceso de entrenamiento es una destilación QAD desde el profesor BF16 Qwen/Qwen4-35B-A3B. El objetivo combina entropía cruzada con soporte unión por chunks (top_p=0,95, top_k=20), MSE sobre el estado oculto final y términos separados de log-odds para EOS y para el fin de razonamiento (etiqueta think). Se exportó en el paso 3.375 de una ejecución de 3.391 pasos, sobre aproximadamente 1.008B tokens de rollouts nativos del profesor y 574.271 documentos de codificación, matemáticas, ciencia, seguimiento de instrucciones, conocimiento, búsqueda de hechos y pools multilingües. En el conjunto retenido de 2.000 documentos (3.545.205 tokens), la pérdida total bajó de 0,13119 a 0,10862 (−17,2 %), con KLD de 0,13831 a 0,10777 y MSE oculto de 0,62957 a 0,48490.

La calibración de activaciones se realizó sobre 100.057.750 tokens mixtos (49.997.661 de texto web/código/ciencia/matemáticas sin plantilla y 50.060.089 de rollouts nativos estratificados por fuente, sin solapamiento con el conjunto de evaluación). Se observaron directamente 10.239 de los 10.240 expertos; el único no observado (capa 11, experto 193) usa la escala máxima w2 de su capa.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con modo de pensamiento (etiquetas think) heredado del profesor.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el codificador de visión incluido.
- Razonamiento matemático y científico, apoyado por el pool de destilación específico.
- Generación y comprensión de código.
- Seguimiento de instrucciones y respuesta a preguntas factuales.
- Capacidades multilingües (el pool de entrenamiento incluye datos multilingües; no se detalla la cobertura exacta).
- Decodificación especulativa mediante la capa MTP incluida en el checkpoint.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente multimodal en local: desplegar el modelo en una estación de trabajo con GPU de 24-48 GB para responder preguntas sobre imágenes y documentos, aprovechando el codificador de visión y el formato NVFP4 para reducir huella de memoria.
- Razonamiento con cadena de pensamiento: usar el modo de pensamiento (etiquetas think) para tareas de matemáticas y ciencia donde se requiere trazabilidad del razonamiento, con la capa MTP acelerando la generación.
- Generación de código asistida: integrar el modelo en un IDE o pipeline de revisión de código, aprovechando los datos de codificación del pool de destilación.
- Procesamiento de documentación técnica con imágenes: extraer y resumir información de manuales, diagramas y capturas, combinando entrada image-text-to-text con contexto conversacional.
- Investigación sobre cuantización: usar el checkpoint como referencia para estudiar el impacto de QAD en precisión mixta NVFP4/MXFP8 frente al profesor BF16, comparando pérdidas de destilación y KLD.
- Despliegue en clústeres con vLLM: servir el modelo con la imagen vllm/vllm-openai:qwen4, asegurando que quant_config se propague a ParallelLMHead, para entornos de inferencia a escala.
- Prototipado de agentes conversacionales multilingües: emplear el modelo como motor de diálogo en pruebas de concepto, dado que el pool de entrenamiento incluye datos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación downstream completa y la cualificación para serving en producción no se han completado. Solo se reportan métricas de destilación sobre el conjunto retenido:

| Metrica | Baseline cuantizado | Checkpoint QAD | Variacion |
|---|---|---|---|
| Perdida total | 0,13119 | 0,10862 | −17,2 % |
| Nucleus TV | 0,09863 | 0,08361 | −15,2 % |
| KLD | 0,13831 | 0,10777 | −22,1 % |
| MSE estado oculto | 0,62957 | 0,48490 | −23,0 % |
| Log-odds fin de pensamiento | 0,002177 | 0,000087 | −96,0 % |

## Requisitos de hardware

- Peso del checkpoint: 31,95 GiB en 9 shards safetensors; aproximadamente 20,9 GiB de pesos en GPU con las tablas PLE NVFP4 descargadas a CPU.
- VRAM estimada: al menos 24 GiB para inferencia con offload de PLE a CPU; 40-48 GiB recomendables para mantener todo en GPU y evitar latencias de transferencia.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) o RTX 5090 (32 GB) con offload parcial.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:qwen4, con soporte de Qwen4MoeForConditionalGeneration, tablas PLE NVFP4 y ParallelLMHead cuantizado) y transformers con trust_remote_code=True (requiere tiktoken y xgrammar para Qwen4Tokenizer).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales, 8+1 expertos activos | no disponible | apache-2.0 | NVFP4/MXFP8 safetensors | Checkpoint QAD experimental, multimodal, sin benchmarks downstream |
| Qwen/Qwen4-35B-A3B (profesor) | 35B-A3B | no disponible | apache-2.0 | BF16 safetensors | Referencia de calidad; mayor huella de memoria |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint work in progress: el autor advierte que puede requerir entrenamiento adicional y que no se han completado benchmarks downstream ni la cualificación para producción.
- Riesgo de degradación de calidad por cuantización: aunque la pérdida de destilación baja un 17,2 %, no hay evidencia de rendimiento en tareas reales (MMLU, HumanEval, GSM8K, etc.).
- El codificador de visión y la capa MTP se cuantizaron solo con PTQ (no destilados), por lo que su calidad puede ser inferior a la del profesor.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Cobertura de idiomas no documentada; el soporte multilingüe se infiere del pool de entrenamiento, no de una evaluación.
- Longitud de contexto no especificada en la información disponible.
- Requiere runtimes con soporte específico (Qwen4MoeForConditionalGeneration, PLE NVFP4, ParallelLMHead cuantizado); un vLLM estándar puede no cargar el checkpoint correctamente.
- Licencia apache-2.0 permite uso comercial, pero al ser un artefacto experimental conviene validar calidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ModelOpt (NVIDIA): no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
