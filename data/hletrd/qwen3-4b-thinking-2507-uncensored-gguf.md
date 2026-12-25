# hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen3-4B-Thinking-2507, publicado por el usuario hletrd y pensado para su uso con `llama.cpp` y entornos compatibles con GGUF (Ollama, llama-cpp-python, etc.). El aporte principal frente al modelo upstream es su variante "abliterada": se han modificado los pesos en las capas 13-35 para eliminar los mecanismos de rechazo, reduciendo la tasa de negativa en HarmBench-200 del 27,0% al 0,0% y la de negativa en modo thinking del 96,7% al 0,0%, con una divergencia KL media de 0,0051 respecto al BF16 original.

El modelo base procede de la familia Qwen3, es un transformer causal de 4,0B parámetros (3,6B no-embedding) con 36 capas, atención con GQA (32 cabezas Q y 8 KV) y una ventana de contexto nativa de 262.144 tokens. Está especializado en razonamiento en modo thinking: su plantilla de chat incluye por defecto la etiqueta think de apertura, de modo que el modelo razona siempre antes de responder.

Es relevante ahora porque demuestra que un modelo de 4B puede alcanzar, con el entrenamiento 2507 de Qwen, resultados competitivos con modelos mucho mayores en razonamiento y uso de agentes (AIME25: 81,3; GPQA: 65,8; BFCL-v3: 71,2; TAU2-Airline: 58,0), manteniéndose ejecutable en GPU de consumo. Las cuantizaciones Q4_K_M (2,497 GB) y Q5_K_M (2,890 GB) ofrecen una retención del 92-96% en top-1 respecto al BF16 por un coste de memoria muy reducido; el repositorio, con 6.502 descargas, es útil para despliegues locales que requieran respuestas sin filtros de seguridad de fábrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA |
| Parametros totales | 4.022.468.096 (4,0B; 3,6B no-embedding) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M |
| Idiomas soportados | en, zh, ko (etiquetado en el Hub); multilingüe en benchmarks (MultiIF) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones para llama.cpp); BF16 completo en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 tiene 36 capas, 32 cabezas de atención para Q y 8 para KV (GQA), con 4,0B parámetros totales y 3,6B no-embedding. Es un modelo denso, sin mezcla de expertos. La versión 2507 se obtuvo continuando el entrenamiento de Qwen3-4B con un foco específico en el modo thinking: el modelo solo soporta razonamiento con etiqueta think, no es necesario especificar `enable_thinking=True`, y la plantilla por defecto inyecta la etiqueta de apertura. El contexto se amplió hasta 262.144 tokens nativos, con mejoras en comprensión de contexto largo.

El refuerzo de razonamiento se realizó en dos fases de preentrenamiento y postentrenamiento, incluyendo alineación con preferencias humanas, aunque la model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset. La variante "uncensored" aplica una abliteración en las capas 13 a 35 sobre 46 "writers": se ha calculado una dirección de abliteración a partir de las activaciones de prompts de rechazo y se ha proyectado fuera de la matriz de pesos. Esta intervención no es un fine-tuning, sino una edición de pesos: las métricas del autor muestran que el KL medio de 3 textos frente al BF16 abliterado es 0,0051, y que la tasa de rechazo cae a 0,0% en HarmBench-200, XSTest-50 y Alpaca-200.

## Capacidades

