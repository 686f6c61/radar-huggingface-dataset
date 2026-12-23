# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP en formato GGUF es una cuantización estática de tipo K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, publicada por el usuario ggufvault. El modelo original lo desarrolla JetBrains y emplea la arquitectura MellumForCausalLM con 12,15B parámetros totales y una ventana de contexto máxima de 131.072 tokens. La nomenclatura A2.5B sugiere 2,5B parámetros activos, aunque la model card no detalla explícitamente la configuración de mezcla de expertos.

El modelo está orientado a generación de texto con modo de razonamiento (etiquetas think), decodificación especulativa mediante MTP (multi-token prediction) y uso conversacional con soporte de function calling mediante plantilla ChatML. Su relevancia radica en que combina buen rendimiento en código, matemáticas y tareas agénticas con una licencia Apache 2.0 permisiva, y esta versión GGUF permite ejecutarlo localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

Al tratarse de una cuantización, las capacidades y el rendimiento son los del modelo base, con la degradación habitual asociada a la cuantización. El repositorio ocupa 24,8 GB e incluye varios niveles de cuantización; el idioma declarado oficialmente es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer causal, probablemente MoE con 2,5B activos; configuración exacta no detallada) |
| Parametros totales | 12,15B |
| Parametros activos | 2,5B (según nomenclatura A2.5B; no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla ChatML embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 12,15B parámetros con ventana de 131.072 tokens y arquitectura denominada MellumForCausalLM. La nomenclatura 12B-A2.5B apunta a un diseño de mezcla de expertos con aproximadamente 2,5B parámetros activos por token, aunque la información disponible no especifica número de expertos, top-k de enrutamiento ni detalles del pre-entrenamiento. El sufijo MTP indica soporte de multi-token prediction, técnica que permite decodificación especulativa para acelerar la inferencia.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. La cuantización GGUF se generó con llama.cpp mediante K-quants estáticos, usando un corpus de calibración denominado bartowski_v6 (mezcla de chat multi-turno, tool calling, razonamiento matemático y código, compuesto por Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python code instructions). El modelo base reporta modo de razonamiento con etiquetas think y una plantilla ChatML compatible con herramientas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Modo de razonamiento (thinking) con etiquetas think para tareas de matemáticas y lógica.
- Generación de código y resolución de problemas de programación (LiveCodeBench v6: 82; HumanEval+: 91,5).
- Razonamiento matemático competitivo (AIME 25/26: 83,3; GSM-Plus: 88,3).
- Soporte de tool calling y function calling mediante plantilla ChatML con etiquetas tool_call.
- Capacidades agénticas de varios pasos: SWE-bench Verified 47, Terminal-Bench 2.1 17,4, BFCL v4 62,3.
- Decodificación especulativa mediante MTP para reducir latencia en inferencia local.
- Cumplimiento de instrucciones (IFEval 90,6).
- Capacidades multilingües: únicamente inglés declarado; no hay evidencia de soporte de otros idiomas.
- No se mencionan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en editores o IDE con integración mediante llama.cpp u Ollama, aprovechando su rendimiento en HumanEval+ (91,5) y LiveCodeBench v6 (82) sin requerir conexión a la nube.
- Agente de resolución de issues en repositorios: con SWE-bench Verified de 47 y soporte de tool calling, puede integrarse en flujos que leen código, ejecutan pruebas y proponen parches dentro de pipelines de CI.
- Atención al cliente automatizada en inglés: la ventana de 131K tokens permite mantener conversaciones largas con historial extenso y documentos de referencia; la plantilla ChatML facilita el despliegue en Open WebUI o LM Studio.
- Automatización con herramientas (function calling): con BFCL v4 de 62,3 y formato tool_call documentado, es adecuado para asistentes que consultan APIs, bases de datos o sistemas internos mediante llamadas estructuradas.
- Razonamiento matemático asistido: el modo thinking y los resultados en AIME (83,3) y GSM-Plus (88,3) lo hacen útil para tutores o validadores de problemas matemáticos en entornos educativos o de análisis.
- Ejecución en portátiles o estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M y Q5_K_M permiten desplegar el modelo en equipos con 8-12 GB de VRAM o incluso CPU, cubriendo casos de prototipado y desarrollo offline.
- Evaluación y benchmarking de agentes: al ser un modelo abierto con licencia Apache 2.0 y métricas publicadas en múltiples suites, sirve como referencia reproducible en investigación sobre agentes y tool use.

## Benchmarks y rendimiento

Los resultados corresponden al modelo base sin cuantizar, según lo reportado por JetBrains. Las cuantizaciones GGUF pueden degradar ligeramente estas cifras, especialmente en Q4_K_M.

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-13 GB en Q8_0, 10-11 GB en Q6_K, 8-9 GB en Q5_K_M y 7-8 GB en Q4_K_M (estimación basada en 12,15B parámetros; no confirmada por el autor).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para Q8_0 con contexto amplio; RTX 4070 Ti / 4070 (12 GB) para Q5_K_M o Q4_K_M; A100, H100 o L40S para despliegues de producción con mayor concurrencia.
- Compatibilidad con GPU de consumo: sí, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 8-12 GB; el modelo completo en Q8_0 requiere al menos 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. No se documenta soporte directo en vLLM o TGI para los ficheros GGUF.
- Latencia y throughput: no disponibles. El soporte MTP (decodificación especulativa) debería mejorar el throughput respecto a la decodificación autoregresiva estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Puntos fuertes |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-MTP | 12,15B totales / 2,5B activos (según nomenclatura) | 131.072 | Apache 2.0 | Código, matemáticas, tool use, agéntico |
| Mellum2-12B-A2.5B-Thinking | 12,15B (generación anterior) | no disponible | Apache 2.0 | Inferior en agéntico y matemáticas (SWE-bench 2,0) |
| Qwen3.5 (9B) | 9B | no disponible | no disponible | Mejor en conocimiento (GPQA 77,8), SWE-bench 50, AIME 86,7 |
| Gemma 4 (E4B) | no disponible | no disponible | no disponible | Mejor en seguridad (XSTest 95,2), inferior en código y agéntico |

Mellum2.1 destaca frente a Mellum2 en capacidades agénticas (SWE-bench Verified pasa de 2,0 a 47,0) y matemáticas (AIME de 60,1 a 83,3). Frente a Qwen3.5 (9B) queda por detrás en conocimiento y tareas agénticas, pero por delante en tool use (BFCL v4: 62,3 frente a 58,5) y seguridad (HarmBench 8,5 frente a 6,6). Frente a Gemma 4 (E4B) es superior en código, matemáticas y agéntico, aunque inferior en seguridad. La licencia Apache 2.0 de Mellum2.1 es una ventaja clara para uso comercial.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Sesgos: no se documentan análisis de sesgo en la model card; el modelo hereda los sesgos de los datos de entrenamiento no especificados.
- Alucinación: riesgo habitual en modelos generativos, agravado en tareas de conocimiento (GPQA Diamond 64,6, MixEval-Hard 46,4, por debajo de Qwen3.5).
- Cuantización: las versiones GGUF Q4_K_M y Q5_K_M pueden degradar la precisión respecto al modelo base; para tareas críticas se recomienda Q8_0.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base JetBrains por si existen términos adicionales no reflejados en esta model card.
- Repositorio: 0 descargas y 0 likes en el momento de la consulta; es una cuantización comunitaria sin validación extensa de la comunidad.
- Seguridad: XSTest de 88,8 es inferior a Gemma 4 (95,2) y Qwen3.5 (95,6); conviene aplicar filtros adicionales en producción.
- Contexto: aunque se declara 131.072 tokens, no hay evidencia publicada de rendimiento efectivo en ventanas tan largas; en cuantizaciones GGUF el contexto máximo puede verse limitado por la configuración de llama.cpp.
- El autor no proporciona guía de despliegue detallada ni cifras de latencia; la integración en producción requiere pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Linaje upstream: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Repositorio de iQuants: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
