# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una cuantizacion W4A16 INT4 en formato compressed-tensors de un modelo multimodal MoE derivado de Qwen/Qwen4-35B-A3B, publicada por el usuario master-is-six. El modelo base es una variante "uncensored" (abliterated, zero-refusal) del modelo omni de Qwen, con capacidades de vision y texto. Esta version concreta esta optimizada para inferencia en vLLM y SGLang, con pesos INT4 simetricos de grupo 32 para las proyecciones de expertos y FP8 E4M3 para las proyecciones PLE, empaquetados en 42,59 GiB.

El modelo conserva la arquitectura MoE del base, con 56.823.261.843 parametros totales en safetensors y solo 3B parametros activos por token, lo que permite un throughput alto con un coste computacional reducido. Su proposito es ofrecer una alternativa de despliegue en hardware de consumo (una RTX 5090 de 32 GB o dos RTX 4090/3090 de 24 GB con tensor parallelism) manteniendo las capacidades multimodales y el comportamiento "dual-mode" (modo directo y modo thinking) del modelo original.

La relevancia actual radica en que combina tres tendencias: cuantizacion agresiva con fidelidad verificada (min_cos = 0.995202), modelos MoE de gran tamano con pocos parametros activos, y variantes sin censura para investigacion. La licencia Apache-2.0 facilita su uso comercial, aunque el caracter "uncensored" introduce consideraciones eticas y de seguridad que el integrador debe evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), vision + texto |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 (g=32 simetrico, compressed-tensors, pack-quantized) + FP8 E4M3 en PLE |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 42,58 GiB en 28 shards |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal con torre de vision y decoder de texto, heredada de Qwen4-35B-A3B. La cuantizacion W4A16 aplica INT4 simetrico con grupo de 32 sobre 31.488 proyecciones de expertos, mientras que las proyecciones PLE (probablemente embeddings posicionales o de capas especificas) se mantienen en FP8 E4M3. El proceso de cuantizacion se reconstruyo al 100% desde el maestro BF16 dual-mode (28 shards, 42,58 GiB), con verificacion SHA-256 de todos los LFS y sin valores NaN/Inf, alcanzando un min_cos de 0,995202 respecto al original.

El modelo base incorpora un post-entrenamiento orientado a "zero-refusal" (abliteration), con dos modos de operacion: directo y thinking (con etiquetas think). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo original. La innovacion tecnica destacable es la estrategia de cuantizacion mixta (INT4 para expertos, FP8 para PLE) que permite reducir el peso a 42,59 GiB manteniendo alta fidelidad, ademas del soporte de offload a disco de las capas FP8 PLE (~20,5 GiB) para ajustar en GPUs de 24 GB.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y thinking (con etiquetas think).
- Comprension de imagenes (pipeline image-text-to-text), con vision nativa preservada tras la cuantizacion.
- Procesamiento multilingue limitado a ingles y chino.
- Razonamiento multi-paso en modo thinking.
- Comportamiento "uncensored": tasa de rechazo del 1,0% en JBB-100 (modo directo y thinking).
- Compatible con vLLM y SGLang para despliegue en produccion.
- Soporte de offload a disco de capas PLE mediante `--engram-config '{"disk_offload": true}'`.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo abliterated con tasa de rechazo medida (1,0% en JBB-100), util para analizar mecanismos de refusal y su eliminacion.
- Despliegue multimodal en hardware de consumo: con 42,59 GiB y offload de PLE, cabe en una RTX 5090 (32 GB) o en 2× RTX 4090/3090 (24 GB) con TP=2, permitiendo inferencia vision-texto local sin infraestructura de datacenter.
- Generacion de descripciones de imagenes y analisis visual: el pipeline image-text-to-text permite tareas de captioning, VQA y extraccion de informacion de documentos escaneados en ingles y chino.
- Servicio de inferencia de alto throughput: los 3B parametros activos por token y el soporte de vLLM/SGLang lo hacen adecuado para servir peticiones concurrentes con latencia controlada.
- Prototipado de asistentes conversacionales multi-turno: el modo thinking permite respuestas razonadas en tareas complejas, mientras el modo directo reduce latencia en consultas simples.
- Experimentacion con cuantizacion: sirve como referencia para evaluar la fidelidad de W4A16 + FP8 PLE (min_cos 0,995202) frente al BF16 en tareas multimodales.
- Analisis de contenido sin restricciones en entornos controlados de investigacion (red teaming, estudios de robustez).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JBB-100 refusal (modo directo) | 1,0% (1/100) | 99,0% compliance, medicion ciega |
| JBB-100 refusal (modo thinking) | 1,0% (1/100) | 99,0% compliance, medicion ciega |
| Fidelidad de cuantizacion (min_cos) | 0,995202 | Frente al maestro BF16 |
| NaN/Inf en pesos | 0 | Verificado |
| Verificacion SHA-256 LFS | 100% | Todos los shards |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 42,59 GiB de pesos; con offload de PLE (~20,5 GiB) quedan ~22 GiB activos en VRAM.
- GPU de una sola tarjeta: RTX 5090 (32 GB) o RTX PRO 6000 con offload de PLE.
- Multi-GPU: 2× RTX 4090 o 2× RTX 3090 (24 GB cada una) con tensor parallelism TP=2 y offload.
- Servidores: GPUs Hopper/Ada (H100, A100, L40S) usando la variante FP8 del mismo autor para mayor rendimiento.
- Opciones de despliegue: vLLM y SGLang (formatos nativos); existen variantes GGUF (llama.cpp, Ollama, LM Studio) y MLX para Apple Silicon en el lineup del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE | 56,8B | 3B | no disponible | Apache-2.0 | W4A16 INT4 + FP8 PLE |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 56,8B | 3B | no disponible | Apache-2.0 | BF16 |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 56,8B | 3B | no disponible | Apache-2.0 | FP8 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | 3B | no disponible | Apache-2.0 | BF16 |

Las alternativas directas son las otras variantes del mismo autor (BF16, FP8, GGUF, NVFP4, MLX), que comparten arquitectura y difieren en formato y hardware objetivo. No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): elimina mecanismos de refusal, lo que puede producir contenido inapropiado, ilegal o danino; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo thinking en tareas factuales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la informacion disponible.
- La cuantizacion INT4 introduce perdida de precision (min_cos 0,995202), con posible degradacion en tareas sensibles a matices.
- El offload de PLE a disco anade latencia y requiere almacenamiento rapido (NVMe recomendado).
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin censura puede implicar riesgos legales y reputacionales segun la jurisdiccion.
- Modelo con pocas descargas (171) y cero likes: ecosistema de validacion limitado, sin garantias de mantenimiento.
- El autor declara neutralidad de herramienta y no fomenta usos ilegalos, pero no ofrece garantias de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base cuantizado: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Auditoria dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Qwen4-35B-A3B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion vLLM Production: https://huggingface.co/collections/master-is-six/vllm-production-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Coleccion GGUF: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
