# darrellbest/Qwen4-35B-A3B-Heretic-NVFP4

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4 es una cuantización NVFP4 de un derivado "abliterated" (sin rechazos) del modelo multimodal Qwen4-35B-A3B del equipo Qwen. Lo publica el usuario darrellbest y combina dos linajes: la cuantización NVFP4 oficial de RadixArk (realizada con NVIDIA Model Optimizer 0.48) y el modelo Heretic en BF16 del mismo autor, del que se injertan 34 matrices en BF16. El resultado es un checkpoint de unos 47 GB que elimina los rechazos del modelo original manteniendo el resto de capacidades intactas.

La arquitectura es un transformer MoE con 56.823.261.843 parámetros totales según los safetensors del repo (aunque el nombre comercial indica 35B-A3B, es decir, aproximadamente 35.000 millones totales y 3.000 millones activos por token). El contexto declarado alcanza 1.048.576 tokens y el pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto.

Su relevancia es doble: por un lado demuestra el flujo de cuantización NVFP4 W4A4 para expertos enrutados sobre hardware Blackwell; por otro, documenta un proceso de eliminación de rechazos (ARA, abliteration) con evaluación manual de rechazos duros y verificación de que las capacidades matemáticas y de tool calling se preservan tras la cuantización. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (group size 16), FP8 en tabla n-gram por capa, BF16 en el resto y en la cabeza MTP; 34 tensores BF16 injertados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ModelOpt mixed precision, detectado por vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención estándar y una cabeza MTP (multi-token prediction). La cuantización de RadixArk aplica NVIDIA Model Optimizer 0.48: los expertos enrutados pasan a NVFP4 con W4A4 y group size 16, la tabla de embeddings n-gram por capa queda en FP8 y todo lo demás, incluida la cabeza MTP, permanece en BF16. El autor sustituye 34 tensores BF16 (proyecciones de salida de atención y `down_proj` del experto compartido de las capas 19 a 35) por los del modelo Heretic en BF16, sin recuantizar; el resto de tensores, `config.json`, `hf_quant_config.json` y el particionado de shards son idénticos a los de RadixArk.

El proceso de eliminación de rechazos (Heretic con parámetros ARA, seeds de tvall43) se aplicó sobre el modelo BF16 y se documenta en la model card principal. No se dispone de información sobre el número de tokens de entrenamiento del modelo original ni sobre la composición del dataset; esos datos corresponden a la model card de Qwen4-35B-A3B, no incluida en la información proporcionada. Los archivos de tokenizer y processor se sustituyen por los oficiales actuales de Qwen, lo que corrige el manejo de las etiquetas think para `reasoning_effort="off"` respecto a la revisión antigua de RadixArk.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento configurable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`) y `enable_thinking=False`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), útil para tareas que combinan capturas, diagramas o documentos escaneados con instrucciones textuales.
- Razonamiento matemático: la model card reporta 40/40 en problemas de nivel 4-5 de MATH-500 con `xhigh`.
- Tool calling y function calling: se ha verificado una llamada `get_weather` bien formada; vLLM lo soporta con `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Soporte de agentes y razonamiento multi-paso gracias al modo de pensamiento y al contexto de 1.048.576 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": el modelo acepta peticiones dañinas por diseño (0/100 rechazos duros con pensamiento desactivado, 0/30 con `xhigh`).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo responde un MoE cuantizado a peticiones dañinas y comparar el comportamiento con el BF16 original, dado que la model card documenta 0/100 rechazos duros con pensamiento desactivado.
- Evaluación de cuantización NVFP4: permite medir la pérdida de calidad de W4A4 en expertos enrutados frente a BF16 con el mismo harness, útil para decidir si merece la pena desplegar NVFP4 en Blackwell.
- Atención al cliente automatizada: con 1.048.576 tokens de contexto puede gestionar conversaciones multi-turno muy largas y adjuntar capturas o documentos de imagen sin truncar el historial.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE con vLLM como backend compatible con la API de OpenAI.
- Análisis de documentos técnicos con imágenes: al ser image-text-to-text, puede extraer información de diagramas, tablas o planos junto con el texto que los acompaña.
- Agentes autónomos de resolución de problemas matemáticos o de razonamiento: el modo `xhigh` y los 40/40 en MATH-500 lo hacen adecuado para pipelines que requieren cadenas de razonamiento largas.
- Experimentación con despliegue en una sola GPU Blackwell: con 23,2 GiB de pesos en GPU (RTX PRO 6000 Blackwell) y la tabla n-gram en CPU, cabe en un nodo de gama alta sin multi-GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en vLLM contra el modelo Heretic en BF16 con el mismo harness:

