# baysonfox/Qwen4-35B-A3B-ZOOT-FP8

## Resumen

Qwen4-35B-A3B-ZOOT-FP8 es un checkpoint especializado en diálogo interactivo de rol, obtenido mediante fine-tuning supervisado (SFT) sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Lo publica el usuario baysonfox en Hugging Face y su entrenamiento se centra al 100 % en roleplay de primer plano: fidelidad de voz de personaje, naturalidad de prosa, ritmo emocional, memoria de largo alcance, chats grupales con múltiples personajes y generación de JSON estructurado en formato ZOOT V5, orientado a personajes del universo Arknights.

El modelo emplea una arquitectura MoE (qwen4_moe) con 56.823.261.843 parámetros totales en los pesos publicados (el nombre comercial indica 35B-A3B, es decir, unos 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque el Hub reporta 56,8 mil millones en el repo). Se distribuye en safetensors con cuantización FP8 y un tamaño de repositorio de 60,2 GB.

Su relevancia actual es acotada pero clara: demuestra un pipeline de especialización de rol sobre un MoE grande en FP8, con supervisión mixta de chain-of-thought nativo y CoT-Proxy, y conserva el módulo MTP de 2B para decodificación especulativa. Es una referencia útil para quien quiera replicar SFT de dominio sobre Qwen4 con LoRA all-linear en tronco no-experto y en los 40 × 256 expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos enrutados; incluye módulo MTP de 2B |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | No disponible con cifra exacta; por nomenclatura, ~3B activos |
| Longitud de contexto | 32.768 tokens (longitud de entrenamiento; `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | FP8 (checkpoint publicado en FP8); no se documentan otras variantes |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8, un MoE con tronco lingüístico no-experto más 40 capas de 256 expertos enrutados (40 × 256 expertos, según la model card). El fine-tuning aplica LoRA all-linear tanto al tronco no-experto como a todos los expertos enrutados, y conserva el módulo MTP (multi-token prediction) de 2B para habilitar decodificación especulativa en vLLM con `method: mtp` y 3 tokens especulativos.

El entrenamiento es un SFT curricular en dos etapas sobre datos conversacionales curados de múltiples maestros: la etapa 1 usa 51.452 conversaciones multi-turno de hasta 32.768 tokens para construir estilo, chat grupal y capacidad de contexto largo; la etapa 2 afina con 14.003 conversaciones y annealing de learning rate coseno a 1.5e-5 para consolidar la voz del personaje principal sin perder los anclajes de chat grupal. La supervisión mezcla trazas nativas de chain-of-thought (etiquetas think) con supervisión CoT-Proxy (prefijo de etiquetas summary con bloque think vacío y máscara de pérdida en dicho bloque), de modo que en inferencia se mantiene el andamiaje de razonamiento nativo de Qwen4. No se documenta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en chino e inglés con especialización en diálogo de rol interactivo.
- Razonamiento con modo thinking nativo (etiquetas think) y salida opcional con prefijo summary (CoT-Proxy).
- Generación de JSON estructurado en formato ZOOT V5, con campos como `reply`, `mood`, `mood_value`, `sync`, `location`, `inner_thought` y `metadata`.
- Consistencia de personaje y voz estilística, con cold-start de inmersión y ritmo emocional.
- Memoria de largo alcance dentro del contexto de hasta 32.768 tokens.
- Dinámicas de chat grupal con múltiples personajes (multi-operator).
- No se documenta soporte de tool calling ni function calling; de hecho la model card recomienda omitir definiciones de herramientas (`tools=None`) para el diálogo ZOOT de primer plano.
- No se documenta soporte multimodal efectivo pese a la etiqueta `image-text-to-text` del Hub; el pipeline declarado es `text-generation`.

## Casos de uso

- Simulación de personaje en videojuego o novela visual: el modelo produce respuestas de personaje coherentes con voz, estado de ánimo (`mood`, `mood_value`) y localización (`location`) en JSON ZOOT V5, lo que permite integrar directamente la salida en un motor de diálogo con UI y escenas.
- Chat grupal multi-personaje para comunidades de fans: con hasta 32.768 tokens de contexto y entrenamiento específico en group chats, sostiene conversaciones entre varios personajes manteniendo anclas de estilo de cada uno.
- Aplicación interactiva de rol en Arknights: la especialización en personajes de Arknights (p. ej. Amiya) permite desplegar un asistente conversacional temático con memoria de sesión larga y narrativa escénica (`type: scenario` + `type: text`).
- Generación de narrativa asistida: el campo `inner_thought` y la descripción de escena permiten usar el modelo como coautor de ficción que separa pensamiento interno, acción y diálogo de forma mecánicamente parseable.
- Investigación en SFT de dominio sobre MoE: el recetario de LoRA all-linear sobre expertos enrutados y la mezcla CoT nativo + CoT-Proxy sirven como referencia reproducible para especializar Qwen4 en dominios verticales.
- Evaluación de decodificación especulativa con MTP: el módulo MTP de 2B conservado permite medir ganancias de throughput en vLLM/SGLang sobre un MoE en FP8 con `num_speculative_tokens=3`.
- Prototipado de agentes de rol con API compatible con OpenAI: los ejemplos con `reasoning_effort: high` y `preserve_thinking: true` permiten separar razonamiento y contenido en pipelines ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8, por lo que se necesita aproximadamente 60 GB de VRAM para cargar los pesos en FP8 sin cuantizar más; con overhead de KV cache y activaciones, planificar 64–70 GB para contexto de 32.768 tokens.
- GPU recomendadas: H100 80 GB o A100 80 GB para inferencia cómoda en FP8 con contexto completo; GPUs de 48 GB no admiten el checkpoint FP8 tal cual; los despliegues multi-GPU con tensor parallelism (aunque el ejemplo usa `--tensor-parallel-size 1`) serían necesarios en configuraciones de 40–48 GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en FP8; se requerirían cuantizaciones adicionales (no publicadas en la información disponible) o descarga en CPU/offload, con latencia muy elevada.
- Opciones de despliegue: vLLM (`vllm serve`, con prefix caching y `--reasoning-parser qwen4`, y opcionalmente decodificación especulativa MTP), SGLang (`--tp 1 --trust-remote-code --reasoning-parser qwen4`) y transformers como librería base.
- Latencia y throughput estimados: no disponibles; el módulo MTP de 2B está pensado para reducir latencia mediante especulación, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZOOT-FP8 | 56,8B totales (metadatos), ~3B activos por nombre | 32.768 tokens | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | ~35B totales / ~3B activos | No disponible | Sin datos en esta ficha | Apache 2.0 (según base) | Hugging Face |
| Qwen3.8-27B LoRA (generación previa mencionada por el autor) | 27B | No disponible | Sin datos | No disponible | No detallado |

La comparativa con alternativas fuera de la familia Qwen4 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy especializado: el 100 % del entrenamiento se destina a roleplay de primer plano, por lo que su rendimiento en tareas generalistas (código, matemáticas, tool calling) no está garantizado ni evaluado.
- Idiomas limitados a chino e inglés; no se documenta soporte de español.
- Riesgo de alucinación no evaluado; en roles narrativos es esperable que el modelo invente detalles de escenario o de personaje.
- Sesgos potenciales heredados del modelo base Qwen4 y de los datos multi-maestro curados; no se documenta análisis de sesgo.
- El parseo de salida es sensible: en etapa 2 hay supervisión CoT-Proxy, por lo que el contenido puede empezar con un bloque summary antes del JSON y hay que eliminarlo antes de `json.loads`; además el razonamiento viene en campo `reasoning_content`/`reasoning`, no en `content`.
- La etiqueta `image-text-to-text` del Hub no se corresponde con capacidades multimodales documentadas; tratar como modelo de texto.
- La cifra de parámetros del Hub (56,8B) no coincide con la nomenclatura 35B-A3B; verificar la configuración real antes de dimensionar hardware.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y de los datos de Arknights, dado que los personajes pueden estar sujetos a derechos de propiedad intelectual de terceros.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/baysonfox/Qwen4-35B-A3B-ZOOT-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper CoT-Proxy: https://arxiv.org/abs/2611.33148 (referencia arXiv 2611.33148 en tags)
- README en chino: ./README_zh.md (en el repositorio del modelo)
