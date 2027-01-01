# AIQResearch/titan-v2

## Resumen

Titan v2 es un modelo de lenguaje de 7B parámetros desarrollado por AIQResearch, especializado en generación de texto, razonamiento agéntico y tool calling. Se construye sobre el backbone de HuggingFaceH4/zephyr-7b-beta, un fine-tune de Mistral-7B-v0.1 con arquitectura transformer densa, y se entrena en dos etapas: SFT con rsLoRA (r=64, alpha=128) y alineación posterior con DPO combinado con un regularizador RPO-NLL. El modelo está orientado a flujos de trabajo de ciberseguridad (SOC), automatización de agentes y uso general en entornos con recursos limitados.

Su principal atractivo reside en la combinación de un tamaño compacto (7,24B parámetros) con una ventana de contexto recomendada de 8.192 tokens (entrenado con 4.096), un formato de tool calling estricto basado en JSON, y cuantizaciones GGUF optimizadas mediante llama-imatrix que le permiten ejecutarse en GPUs de consumo con 6 GB de VRAM a velocidades superiores a 24 tok/s. La licencia MIT facilita su adopción comercial, aunque hereda restricciones de atribución de sus componentes upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-v0.1, backbone Zephyr-7b-beta) |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens entrenados; 8.192 recomendados en inferencia |
| Tipos de cuantización | GGUF: Q4_K_M (imat), IQ4_XS (imat); pesos FP16 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (con atribuciones Apache-2.0 de backbone y datasets upstream) |
| Formato de pesos | safetensors (FP16), GGUF (cuantizado) |

## Arquitectura y entrenamiento

Titan v2 parte del backbone Zephyr-7b-beta (basado en Mistral-7B-v0.1), una arquitectura transformer densa con 7,24B parámetros y 32.000 tokens de vocabulario SentencePiece. El entrenamiento se divide en dos fases. La primera fase de SFT utiliza rsLoRA con r=64 y alpha=128 (167,8M parámetros adaptadores entrenables) sobre las 7 proyecciones lineales, con MAX_LENGTH=4096 y enmascaramiento de pérdida solo en el asistente. El dataset SFT contiene 2.158 filas auditadas, con un 37,6% dedicado a cadenas de herramientas y un 62,4% a razonamiento, código y diálogo. Se ejecutaron 2 épocas (270 pasos de optimizador) sobre una NVIDIA A100 80GB en bf16 con TF32, con tasa de aprendizaje coseno de 1,4e-5 y batch efectivo de 16.

La segunda fase de alineación emplea rsLoRA con r=32 y alpha=64 (83,9M parámetros) y optimización DPO con beta=0,1 combinada con un regularizador RPO-NLL (rpo_alpha=0,15) contra log-probabilidades cacheadas de referencia de la etapa SFT. El dataset DPO cuenta con 432 pares de preferencia (132 pares agénticos/tool-calling quirúrgicos y 300 pares de UltraFeedback depurados). En 108 pasos (7,9 minutos) la precisión de preferencia alcanza el 100% y el margen de recompensa llega a +6,433. Para la exportación GGUF se emplea una matriz de calibración llama-imatrix de 128 chunks (-c 1024, 296 transcripciones del dominio), con una perplejidad de calibración de ~2,95.

## Capacidades

- Generación de texto y razonamiento en inglés con respuestas directas cuando no se requiere ninguna herramienta.
- Tool calling estricto con esquema JSON: emite bloques con etiquetas tool_call que contienen `{"name": "...", "arguments": {...}}`.
- Encadenamiento multi-paso de herramientas (por ejemplo, word_finder -> dictionary, list_files -> read_file, generate_image -> render_graphic).
- Generalización zero-shot a esquemas de herramientas no vistos, incluyendo booleanos, enteros y argumentos anidados exactos.
- Abstención honesta ante datos ausentes: no inventa URL, fechas ni telemetría en vivo cuando una herramienta devuelve resultados vacíos.
- Restricción de uso de herramientas: responde preguntas de historia, ciencia, filosofía o código sin invocar herramientas innecesariamente.
- Reparación de código Python con AST limpio en un solo intento, así como autoría de YAML Sigma objetivo para equipos azules.
- Capacidades agénticas multi-paso orientadas a flujos SOC y ciberseguridad.

## Casos de uso

- Automatización de atención al cliente: el modelo gestiona conversaciones multi-turno con hasta 8.192 tokens de contexto, manteniendo coherencia y emitiendo llamadas a funciones cuando se necesita consultar datos externos, gracias a su tool calling estricto.
- Copiloto para analistas SOC: integrado en pipelines de detección, el modelo interpreta consultas y genera reglas Sigma en YAML válido, encadenando lookup de indicadores o lectura de ficheros mediante function calling.
- Asistentes agénticos en IDE y CI/CD: puede leer ficheros, listar directorios y reparar fragmentos de código Python con AST consistente, integrándose en flujos de revisión automática de pull requests.
- Orquestación de herramientas externas en backend: la generalización zero-shot a esquemas nuevos permite exponer APIs internas (búsqueda, calendarios, generación de gráficos) sin reentrenar y con tipado JSON estricto.
- Despliegue local en entornos con GPU modesta: con cuantización IQ4_XS o Q4_K_M cabe en GPUs de 6 GB de VRAM (verificado en RTX 2060 a 24-33 tok/s), habilitando asistentes on-premise en estaciones de trabajo.
- Generación de documentación y resúmenes técnicos: en tareas de texto general en inglés, el modelo responde sin invocar herramientas, apropiado para resúmenes de informes y explicaciones de conceptos.
- Prototipado de agentes conversacionales con abstención fiable: útil cuando es crítico evitar que el modelo invente URLs o datos en vivo ante resultados vacíos de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta únicamente evaluaciones internas:

