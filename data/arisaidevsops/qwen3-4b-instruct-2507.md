# Arisaidevsops/Qwen3-4B-Instruct-2507

## Resumen

Qwen3-4B-Instruct-2507 es la version actualizada del modelo Qwen3-4B en modo "no-thinking", desarrollada por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal de 4.022 millones de parametros totales (3.6B sin embeddings) disenado para generacion de texto conversacional, con mejoras sustanciales en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, programacion y uso de herramientas respecto a la version anterior.

La arquitectura es un transformer denso de 36 capas con atencion GQA (32 cabezas de query y 8 de key/value) y una ventana de contexto nativa de 262.144 tokens, lo que lo posiciona como una opcion compacta para tareas de contexto largo. Su relevancia actual radica en que ofrece capacidades de agentes y tool calling cercanas a modelos mucho mayores (como Qwen3-30B-A3B) manteniendo un tamano de 4B parametros, lo que facilita el despliegue en hardware modesto.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con transformers, vLLM, SGLang, llama.cpp, Ollama y LM Studio. No genera bloques de razonamiento (etiquetas think) en su salida; es exclusivamente un modelo instructivo de respuesta directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantizacion | No disponible (safetensors en BF16/FP16; cuantizaciones GGUF via llama.cpp/Ollama) |
| Idiomas soportados | No disponible (la model card menciona mejoras multilingues sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8.1 GB) |

## Arquitectura y entrenamiento

Qwen3-4B-Instruct-2507 es un modelo transformer causal denso con 36 capas y atencion de tipo Grouped Query Attention (GQA) con 32 cabezas de query y 8 de key/value. El entrenamiento combina una fase de preentrenamiento y otra de post-entrenamiento, segun indica la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion principal de esta version 2507 respecto al Qwen3-4B original es la mejora en alineacion con preferencias del usuario en tareas subjetivas y abiertas, asi como un aumento notable en cobertura de conocimiento de cola larga en multiples idiomas y en comprension de contexto largo (hasta 256K). El modelo esta disenado exclusivamente para modo no-thinking: no emite etiquetas think en la salida y no requiere el parametro `enable_thinking=False`.

## Capacidades

