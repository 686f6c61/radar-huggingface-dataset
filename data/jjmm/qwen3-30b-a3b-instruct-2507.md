# jjmm/Qwen3-30B-A3B-Instruct-2507

## Resumen
Qwen3-30B-A3B-Instruct-2507 es la version actualizada del modelo Qwen3-30B-A3B de Qwen (Alibaba) en modo no-thinking, publicado en julio de 2025. Se trata de un modelo causal de lenguaje con arquitectura Mixture of Experts (MoE) de 30.500 millones de parametros totales y 3.300 millones activos, disenado para tareas de generacion de texto en conversacion.

La version 2507 corrige el comportamiento del modo no-thinking: no genera bloques de etiquetas think y ya no es necesario especificar `enable_thinking=False`. La model card declara mejoras en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, ademas de una ventana de contexto nativa de 262.144 tokens.

La relevancia de este modelo reside en la combinacion de contexto extralargo y coste de inferencia reducido: al activar solo 8 de los 128 expertos por token, la carga computacional se acerca a la de un modelo de unos 3.300 millones de parametros activos, pese a un repositorio de pesos de 61,1 GB. La ficha corresponde a un mirror alojado por jjmm con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de lenguaje con Mixture of Experts (qwen3_moe) |
| Parametros totales | 30.532.122.624 (segun metadatos del Hub); 30,5B segun la model card |
| Parametros activos | 3,3B (29,9B sin contar embeddings) |
| Longitud de contexto | 262.144 tokens nativamente |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el sanitizado apunta a soporte via transformers/safetensors, no detalla GGUF |
| Idiomas soportados | No disponibles en los metadatos; la card menciona mejoras en conocimiento long-tail en "multiples lenguajes" sin listarlos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (library_name: transformers) |
| Capas | 48 |
| Cabezas de atencion | GQA: 32 cabezas Q y 4 cabezas KV |
| Expertos | 128 expertos totales, 8 activados por token |

## Arquitectura y entrenamiento
La arquitectura es un modelo causal de lenguaje basado en Mixture of Experts con 128 expertos y enrutamiento que activa 8 expertos por token. Cuenta con 48 capas y atencion Grouped-Query Attention (GQA) con 32 cabezas de consulta y 4 de valor, lo que reduce el coste de memoria de la cache KV respecto a un MHA convencional. El modelo se distribuye en dos etapas de entrenamiento, preentrenamiento y postentrenamiento, segun declara la model card.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similares. La version 2507 se presenta como una actualizacion del modo no-thinking de Qwen3-30B-A3B, con mejoras especificas en alineacion con preferencias, conocimiento long-tail multilingue y comprension de contextos de hasta 256K. Las referencias al pie de la model card (papers de arXiv) no se detallan en el texto extraido y no se puede confirmar su correspondencia con datos concretos de entrenamiento.

## Capacidades
- Generacion de texto en conversacion multi-turno con contexto nativo de 262.144 tokens.
- Seguimiento de instrucciones complejas y tareas de comprension de texto.
- Razonamiento logico y matematicas: la card reporta resultados en AIME25, HMMT25, GPQA y ZebraLogic.
- Generacion de codigo: resultados en LiveCodeBench v6, MultiPL-E y Aider-Polyglot.
- Uso de herramientas (tool calling / function calling) y evaluaciones de agentes (BFCL-v3, TAU1/TAU2).
- Capacidades multilingues: la card indica mejoras sustanciales en cobertura multilingue long-tail, aunque no lista idiomas concretos.
- Modo no-thinking: no genera etiquetas think en la salida y no requiere el parametro `enable_thinking=False`.
- No se menciona soporte de vision, audio u otras modalidades en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con historial largo aprovechando los 262.144 tokens de contexto, manteniendo coherencia en hilos extensos sin truncar.
- Generacion de codigo en produccion: admite tool calling y puede integrarse en pipelines de CI/CD para sugerir parches, explicar errores o generar tests, con el respaldo de resultados en LiveCodeBench v6 y MultiPL-E (83,8).
- Asistentes de investigacion y analisis de documentos largos: la ventana de 256K permite cargar informes completos, expedientes o bases de codigo extensas y responder preguntas sobre ellas sin fragmentar.
- Agentes basados en herramientas: las evaluaciones BFCL-v3 y TAU1/TAU2 muestran soporte para flujos de agente con llamadas a funciones, util en automatizacion de tareas de backoffice.
- Razonamiento matematico y cientifico: los resultados en AIME25 (61,3) y GPQA (70,4) lo hacen adecuado para asistencia en resolucion de problemas tecnicos y academicos.
- Generacion creativa y redaccion: la card reporta Creative Writing v3 (86,0) y WritingBench (85,5), utiles en marketing, guiones o contenido editorial.
- Educacion y tutoria: el modelo puede actuar como tutor interactivo con seguimiento de instrucciones (IFEval 84,7) y explicaciones de conceptos paso a paso.
- Traduccion y procesamiento multilingue: mejoras en PolyMATH (43,1) y MMLU-ProX (72,0) lo hacen apto para tareas multilingues en entornos globales.

