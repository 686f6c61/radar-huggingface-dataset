# artorialabs/MiniIndo

## Resumen

MiniIndo es una familia de modelos de lenguaje compactos especializados en indonesio, desarrollados por Nagisa Artoria bajo el sello artorialabs. Se construye mediante destilación de conocimiento y poda estructurada a partir de Qwen/Qwen2.5-0.5B-Instruct, con el objetivo de ofrecer inferencia 100 % local en CPUs de baja potencia sin GPU. La familia abarca variantes de 66M, 101M, 194M y 376M parámetros, todas derivadas del mismo backbone de 24 capas y con un vocabulario reducido de 151.936 a 20.000 tokens.

El modelo resuelve un problema concreto: servir como primera línea de respuesta local, rápida y con preservación de privacidad, antes de escalar consultas pesadas, fuera de contexto o en tiempo real a un agente en la nube. Para ello incorpora un mecanismo de doble escalado basado en un contrato de token explícito y en un umbral calibrado sobre la incertidumbre (logprobs medias por token). Está pensado para escenarios de atención conversacional en indonesio, especialmente integraciones con WhatsApp.

La relevancia actual radica en su enfoque CPU-first: el modelo se ha probado en un Intel Core i5-5200U a ~1,5 GHz con dos hilos, lo que lo sitúa en el extremo opuesto a los LLM que requieren aceleradores dedicados. La versión publicada en Hugging Face bajo el identificador artorialabs/MiniIndo contiene 101.454.976 parámetros en safetensors y se distribuye con licencia Apache 2.0, junto con cuantizaciones GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-0.5B-Instruct, con vocabulario reducido y poda de FFN |
| Parametros totales | 101.454.976 (variante publicada como safetensors); familia completa: 66M, 101M, 194M y 376M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento de destilación usa secuencias de 512 a 1280 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M y Q3_K_M (publicados); FP16 en checkpoints intermedios |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

MiniIndo parte de Qwen/Qwen2.5-0.5B-Instruct (494M parámetros, vocabulario de 151.936 tokens). La primera transformación es una compresión de vocabulario: se extraen los 20.000 tokens BPE más relevantes para indonesio, inglés y código, y se remapean `embed_tokens` y `lm_head` 1:1 mediante `id_map.pt`, reduciendo los embeddings de 136M a 17,92M de parámetros sin alterar la semántica de tokenización de Qwen2.5. Sobre esa base se aplican distintas estrategias de dimensionado: la variante de 376M conserva las 24 capas y el FFN de 4864 sin pérdida de pesos; la de 194M mantiene las 24 capas de atención intactas y poda el FFN de 4864 a 2048 por saliencia L2 activación × peso; las de 101M y 66M reducen además el número de capas a 14/24 y 8/24 respectivamente, con FFN de 1536.

El entrenamiento se organiza en dos etapas. La primera es una curación por destilación (KL sobre top-64 logits, temperatura 2.0, alpha 0.75) usando Qwen2.5-1.5B-Instruct como profesor, con secuencias de 512 a 1280 tokens; la variante de 194M converge a KL de 0.42–0.67 en 600 pasos. La segunda etapa es un SFT curado con 14.234 muestras de indonesio y ventanas de WhatsApp, con label smoothing de 0.05 y batching agrupado por longitud. Los datos de preentrenamiento y SFT se sometieron a un scrubbing estricto de PII (teléfonos, URLs, correos, nombres reemplazados por seudónimos) y a un filtro de descontaminación contra los conjuntos de evaluación. La síntesis de datos se realizó con Qwen3-4B-Instruct-2507 sobre 538/540 ventanas de chat saneadas, generando pares pregunta-respuesta, resúmenes de grupo y ejercicios de escalado fuera de contexto.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con especial énfasis en registro informal y conversaciones multi-turno.
- Respuesta fundamentada en contexto (grounded QA) sobre fragmentos de conversación, con atribución de múltiples hablantes.
- Detección explícita de consultas fuera de contexto o que requieren información en tiempo real mediante el token de contrato `[ESKALASI_CLOUD]`.
- Señal de incertidumbre calibrada: el servidor puede devolver `logprobs` por token y el cliente calcula la media (`avg_lp`) para decidir el escalado a la nube.
- Razonamiento aritmético multi-unidad y explicaciones técnicas básicas de Python, incluidas en el mix de SFT.
- Resumen de conversaciones de grupo (campo `a_sum` en el dataset de entrenamiento).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente multi-paso: no disponible; el diseño apunta a un rol de primera línea con escalado externo.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Atención al cliente por WhatsApp en indonesio: el modelo gestiona conversaciones multi-turno y responde localmente consultas cubiertas por el contexto, con escalado automático a la nube cuando detecta el token de contrato o una `avg_lp` por debajo del umbral (-0.95 para 194M, -0.78 para 376M).
- Primera línea de soporte con preservación de privacidad: al ejecutarse en CPU local sin GPU, los mensajes no salen del dispositivo salvo que se produzca el escalado, lo que encaja en entornos con requisitos de residencia de datos.
- Despliegue en hardware de gama baja: probado en un Intel Core i5-5200U a ~1,5 GHz con dos hilos, adecuado para cajas de sucursal, routers o mini-PC sin acelerador.
- Filtrado y triaje de mensajes: el modelo puede clasificar consultas como resolubles localmente o candidatas a escalado, reduciendo el coste de nube en volúmenes altos de conversación.
- Resumen de grupos de chat: genera resúmenes concisos de ventanas de conversación, útil para paneles de moderación o para poner al día a un operador humano.
- Asistente de código y explicaciones técnicas en indonesio: responde dudas básicas de Python y conceptos técnicos dentro del mix de entrenamiento, como apoyo en formación interna.
- Razonamiento aritmético cotidiano: resuelve problemas verbales de varias unidades, adecuado para calculadoras conversacionales o asistentes de compras.