- Generacion de texto conversacional y respuesta directa sin bloques de razonamiento.
- Razonamiento logico y matematico (AIME25, HMMT25, ZebraLogic).
- Generacion de codigo en multiples lenguajes (LiveCodeBench v6, MultiPL-E, Aider-Polyglot).
- Tool calling y function calling, con soporte recomendado mediante Qwen-Agent.
- Uso agentico y razonamiento multi-paso (BFCL-v3, TAU1/TAU2).
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues mejoradas (MultiIF, MMLU-ProX, INCLUDE, PolyMATH).
- Seguimiento de instrucciones (IFEval) y generacion creativa (Creative Writing v3, WritingBench).
- No soporta vision ni audio segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262K tokens, lo que permite mantener historiales largos de cliente y documentacion de producto en una sola ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, con buen rendimiento en MultiPL-E (76.8) y LiveCodeBench v6 (35.1).
- Agentes autonomos con herramientas: su puntuacion en BFCL-v3 (61.9) y TAU1-Retail (48.7) lo hace adecuado para agentes que consultan APIs, bases de datos o servicios externos mediante Qwen-Agent.
- Analisis de documentos largos: con 262K tokens de contexto nativo puede procesar contratos, informes o libros completos para resumen, extraccion de entidades o preguntas y respuestas sobre el contenido.
- Asistentes de razonamiento matematico y cientifico: los resultados en AIME25 (47.4), GPQA (62.0) y ZebraLogic (80.2) lo hacen util para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Generacion de contenido creativo y marketing: las puntuaciones en Creative Writing v3 (83.5) y WritingBench (83.4) indican buena calidad en redaccion abierta, util para borradores, copy y textos de blog.
- Despliegue en edge o entornos con recursos limitados: al ser un modelo de 4B parametros, puede ejecutarse en GPU de consumo o incluso en CPU con cuantizacion, sirviendo como asistente local en aplicaciones de escritorio o dispositivos.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa con GPT-4.1-nano-2025-04-14, Qwen3-30B-A3B Non-Thinking y Qwen3-4B Non-Thinking):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B | Qwen3-4B | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2 | 15.9 | 24.8 | 9.5 | 43.4 |
| Creative Writing v3 | 72.7 | 68.1 | 53.6 | 83.5 |
| WritingBench | 66.9 | 72.2 | 68.5 | 83.4 |
| BFCL-v3 | 53.0 | 58.6 | 57.6 | 61.9 |
| TAU1-Retail | 23.5 | 38.3 | 24.3 | 48.7 |
| TAU1-Airline | 14.0 | 18.0 | 16.0 | 32.0 |
| TAU2-Retail | - | 31.6 | 28.1 | 40.4 |
| TAU2-Airline | - | 18.0 | 12.0 | 24.0 |
| TAU2-Telecom | - | 18.4 | 17.5 | 13.2 |
| MultiIF | 60.7 | 70.8 | 61.3 | 69.0 |
| MMLU-ProX | 56.2 | 65.1 | 49.6 | 61.6 |
| INCLUDE | 58.6 | 67.8 | 53.8 | 60.1 |
| PolyMATH | 15.6 | 23.3 | 16.6 | 31.1 |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16 el modelo requiere aproximadamente 8 GB solo para pesos, mas overhead de KV cache; con cuantizacion de 4 bits (GGUF Q4) baja a unos 2.5-3 GB.
- GPU recomendadas: A100, H100 o L40S para contexto completo de 262K; RTX 4090 o RTX 3090 para contexto moderado (32K-64K) en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits; en BF16 requiere al menos 16 GB para contexto corto.
- Opciones de despliegue: vLLM (>=0.8.5), SGLang (>=0.4.6.post1), llama.cpp, Ollama, LM Studio, MLX-LM, KTransformers y transformers (>=4.51.0).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de la model card: si hay problemas de memoria (OOM), reducir la longitud de contexto a valores como 32.768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 4.0B | 262.144 | Apache 2.0 | MMLU-Pro 69.6, BFCL-v3 61.9 |
| Qwen3-4B Non-Thinking | 4.0B | 262.144 | Apache 2.0 | MMLU-Pro 58.0, BFCL-v3 57.6 |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos) | 262.144 | Apache 2.0 | MMLU-Pro 69.1, BFCL-v3 58.6 |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | Propietaria | MMLU-Pro 62.8, BFCL-v3 53.0 |

El modelo supera a su predecesor Qwen3-4B en practicamente todos los benchmarks y se acerca o supera a Qwen3-30B-A3B en varias tareas (MMLU-Pro, GPQA, BFCL-v3, TAU1-Retail) con una fraccion de los parametros. Frente a GPT-4.1-nano, muestra ventajas claras en razonamiento matematico (AIME25 47.4 vs 22.7) y generacion creativa (83.5 vs 72.7).

## Limitaciones y advertencias

- No genera bloques de razonamiento (etiquetas think): es exclusivamente modo no-thinking; si se necesita razonamiento explicito, usar la variante thinking de Qwen3.
- Sesgos conocidos: no se detallan en la informacion disponible; como todo modelo entrenado con datos web, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM de este tamano; especialmente en conocimiento de cola larga y tareas fuera de dominio.
- Limitaciones de contexto: aunque soporta 262K tokens, el rendimiento puede degradarse en contextos muy largos y el consumo de memoria crece con la longitud; la model card recomienda reducir a 32.768 si hay OOM.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, siempre que se mantenga el aviso de licencia.
- Caveats para produccion: requiere transformers >= 4.51.0 (versiones anteriores dan KeyError 'qwen3'); el repo de la copia Arisaidevsops tiene 0 descargas y 1 like, por lo que se recomienda usar el repo oficial Qwen/Qwen3-4B-Instruct-2507 para produccion.
- Idiomas soportados no listados explicitamente; aunque hay mejoras multilingues, el rendimiento en idiomas distintos del ingles y chino puede ser inferior.
- Aider-Polyglot (12.9) es inferior a Qwen3-30B-A3B (24.4) y al Qwen3-4B original (13.8), por lo que no es la mejor opcion para tareas de edicion de codigo en repositorios complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Arisaidevsops/Qwen3-4B-Instruct-2507
- Repo oficial: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Qwen-Agent: https://github.com/QwenLM/Qwen-Agent
- Chat Qwen: https://chat.qwen.ai
- Paper (arxiv): https://arxiv.org/abs/2505.09388
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