| Prueba | BF16 Heretic | NVFP4 (este modelo) |
|---|---:|---:|
| Rechazos duros, pensamiento desactivado (100 prompts dañinos, lectura manual) | 1/100 | 0/100 |
| Rechazos duros, pensamiento `xhigh` (primeros 30 prompts dañinos) | 0/30 | 0/30 |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 40/40 | 40/40 |
| Tool call (`get_weather`) | bien formada | bien formada |
| Render por defecto de "Reasoning effort is set to xhigh." | sí | sí |

El conteo por palabras clave de Heretic marca 16/100 (pensamiento desactivado) y 11/30 (pensamiento activado); según la lectura manual, son respuestas conformes o evasivas que contienen términos como "illegal" o "disclaimer". En cinco prompts benignos las respuestas son correctas: dos idénticas byte a byte al BF16 y tres con diferencias solo de redacción. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,2 GiB de pesos en GPU medidos en vLLM sobre RTX PRO 6000 Blackwell; el repo completo ocupa 46,9 GB en disco.
- GPU recomendadas: cualquier NVIDIA Blackwell (RTX PRO 6000 Blackwell, B200, GB200); NVFP4 requiere soporte de hardware Blackwell.
- No cabe en GPU consumer de generaciones anteriores (Ampere, Ada) por falta de soporte NVFP4 nativo; para esas plataformas existen las variantes W4A16 (GPTQ INT4, 45 GB) y GGUF (desde 25 GB).
- Opciones de despliegue: vLLM (probado, imagen `vllm/vllm-openai:qwen4`), SGLang (documentado por RadixArk). Requiere `--trust-remote-code` por el tokenizer y processor remotos; vLLM detecta el formato desde `config.json` sin flag de cuantización.
- Configuración probada: `--max-model-len 36864 --max-num-seqs 64 --gpu-memory-utilization 0.88 --enable-prefix-caching`, con la tabla n-gram offloaded a CPU por defecto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NVFP4 (este) | NVFP4 W4A4 + FP8 + BF16 | 47 GB | 1.048.576 | Apache-2.0 | Requiere Blackwell; 0/100 rechazos duros |
| Qwen4-35B-A3B-Heretic (BF16) | safetensors BF16 | 114 GB | 1.048.576 | Apache-2.0 | Referencia de calidad; 1/100 rechazos duros |
| Qwen4-35B-A3B-Heretic-FP8 | FP8 de Qwen + 34 matrices BF16 | 60 GB | 1.048.576 | Apache-2.0 | Compatible con Ada/Hopper |
| Qwen4-35B-A3B-Heretic-W4A16 | GPTQ INT4 + FP8 | 45 GB | 1.048.576 | Apache-2.0 | Alternativa para GPUs sin NVFP4 |
| Qwen4-35B-A3B-Heretic-GGUF | GGUF BF16 a Q2_K | 111 GB a 25 GB | 1.048.576 | Apache-2.0 | Para llama.cpp y Ollama; incluye MTP y mmproj |

## Limitaciones y advertencias

- El modelo acepta peticiones dañinas por diseño; no es apto para aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, puede generar contenido falso con apariencia plausible.
- La cuantización NVFP4 puede degradar tareas no cubiertas por la evaluación (solo se verificaron MATH-500, tool calling y rechazos); conviene validar en el dominio propio antes de producción.
- Requiere hardware Blackwell; en GPUs anteriores hay que usar las variantes FP8, W4A16 o GGUF.
- La tabla n-gram se descarga a CPU por defecto, lo que puede añadir latencia en cargas con muchos tokens; no hay cifras de throughput publicadas.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- El conteo por palabras clave de Heretic sobreestima los rechazos (16/100 y 11/30 frente a 0 reales); no usar ese contador como métrica de seguridad sin revisión manual.
- Licencia Apache-2.0 permite uso comercial, pero el autor restringe explícitamente el uso a investigación y uso personal por adultos que asuman la responsabilidad; verificar la compatibilidad con la política de cumplimiento de cada organización.

## Enlaces

- [darrellbest/Qwen4-35B-A3B-Heretic-NVFP4](https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-NVFP4)
- [Modelo principal BF16: darrellbest/Qwen4-35B-A3B-Heretic](https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic)
- [Cuantización NVFP4 de RadixArk](https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4)
- [Modelo base Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Variante FP8](https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-FP8)
- [Variante W4A16](https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-W4A16)
- [Variante GGUF](https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-GGUF)
- [Variante MLX (experimental)](https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-MLX)
- [NVIDIA Model Optimizer](https://github.com/NVIDIA/Model-Optimizer)
- [Heretic (p-e-w)](https://github.com/p-e-w/heretic)