## Benchmarks y rendimiento

| Benchmark | Qwen3-30B-A3B-Instruct-2507 | Qwen3-30B-A3B Non-Thinking | Qwen3-235B-A22B Non-Thinking | GPT-4o-0327 | Gemini-2.5-Flash Non-Thinking | Deepseek-V3-0324 |
|---|---|---|---|---|---|---|
| MMLU-Pro | 78,4 | 69,1 | 75,2 | 79,8 | 81,1 | 81,2 |
| MMLU-Redux | 89,3 | 84,1 | 89,2 | 91,3 | 90,6 | 90,4 |
| GPQA | 70,4 | 54,8 | 62,9 | 66,9 | 78,3 | 68,4 |
| SuperGPQA | 53,4 | 42,2 | 48,2 | 51,0 | 54,6 | 57,3 |
| AIME25 | 61,3 | 21,6 | 24,7 | 26,7 | 61,6 | 46,6 |
| HMMT25 | 43,0 | 12,0 | 10,0 | 7,9 | 45,8 | 27,5 |
| ZebraLogic | 90,0 | 33,2 | 37,7 | 52,6 | 57,9 | 83,4 |
| LiveBench 20241125 | 69,0 | 59,4 | 62,5 | 63,7 | 69,1 | 66,9 |
| LiveCodeBench v6 | 43,2 | 29,0 | 32,9 | 35,8 | 40,1 | 45,2 |
| MultiPL-E | 83,8 | 74,6 | 79,3 | 82,7 | 77,7 | 82,2 |
| Aider-Polyglot | 35,6 | 24,4 | 59,6 | 45,3 | 44,0 | 55,1 |
| IFEval | 84,7 | 83,7 | 83,2 | 83,9 | 84,3 | 82,3 |
| Arena-Hard v2 | 69,0 | 24,8 | 52,0 | 61,9 | 58,3 | 45,6 |
| Creative Writing v3 | 86,0 | 68,1 | 80,4 | 84,9 | 84,6 | 81,6 |
| WritingBench | 85,5 | 72,2 | 77,0 | 75,5 | 80,5 | 74,5 |
| BFCL-v3 | 65,1 | 58,6 | 68,0 | 66,5 | 66,1 | 64,7 |
| TAU1-Retail | 59,1 | 38,3 | 65,2 | 60,3 | 65,2 | 49,6 |
| TAU1-Airline | 40,0 | 18,0 | 32,0 | 42,8 | 48,0 | 32,0 |
| TAU2-Retail | 57,0 | 31,6 | 64,9 | 66,7 | 64,3 | 71,1 |
| TAU2-Airline | 38,0 | 18,0 | 36,0 | 42,0 | 42,5 | 36,0 |
| TAU2-Telecom | 12,3 | 18,4 | 24,6 | 29,8 | 16,9 | 34,0 |
| MultiIF | 67,9 | 70,8 | 70,2 | 70,4 | 69,4 | 66,5 |
| MMLU-ProX | 72,0 | 65,1 | 73,2 | 76,2 | 78,3 | 75,8 |
| INCLUDE | 71,9 | 67,8 | 75,6 | 82,1 | 83,8 | 80,1 |
| PolyMATH | 43,1 | 23,3 | 27,0 | 25,5 | 41,9 | 32,2 |

