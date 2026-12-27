# brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF

## Resumen
Qwen4-35B-A3B-Coding-REAP25-GGUF es una especialización en código del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario brijksharma en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) podado un 25 % mediante la técnica REAP (saliency basada en `gate_weight × ||expert_output||_2`) de Cerebras, aplicada sobre 24.576 trayectorias deduplicadas de código y agentes SWE. La poda reduce los expertos enrutados de 256 a 192 por capa, pasando de 35,0B de backbone a 26,98B en GPU, sin fine-tuning posterior.

El modelo original mantiene 8 expertos enrutados + 1 compartido activos por token (≈3B/token), por lo que la inferencia es eficiente pese al tamaño total. Adicionalmente incorpora tablas PLE/Engram de 20,48B parámetros que pueden offloadearse a CPU/SSD en llama.cpp, dejando el uso real de VRAM en GPU en el rango de 16,5–22,3 GiB. Se distribuye en formato GGUF cuantizado directamente desde el BF16 original, orientado a llama.cpp y compatible con endpoints y despliegue local en GPUs de 24–32 GB.

Su relevancia actual radica en ofrecer una alternativa orientada a código y agentes SWE con un buen equilibrio entre retención de calidad (poda del 25 % con convergencia Top-75 % del 99,84 % y Spearman ρ de 0,99986 según el autor) y requisitos de VRAM contenidos para estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de Qwen4-35B-A3B, podada vía REAP |
| Parametros totales | 47.459.759.232 (incluye 20,48B de tablas PLE/Engram); backbone GPU 26,98B tras la poda (de 35,0B originales) |
| Parametros activos | 8 expertos enrutados + 1 compartido, ≈3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto de Qwen4 base; verificado por el autor en benchmarks 1M-context según la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo); cuantizado desde BF16 original |
| Expertos enrutados por capa | 192 / 256 (REAP25) |
| Tamaño del repo | 109,3 GB (incluye todas las variantes GGUF) |

## Arquitectura y entrenamiento
Arquitectura MoE derivada de Qwen/Qwen4-35B-A3B, con 256 expertos enrutados por capa que se podan a 192 mediante REAP, manteniendo 8 enrutados y 1 compartido activos por token. La saliencia se perfila con `gate_weight × ||expert_output||_2` sobre 24.576 trayectorias deduplicadas de código y agentes SWE; el autor reporta una convergencia Top-75 % del 99,84 % y una correlación de Spearman ρ = 0,99986. La operación es puramente de poda estructural sin fine-tuning posterior ni RLHF ni DPO adicional.

Se eliminan explícitamente los tensores de visión (333) y MTP (31), quedando el modelo como text-only. El backbone se comprime de 35,0B a 26,98B parámetros en GPU, mientras que las tablas PLE/Engram (20,48B) se conservan y se recomienda offloadearlas a CPU/SSD mediante `-ot per_layer_token_embd=CPU` en llama.cpp. La cuantización se realiza directamente desde BF16 para evitar pérdida por doble cuantización.

## Capacidades
- Generación de código y razonamiento técnico en dominios de programación.
- Soporte de agentes autónomos y razonamiento multi-paso orientado a SWE (resolución de tareas de ingeniería de software).
- Compatible con tool calling mediante `--jinja` y `--reasoning-format deepseek` en llama.cpp.
- Modo de razonamiento explícito (formato DeepSeek; el autor recomienda `--reasoning-format deepseek`).
- Capacidad de contexto largo (hasta 1M tokens) para proyectos de código grandes o repositorios completos.
- Solo texto (visión y MTP eliminados).
- Conversacional multi-turno.
- Idiomas soportados: no disponibles en los metadatos.

## Casos de uso
- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD o en asistentes de PR review; el tool calling y el formato de razonamiento abierto permiten invocarlo desde flujos automatizados de corrección y refactorización.
- Agentes autónomos de SWE: resolución de issues y tareas de programación multi-paso; la poda REAP se calibró precisamente sobre trayectorias SWE, por lo que el dominio de agentes es directamente afín.
- Asistente local para desarrolladores en estaciones de 24 GB: con Q5_K_M y PLE offload, cabe en una RTX 4090/3090 o A10 y ofrece contexto largo para trabajar sobre repositorios reales.
- Code completion y chat en IDE vía llama-server: la API compatible con endpoints permite servir el modelo en modo conversacional con `-c 65536` y cache de KV en q8_0.
- Generación de tests y documentación técnica: el razonamiento en formato deepseek facilita la producción de explicaciones y código derivado sin contaminación de benchmarks según el autor.
- Análisis de código en repositorios extensos: el contexto configurado hasta 1M tokens permite estudiar ficheros completos o concatenados sin truncar, manteniendo VRAM controlada gracias al offload de PLE.
- Evaluación como checkpoint base para investigación en poda de MoE: sirve como punto de comparación frente a REAP40 y REAP50 del mismo autor.

