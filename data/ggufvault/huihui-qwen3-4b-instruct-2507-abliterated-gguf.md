# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF es una cuantización en formato GGUF del modelo huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, que a su vez deriva de Qwen/Qwen3-4B-Instruct-2507. El repositorio lo publica el usuario ggufvault y ofrece pesos estáticos K-Quant (Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, listos para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base tiene 4.022.468.096 parámetros (4,02B) y una ventana de contexto máxima de 262.144 tokens.

La variante "abliterated" es una modificación del modelo original de Qwen en la que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir el comportamiento de censura del modelo. El resultado es un modelo de conversación orientado a instrucciones con menor tendencia a negarse a responder, manteniendo la arquitectura Qwen3ForCausalLM y la plantilla de chat ChatML de Qwen.

Su relevancia actual radica en que permite desplegar localmente un modelo de 4B con contexto de 256K en hardware de consumo, con cuantizaciones que van desde Q4_K_M hasta Q6_K, y con soporte nativo de tool calling y plantilla de chat embebida en cada archivo GGUF. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "abliterated" introduce consideraciones de seguridad que conviene evaluar antes de usar en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parámetros totales | 4.022.468.096 (4,02B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), embebida en `tokenizer.chat_template` (4.040 caracteres) |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20 |
| Tamaño del repo | 9,0 GB |
| Modelo base | huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated |
| Linaje upstream | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de 4,02B parámetros. No es un modelo MoE: todos los parámetros están activos en cada paso de inferencia. La ventana de contexto alcanza 262.144 tokens, lo que permite procesar documentos extensos y conversaciones multi-turno largas en un modelo de tamaño reducido.

Los datos de entrenamiento del modelo original Qwen3-4B-Instruct-2507 (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La variante "abliterated" de huihui-ai aplica una modificación post-entrenamiento basada en ablación de direcciones de rechazo, que reduce la probabilidad de que el modelo se niegue a responder a determinadas peticiones. La cuantización GGUF se realizó mediante conversión estática K-Quant con llama.cpp, generando variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M.

La plantilla de chat embebida en cada GGUF es ChatML con soporte de "thinking" y de tool calling mediante etiquetas XML `<tool_call>` y `<tools>`. El modelo incluye tokens de parada `<|im_end|>` y `<|im_start|>`, y los parámetros de muestreo por defecto en `generation_config.json` son temperature=0,7, top_p=0,8 y top_k=20.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y resolución de problemas matemáticos y lógicos (los benchmarks del modelo base muestran resultados en AIME25, HMMT25 y ZebraLogic).
- Generación de código en múltiples lenguajes (LiveCodeBench v6, MultiPL-E, Aider-Polyglot en el modelo base).
- Tool calling y function calling con formato XML `<tool_call>` y `<tools>`, según la plantilla Jinja2 embebida.
- Soporte de agentes y razonamiento multi-paso (benchmarks BFCL-v3, TAU1-Retail, TAU1-Airline, TAU2-Retail en el modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking" soportado por la plantilla ChatML (etiquetas think).
- Comportamiento "abliterated": menor tendencia a rechazar peticiones respecto al modelo original.
- Contexto largo de hasta 262.144 tokens para documentos extensos y conversaciones largas.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, adecuado para despliegue en escritorio con Ollama o LM Studio sin depender de la nube.
- Generación de código en pipelines locales: con soporte de tool calling y plantilla ChatML, puede integrarse en flujos de autocompletado o generación de código en entornos de desarrollo con llama.cpp.
- Agentes autónomos de bajo coste: los benchmarks de agente del modelo base (BFCL-v3 61,9; TAU1-Retail 48,7) indican capacidad para tareas de llamada a funciones y razonamiento multi-paso en un modelo de 4B.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre documentos extensos sin truncar.
- Investigación sobre alineación y seguridad: la variante "abliterated" es útil para estudiar el comportamiento de modelos sin censura y comparar con el modelo original de Qwen.
- Prototipado de aplicaciones conversacionales con requisitos de privacidad: al ejecutarse localmente en GGUF, los datos no salen del equipo, lo que resulta adecuado para entornos con restricciones de confidencialidad.
- Evaluación de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite comparar calidad y tamaño en un mismo modelo para elegir el compromiso adecuado.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base Qwen/Qwen3-4B-Instruct-2507 (cifras de referencia previas a la cuantización, copiadas de la model card). No se han publicado resultados específicos para la variante abliterated ni para las cuantizaciones GGUF.

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 4,02B en Q4_K_M ocupa aproximadamente 2,5-3 GB; en Q5_K_M, alrededor de 3-3,5 GB; en Q6_K, unos 3,5-4 GB; en Q8_0, cerca de 4,5-5 GB. Estas cifras son estimaciones basadas en el tamaño del modelo y la cuantización, no datos publicados en la información disponible.
- GPU recomendadas: el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares. En GPU de datacenter como A100 o H100 se ejecuta con holgura y permite contextos largos con mayor throughput.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones más pequeñas (Q4_K_M) y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio está etiquetado como compatible con endpoints y con la librería transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF en HF | Variante abliterated, cuantizada en Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | Apache 2.0 | Safetensors en HF | Modelo original sin ablación; benchmarks de referencia arriba |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | 4,02B | 262.144 | Apache 2.0 | Safetensors en HF | Modelo base de esta cuantización, sin GGUF |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos, MoE) | no disponible | Apache 2.0 | HF | Mayor tamaño, MoE; benchmarks en la tabla anterior |

No se dispone de datos de benchmarks específicos de la variante abliterated ni de las cuantizaciones GGUF para comparar el rendimiento real frente al modelo original.

## Limitaciones y advertencias

- La variante "abliterated" reduce las barreras de rechazo del modelo, lo que puede aumentar el riesgo de generar contenido inapropiado, sesgado o dañino. No se recomienda su uso en producción sin filtros y evaluaciones de seguridad adicionales.
- Riesgo de alucinación: como todo modelo de 4B, puede inventar datos, citas o hechos, especialmente en contextos largos o dominios especializados.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo en safetensors; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la calidad en tareas de razonamiento y código.
- Idiomas soportados: no disponibles en la información proporcionada; el rendimiento multilingüe no está verificado para esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación abliterated puede conllevar responsabilidades adicionales en materia de seguridad y cumplimiento normativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La información de benchmarks corresponde al modelo base Qwen3-4B-Instruct-2507, no a la variante abliterated ni a las cuantizaciones; los resultados reales pueden diferir.
- El contexto máximo de 262.144 tokens puede requerir configuraciones específicas de llama.cpp y memoria adicional para la caché KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