Nota: los resultados de Arena-Hard v2 se evaluaron con GPT-4.1 para reproducibilidad. Los valores marcados con # en la tabla original de la card corresponden a GPT-4o-20241120 por indisponibilidad de la API de function calling nativa de GPT-4o-0327.

## Requisitos de hardware
- VRAM estimada: cargar los 30,5B parametros en bf16 requiere del orden de 60 GB de VRAM mas memoria para la cache KV; con cuantizacion de 8 bits o 4 bits el requisito baja proporcionalmente, aunque la model card no proporciona valores oficiales.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU consumer para inferencia a mayor precision. En consumer una RTX 4090 (24 GB) no permite cargar el modelo completo en bf16, pero si con cuantizacion agresiva o mediante offload.
- Despliegue: la card recomienda `sglang>=0.4.6.post1` o `vllm>=0.8.5` con servidor OpenAI-compatible; tambien es compatible con `transformers` (se advierte que con versiones anteriores a 4.51.0 aparece `KeyError: 'qwen3_moe'`).
- La card no detalla latencias ni throughput concretos; al activar 8 de 128 expertos por token, el coste computacional por token es sensiblemente inferior al de un modelo denso de 30B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos fuertes (segun la card) |
|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 | 30,5B totales / 3,3B activos | 262.144 | Apache-2.0 | Razonamiento (AIME25 61,3), codigo (MultiPL-E 83,8), alineacion (Arena-Hard v2 69,0) |
| Qwen3-30B-A3B Non-Thinking | 30,5B totales / 3,3B activos | 262.144 (nativo) | Apache-2.0 | Version anterior: inferiores en casi todos los benchmarks |
| Qwen3-235B-A22B Non-Thinking | 235B totales / 22B activos | 262.144 (nativo) | Apache-2.0 | Mejor en TAU2-Retail y Aider-Polyglot; mayor coste de inferencia |
| Deepseek-V3-0324 | No detallado en la card | No detallado | No detallado en la card | Lidera en MMLU-Pro (81,2) y SuperGPQA (57,3) |
| GPT-4o-0327 | Propietario | No detallado | Propietaria | Compite en MMLU-Redux (91,3) y IFEval (83,9) |
| Gemini-2.5-Flash Non-Thinking | Propietario | No detallado | Propietaria | Fuerte en GPQA (78,3), AIME25 (61,6) y MMLU-ProX (78,3) |

## Limitaciones y advertencias
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en conocimiento long-tail; requiere validacion en produccion.
- Sesgos: la model card no detalla evaluaciones de sesgo ni composicion del dataset de entrenamiento, por lo que el sesgo no puede acotarse a partir de la informacion proporcionada.
- Idiomas: la card menciona mejoras multilingues pero no lista idiomas soportados; conviene validar el rendimiento en el idioma objetivo antes de desplegar.
- El modelo solo opera en modo no-thinking; si se necesita razonamiento explicito con etiquetas think hay que usar otra variante del mismo autor (modo thinking de Qwen3).
- Aider-Polyglot (35,6) y TAU2-Telecom (12,3) muestran un rendimiento inferior al de modelos de mayor tamano en tareas de agente y edicion de codigo multiarchivo: evaluar antes de usarlo en pipelines autonomos.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia.
- El repositorio jjmm/Qwen3-30B-A3B-Instruct-2507 es un mirror comunitario con 0 descargas y 0 likes en el momento de la consulta; el original es Qwen/Qwen3-30B-A3B-Instruct-2507 y conviene descargar desde el repositorio oficial para garantizar integridad y actualizaciones.
- La version de transformers debe ser >= 4.51.0 para evitar errores de carga (KeyError 'qwen3_moe').

## Enlaces
- Mirror en Hugging Face: https://huggingface.co/jjmm/Qwen3-30B-A3B-Instruct-2507
- Modelo original: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Licencia original: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/main/LICENSE
- Chat demo: https://chat.qwen.ai/?model=Qwen3-30B-A3B-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Imagen de la card: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-2507/Qwen3-30B-A3B-Instruct-2507.jpeg
- Papers referenciados en los tags: arxiv:2402.17463, arxiv:2407.02490, arxiv:2501.15383, arxiv:2404.06654, arxiv:2505.09388
