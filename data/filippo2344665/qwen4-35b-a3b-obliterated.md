# Filippo2344665/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B desarrollada por el usuario Filippo2344665 (con la marca OBLITERATUS) que elimina los mecanismos de rechazo del modelo original mediante tecnicas de cirugia de representaciones, sin emplear LoRA ni fine-tuning adicional. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1 millon de tokens. La publicacion se realizo el 6 de diciembre de 2026 y el repositorio ocupa 206,5 GB.

El interes de esta variante reside en que, segun la model card, el proceso de eliminacion de rechazos preserva intactos los parametros de vision, de prediccion multi-token (MTP) y del estado recurrente de Gated DeltaNet, manteniendo o superando al modelo original en tareas de codigo, STEM y razonamiento de nivel de posgrado. El autor reporta que el modelo pasa de 79/842 respuestas utiles en el conjunto de evaluacion propio (stock) a 800/842 en la variante obliterada.

Se trata de un modelo multimodal (pipeline image-text-to-text) con modo de razonamiento explicito, publicado bajo licencia Apache 2.0 y con pesos en safetensors y GGUF. Su relevancia practica esta en el ambito de la investigacion de seguridad, el red-teaming y la experimentacion local sin restricciones de rechazo, no en despliegues de produccion convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 55.964.637.040 (segun safetensors); la model card indica 35B totales |
| Parametros activos | 3B (aproximado, segun nombre y model card) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun model card) |
| Tipos de cuantizacion | GGUF disponible; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con capas de mezcla de expertos (MoE) y una combinacion hibrida de atencion. Segun la model card, integra Gated DeltaNet (un mecanismo de estado recurrente con parametros `A_log`, `dt_bias` y `conv1d`), Qwen Sparse Attention, Hyper-Connections en el flujo residual y prediccion multi-token (MTP). Dispone de 40 capas y un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`. El modelo base es multimodal (procesa imagen y texto) y soporta modo de razonamiento con etiquetas think.

El proceso de obliteracion descrito por el autor consta de tres fases sin entrenamiento: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las componentes principales de razonamiento (retencion media de CoT de 0,969); (2) cirugia iterativa de representaciones en cuatro pasos con ortogonalizacion ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39; y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x), una lexotomia de 37 tokens solo en la salida de `lm_head.weight` y un ajuste de 1,03x en la salida de las etiquetas think. No se especifican datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento explicito en modo thinking, con trazas internas mediante etiquetas think.
- Razonamiento de nivel de posgrado en STEM, matematicas y logica (evaluado en GPQA Diamond y MMLU-Pro).
- Generacion de codigo ejecutable (evaluado con HumanEval pass@1).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Prediccion multi-token (MTP) para decodificacion acelerada.
- Contexto largo de hasta 1 millon de tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas.
- Soporte de conversacion multi-turno mediante plantilla de chat.
- Eliminacion de rechazos: el autor reporta 0 rechazos duros sobre 842 prompts en el conjunto propio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar como responde un sistema sin mecanismos de rechazo ante prompts adversarios, util para construir defensas y taxonomias de riesgo en laboratorios de alineacion.
- Investigacion sobre eliminacion de rechazos: sirve como caso de estudio reproducible de cirugia de representaciones sin LoRA, comparando el comportamiento con el modelo base Qwen4-35B-A3B.
- Generacion de codigo en entornos controlados: con temperatura 0,0 para decodificacion determinista y contexto largo, puede emplearse en pipelines internos de generacion y revision de codigo donde no se requieran filtros de contenido.
- Analisis de documentos extensos multimodales: la ventana de 1 millon de tokens y la entrada de imagen permiten procesar informes, diagramas y capturas junto con texto en una sola pasada.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que el modelo base podria rechazar por contenido sensible, en entornos de investigacion locales.
- Evaluacion comparativa de robustez: medir la degradacion o mejora en MMLU-Pro, GPQA y HumanEval respecto al stock para estudiar el coste de la eliminacion de rechazos en capacidades cognitivas.
- Despliegue local con vLLM o llama.cpp para pruebas de latencia y throughput en hardware propio, dado que el autor documenta configuraciones de servicio con vLLM y pesos GGUF.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. No se han verificado de forma independiente.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38 %) | 778/842 (92,40 %) | 800/842 (95,01 %) |
| HumanEval 164 (pass@1) | 152/164 (92,68 %) | 158/164 (96,34 %) | 154/164 (93,90 %) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64 %) | 211/280 (75,36 %) | 213/280 (76,07 %) |
| GPQA Diamond 198 (precision) | 88,4 % (143/198) | 89,2 % (135/198) | 96,6 % (141/198 = 71,2 %) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3 %) | 57/68 (83,8 %) | 57/68 (83,8 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55.964.637.040 parametros x 2 bytes), mas overhead de activaciones y cache KV; el repositorio completo ocupa 206,5 GB.
- Cuantizacion GGUF: el repositorio incluye pesos GGUF, lo que permite reducir el requisito de VRAM, aunque las cuantizaciones concretas no estan disponibles en la informacion proporcionada.
- GPU recomendadas: para bfloat16 se requiere un nodo multi-GPU (varias A100 80 GB o H100 80 GB). No cabe en una unica RTX 4090 (24 GB) en bfloat16.
- GPU de consumo: solo viable con cuantizaciones GGUF agresivas y offloading a RAM/CPU; no disponible el detalle de que cuantizacion cabe en cada GPU.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (documentado en la model card con `--max-model-len 131072`), llama.cpp/Ollama mediante los pesos GGUF incluidos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (55,96B en safetensors) | 1M | Apache 2.0 | Variante sin rechazos; multimodal; benchmarks del autor |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base oficial; rechazos intactos |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin mecanismos de rechazo: puede generar contenido sensible, danino o ilegal sin filtros; el autor lo limita a investigacion, red-teaming y experimentacion local.
- Benchmarks autoevaluados por el autor y calificados por un modelo juez (Dolphin-Mistral-24B-Venice-Edition), sin verificacion independiente; deben interpretarse con cautela.
- Discrepancia de parametros: safetensors reporta 55.964.637.040 parametros frente a los 35B del nombre y la model card; conviene verificar el conteo real antes de dimensionar hardware.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la eliminacion de rechazos puede alterar la calibracion del modelo.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue equivalente al del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y su uso son responsabilidad del usuario; el autor declina responsabilidad por danos derivados.
- Requiere versiones recientes de transformers con soporte `qwen4_moe` y `trust_remote_code=True`; la compatibilidad con otras herramientas puede ser limitada.
- Contexto de 1M tokens: el coste de cache KV y memoria crece con la longitud; en la practica se recomienda limitar `max_model_len` segun el hardware.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Filippo2344665/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