## Benchmarks y rendimiento

La model card menciona una sección de benchmarks en vivo sobre Intel Core i5-5200U a ~1,5 GHz con `-t 2` y prioridad `BelowNormal`, pero el contenido proporcionado se interrumpe antes de mostrar las cifras. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Benchmark | MiniIndo-101M | MiniIndo-194M | MiniIndo-376M |
|---|---|---|---|
| MMLU | no disponible | no disponible | no disponible |
| HumanEval | no disponible | no disponible | no disponible |
| GSM8K | no disponible | no disponible | no disponible |
| KL de destilación | no disponible | 0.42–0.67 | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica para el objetivo principal, ya que el modelo está diseñado para inferencia en CPU; el repo safetensors ocupa 1,4 GB.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria puede ejecutar la versión transformers, pero el diseño prioriza CPU.
- Cabe en GPU de consumo: sí, por tamaño (101M parámetros), aunque no es el escenario objetivo.
- CPU de referencia: Intel Core i5-5200U a ~1,5 GHz, doble núcleo, sin GPU, con `-t 2` y prioridad `BelowNormal`.
- Opciones de despliegue: llama.cpp / `llama-server` en `127.0.0.1:8095` con `logprobs=true`; también transformers con safetensors; se publican GGUF Q4_K_M y Q3_K_M.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a mediciones en vivo sobre el i5-5200U pero las cifras no se incluyen en el extracto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| MiniIndo-101M | 101M | no disponible | id, en | Apache 2.0 | CPU-first, escalado a nube |
| Qwen2.5-0.5B-Instruct | 494M | no disponible | multilingüe | Apache 2.0 | Modelo base generalista |
| Qwen2.5-1.5B-Instruct | 1.500M | no disponible | multilingüe | Apache 2.0 | Profesor de destilación |

La comparación directa con alternativas del mismo tamaño y especialización en indonesio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en indonesio e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente tras la compresión de vocabulario a 20.000 tokens.
- La poda agresiva de capas en las variantes de 66M y 101M puede degradar el conocimiento factual; la propia model card reconoce que eliminar 10–16 capas de 24 rompe la alineación del residual stream.
- Riesgo de alucinación mitigado parcialmente por el umbral de `avg_lp` y el token `[ESKALASI_CLOUD]`, pero no eliminado; el escalado depende de que el cliente implemente correctamente la comprobación de logprobs.
- El contexto de entrenamiento se limita a secuencias de 512–1280 tokens; no se especifica la ventana de contexto efectiva en inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece compromisos de soporte.
- El dataset de SFT se generó con Qwen3-4B-Instruct-2507, por lo que puede heredar sesgos del profesor y del corpus de chats de WhatsApp, aunque se aplicó scrubbing de PII y seudonimización.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez adversarial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/artorialabs/MiniIndo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor de destilación etapa 1: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Generador de datos SFT: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper Minitron (referencia metodológica): no disponible en la información proporcionada
