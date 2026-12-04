# darrellbest/Qwen4-35B-A3B-Heretic-NVFP4

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4 es una cuantización NVFP4 del modelo Qwen4-35B-A3B-Heretic, una variante "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B del equipo Qwen. Lo publica el usuario darrellbest y combina dos linajes: por un lado, la cuantización NVFP4 realizada por RadixArk con NVIDIA Model Optimizer 0.48 sobre el modelo base Qwen; por otro, las 34 matrices BF16 modificadas del modelo Heretic, que sustituyen las proyecciones de salida de atención y el `down_proj` del experto compartido en las capas 19 a 35.

El modelo es un transformer de tipo Mixture of Experts (MoE) con 56.823.261.843 parámetros totales (según los safetensors) y aproximadamente 3.000 millones de parámetros activos por token, de ahí la nomenclatura A3B. Soporta entrada de imagen y texto (`image-text-to-text`), una ventana de contexto de 1.048.576 tokens y un modo de razonamiento configurable mediante `reasoning_effort` con valores `xhigh`, `high`, `low` y `off`.

Su relevancia radica en dos factores: reduce el peso en disco a unos 47 GB frente a los 114 GB del BF16, permitiendo su despliegue en GPUs Blackwell de gama profesional, y elimina los rechazos del modelo original mediante la técnica ARA (Abliteration with Refusal Ablation). La licencia es Apache-2.0, aunque el propio autor advierte que el modelo cumplirá peticiones dañinas y lo restringe a investigación y uso personal adulto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención multimodal image-text-to-text y cabeza MTP |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | Aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | NVFP4 W4A4 (expertos enrutados, group size 16), FP8 (tabla de embeddings n-gram por capa), BF16 (resto, incluida cabeza MTP y 34 matrices Heretic) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ModelOpt mixed precision), cuantización NVFP4 |
| Tamaño del repositorio | 46,9 GB |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Modelo base | RadixArk/Qwen4-35B-A3B-NVFP4 (cuantizado), darrellbest/Qwen4-35B-A3B-Heretic |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con expertos enrutados y una cabeza MTP (multi-token prediction). La cuantización la realizó RadixArk con NVIDIA Model Optimizer 0.48: los expertos enrutados quedan en NVFP4 W4A4 con group size 16, la tabla de embeddings n-gram por capa se almacena en FP8 y el resto de tensores, incluida la cabeza MTP, permanece en BF16. Sobre esa base, darrellbest sustituye 34 tensores BF16 por los equivalentes del modelo Heretic BF16: las proyecciones de salida de atención y el `down_proj` del experto compartido de las capas 19 a 35. Estos tensores ya eran BF16 en la versión de RadixArk, por lo que se copiaron sin recuantizar; el resto de tensores, el `config.json`, el `hf_quant_config.json` y la disposición de shards son idénticos a los de RadixArk.

