# minusgato/Minus-Qwen4-0.8B

## Resumen

Minus-Qwen4-0.8B es una conversión experimental del modelo Qwen3.5-0.8B a una arquitectura denominada Qwen4, publicada por el usuario independiente minusgato en Hugging Face. No se trata de un modelo oficial de Qwen ni tiene relación con el equipo que desarrolla la familia Qwen; es un ejercicio de reentrenamiento y destilación llevado a cabo como parte del desarrollo de Minus, un agente conversacional en portugués con forma de gato antropomórfico que el autor pretende ejecutar localmente.

El modelo conserva los 808,6 millones de parámetros del Qwen3.5-0.8B original (solo texto, sin visión) y sustituye las 24 capas del transformer original por bloques `Qwen4ForCausalLM` con hyper-connections de 4 flujos, atención lineal e atención indexada (QSA) cada 4 capas. El proceso de recuperación de capacidades se basa en destilación de logits desde el propio Qwen3.5-0.8B primero y desde Qwen3.5-4B (top-100) después, seguido de destilación on-policy en la que el modelo genera y el Qwen3.5-4B corrige token a token.

La relevancia de esta ficha es fundamentalmente documental y de advertencia: el autor marca explícitamente el modelo como "not-for-use". Los benchmarks publicados muestran un deterioro generalizado frente al modelo base (media simple de 22,1 frente a 34,2), con caídas severas en código (HumanEval 8,5 frente a 23,8) y matemáticas (GSM8K 21,8 frente a 50,8). Se publica aquí como registro técnico de una conversión de arquitectura en curso, no como una herramienta lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen4ForCausalLM`: hyper-connections con 4 flujos, atención lineal y atención indexada (QSA) cada 4 capas |
| Parámetros totales | 808.643.904 (808,6 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos publicados); versión GGUF disponible en repositorio separado |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen3.5-0.8B y convierte sus 24 capas a la arquitectura Qwen4, que combina hyper-connections de 4 flujos con atención lineal e atención indexada (QSA) aplicada cada 4 capas. Esta combinación busca reducir el coste computacional de la atención manteniendo la capacidad de recuperar información a distancia, aunque en esta conversión concreta el resultado neto es una pérdida de rendimiento respecto al original. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset utilizado en la destilación.

El entrenamiento se estructura en dos fases. Primero, una recuperación por destilación de logits desde Qwen3.5-0.8B y, posteriormente, desde Qwen3.5-4B con top-100. Después, una fase de destilación on-policy en la que el propio Minus genera respuestas y el Qwen3.5-4B las corrige token a token. La versión publicada corresponde a la ronda 15 de 40 de esta fase on-policy. No se menciona el uso de RLHF ni DPO. El autor documenta una evolución por versiones (port original, Mix6, OPD fase 1, fase 2 ronda 6 y fase 2 ronda 15) con resultados medidos en los mismos conjuntos de preguntas.

## Capacidades

- Generación de texto conversacional en portugués e inglés, orientada a un agente con personalidad definida (Minus).
- Razonamiento básico y respuesta a preguntas de conocimiento general, con rendimiento cercano al azar en varias pruebas (MMLU-Pro 12,5 %, SuperGPQA 10,4 %).
- Matemáticas elementales con resultados limitados (GSM8K 21,8 %, MGSM 17,3 %).
- Generación de código muy deficiente: HumanEval 8,5 %, con errores frecuentes incluso en programas de pocas líneas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor no reporta mediciones propias en benchmarks de agentes (DeepSWE, Terminal-Bench, NL2Repo); el modelo no fue evaluado en esas pruebas.
- Capacidades multilingües limitadas a portugués e inglés.
- Modo thinking: no disponible.
- Visión y audio: no soportados (modelo solo texto).

## Casos de uso

- Registro y documentación de conversiones de arquitectura: el modelo sirve como caso de estudio reproducible de cómo se comporta un transformer de 0,8 B al sustituir sus capas por bloques con hyper-connections y atención lineal, útil para investigadores que analicen el coste de este tipo de conversión.
- Experimentación académica sobre destilación on-policy: la secuencia de versiones publicada (port original, Mix6, OPD fase 1, fase 2 rondas 6 y 15) permite estudiar la evolución del rendimiento de un estudiante de 0,8 B corregido por un profesor de 4 B.
- Pruebas de infraestructura de despliegue local: al ser un modelo pequeño en bf16 y con versión GGUF, permite validar pipelines de inferencia (llama.cpp, Ollama) en hardware modesto antes de migrar a modelos mayores.
- Desarrollo del agente Minus en entorno controlado: el autor lo usa como cerebro local del agente conversacional en portugués, siempre fuera de producción y con expectativas de calidad muy bajas.
- Evaluación comparativa de degradación por conversión: útil para medir cuánto rendimiento se pierde al reconvertir un modelo base pequeño, con cifras concretas por benchmark frente al Qwen3.5-0.8B original.
- Docencia sobre limitaciones de los modelos pequeños destilados: los resultados cercanos al azar en MMLU-Pro y SuperGPQA sirven para ilustrar por qué un modelo de 0,8 B convertido y destilado no sustituye a su base en tareas de conocimiento.

No se recomienda ningún caso de uso en producción, atención al cliente, generación de código o toma de decisiones, tal como advierte el propio autor.

## Benchmarks y rendimiento

Resultados publicados por el autor, en porcentaje de acierto, sobre subconjuntos de cada benchmark, 0-shot y sin razonamiento. No son comparables con puntuaciones oficiales completas.

| Benchmark | Ítems | Minus-Qwen4-0.8B | Qwen3.5-0.8B | DeepSeek-V4.1-Flash | Qwen4-35B-A3B | Azar |
|---|---|---|---|---|---|---|
| MMLU-Pro | 1189 | 12,5 | 21,0 | 74,1 | – | 11 |
| C-Eval | 1190 | 32,9 | 43,0 | 92,1 | – | 25 |
| SuperGPQA | 1189 | 10,4 | 13,1 | 53,1 | – | 11 |
| GPQA Diamond | 198 | 28,3 | 24,7 | 90,9 | 86,9 | 25 |
| HellaSwag | 1188 | 44,9 | 50,0 | 87,2 | – | 25 |
| GSM8K | 262 | 21,8 | 50,8 | 93,0 | – | 0 |
| MGSM | 150 | 17,3 | 47,3 | 80,2 | – | 0 |
| HumanEval | 164 | 8,5 | 23,8 | 79,4 | – | 0 |

Evolución por versiones del propio Minus (mismas preguntas):

| Benchmark | Port original | Mix6 | OPD fase 1 | Fase 2, ronda 6 | Fase 2, ronda 15 | Qwen3.5-0.8B |
|---|---|---|---|---|---|---|
| GPQA Diamond | 27,3 | 30,8 | 26,8 | 24,7 | 28,3 | 24,7 |
| MMLU-Pro | 12,1 | 15,1 | 13,2 | 13,1 | 12,5 | 21,0 |
| SuperGPQA | 11,3 | 13,6 | 12,3 | 10,7 | 10,4 | 13,1 |
| C-Eval | 28,8 | 32,2 | 29,7 | 33,6 | 32,9 | 43,0 |
| HellaSwag | 42,3 | 43,6 | 41,8 | 44,3 | 44,9 | 50,0 |
| GSM8K | 18,7 | 12,2 | 21,4 | 22,1 | 21,8 | 50,8 |
| MGSM | 13,3 | 8,7 | 16,0 | 14,0 | 17,3 | 47,3 |
| HumanEval | 6,7 | 6,7 | 7,3 | 6,7 | 8,5 | 23,8 |
| Media simple | 20,1 | 20,4 | 21,1 | 21,2 | 22,1 | 34,2 |

Benchmarks de agentes y SWE (solo para modelos grandes de referencia; el Minus y el Qwen3.5-0.8B no fueron medidos por el autor en estas pruebas):

| Benchmark | Qwen4-35B-A3B | DeepSeek-V4.1-Flash | Fuente |
|---|---|---|---|
| DeepSWE v1.1 | 61,8 | 74,2 | autores |
| NL2Repo | 51,7 | 65,4 | autores |
| Terminal-Bench 4.1 | 21,2 | 28,3 | Artificial Analysis |
| Terminal-Bench Science 0.1 | 5,2 | 9,0 | Artificial Analysis |
| AutomationBench-AA | 57,9 | 68,9 | Artificial Analysis |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,6 GB solo para pesos (808,6 M × 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 3,3 GB.
- En cuantización GGUF de 4 bits, el modelo cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU. Para bf16 sin cuantizar, una RTX 4090 o A100 no aportan ventaja por el reducido tamaño.
- Cabe en GPU de consumo: sí, en todas las gamas mencionadas, incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama mediante la versión GGUF publicada en minusgato/Minus-Qwen4-0.8B-GGUF. No se confirma soporte de vLLM ni TGI para la arquitectura Qwen4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Minus-Qwen4-0.8B | 808,6 M | no disponible | 12,5 | 21,8 | 8,5 | Apache 2.0 | Hugging Face (experimental, not-for-use) |
| Qwen3.5-0.8B | 0,8 B | no disponible | 21,0 | 50,8 | 23,8 | Apache 2.0 (según license_link del autor) | Hugging Face (oficial) |
| Qwen3.5-4B | 4 B (aprox.) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (oficial) |
| DeepSeek-V4.1-Flash | no disponible | no disponible | 74,1 | 93,0 | 79,4 | no disponible | Hugging Face (oficial) |

La comparación relevante es con el Qwen3.5-0.8B del que deriva: el Minus pierde entre 8 y 29 puntos en los benchmarks medidos, salvo en GPQA Diamond, donde sube de 24,7 a 28,3. Los modelos de 4 B y DeepSeek-V4.1-Flash se incluyen solo como referencia de escala, tal como hace el autor.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está listo para uso ("not-for-use") y desaconseja su empleo en producción, estudio, decisiones o consejos.
- Alucinación severa: inventa fechas, lugares y biografías con seguridad, según el propio autor.
- Bucles repetitivos en la generación.
- Código casi siempre incorrecto: resuelve 14 de 164 problemas de HumanEval frente a 39 del modelo original.
- Rendimiento general por debajo del Qwen3.5-0.8B en la mayoría de pruebas, con varias puntuaciones cercanas al azar (MMLU-Pro 12,5 frente a azar de 11; SuperGPQA 10,4 frente a azar de 11).
- Idiomas limitados a portugués e inglés; no se documenta soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo con contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del modelo hace inviable cualquier despliegue comercial responsable.
- Los benchmarks fueron medidos por el autor sobre subconjuntos, 0-shot y sin razonamiento; no son comparables con puntuaciones oficiales completas.
- No es un modelo oficial de Qwen: la arquitectura Qwen4 aplicada aquí es una conversión del autor, no una implementación respaldada por el equipo Qwen.
- No se documenta soporte de tool calling ni de agentes, pese a que el agente Minus pretenda usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minusgato/Minus-Qwen4-0.8B
- Versión GGUF: https://huggingface.co/minusgato/Minus-Qwen4-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Informe técnico de DeepSeek-V4.1-Flash: https://arxiv.org/abs/2609.19969
- Model card oficial de Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficha de Qwen4-35B-A3B en Artificial Analysis: https://artificialanalysis.ai/models/qwen4-35b-a3b
- Ficha de DeepSeek-V4.1-Flash en Artificial Analysis: https://artificialanalysis.ai/models/deepseek-v4-1-flash
- Ficha de Qwen3.5-0.8B en Artificial Analysis: https://artificialanalysis.ai/models/qwen3-5-0-8b