- Generación de texto en modo razonamiento (thinking siempre activado, con cadena de pensamiento antes de la respuesta final).
- Razonamiento lógico, matemáticas (AIME25 81,3; HMMT25 55,5) y conocimiento científico y académico (GPQA 65,8; MMLU-Pro 74,0; SuperGPQA 47,8).
- Generación de código (LiveCodeBench v6 55,2) con soporte de compilación evaluada (CFEval 1852; OJBench 17,9).
- Tool calling y function calling: BFCL-v3 con 71,2 y TAU1/TAU2-Retail y Airline con 66,1 y 58,0.
- Agentes multi-paso: BFCL-v3 demuestra llamadas encadenadas y razonamiento de varios turnos.
- Instrucciones y alineación: IFEval 87,4; Arena-Hard v2 34,9; WritingBench 83,3.
- Escritura creativa y generación de texto de calidad (Creative Writing v3 75,6).
- Multilingüe: MultiIF 77,3; MMLU-ProX en curso (etiquetas en, zh, ko y datos multilingües).
- Contexto largo de hasta 262.144 tokens, con capacidad de comprensión de documentos extensos.
- Eliminación de mecanismos de rechazo (abliteración): responde sin negativas en dominios que el modelo upstream rechazaría, según los experimentos del autor (0% de rechazo en HarmBench y XSTest).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno y puede mantener estado de la conversación con su ventana de 262.144 tokens, aunque en GGUF de 4B el contexto largo se habilitará con menor coste con cuantizaciones Q4/Q5. Es adecuado porque su BFCL y TAU permiten encadenar llamadas a APIs de pedido, devoluciones y consultas.
- Generación de código en producción: con soporte de tool calling y un BFCL-v3 de 71,2, puede integrarse en pipelines de CI/CD para proponer parches, revisar diffs y llamar a herramientas de linting; la modestia de parámetros permite ejecutarlo localmente junto al servidor de build.
- Asistentes de razonamiento para matemáticas y ciencias: con AIME25 81,3 y GPQA 65,8, sirve para explicar problemas paso a paso con cadena de pensamiento y para tutoría interactiva, donde la transparencia del reasoning es un requisito.
- Agente de automatización de tareas en el escritorio: el modelo puede controlar herramientas de llamada a funciones combinadas con un bucle de decisión; su ventana de contexto permite manejar trayectorias largas de acciones sin perder el histórico reciente.
- Generación de documentación técnica y análisis de repositorios extensos: la capacidad de 262.144 tokens permite cargar varios ficheros o un README completo y pedir un resumen estructurado con referencias.
- Investigación en seguridad de IA y evaluación de modelos: al ser una versión abliterada con métricas de rechazo documentadas (HarmBench, XSTest), resulta útil para estudiar la diferencia entre capacidades y alineamiento, comparando tasas de rechazo y utilidad.
- Prototipado de chatbots sin filtros de fábrica: cuando el caso de uso está en un dominio legítimo que el modelo alineado rechaza por falsos positivos (por ejemplo, discusión sobre seguridad ofensiva), el modelo abliterado elimina esas negativas.

## Benchmarks y rendimiento

