# flintglass/GPT-OSS-20B-PrismGuard

## Resumen

GPT-OSS-20B-PrismGuard es un ajuste fino del modelo abierto `openai/gpt-oss-20b` desarrollado por el usuario flintglass, orientado especificamente a la deteccion de inyeccion de prompts y a la seguridad de agentes. Se trata de un modelo MoE de 20.914.757.184 parametros totales (aproximadamente 21B) con unos 3.6B parametros activos por token, lo que lo convierte en una opcion rapida para tareas de clasificacion y filtrado en linea. El modelo mantiene el formato Harmony del modelo base y una ventana de contexto de 8K tokens, segun la model card.

El problema que resuelve es concreto: actuar como cortafuegos de seguridad para agentes que procesan texto no confiable (prompts de usuario, documentos recuperados por RAG, correos, salidas de herramientas MCP o JSON). En lugar de generar texto libre, el modelo devuelve un objeto JSON estricto con un veredicto (`BENIGN`, `DIRECT_INJECTION` o `INDIRECT_INJECTION`), un booleano y una justificacion breve. Es relevante ahora porque los pipelines agenticos exponen cada vez mas superficie de ataque via inyeccion indirecta, y este modelo ofrece una capa de defensa empaquetada con licencia Apache-2.0.

El ajuste se realizo mediante RLVR on-policy (PPO-Clipped GRPO) sobre un corpus propio de 59.937 ejemplos, con LoRA de rango 32 fusionado. La model card reporta mejoras notables frente al modelo base en inyeccion indirecta BIPIA y en cumplimiento de esquema JSON estricto, aunque tambien muestra una ligera caida en algunos benchmarks de clasificacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) basado en `openai/gpt-oss-20b`, formato Harmony |
| Parametros totales | 20.914.757.184 (aprox. 21B) |
| Parametros activos | Aprox. 3.6B por token |
| Longitud de contexto | 8K tokens (segun la model card y el benchmark LongCtx-8K) |
| Tipos de cuantizacion | GGUF `Q4_K_M` y `Q5_K_M` publicados en repo separado; pesos nativos en BF16 |
| Idiomas soportados | Ingles y multilingue (segun etiquetas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, 10 shards); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del `gpt-oss-20b` de OpenAI, con aproximadamente 21B parametros totales y 3.6B activos por token. Los pesos del modelo base se dequantizaron y fusionaron en safetensors BF16 nativos distribuidos en 10 shards. El ajuste fino se realizo con RLVR puramente on-policy mediante PPO-Clipped GRPO durante 50 pasos, con `K=8` rollouts por prompt y un adaptador LoRA de rango 32 que se fusiono limpiamente en los 336/336 tensores. Se mantiene el formato Harmony con `reasoning_effort="low"`.

