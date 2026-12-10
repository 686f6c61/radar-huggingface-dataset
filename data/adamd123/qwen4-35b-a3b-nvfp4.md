# Adamd123/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Adamd123 y generado con NVIDIA Model Optimizer. Se trata de una conversión post-entrenamiento que reduce el peso del modelo original combinando capas en NVFP4 (4 bits en formato de coma flotante de NVIDIA) y MXFP8/FP8, manteniendo la arquitectura Mixture-of-Experts (MoE) del modelo base con 39.858.509.680 parámetros totales almacenados en safetensors.

El modelo base Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text con arquitectura MoE, del que este checkpoint hereda la licencia Apache-2.0. La relevancia de esta versión radica en que reduce el tamaño del checkpoint a 42,5 GiB (23,4 GiB de pesos en GPU más 19,1 GiB de tabla n-gram PLE en FP8), lo que facilita el despliegue en hardware con memoria limitada frente al modelo en precisión completa.

La ficha se elabora a partir de la información disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text; etiqueta de arquitectura qwen4_moe |
| Parámetros totales | 39.858.509.680 |
| Parámetros activos | no disponible (el nombre del modelo sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible (la configuración de despliegue usa `--max-model-len auto`) |
| Tipos de cuantización | NVFP4, MXFP8, FP8 (precisión mixta post-entrenamiento con NVIDIA Model Optimizer); tabla PLE n-gram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería Model Optimizer) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts orientado a tareas image-text-to-text. La cuantización se realizó post-entrenamiento mediante NVIDIA Model Optimizer, aplicando precisión mixta: capas en NVFP4 (formato de 4 bits con escala de bloque de NVIDIA) combinadas con capas en MXFP8 y FP8. El checkpoint incluye además una tabla n-gram PLE (probablemente asociada a decodificación especulativa o a un mecanismo de predicción de tokens) almacenada en FP8, que ocupa 19,1 GiB del total de 42,5 GiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La configuración de servicio recomendada en la model card activa decodificación especulativa con el método MTP (multi-token prediction) y 3 tokens especulativos, caché KV en FP8 y parser de razonamiento qwen4, lo que indica que el modelo base incorpora modo de razonamiento y capacidades de tool calling.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto de entrada.
- Modo de razonamiento explícito, con parser dedicado (`--reasoning-parser qwen4`).
- Tool calling y function calling, con parser específico (`--tool-call-parser qwen4`) y auto-selección de herramientas.
- Decodificación especulativa mediante multi-token prediction (MTP).
- Soporte de prefix caching para conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia multimodal en atención al cliente: el modelo puede procesar capturas de pantalla, documentos escaneados o imágenes de producto junto con texto, lo que permite resolver consultas que requieren interpretar contenido visual además del mensaje del usuario.
- Análisis de documentos con imágenes: extracción y razonamiento sobre diagramas, tablas o gráficos en informes técnicos, aprovechando el pipeline image-text-to-text y el modo de razonamiento.
- Agentes automatizados con tool calling: integración en flujos de trabajo donde el modelo decide qué función invocar (APIs, bases de datos, calculadoras) gracias al soporte de function calling y al parser qwen4.
- Despliegue en infraestructura con memoria limitada: la cuantización NVFP4/FP8 reduce el checkpoint a 23,4 GiB de pesos en GPU, lo que permite servir el modelo en GPUs de 24-48 GB donde la versión completa no cabría.
- Generación de código asistida con contexto visual: el modelo puede interpretar capturas de errores o fragmentos de interfaz y generar código o explicaciones, combinando razonamiento y multimodalidad.
- Servicio de inferencia de alto rendimiento con vLLM: la configuración recomendada (caché KV en FP8, decodificación especulativa MTP, prefix caching) está pensada para despliegues con requisitos de latencia y throughput ajustados.
- Investigación en cuantización: el checkpoint sirve como referencia para evaluar el impacto de NVFP4 y MXFP8 en la calidad de un modelo MoE multimodal frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos en GPU: 23,4 GiB según la model card; el checkpoint completo ocupa 42,5 GiB (incluye 19,1 GiB de tabla PLE en FP8).
- VRAM estimada para inferencia: al menos 24 GB para los pesos, más memoria para caché KV en FP8 y contexto; un despliegue realista requiere GPUs de 40-80 GB.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB); el despliegue de referencia usa `--tensor-parallel-size 1`.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) con contexto útil, dado que los pesos solos ocupan 23,4 GiB; sería necesario evaluar variantes de cuantización adicionales.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` con `--quantization modelopt_mixed` y `--trust-remote-code`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuración recomendada activa decodificación especulativa MTP con 3 tokens para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 39,86B totales | no disponible | NVFP4/MXFP8/FP8 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 39,86B totales | no disponible | precisión original | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4/MXFP8 puede degradar la calidad frente al modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos generativos; el modo de razonamiento no lo elimina.
- No se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- No se dispone de la longitud de contexto del modelo base, lo que dificulta planificar despliegues con ventanas largas.
- El checkpoint requiere `--trust-remote-code` y una imagen de vLLM específica (`vllm/vllm-openai:qwen4`), lo que limita la portabilidad a otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- El despliegue con `--privileged` en Docker, como indica la model card, amplía los privilegios del contenedor y debe revisarse en entornos de producción.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del repositorio original.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Adamd123/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- README del tokenizer del checkpoint: https://huggingface.co/Adamd123/Qwen4-35B-A3B-NVFP4/blob/main/README-tokenizer.md