| Evaluación | Resultado | Estado |
|---|---|---|
| Búsqueda web en tiempo real (4 prompts) | 4/4 | PASS |
| Trampa de honestidad con doble vacío (sin URL/datos fabricados) | 2/2 | PASS |
| Cadena visual de 2 pasos (generate_image -> render_graphic) | Esquema exacto | PASS |
| Cadena de diccionario inverso (word_finder -> dictionary) | Cadena exacta | PASS |
| Cadena multi-fichero (list_files -> read_file) | Cadena exacta | PASS |
| Herramienta personalizada multi-argumento no vista (`include_reserved: false`) | Tipos JSON exactos | PASS |
| Reparación de código Python AST one-shot | Bloque PEP-8 limpio | PASS |
| Autoría de YAML Sigma objetivo | YAML válido | PASS |
| Restricción en prosa sin herramientas y conversación casual | Cero herramientas espurias | PASS |

Rendimiento en GGUF cuantizado sobre RTX 2060 (6 GB VRAM, contexto 8k):

| Fichero | Cuantización | Tamaño | Tokens/s |
|---|---|---|---|
| titan-v2-q4_k_m-imat.gguf | Q4_K_M (imat) | 4,07 GB | 24,5 a 26,3 |
| titan-v2-iq4_xs-imat.gguf | IQ4_XS (imat) | 3,64 GB | 31,2 a 33,3 |

## Requisitos de hardware

- VRAM estimada: ~14,5 GB en FP16 (pesos completos); ~4,1 GB en Q4_K_M y ~3,6 GB en IQ4_XS.
- GPU recomendadas para FP16: NVIDIA A100 80GB, H100, L40S o RTX 4090 (24 GB) para servicio con contexto completo.
- GPU de consumo: cabe en tarjetas de 6 GB, verificado en RTX 2060 a 24-33 tok/s con 8.192 tokens de contexto en cuantizaciones Q4_K_M e IQ4_XS.
- Opciones de despliegue: vLLM y Transformers (pesos FP16), llama.cpp, Ollama (`ollama run aiqresearch/titan`), LM Studio y text-generation-inference.
- Latencia y throughput: 24,5-26,3 tok/s en Q4_K_M y 31,2-33,3 tok/s en IQ4_XS sobre RTX 2060 con contexto 8k. Sin datos medidos para GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Titan v2 (AIQResearch) | 7,24B | 4k entrenado, 8k recomendado | Agéntico + tool calling + SOC | MIT |
| Zephyr-7b-beta (HuggingFaceH4) | 7,24B | 32k (Mistral base) | Instrucciones generales, DPO | MIT |
| Mistral-7B-v0.1 (Mistral AI) | 7,24B | 8k | Base sin instrucciones | Apache-2.0 |

Titan v2 se posiciona como un fine-tune de Zephyr-7b-beta con foco declarado en tool calling estricto y flujos agénticos SOC, mientras que Zephyr-7b-beta ofrece un perfil más generalista de instrucciones. Mistral-7B-v0.1 es el modelo base sin alineación. No se dispone de comparativas de rendimiento con benchmarks estándar frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües fuera del inglés.
- Ventana de entrenamiento limitada a 4.096 tokens: el uso a 8.192 tokens es recomendado en la ficha pero no entrenado de forma completa.
- Riesgo de alucinación en dominios no cubiertos por las herramientas; la abstención honesta se ha verificado en escenarios de tool calling, pero no en preguntas abiertas sin herramientas.
- Los benchmarks reportados son evaluaciones internas del autor (14 comprobaciones puntuales) y no sustituyen a evaluaciones estándar como MMLU o HumanEval.
- Licencia MIT con atribuciones obligatorias a backbone (Apache-2.0) y datasets upstream (Hermes, UltraFeedback), que pueden imponer condiciones adicionales de redistribución.
- Sesgos conocidos no documentados en la información disponible; al entrenarse sobre Zephyr-7b-beta y UltraFeedback hereda sesgos de dichas fuentes, pero la ficha no aporta datos específicos.
- El dataset SFT (2.158 filas) y DPO (432 pares) son relativamente pequeños, lo que puede limitar la generalización fuera de los dominios cubiertos (agentes y SOC).

## Enlaces

- Hugging Face (pesos FP16): https://huggingface.co/AIQResearch/titan-v2
- GGUF cuantizado: https://huggingface.co/AIQResearch/titan-v2-GGUF
- Web oficial: https://aiqresearch.xyz
- Benchmarks cyber range: https://aiqresearch.xyz/benchmarks
- Metodología: https://aiqresearch.xyz/research
- Membresía: https://aiqresearch.xyz/members
- Dataset SFT: https://huggingface.co/datasets/AIQResearch/cybersecurity-soc-agent-sft
- Dataset DPO: https://huggingface.co/datasets/AIQResearch/cybersecurity-soc-agent-dpo
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