## Benchmarks y rendimiento
No se han publicado resultados numericos detallados de benchmarks en la informacion disponible. La model card remite a los resultados de Iso-VRAM EvalPlus (`HumanEval+`, `MBPP+`) y a 23-check autonomous coding publicados en la model card del modelo REAP50 del mismo autor. Tampoco se publican latencias ni throughput concretos para este repositorio.

## Requisitos de hardware

| Cuantizacion | Tamaño en disco (incl. PLE) | VRAM GPU estimada (PLE en CPU) | Hardware objetivo |
|---|---:|---:|---|
| Q4_K_M | 30,62 GB | ~16,5 GiB | GPU 24 GB con contexto largo |
| Q5_K_M | 34,65 GB | ~19,2 GiB | GPU 24 GB (recomendada) |
| Q6_K | 43,97 GB | ~22,3 GiB | GPU 24–32 GB / Mac 48 GB |

- Inferencia en consumer GPU: cabe en RTX 4090 / RTX 3090 (24 GB) con Q4_K_M o Q5_K_M, siempre que el PLE se offloadee a CPU.
- Recomendación del autor: `llama-server -hf brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF:Q5_K_M -ngl 99 -c 65536 -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`.
- Motores de despliegue: llama.cpp (llama-server) es el objetivo principal; compatible con endpoints. No se documenta disponibilidad en vLLM, Ollama, TGI u otros.
- Necesidad de memoria en ancho de banda: el PLE de 20,48B ocupa 14–23 GB adicionales en disco y puede residir en CPU/SSD con mmap.
- Latencia y throughput: no disponibles.
- Para contextos de 1M tokens conviene recurrir a la variante REAP50 (16 GB) o REAP40 según la propia guía del autor.

## Comparativa con modelos similares

| Modelo | Poda % | Expertos enrutados | Backbone GPU | Total almacenado | Contexto | Licencia | Disponibilidad | Uso recomendado |
|---|---:|---:|---:|---:|---|---|---|---|
| Qwen4-35B-A3B-Coding-REAP25-GGUF (este) | 25 % | 192 / 256 | 26,98B | 47,46B | Hasta 1M | Apache-2.0 | HF (GGUF) | GPUs 24–32 GB, corte casi sin pérdida |
| Qwen4-35B-A3B-Coding-REAP40-GGUF | 40 % | 154 / 256 | 22,14B | 42,62B | Hasta 1M | Apache-2.0 | HF (GGUF) | GPUs 16–24 GB, retención equilibrada |
| Qwen4-35B-A3B-Coding-REAP50-GGUF | 50 % | 128 / 256 | 18,92B | 39,40B | Hasta 1M | Apache-2.0 | HF (GGUF) | GPUs 16 GB, `Q8_0` y 1M de contexto en 24 GB |
| Qwen/Qwen4-35B-A3B (base original) | 0 % | 256 / 256 | 35,0B | — | Hasta 1M | Apache-2.0 | HF | Referencia sin poda; mayor calidad |

## Limitaciones y advertencias
- La poda REAP del 25 % supone una reducción estructural del 25 % de los expertos enrutados; aunque el autor reporta convergencia del 99,84 % en Top-75 %, puede haber regresiones en tareas fuera del dominio de calibración (código y SWE).
- Eliminación de visión y MTP: no apto para tareas multimodales ni para decodificación especulativa con MTP.
- El widget de Hugging Face contabiliza 47B parámetros y puede inducir a confusión: para inferencia en GPU hay que ocultar/offloadear el PLE (20,48B) o los requisitos reales de VRAM se disparan.
- El repositorio pesa 109,3 GB por contener todas las cuantizaciones; elegir una sola variante al descargar.
- Riesgo de alucinación de código y APIs: no se publican benchmarks completos verificables en la model card de este repo; conviene contrastar antes de usar en producción.
- Idiomas oficiales no declarados; el comportamiento multilingüe no está documentado en los metadatos.
- Licencia Apache-2.0: uso comercial permitido con atribución; revisar la licencia del modelo base Qwen4 por si hubiese términos adicionales aplicables.
- Calibración REMAP con "zero benchmark contamination" según el autor: la afirmación no está verificada de forma independiente y proviene de la propia model card.
- El modelo no tiene descargas ni likes registrados en el momento de redactar la ficha; no existe evidencia comunitaria publicada sobre su comportamiento en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint REAP50 (referencia para benchmarks EvalPlus y 1M-context): https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF
- Checkpoint REAP40: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Paper de REAP (Cerebras, no enlazado en la card pero referenciado por nombre): no disponible en la informacion proporcionada
- Demos, blogs o repos adicionales: no disponibles en la informacion proporcionada
