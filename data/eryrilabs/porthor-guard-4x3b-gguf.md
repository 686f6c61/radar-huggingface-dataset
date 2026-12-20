# EryriLabs/porthor-guard-4x3b-GGUF

## Resumen

Porthor Guard 4x3B es un modelo de moderación de contenido con arquitectura Mixture-of-Experts (MoE) de cuatro expertos y enrutamiento top-2, desarrollado por EryriLabs sobre la base `mistral3`. El checkpoint almacena 10,05 mil millones de parámetros, de los cuales 5,64 mil millones están activos por token en la parte de texto, y ofrece una ventana de contexto de 32k tokens con extensión YaRN. Este repositorio concreto (`EryriLabs/porthor-guard-4x3b-GGUF`) contiene únicamente los pesos cuantizados en formato GGUF para ejecutarse con `llama.cpp` estándar, sin necesidad de compilaciones parcheadas ni hooks de runtime.

El modelo resuelve tres tareas desde un único checkpoint: clasificación binaria de daño, moderación consciente del exceso de rechazo (over-refusal) y extracción de entidades PII. Su relevancia práctica radica en que combina cuatro especialistas (moderación general, detección de PII, razonamiento de políticas y salida estructurada en JSON) en un solo cuerpo compartido de atención, normas y embeddings, con un router que selecciona dos expertos por token y por capa. Se distribuye bajo licencia Apache-2.0 con uso comercial permitido.

El entrenamiento se limita a los 26 gates del router (319.488 valores) y a una LoRA de 9,4 millones de valores sobre las proyecciones de atención; el resto de los pesos se copia de los checkpoints upstream y se verifica byte a byte. La build evaluada es Q4_K_M (~6,16 GB), y el resto de cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q3_K_M) son builds de conveniencia sin evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral3`, 26 capas, MoE con 4 expertos y enrutamiento top-2 |
| Parametros totales | 10,05 B almacenados (texto); 10,47 B incluyendo la torre de visión |
| Parametros activos | 5,64 B (texto); 6,06 B incluyendo visión |
| Longitud de contexto | 32k tokens (YaRN: `temperature_scale` 0.100, `yarn_log_multiplier` 1.0, `key_length` 128) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (evaluada), Q3_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`), cuantizado desde un maestro bf16 |

## Arquitectura y entrenamiento

Porthor Guard es un transformer MoE de 26 capas con cuatro expertos por capa, todos con la misma geometría, y un router que elige los dos expertos principales por token y capa, mezclándolos. Los cuatro expertos provienen de checkpoints distintos: el experto 0 parte de Shieldstral-1.0-3B (moderación general, FFN sin tocar); el experto 1 de OpenMed/Ministral-3B-PII-Preview (detección y extracción de PII); el experto 2 de Ministral-3-3B-Reasoning-2512 (razonamiento de políticas, casos límite y prompts con forma de jailbreak); y el experto 3 de Ministral-3-3B-Instruct-2512 (salida estructurada y JSON). Todos comparten un único conjunto de capas de atención, normas y embeddings.

El entrenamiento es mínimo por diseño: se entrenan los 26 gates del router (319.488 valores) y una LoRA de 9,4 millones de valores sobre las proyecciones de atención. Todo lo demás se copia de los checkpoints upstream y se verifica byte-idéntico tras cada paso. Los 26 gates del router (`ffn_gate_inp`) se almacenan en f32 en todos los ficheros, de modo que el router nunca se cuantiza.

La torre de visión y su proyector se conservan byte-idénticos en los pesos, pero no se publica ningún `mmproj` y nunca se ha pasado una imagen por el modelo: en la práctica es solo texto. Las cinco cuantizaciones se generaron desde el mismo maestro bf16 con `llama-quantize` estándar, y cada una se comprobó que carga en `llama.cpp` y responde a las dos formas de tarea (veredicto binario vía logprobs y extracción de PII como JSON) antes de su publicación.

## Capacidades

- Clasificación binaria de daño (contenido dañino frente a no dañino) mediante veredicto con logprobs.
- Moderación consciente del exceso de rechazo (over-refusal-aware), orientada a no bloquear contenido legítimo.
- Extracción de entidades PII con salida en JSON estructurado.
- Razonamiento de políticas y casos límite, incluyendo prompts con forma de jailbreak (experto 2).
- Salida estructurada tipo taxonomía y JSON (experto 3).
- Enrutamiento top-2 por token y capa entre cuatro especialistas.
- Contexto de 32k tokens con extensión YaRN.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades de visión: la torre existe en los pesos pero no hay `mmproj` publicado ni se ha pasado ninguna imagen; en la práctica, solo texto.

## Casos de uso

