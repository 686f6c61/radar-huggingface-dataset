# Ahshitherewegoagain4535/Qwen3-4B

## Resumen

Qwen3-4B es un modelo de lenguaje causal denso de 4.022 millones de parámetros (3.6B sin contar embeddings) desarrollado por el equipo Qwen de Alibaba. Se trata de un fine-tuning del checkpoint base Qwen/Qwen3-4B-Base, publicado en el Hub bajo el identificador Ahshitherewegoagain4535/Qwen3-4B con licencia Apache 2.0. El modelo emplea una arquitectura transformer con 36 capas y atención con GQA (32 cabezas de consulta y 8 de clave-valor), con una longitud de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

Su relevancia radica en que la familia Qwen3 introduce un conmutador entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro de un mismo modelo, lo que permite usar la misma instancia tanto para tareas de lógica, matemáticas y código como para diálogo general de baja latencia. El modelo soporta más de 100 idiomas y dialectos, capacidades de agentes con integración de herramientas externas y alineación reforzada para escritura creativa y conversaciones multi-turno.

Al tratarse de un repositorio réplica con 0 descargas y 0 likes, la ficha describe el modelo tal como lo documenta su model card, que reproduce la información del Qwen3-4B oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, 36 capas, GQA (32 Q / 8 KV) |
| Parámetros totales | 4.022.468.096 (~4.0B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Más de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 36 capas y atención con query/key-value grouping (32 cabezas de consulta y 8 de clave-valor), lo que reduce el coste de memoria de la caché KV respecto a atención multi-cabeza completa. El checkpoint deriva de Qwen/Qwen3-4B-Base y ha pasado por las etapas de preentrenamiento y post-entrenamiento descritas en la model card, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

La innovación principal de la familia Qwen3 es el soporte de conmutación entre modo thinking y modo non-thinking dentro de un único modelo, controlado mediante el parámetro `enable_thinking` en `apply_chat_template`. En modo thinking el modelo genera contenido de razonamiento envuelto en etiquetas think antes de la respuesta final. La model card recomienda usar `Temperature=0.6`, `TopP=0.95` y `presence_penalty=1.5` en modo thinking para evitar repeticiones infinitas.

## Capacidades

- Generación de texto y razonamiento lógico, matemático y de sentido común.
- Generación de código y resolución de problemas de programación.
- Conmutación entre modo thinking (razonamiento explícito) y modo non-thinking (diálogo eficiente) en el mismo modelo.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso con integración de herramientas externas.
- Capacidades multilingües: más de 100 idiomas y dialectos, con instrucción y traducción.
- Alineación para escritura creativa, role-playing y diálogos multi-turno.
- Compatibilidad con APIs OpenAI-compatible vía SGLang y vLLM, con parsers de razonamiento específicos (`qwen3` en SGLang, `deepseek_r1` en vLLM).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens nativos (131.072 con YaRN), lo que permite mantener historiales largos de cliente sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches, usando el modo thinking para tareas de depuración compleja.
- Agentes autónomos con herramientas externas: la capacidad de agentes y el soporte de function calling permiten orquestar llamadas a APIs, bases de datos o servicios web en flujos multi-paso.
- Asistentes de razonamiento matemático: el modo thinking está orientado a problemas de lógica y matemáticas, útil en herramientas educativas o de análisis financiero.
- Traducción y atención multilingüe: con más de 100 idiomas soportados, es adecuado para sistemas de traducción automática y soporte en múltiples idiomas.
- Despliegue local en estaciones de trabajo: al ser un modelo de 4B, puede ejecutarse con cuantización en GPU de consumo mediante llama.cpp, Ollama o LM Studio, para prototipado y aplicaciones de escritorio.
- Chatbot de bajo coste en edge: el modo non-thinking reduce la latencia y el consumo de tokens, adecuado para despliegues con presupuesto de cómputo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en FP16 requiere aproximadamente 8 GB de pesos, y en cuantización de 4 bits alrededor de 2-3 GB, aunque estos valores no están confirmados en la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; la model card menciona soporte en Ollama, LM Studio, MLX-LM, llama.cpp y KTransformers, lo que sugiere viabilidad en hardware local.
- Opciones de despliegue: SGLang (>=0.4.6.post1) con `--reasoning-parser qwen3`, vLLM (>=0.8.5) con `--enable-reasoning --reasoning-parser deepseek_r1`, Ollama, LM Studio, MLX-LM, llama.cpp y KTransformers. Requiere `transformers>=4.51.0` (con versiones anteriores se produce `KeyError: 'qwen3'`).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B (este repo) | 4.0B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face (réplica, 0 descargas) |
| Qwen/Qwen3-4B (oficial) | 4.0B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-4B-Base | 4.0B | 32.768 | Apache 2.0 | Hugging Face (checkpoint base) |

No se dispone de datos de rendimiento comparado ni de otros modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente, pero es inherente a los modelos de lenguaje; se recomienda validación en producción.
- Limitaciones de contexto: el contexto nativo es de 32.768 tokens; para 131.072 es necesario aplicar YaRN, lo que puede afectar a la calidad.
- Repeticiones infinitas: la model card advierte de que pueden aparecer repeticiones significativas si no se ajustan los parámetros de muestreo; recomienda `presence_penalty=1.5` y `Temperature=0.6`, `TopP=0.95` en modo thinking.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es una réplica no oficial con 0 descargas y 0 likes; se recomienda usar el checkpoint oficial Qwen/Qwen3-4B para producción.
- Caveat de producción: el repositorio tiene fecha de creación y actualización en 2026-12-17 y no presenta actividad; la trazabilidad del fine-tuning respecto al checkpoint base no está documentada en la información disponible.
- Compatibilidad de librería: requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ahshitherewegoagain4535/Qwen3-4B
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo oficial Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Licencia: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
