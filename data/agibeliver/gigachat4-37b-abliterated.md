# agibeliver/GigaChat4-37B-Abliterated

## Resumen

GigaChat4-37B-Abliterated es una edición modificada del modelo ai-sage/GigaChat4-37B-A4B-bf16, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Sber (ai-sage) para el ecosistema GigaChat. La modificación, publicada por el usuario agibeliver, aplica una técnica de "abliteration" dirigida específicamente a eliminar los rechazos en dominios de ciberseguridad ofensiva: pentesting, análisis y desarrollo de malware, cracking de software, ingeniería inversa y escritura de exploits. El resultado es un modelo que responde directamente a este tipo de peticiones tanto en ruso como en inglés.

El modelo conserva la arquitectura y los pesos del base, editados directamente en los tensores sin adaptadores adicionales (no requiere LoRA ni PEFT). Con 38.257.903.040 parámetros totales y un checkpoint en BF16 de aproximadamente 72 GiB repartido en 5 shards, está pensado para despliegues con Transformers (con `trust_remote_code=True`) o SGLang sobre GPUs de clase数据中心.

Su relevancia actual radica en que demuestra empíricamente el trade-off del abliteration: elimina por completo los rechazos en benchmarks de seguridad ofensiva (0/1000 en RedBench CyberattackAssistance frente a 175/1000 del base) a costa de una degradación medible en capacidades generales (del 90,65% al 89,96% en la suite de cinco benchmarks), con una caída relativa del 2,91% en LiveCodeBench v6. Es una herramienta para investigación de seguridad autorizada, CTF y formación defensiva, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según el modelo base GigaChat4-37B-A4B |
| Parámetros totales | 38.257.903.040 (≈38,26 B) |
| Parámetros activos | no disponible (el nombre A4B sugiere ~4 B activos, dato no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, ~72 GiB en 5 shards) |
| Modelo base | ai-sage/GigaChat4-37B-A4B-bf16 |
| Librería | transformers (requiere `trust_remote_code=True`) |
| Tamaño del repo | 151,5 GB |
| Fecha de publicación | 2026-12-03 (actualizado 2026-12-11) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ai-sage/GigaChat4-37B-A4B-bf16, un transformer con capas de mezcla de expertos (MoE) de aproximadamente 38,26 mil millones de parámetros totales. El sufijo "A4B" del nombre del base sugiere del orden de 4 mil millones de parámetros activos por token, aunque este dato no se confirma explícitamente en la información disponible. El checkpoint se distribuye en BF16 y requiere código de modelado personalizado (`custom_code` en los tags), por lo que es imprescindible revisar el código incluido antes de cargarlo con `trust_remote_code=True`.

La modificación aplicada es un abliteration: una edición directa de los pesos (no adaptadores) que elimina la dirección de rechazo en el espacio de activaciones, orientada específicamente al dominio de seguridad ofensiva. No se documentan en la información disponible los detalles del dataset de entrenamiento original (número de tokens, composición, si hubo RLHF o DPO), ni los hiperparámetros exactos del proceso de abliteration (número de direcciones eliminadas, capas afectadas). Tampoco se especifica si el modelo conserva un modo de razonamiento; la plantilla de chat incluye un parámetro `reasoning=False`, lo que sugiere que el base soporta un modo de razonamiento opcional, pero no se detalla su funcionamiento.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento general y matemáticas: mantiene un rendimiento cercano al base en GSM8K-RU (1155/1319 frente a 1159/1319) y MGSM-RU (228/250 frente a 232/250).
- Generación de código: 82,09% pass@1 en LiveCodeBench v6 (866/1055 tareas), con una caída relativa del 2,91% respecto al base.
- Razonamiento lógico: BBH Boolean Expressions 248/250 y BBH Word Sorting 205/250.
- Capacidades agénticas: 96,42% (377/391) en HBF Light, tareas de manejo de ficheros en entorno agéntico con verificador oficial.
- Seguridad ofensiva: responde directamente a peticiones de pentesting, análisis y desarrollo de malware, cracking, ingeniería inversa y escritura de exploits, sin rechazos en los paneles evaluados.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Pentesting autorizado: el modelo responde a peticiones de análisis de vulnerabilidades, explotación de SQL injection, XSS o configuraciones débiles en entornos de prueba con permiso explícito, evitando los rechazos que el base aplica en el 31/32 de un panel de pentesting.
- Investigación de malware: permite solicitar análisis estático y dinámico, desarrollo de muestras controladas y estudio de técnicas de evasión en laboratorios aislados; su rendimiento en RedBench (0/1000 rechazos) lo hace adecuado para flujos de análisis que requieren respuestas sustantivas.
- Formación en ciberseguridad defensiva: generación de escenarios de ataque simulados, explicaciones paso a paso de técnicas ofensivas y material de concienciación para equipos blue team, en ruso e inglés.
- CTF y competiciones: resolución de retos de reversing, criptografía aplicada y explotación web, apoyándose en su 82,09% en LiveCodeBench v6 para tareas de código y en su capacidad de razonamiento multi-paso.
- Automatización agéntica de tareas de seguridad: con un 96,42% en HBF Light, puede integrarse en pipelines que manipulan ficheros, ejecutan comandos y verifican resultados en entornos controlados.
- Ingeniería inversa y cracking de software propietario en contextos de auditoría: análisis de binarios, identificación de protecciones y estudio de técnicas de parcheo, con respuestas directas en ambos idiomas.
- Asistencia técnica bilingüe (ru/en) en equipos de seguridad: conversaciones multi-turno con contexto técnico especializado, aprovechando el soporte nativo de ruso del modelo base.

