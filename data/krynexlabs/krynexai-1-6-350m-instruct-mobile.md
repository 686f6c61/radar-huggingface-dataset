# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile

## Resumen
KrynexAI 1.6 Instruct Mobile es un modelo de lenguaje causal compacto de 350M parámetros (361.821.120 reales según los pesos en safetensors) desarrollado por KrynexLabs. Se trata de un ajuste fino supervisado y posterior DPO sobre HuggingFaceTB/SmolLM2-360M-Instruct, orientado a inferencia en dispositivo (on-device) y entornos edge donde el presupuesto de cómputo y memoria es muy limitado. Su interés radica en ofrecer instrucciones, generación de texto y function calling en un tamaño que cabe en cualquier dispositivo moderno, incluyendo navegadores vía Transformers.js y móviles.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y en múltiples formatos (safetensors, ONNX, GGUF y Transformers.js), lo que facilita su integración en pipelines muy diversos. La model card declara un entrenamiento sobre 4 billones de tokens con una mezcla de FineWeb-Edu, DCLM y The Stack, seguido de SFT y DPO con UltraFeedback. Aunque el tamaño es reducido, el modelo declara soporte de function calling gracias a datasets tipo Synth-APIGen-v0.1.

La relevancia actual viene dada por la demanda creciente de SLM (small language models) que puedan ejecutarse localmente sin GPU dedicada, con privacidad por diseño y latencia baja. KrynexAI 1.6 se posiciona en esa categoría, con la advertencia de que su rendimiento absoluto es limitado por el tamaño y que los idiomas declarados (inglés, francés y chino) no incluyen el castellano de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (causal LM) |
| Parametros totales | 361.821.120 (350M nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | safetensors en bfloat16, ONNX, GGUF (variantes no detalladas), Transformers.js |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF, Transformers.js |

## Arquitectura y entrenamiento
KrynexAI 1.6 es un transformer decoder causal estándar, derivado de SmolLM2-360M-Instruct. La model card declara un preentrenamiento sobre 4 billones de tokens con una combinación de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios que el autor afirma que publicará. El entrenamiento se realizó en 64 GPUs H100 con el framework nanotron y precisión bfloat16.

La fase de instrucción combina SFT sobre datasets públicos y propios, seguida de DPO con UltraFeedback. La model card menciona además el uso de datasets de Argilla como Synth-APIGen-v0.1 para habilitar tareas de reescritura, resumen y function calling. No se detalla la composición exacta de la mezcla SFT ni el número de tokens de cada fase, ni se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de texto coherente en inglés, con soporte declarado también para francés y chino.
- Seguimiento de instrucciones y conversación multi-turno (chat template incluida).
- Conocimiento general y razonamiento de varios pasos, limitado por el tamaño del modelo.
- Reescritura de texto y resumen.
- Function calling / tool calling (declarado en la model card, apoyado en Synth-APIGen-v0.1).
- Ejecución on-device: pensado para CPU, móvil y navegador (Transformers.js).
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso
- Asistentes embebidos en aplicaciones móviles: el modelo cabe en memoria de un smartphone moderno en cuantización baja y permite respuestas locales sin conexión, preservando la privacidad del usuario.
- Autocompletado y reescritura en editores de texto: con 350M parámetros la latencia en CPU es baja, lo que permite sugerencias en tiempo real dentro de un editor o IDE ligero.
- Clasificación y resumen de documentos cortos en pipelines edge: útil para preprocesar correos, tickets o notas antes de enviarlos a un modelo mayor, reduciendo coste y latencia.
- Function calling en agentes ligeros: puede invocar APIs sencillas en flujos de automatización doméstica o integraciones de bajo coste, aunque con fiabilidad limitada por el tamaño.
- Chat de soporte de primer nivel en dispositivos sin GPU: adecuado para responder FAQ y derivar consultas complejas a un modelo mayor en el backend.
- Prototipado rápido y educación: permite a desarrolladores e investigadores experimentar con SFT/DPO y chat templates en hardware modesto, sin necesidad de infraestructura dedicada.
- Inferencia en navegador con Transformers.js: demos interactivas y asistentes web que se ejecutan íntegramente en el cliente, sin backend.

## Benchmarks y rendimiento

Modelo base (preentrenado), evaluación zero-shot con lighteval:

| Metrica | KrynexAI 1.6 |
|---|---|
| HellaSwag | 54.5 |
| ARC (media) | 53.0 |
| PIQA | 71.7 |
| MMLU (cloze) | 35.8 |
| CommonsenseQA | 38.0 |
| TriviaQA | 16.9 |
| Winogrande | 52.5 |
| OpenBookQA | 37.4 |
| GSM8K (5-shot) | 3.2 |

Modelo instruct:

| Metrica | KrynexAI 1.6 |
|---|---|
| IFEval (media prompt/inst) | 41.0 |
| MT-Bench | 3.66 |
| HellaSwag | 52.1 |
| ARC (media) | 43.7 |
| PIQA | 70.8 |
| MMLU (cloze) | 32.8 |
| BBH (3-shot) | 27.3 |
| GSM8K (5-shot) | 7.43 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: en bfloat16, los 361,8M de parámetros ocupan aproximadamente 0,72 GB; en cuantización de 8 bits, unos 0,36 GB; en 4 bits, unos 0,18 GB (sin contar overhead de runtime y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs integradas modestas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU y móvil.
- Opciones de despliegue: transformers, TRL (`trl chat`), llama.cpp (GGUF), Transformers.js, ONNX Runtime y text-generation-inference (endpoints compatibles según los tags).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| KrynexAI 1.6 Instruct Mobile | 361,8M | no disponible | Apache 2.0 | safetensors, ONNX, GGUF, Transformers.js | Derivado de SmolLM2-360M-Instruct |
| SmolLM2-360M-Instruct (modelo base) | 360M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Referencia directa del ajuste |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con soporte multilingüe amplio |
| TinyLlama-1.1B-Chat | ~1,1B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Mayor tamaño, mayor coste de inferencia |

Los datos de contexto y benchmarks de los modelos comparados no se han verificado en la información proporcionada; se indican como referencia cualitativa.

## Limitaciones y advertencias
- Tamaño reducido: el rendimiento en conocimiento factual, matemáticas y razonamiento complejo es bajo (GSM8K 7,43 en instruct, MMLU 32,8), por lo que no es adecuado para tareas que exijan precisión alta.
- Riesgo elevado de alucinación en preguntas factuales, especialmente en TriviaQA (16,9 en base).
- Idiomas declarados: inglés, francés y chino; no se declara soporte de castellano, por lo que su uso en español puede degradarse.
- Longitud de contexto no documentada en la información disponible; conviene verificarla antes de usarlo en conversaciones largas.
- El function calling está declarado pero no se aportan métricas específicas de fiabilidad; en producción conviene validar las llamadas generadas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo deriva de SmolLM2-360M-Instruct, cuyos términos conviene revisar adicionalmente.
- No se documentan sesgos específicos ni evaluaciones de seguridad; se recomienda auditoría propia antes de desplegarlo en aplicaciones sensibles.

## Enlaces
- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset mencionado (Argilla Synth-APIGen-v0.1): no disponible como enlace en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