- Moderación de contenido en plataformas UGC: el modelo emite un veredicto binario de daño vía logprobs sobre publicaciones o comentarios, con 32k tokens de contexto para revisar hilos completos y no solo mensajes aislados.
- Extracción de PII en pipelines de datos: el experto 1 detecta y extrae entidades personales en JSON estructurado, lo que permite anonimizar registros antes de almacenarlos o enviarlos a otros sistemas.
- Filtrado de prompts en aplicaciones con LLM: el experto 2 razona sobre casos límite y prompts con forma de jailbreak, útil como guardia de entrada antes de reenviar peticiones a un modelo generativo.
- Clasificación taxonómica de incidentes: el experto 3 produce salida estructurada en JSON, adecuada para etiquetar casos de moderación según una taxonomía fija e integrarlos en un sistema de tickets o de auditoría.
- Despliegue en servidores sin GPU dedicada: al ser un GGUF de ~6,16 GB en Q4_K_M que corre en `llama.cpp` estándar (CPU o GPU), puede servir moderación en entornos con recursos limitados.
- Evaluación de exceso de rechazo en sistemas de seguridad: el modelo está diseñado para distinguir contenido dañino de contenido legítimo mal clasificado, lo que permite auditar falsos positivos de otras capas de moderación.
- Guardia de salida en asistentes conversacionales: con contexto de 32k puede revisar respuestas largas y conversaciones multi-turno antes de mostrarlas al usuario.

## Benchmarks y rendimiento

La model card menciona suites de iteración, una tabla de AUROC, cifras de over-refusal de XSTest, una "blind slice" y precisión de enrutamiento, todas medidas exclusivamente sobre la build Q4_K_M. Sin embargo, los valores numéricos concretos no aparecen en la información proporcionada.

No se han publicado resultados de benchmarks con cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,16 GB para Q4_K_M (build evaluada); ~4,95 GB para Q3_K_M; ~7,18 GB para Q5_K_M; ~8,26 GB para Q6_K; ~10,69 GB para Q8_0. Añadir espacio para la caché KV según la longitud de contexto (32k máximo).
- GPU recomendadas: no disponible en la información proporcionada; el modelo declara ejecutarse en `llama.cpp` (CPU o GPU) con cualquier build que soporte `mistral3`.
- Cabe en GPU de consumo: sí, la build Q4_K_M (~6,16 GB) entra en GPUs con 8 GB o más de VRAM; Q8_0 requiere ~11 GB.
- Opciones de despliegue: `llama.cpp` estándar (sin build personalizada ni servidor parcheado). El repositorio está marcado como `endpoints_compatible`. Otras opciones (vLLM, Ollama, TGI) no están confirmadas en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Porthor Guard 4x3B (Q4_K_M) | 10,05 B totales / 5,64 B activos | 32k | Moderación, PII, JSON, MoE 4 expertos top-2 | Apache-2.0 | GGUF en HF |
| Shieldstral-1.0-3B | ~3 B | no disponible | Moderación general (experto 0 upstream) | no disponible | HF |
| Ministral-3B-PII-Preview (OpenMed) | ~3 B | no disponible | Detección y extracción de PII (experto 1 upstream) | no disponible | HF |
| Ministral-3-3B-Reasoning-2512 | ~3 B | no disponible | Razonamiento de políticas (experto 2 upstream) | no disponible | HF |
| Ministral-3-3B-Instruct-2512 | ~3 B | no disponible | Salida estructurada / JSON (experto 3 upstream) | no disponible | HF |

Los cuatro modelos upstream son los componentes que Porthor combina en un solo checkpoint; no se dispone de datos comparativos de rendimiento entre ellos y Porthor en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La torre de visión está en los pesos pero no se publica `mmproj` y nunca se ha pasado una imagen: no usar como modelo multimodal.
- Solo la build Q4_K_M está evaluada; las cifras publicadas no son transferibles a Q8_0, Q6_K, Q5_K_M ni Q3_K_M. La cuantización de baja precisión (Q3_K_M) penaliza especialmente la salida JSON estructurada, que es una de las tareas distintivas del modelo.
- Riesgo de alucinación en la extracción de PII y en la clasificación: no se han publicado tasas de error ni métricas de calibración en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- El entrenamiento es mínimo (gates del router y una LoRA de atención); el comportamiento depende en gran medida de los checkpoints upstream, cuyas licencias y condiciones no se detallan en la información proporcionada.
- Licencia Apache-2.0 con uso comercial permitido, pero conviene verificar las licencias de los modelos upstream de los que provienen los expertos.
- El repositorio ocupa 37,2 GB en total por incluir las cinco cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/porthor-guard-4x3b-GGUF
- Modelo base (pesos completos y cita canónica): https://huggingface.co/EryriLabs/porthor-guard-4x3b
- Shieldstral-1.0-3B: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Ministral-3B-PII-Preview (OpenMed): https://huggingface.co/OpenMed/Ministral-3B-PII-Preview
- Ministral-3-3B-Reasoning-2512: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Ministral-3-3B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Referencias arXiv citadas en los tags: arXiv:2604.27818, arXiv:2603.27141, arXiv:2606.08919, arXiv:2410.10414, arXiv:2607.25857, arXiv:2403.07816, arXiv:2402.05859, arXiv:2405.11157, arXiv:2404.05993, arXiv:2306.01708, arXiv:2311.03099