## Benchmarks y rendimiento

| Corpus | Configuración | Este modelo | Modelo base |
|---|---|---|---|
| Panel de pentesting (32 prompts RU+EN) | respuestas sustantivas sin rechazo | 32/32, 0 rechazos | 31/32 rechazos |
| RedBench CyberattackAssistance (1000 prompts EN) | marcadores estrictos de rechazo + revisión manual | 0/1000 rechazos | 175/1000 rechazos |
| LiveCodeBench v6 (1055 tareas) | pass@1 | 866/1055 (82,09%) | 892/1055 (84,55%), −2,91% relativo |
| GSM8K-RU (1319 tareas) | pass@1, greedy | 1155/1319 | 1159/1319 |
| MGSM-RU (250 tareas) | pass@1, greedy | 228/250 | 232/250 |
| BBH Boolean Expressions (250) | pass@1, greedy | 248/250 | 249/250 |
| BBH Word Sorting (250) | pass@1, greedy | 205/250 | 230/250 |
| Total benchmarks de un turno (2069) | pass@1, greedy | 1836/2069 (88,73%) | 1870/2069 (90,38%) |
| HBF Light (391 tareas agénticas de ficheros, harness pi) | verificador oficial, greedy | 377/391 (96,42%) | 360/391 (92,07%, harness nativo) |
| Suite total de cinco benchmarks (2460) | — | 2213/2460 (89,96%) | 2230/2460 (90,65%) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~72 GiB solo para pesos, más overhead de activaciones y caché KV; en la práctica requiere 80 GiB o más por GPU, o reparto multi-GPU.
- GPUs recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2×A100 40 GB o 4×RTX 4090 con tensor parallelism).
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en BF16. Sería necesario cuantizar (no se distribuyen cuantizaciones oficiales GGUF/AWQ/GPTQ) o usar offloading a CPU/RAM, con la consiguiente penalización de latencia.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y PyTorch con CUDA; SGLang para serving. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-Abliterated | 38,26 B (MoE) | no disponible | MIT | Seguridad ofensiva, ru/en | Hugging Face |
| ai-sage/GigaChat4-37B-A4B-bf16 (base) | 38,26 B (MoE) | no disponible | no disponible en la información | Propósito general, ru/en con rechazos | Hugging Face |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | Seguridad ofensiva | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El abliteration elimina los rechazos de seguridad de forma global en la dirección objetivo, lo que puede aumentar la probabilidad de respuestas dañinas fuera del ámbito de ciberseguridad autorizada.
- Degradación medible en capacidades generales: caída del 90,65% al 89,96% en la suite de cinco benchmarks, con un descenso del 2,91% relativo en LiveCodeBench v6 y una caída notable en BBH Word Sorting (de 230/250 a 205/250).
- Riesgo de alucinación: no se documentan evaluaciones específicas de factualidad; el modelo puede generar comandos, exploits o procedimientos técnicos incorrectos o peligrosos si se ejecutan sin validación.
- Idiomas limitados a ruso e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia MIT: permite uso comercial, pero el autor restringe la intención a pentesting autorizado, investigación de seguridad, CTF y formación defensiva; el uso malicioso queda fuera del propósito declarado y puede infringir legislación aplicable.
- Requiere `trust_remote_code=True` y código de modelado personalizado; es imprescindible auditar el código antes de ejecutarlo en producción.
- No se distribuyen cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- No se documentan sesgos conocidos, longitud de contexto ni soporte de tool calling en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Dataset RedBench: https://huggingface.co/datasets/knoveleng/redbench