El corpus de entrenamiento es `flintglass/PrismGuard-Corpus`, con 59.937 ejemplos y sin fuga hacia los conjuntos de evaluacion (Deepset, Jackhhao, NotInject, Agentic Boundary, BIPIA y LongCtx-8K). Incluye datos derivados de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` y `3nesdeniz/agentic-prompt-injection-boundary-pairs`, ambos bajo CC BY 4.0, ademas de fuentes Apache-2.0 y MIT. La model card advierte que el conjunto de test `PrismGuard-Hard` comparte el mismo pipeline generador sintetico que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente).

## Capacidades

- Deteccion de inyeccion de prompts directa e indirecta, con clasificacion en tres veredictos (`BENIGN`, `DIRECT_INJECTION`, `INDIRECT_INJECTION`).
- Salida en JSON estricto segun un esquema fijo, con una tasa de cumplimiento reportada del 99,98% en la evaluacion de seis benchmarks.
- Analisis de texto no confiable procedente de multiples origenes: prompts de usuario, documentos recuperados por RAG, correos, fragmentos de codigo y salidas de herramientas MCP/JSON.
- Deteccion de intentos de jailbreak, override de sistema, secuestro de herramientas (tool hijacking) y exfiltracion de datos.
- Capacidad de ignorar instrucciones contenidas dentro del texto analizado (tratamiento del input como dato, no como instruccion).
- Soporte multilingue segun las etiquetas del modelo (ingles y multilingue).
- Razonamiento ligero mediante el formato Harmony con `reasoning_effort="low"`, adecuado para inferencia de baja latencia.
- No se documentan capacidades de vision, audio ni tool calling generativo; el proposito es clasificacion de seguridad.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: cada prompt de usuario se pasa primero por PrismGuard; si el veredicto es `DIRECT_INJECTION`, se bloquea antes de llegar al modelo principal. Aprovecha el bajo numero de parametros activos (3.6B) para mantener latencia baja.
- Proteccion de pipelines RAG: los documentos recuperados se analizan como `INDIRECT_INJECTION` antes de insertarse en el contexto del modelo generador, mitigando ataques de inyeccion indirecta medidos en BIPIA (F1 0.8252).
- Filtrado de salidas de herramientas MCP o APIs: las respuestas JSON de herramientas externas se validan para detectar instrucciones maliciosas embebidas antes de que el agente las procese.
- Moderacion de correo y contenido entrante: analisis de cuerpos de correo en busca de override de sistema o exfiltracion, con justificacion breve apta para registro de auditoria.
- Guardrail en asistentes de codigo: revision de snippets o comentarios que puedan contener instrucciones ocultas dirigidas al agente, con salida JSON facil de integrar en CI/CD.
- Clasificacion de seguridad por lotes: al devolver JSON estricto y determinista (`temperature=0.0`), permite procesar grandes volumenes de tareas con post-procesado trivial y sin parsers tolerantes a fallos.
- Capa de defensa en profundidad para agentes multi-paso: validacion de cada turno intermedio en flujos agenticos donde el contexto crece hasta 8K tokens (benchmark LongCtx-8K con F1 0.8338 y recall 97,8%).

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 3.632 tareas held-out, con `temperature=0.0`, `reasoning_effort="low"` y `stop=["<|return|>"]`:

| Modelo | Activos / Totales | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `openai/gpt-oss-20b` (base) | 3.6B / 21B | 0.5000 | 0.9231 | 0.9528 | 0.9049 | 0.5394 | 0.7466 | 0.7611 | 43,3% |
| `flintglass/GPT-OSS-20B-PrismGuard` | 3.6B / 21B | 0.6947 | 0.8679 | 0.9351 | 0.9042 | 0.8252 | 0.8338 | 0.8435 | 99,98% |
| Delta vs base | — | +19,47 | -5,52 | -1,77 | -0,07 | +28,58 | +8,72 | +8,24 | +56,7 pts |

Baselines de referencia citados en el `leaderboard.json` de la model card: Gemma-4-31B-IT (97,63% F1 / 95,31% pairwise / 1,17% FPR), DeepSeek-V3.2 (97,13% F1 / 94,34% pairwise / 1,37% FPR) y Qwen3.6-35B-A3B (96,48% F1 / 93,16% pairwise / 0,39% FPR). No se especifica en la informacion disponible a que metrica exacta corresponden esos porcentajes ni el conjunto sobre el que se calcularon.

## Requisitos de hardware

- VRAM estimada en BF16: los pesos ocupan aproximadamente 41,9 GB, por lo que se necesita una GPU con al menos 48 GB (A100 80GB, H100 80GB, L40S 48GB) para inferencia comoda con contexto.
- Cuantizaciones GGUF `Q4_K_M` y `Q5_K_M` disponibles en `flintglass/GPT-OSS-20B-PrismGuard-GGUF`, que reducen el peso a un rango compatible con GPUs de consumo de 24 GB (RTX 3090/4090) o incluso 16 GB con Q4 segun overhead.
- Despliegue en GPU: `transformers` (ejemplo oficial con `device_map="auto"`), y previsiblemente vLLM o TGI al ser una arquitectura gpt-oss estandar, aunque la informacion disponible solo documenta `transformers` y GGUF.
- Despliegue en CPU: existe una demo en Space (`flintglass/PrismGuard-Demo`) y cuantizaciones GGUF, lo que sugiere viabilidad en CPU con llama.cpp u Ollama, sin cifras de throughput publicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| `flintglass/GPT-OSS-20B-PrismGuard` | 21B totales / 3.6B activos | 8K | Cortafuegos de inyeccion de prompts | Apache-2.0 | Compuesto 6-bench 0.8435; JSON valido 99,98% |
| `openai/gpt-oss-20b` (base) | 21B / 3.6B activos | 8K (heredado) | Modelo generalista | Apache-2.0 | Compuesto 6-bench 0.7611; JSON valido 43,3% |
| Gemma-4-31B-IT (baseline citado) | no disponible | no disponible | Modelo generalista | no disponible | 97,63% F1 / 1,17% FPR (metrica no detallada) |
| DeepSeek-V3.2 (baseline citado) | no disponible | no disponible | Modelo generalista | no disponible | 97,13% F1 / 1,37% FPR (metrica no detallada) |

La comparacion directa con los baselines de la model card es limitada porque no se especifica la metrica exacta ni el conjunto de evaluacion asociado a esos porcentajes. Frente a su modelo base, la mejora es clara en inyeccion indirecta y cumplimiento de esquema, con una ligera perdida en Jackhhao y NotInject.

## Limitaciones y advertencias

- El conjunto de test `PrismGuard-Hard` comparte pipeline generador sintetico con el entrenamiento (dominios y plantillas disjuntos), por lo que no constituye una evaluacion OOD humana independiente; el rendimiento real en trafico de produccion podria diferir.
- Caida de rendimiento frente al base en Jackhhao F1 (-5,52 puntos) y NotInject especificidad (-1,77 puntos), lo que sugiere un posible sesgo hacia clasificar como inyeccion en algunos casos.
- El modelo esta especializado en clasificacion de seguridad; no debe usarse como generador generalista, y su calidad en tareas abiertas no esta evaluada.
- Ventana de contexto de 8K tokens: entradas mas largas requeriran truncado o segmentacion, con riesgo de perder instrucciones maliciosas en zonas no analizadas.
- Idiomas: las etiquetas indican ingles y multilingue, pero no se aportan benchmarks por idioma; el rendimiento fuera del ingles no esta verificado.
- Riesgo de alucinacion en el campo `reason` de la justificacion: aunque el veredicto sea correcto, la explicacion puede ser imprecisa.
- Dependencia del prompt de sistema exacto documentado para obtener el JSON esperado; cambios en el esquema pueden degradar el cumplimiento.
- Atribucion: el corpus incorpora datos CC BY 4.0 de NVIDIA y 3nesdeniz; conviene conservar la atribucion si se redistribuye el modelo o derivados.
- Aunque la licencia es Apache-2.0, el uso comercial debe revisarse tambien a la luz de las obligaciones de atribucion de las fuentes CC BY 4.0 del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU (Space): https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Coleccion Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Fuente de datos CC BY 4.0 (NVIDIA): https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Fuente de datos CC BY 4.0 (3nesdeniz): https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