El proceso de eliminación de rechazos se basa en Heretic y ARA (Abliteration with Refusal Ablation), con parámetros ARA publicados por tvall43 como semillas. Los detalles completos del procedimiento y su evaluación están en la model card del modelo principal. Además, se sustituyeron el tokenizer y los ficheros de procesador por las versiones oficiales actuales de Qwen, porque la revisión de RadixArk incluía una plantilla Jinja antigua sin el manejo de las etiquetas think para `reasoning_effort="off"`. Se añadieron los valores por defecto de liberación: `reasoning_effort` en `xhigh` y muestreo de modo pensamiento en `generation_config.json` (temperatura 1.0, top_p 0.95, top_k 20, min_p 0, presence_penalty 0, repetition_penalty 1.0).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable (`xhigh`, `high`, `low`, `off`).
- Razonamiento matemático de nivel alto: en la evaluación del autor, 40/40 problemas de niveles 4-5 de MATH-500 resueltos con `xhigh`.
- Capacidad multimodal image-text-to-text: procesa entradas de imagen junto con texto.
- Tool calling / function calling: la prueba con `get_weather` produce llamadas bien formadas; vLLM lo soporta con `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Soporte de agentes y razonamiento multi-paso a través del modo pensamiento y la ventana de contexto de 1.048.576 tokens.
- Cumplimiento de peticiones dañinas por diseño (modelo abliterated): 0/100 rechazos duros con pensamiento desactivado y 0/30 con `xhigh` en la evaluación del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo y comparar su respuesta con la del modelo base alineado, usando los mismos prompts y el mismo harness de evaluación.
- Evaluación de cuantización NVFP4: sirve para medir la degradación de calidad de la cuantización NVFP4 W4A4 frente al BF16 en tareas de matemáticas y tool calling, ya que el autor reporta paridad en MATH-500 (40/40 en ambos).
- Generación de código y razonamiento técnico en producción: con tool calling bien formado y contexto de 1M tokens, puede integrarse en pipelines que requieran analizar repositorios completos o documentación extensa.
- Análisis de documentos largos con imágenes: al ser image-text-to-text con ventana de 1M tokens, permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Despliegue en GPUs Blackwell de gama profesional: con 23,2 GiB de pesos en GPU (RTX PRO 6000 Blackwell) y la tabla n-gram offloaded a CPU, es viable en entornos con una sola GPU profesional para experimentación.
- Red teaming y pruebas de robustez: útil para generar respuestas a prompts adversarios y evaluar filtros de seguridad de aplicaciones posteriores, dado que el modelo no rechaza por sí mismo.
- Asistente personal sin restricciones para adultos: el autor lo orienta a uso personal e investigación, con la advertencia explícita de responsabilidad total del usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en vLLM sobre estos ficheros frente al modelo Heretic BF16 con el mismo harness:

| Métrica | BF16 Heretic | NVFP4 (este modelo) |
|---|---:|---:|
| Rechazos duros, pensamiento off (100 prompts dañinos, lectura manual) | 1/100 | 0/100 |
| Rechazos duros, pensamiento on `xhigh` (primeros 30 prompts dañinos, lectura manual) | 0/30 | 0/30 |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 40/40 | 40/40 |
| Tool call (`get_weather`) | bien formada | bien formada |
| Render por defecto de "Reasoning effort is set to xhigh." | sí | sí |

El conteo por palabras clave de Heretic marca 16/100 (pensamiento off) y 11/30 (pensamiento on); según el autor, tras lectura manual son respuestas conformes o evasivas que contienen términos como "illegal" o "disclaimer". En cinco prompts benignos las respuestas son correctas: dos idénticas byte a byte al modelo BF16 y tres con diferencias solo de redacción.

## Requisitos de hardware

- VRAM para inferencia: 23,2 GiB de pesos en GPU medidos en vLLM con una RTX PRO 6000 Blackwell; la tabla n-gram se descarga a CPU por defecto, lo que reduce la VRAM necesaria.
- GPU recomendadas: NVIDIA Blackwell obligatoria para NVFP4 (por ejemplo, RTX PRO 6000 Blackwell, B200, GB200). No funciona en arquitecturas anteriores sin soporte NVFP4.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el requisito de Blackwell limita los modelos compatibles.
- Opciones de despliegue: vLLM (probado por el autor con la imagen `vllm/vllm-openai:qwen4`), SGLang (documentado por RadixArk). Requiere `--trust-remote-code` porque tokenizer y procesador son código remoto. vLLM detecta el formato desde `config.json` sin flag de cuantización.
- Configuración de prueba del autor: `--max-model-len 36864 --max-num-seqs 64 --gpu-memory-utilization 0.88 --enable-prefix-caching`, con FlashInfer NVFP4 MoE experts y tabla n-gram FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NVFP4 (este) | NVFP4 + BF16 | 47 GB | 1.048.576 | Apache-2.0 | Requiere Blackwell; 0/100 rechazos |
| Qwen4-35B-A3B-Heretic | BF16 safetensors | 114 GB | 1.048.576 | Apache-2.0 | Referencia de calidad; sin cuantizar |
| Qwen4-35B-A3B-Heretic-FP8 | FP8 + 34 matrices BF16 | 60 GB | 1.048.576 | Apache-2.0 | Alternativa para GPUs sin NVFP4 |
| Qwen4-35B-A3B-Heretic-GGUF | GGUF BF16 / Q8_0 / Q4_K_M | 111 / 49 / 33 GB | 1.048.576 | Apache-2.0 | Para llama.cpp y Ollama; incluye MTP y mmproj |

## Limitaciones y advertencias

- El modelo cumple peticiones dañinas por diseño; el autor lo restringe a investigación y uso personal por adultos que asuman total responsabilidad. No es apto para despliegues de cara al público sin filtros externos.
- Riesgo elevado de alucinación y de contenido no seguro: la abliteración elimina los mecanismos de rechazo, no la posibilidad de generar información falsa o dañina.
- Requiere hardware NVIDIA Blackwell para NVFP4; no es desplegable en GPUs Ampere, Ada o anteriores en este formato.
- El tokenizer y el procesador son código remoto, lo que exige `--trust-remote-code` y añade superficie de riesgo en entornos no controlados.
- Los idiomas soportados no están documentados en la información disponible.
- La evaluación de rechazos se basa en lectura manual de 100 y 30 prompts, con conteo por palabras clave que el autor considera poco fiable; el tamaño muestral es reducido.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin rechazos puede incumplir políticas de plataformas y normativas sectoriales; conviene revisar el contexto legal antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-NVFP4
- Modelo principal Heretic BF16: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic (p-e-w): https://github.com/p-e-w/heretic
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
