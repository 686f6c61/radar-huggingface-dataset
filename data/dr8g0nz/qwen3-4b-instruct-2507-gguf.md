# Dr8g0nZ/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Qwen3-4B-Instruct-2507-GGUF es la distribucion en formato GGUF de Qwen3-4B-Instruct-2507, un modelo de lenguaje causal de 4.022 millones de parametros (3.6B no-embedding) desarrollado por Alibaba Qwen y cuantizado por el usuario Dr8g0nZ siguiendo el metodo Unsloth Dynamic 2.0. Se trata de la revision 2507 del modo no-thinking de la familia Qwen3, que elimina la generacion de bloques de razonamiento y se centra en instrucciones, razonamiento logico, matematicas, codigo y uso de herramientas.

El modelo destaca por ofrecer una ventana de contexto nativa de 262.144 tokens (256K) en un tamano de solo 4B de parametros, con 36 capas y atencion GQA (32 cabezas Q, 8 cabezas KV). Su relevancia actual radica en que combina contexto muy largo con mejoras sustanciales frente a la version previa Qwen3-4B Non-Thinking en tareas de conocimiento, razonamiento y alineacion, lo que lo hace apto para despliegue en hardware de consumo mediante llama.cpp, Ollama o vLLM.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas. El repositorio ocupa 66.2 GB, lo que indica que incluye multiples niveles de cuantizacion GGUF (desde alta precision hasta formatos muy comprimidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parametros totales | 4.022.468.096 (4.0B); 3.6B no-embedding |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF (multiples niveles, Unsloth Dynamic 2.0) |
| Idiomas soportados | No disponible en los metadatos; la model card menciona mejoras en cobertura de conocimiento long-tail en multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con libreria transformers declarada) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con atencion de grupo de consultas (GQA), usando 32 cabezas para las consultas y 8 para las claves y valores. La longitud de contexto nativa es de 262.144 tokens. Se entreno en dos fases: preentrenamiento y post-entrenamiento, segun indica la model card. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

La revision 2507 se centra en el modo no-thinking: el modelo no genera etiquetas think en su salida y ya no es necesario especificar `enable_thinking=False`. Las mejoras declaradas respecto a Qwen3-4B Non-Thinking incluyen instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, ademas de una mejor alineacion con preferencias del usuario en tareas subjetivas y abiertas. La cuantizacion GGUF se realizo con Unsloth Dynamic 2.0, que segun la model card ofrece mayor precision que otras cuantizaciones lideres.

## Capacidades

- Generacion de texto conversacional en modo no-thinking (sin bloques de razonamiento).
- Razonamiento logico y matematico, con mejoras sustanciales en AIME25, HMMT25 y ZebraLogic frente a la version anterior.
- Generacion de codigo en multiples lenguajes (LiveCodeBench v6, MultiPL-E).
- Comprension de contexto largo de hasta 262.144 tokens.
- Uso de herramientas y function calling, segun las mejoras declaradas en tool usage.
- Capacidades de agente y razonamiento multi-paso (seccion Agent en la tabla de rendimiento).
- Alineacion mejorada en tareas subjetivas y abiertas (Arena-Hard v2, Creative Writing v3, WritingBench).
- Cobertura de conocimiento long-tail en multiples idiomas.
- No soporta modo thinking ni vision ni audio segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y generacion de codigo en multiples lenguajes (MultiPL-E 76.8), integrable en pipelines de CI/CD para autocompletado, revision o generacion de tests.
- Analisis de documentos largos: su contexto de 256K permite procesar contratos, informes o libros completos en una sola pasada, extrayendo resumenes o respuestas sobre el contenido.
- Agentes autonomos: las capacidades de agente y razonamiento multi-paso permiten encadenar llamadas a herramientas y decisiones secuenciales en flujos automatizados.
- Asistentes de escritura creativa: con Creative Writing v3 de 83.5 y WritingBench de 83.4, es adecuado para generacion de textos abiertos y tareas de redaccion subjetiva.
- Tutoria educativa en matematicas y ciencia: los resultados en AIME25 (47.4), HMMT25 (31.0) y GPQA (62.0) lo hacen util para explicar problemas y resolver ejercicios paso a paso.
- Despliegue local en hardware de consumo: al ser un modelo de 4B en GGUF, puede ejecutarse en GPU consumer mediante llama.cpp u Ollama, lo que facilita prototipado y aplicaciones offline.

## Benchmarks y rendimiento

Datos extraidos de la model card de Qwen3-4B-Instruct-2507:

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 (25.02-25.05) | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2* | 15.9 | 24.8 | 9.5 | 43.4 |
| Creative Writing v3 | 72.7 | 68.1 | 53.6 | 83.5 |
| WritingBench | 66.9 | 72.2 | 68.5 | 83.4 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia general para un modelo de 4B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 2.5-3 GB, pero este dato no esta confirmado en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, al tratarse de un modelo de 4B en formato GGUF, pero no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama y exportacion a Ollama/llama.cpp/HF segun la model card de Unsloth; el repo declara compatibilidad con endpoints (`endpoints_compatible`) y libreria transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (este, GGUF) | 4.0B | 262.144 | Apache 2.0 | Hugging Face (repo Dr8g0nZ) |
| Qwen3-4B Non-Thinking | 4.0B | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-30B-A3B Non-Thinking | 30B (MoE) | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | Propietaria | API OpenAI |

Segun los benchmarks de la model card, Qwen3-4B-Instruct-2507 supera a Qwen3-4B Non-Thinking en practicamente todas las metricas (por ejemplo, MMLU-Pro 69.6 frente a 58.0; Arena-Hard v2 43.4 frente a 9.5) y supera a GPT-4.1-nano en la mayoria de las categorias evaluadas, salvo en Aider-Polyglot (12.9 frente a 9.8, donde GPT-4.1-nano queda por debajo) y en IFEval, donde Qwen3-30B-A3B Non-Thinking obtiene 83.7 frente a 83.4.

## Limitaciones y advertencias

- El modelo solo soporta modo no-thinking; no genera bloques de razonamiento. Si se necesita razonamiento explicito con etiquetas think, hay que usar otra variante de Qwen3.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM de 4B, es probable que presente alucinaciones en conocimiento long-tail.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Idiomas soportados: no disponibles en los metadatos; la model card solo menciona mejoras en cobertura multilingue long-tail.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se identifican restricciones adicionales en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-16, por lo que su madurez y mantenimiento no estan contrastados.
- El tamano del repo (66.2 GB) sugiere multiples cuantizaciones; conviene verificar cual descargar segun el hardware disponible.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo original en BF16/FP16; el impacto exacto no esta cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dr8g0nZ/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Coleccion Unsloth Qwen3: https://huggingface.co/collections/unsloth/qwen3-680edabfb790c8c34a242f95
- Guia Qwen3-2507 de Unsloth: https://docs.unsloth.ai/basics/qwen3-2507
- Unsloth Dynamic 2.0 GGUF: https://docs.unsloth.ai/basics/unsloth-dynamic-v2.0-gguf
- Blog de Unsloth sobre Qwen3: https://unsloth.ai/blog/qwen3
- Notebooks de Unsloth: https://docs.unsloth.ai/get-started/unsloth-notebooks
- GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
- Paper arXiv referenciado en tags: https://arxiv.org/abs/2505.09388