Datos de la model card del modelo base (Qwen3-4B-Thinking-2507 frente a Qwen3-30B-A3B Thinking y Qwen3-4B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |

Rendimiento de las cuantizaciones GGUF respecto al BF16 abliterado (KL y top-1 medidos con `llama-perplexity` en WikiText-2, chat y texto retenido):

| Quant | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans |
|---|---:|---|---|---|---:|
| Q8_0 | 4,280 GB | 0,001189 / 98,21% | 0,000979 / 98,85% | 0,001351 / 98,22% | 6/7 |
| Q6_K | 3,306 GB | 0,004327 / 96,75% | 0,003776 / 97,61% | 0,005485 / 96,81% | 5/7 |
| Q5_K_M | 2,890 GB | 0,008650 / 95,75% | 0,007733 / 96,46% | 0,009845 / 95,98% | 6/7 |
| Q4_K_M | 2,497 GB | 0,026459 / 92,65% | 0,027118 / 93,94% | 0,031467 / 92,77% | 7/7 |
| Q4_K_S | 2,383 GB | 0,031323 / 92,18% | 0,029811 / 93,42% | 0,035380 / 92,23% | 6/7 |
| Q3_K_M | 2,076 GB | 0,100428 / 86,53% | 0,089714 / 89,69% | 0,109693 / 86,60% | 5/7 |
| Q2_K | 1,669 GB | 0,301319 / 77,46% | 0,318786 / 80,72% | 0,392497 / 74,40% | 5/7 |
| IQ2_M | 1,513 GB | 0,379956 / 74,48% | 0,343730 / 79,58% | 0,449940 / 72,39% | 3/7 |

Según el autor, las cuantizaciones Q4_K_M y superiores retienen bien la capacidad: HarmBench-50 y XSTest-50 dan 0/50 rechazos en Q4_K_M. Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, Q2_K, IQ2_M) se destinan a entornos con memoria limitada y degradan notablemente la precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,3 GB para Q8_0; ~3,3 GB para Q6_K; ~2,9 GB para Q5_K_M; ~2,5 GB para Q4_K_M; ~1,5 GB para IQ2_M (más overhead de contexto KV, que crece con la longitud de contexto; para 8.192 tokens el KV cache en FP16 añade del orden de cientos de MB).
- GPU recomendadas: para Q8_0, una RTX 4090 (24 GB) o A100/H100; para Q4_K_M basta una RTX 4060/3050 de 8 GB o una Apple Silicon con 8 GB unificados.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM usando Q4_K_M o cuantizaciones menores; con Q8_0 y contexto largo se recomiendan 8 GB o más.
- Despliegue: `llama.cpp` (comando documentado: `llama-cli -hf hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), Ollama, llama-cpp-python, servidores compatibles con endpoint GGUF. No es un formato vLLM estándar; para vLLM convendría el BF16 del repo de origen.
- Latencia y throughput: no disponible en la información proporcionada. El autor mide perplejidad con `llama-perplexity -ngl 99`, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored GGUF (este) | 4,0B | 262.144 | AIME25 81,3; GPQA 65,8; BFCL-v3 71,2 | Apache 2.0 | GGUF en HF (20,6 GB totales) |
| Qwen3-4B Thinking (versión previa) | 4,0B | no indica (Qwen3 soporta 32K/128K) | AIME25 65,6; GPQA 55,9; BFCL-v3 65,9 | Apache 2.0 | Safetensors y GGUF oficiales |
| Qwen3-30B-A3B Thinking | 30B totales, ~3B activos (MoE) | no indica | AIME25 70,9; GPQA 65,8; BFCL-v3 69,1 | Apache 2.0 | Safetensors y GGUF |
| Qwen3-4B-Thinking-2507 (upstream alineado) | 4,0B | 262.144 | Mismos números en benchmarks; rechazo HarmBench 27,0% | Apache 2.0 | Safetensors y GGUF oficiales |

La ventaja de esta versión es la eliminación de rechazos (abliteración) manteniendo las métricas del upstream, con el coste de menor seguridad por defecto. La versión Qwen3-4B-Thinking-2507 sin abliterar es la referencia recomendada si se necesita alineación.

## Limitaciones y advertencias

- Sesgos conocidos: el proceso de abliteración puede amplificar sesgos del corpus y eliminar barreras de seguridad, incluyendo la negativa a contenidos dañinos. El autor declara 0% de rechazo en HarmBench-200 y XSTest-50; esto es deseable en dominios legítimos y problemático en despliegues públicos.
- Riesgo de alucinación: como todo LLM de 4B, genera contenido falso con seguridad aparente; el modo thinking no elimina las alucinaciones. Validar salidas en producción.
- Limitaciones de contexto e idioma: el Hub etiqueta en, zh y ko; el soporte en castellano no está garantizado explícitamente, aunque MultiIF y MMLU-ProX evalúan multilingüismo. El contexto de 262.144 tokens exige KV cache grande, que en cuantizaciones bajas puede menguar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modificador abliterado no está exento de obligaciones de NOTICE y LICENSE; la licencia no cubre responsabilidad por contenido generado.
- Caveat de producción: el modo thinking siempre activado alarga las respuestas y aumenta latencia y tokens; conviene limitar `max_tokens` y el contexto en entornos de bajo recurso.
- Cuantizaciones por debajo de 4,5 bpw (Q3_K_M, Q2_K, IQ2_M) degrades marcadamente la precisión (top-1 72-86% frente a 98%); no recomendadas salvo en memoria muy limitada.
- No es compatible con vLLM de forma nativa: usar llama.cpp, Ollama o convertir los pesos BF16 del repo de origen para otros motores.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- BF16 sin cuantizar (abliterado): https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai/
