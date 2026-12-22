# ClueyLabs/ferdowsi-4b-v1

## Resumen

Ferdowsi 4B v1 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por ClueyLabs, obtenido mediante ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B. Su objetivo es mejorar el rendimiento en persa iraní cotidiano (incluyendo coloquialismos, *ta'arof* y abreviaturas de toman/rial) sin sacrificar las capacidades originales del modelo base en código, razonamiento, visión y uso de herramientas. Se publica como research preview, con pesos canónicos en BF16 safetensors compatibles con transformers, vLLM y SGLang.

El modelo cuenta con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB. La model card reporta mejoras medibles frente al modelo base de 4B: duplica la puntuación conversacional en persa (33,0 % frente a 16,8 % en Ferdowsi-Conv150), reduce a la mitad los bucles en modo de razonamiento (79,2 % frente a 66,7 % en Thinking Gate 120) y mantiene la precisión en visión (29/30). Está etiquetado como bilingüe persa-inglés y con licencia Apache 2.0.

Su relevancia actual radica en que la mayoría de los modelos abiertos multilingües ofrecen persa de baja calidad (traducción literal, truncamientos y pérdida de contexto en conversaciones multi-turno). Ferdowsi 4B v1 aborda ese problema con datos persas curados y verificaciones explícitas de no-olvido (zero-forgetting) sobre las capacidades heredadas del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration, texto + visión) |
| Parámetros totales | 4.659.865.088 (~4,66 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (canónico); GGUF (repo separado); MLX 8-bit (repo separado) |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

Ferdowsi 4B v1 es un ajuste fino del modelo denso Qwen/Qwen3.5-4B, que combina un codificador de texto con capacidad de visión para tareas de imagen-texto-a-texto. La model card no detalla la arquitectura interna del modelo base más allá de la clase `Qwen3_5ForConditionalGeneration`, por lo que no se dispone de información sobre número de capas, dimensión de atención o mecanismos de atención lineal.

El entrenamiento se realizó con 16,8 millones de tokens persas curados (la misma cifra que el modelo 2B; el 9B usó 33,6 M), procedentes de corpus abiertos en persa y de profesores locales de pesos abiertos, según la model card, sin salidas de modelos propietarios de frontera ni fuga de evaluación. La composición reportada incluye: conocimiento iraní y prosa limpia (7,6 M tokens), preguntas y respuestas factuales multiángulo (9,7 M), diálogos multi-turno naturales en 8 dominios iraníes (3,1 M), incertidumbre honesta y abstención (1,0 M) y trazas de razonamiento bilingües con etiquetas think, código Python, STEM y esquemas de tool calling (12,1 M). Se aplica normalización estricta de ZWNJ (`می‌شود`). No se indica si hubo RLHF o DPO.

## Capacidades

- Generación de texto en persa iraní e inglés, con registro coloquial y formal.
- Razonamiento en modo dual: modo rápido (NOTHINK) y modo de razonamiento opcional con etiquetas think.
- Generación de código Python (HumanEval-164: 128/164 en BF16, 129/164 en Q8).
- Comprensión multimodal imagen-texto (precisión de 29/30 en el conjunto Vision-30 reportado).
- Tool calling y function calling con esquemas estructurados (Tool30: 44/45 en modo NOTHINK y 43/45 en modo TH según la model card).
- Defensa frente a inyección de prompts (48/60 en Tool-Inject-60, con 0 acciones fabricadas).
- Conversación multi-turno con memoria entre turnos en dominios cotidianos iraníes.
- Abstención ante premisas falsas o prompts ambiguos (conjunto de 1,0 M tokens dedicado).
- Capacidades multilingües limitadas a persa e inglés.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multi-turno en registro coloquial y formal, con normalización de ZWNJ y comprensión de *ta'arof*, lo que reduce las respuestas traduccionales típicas de modelos multilingües genéricos.
- Asistentes de escritura y cambio de registro: útil para redactar correos, mensajes y textos administrativos en persa, alternando entre registro formal y coloquial según el contexto.
- Agentes con tool calling: soporta esquemas estructurados de llamadas a funciones, por lo que puede integrarse en flujos de automatización con herramientas externas (búsqueda, cálculo, APIs) con defensa frente a inyección de prompts.
- Análisis de documentos e imágenes en persa: al ser imagen-texto-a-texto, permite extraer información de capturas, formularios o documentos escaneados en persa y responder preguntas sobre ellos.
- Generación y revisión de código: mantiene HumanEval-164 en 128/164, por lo que es adecuado para asistencia de programación en inglés y comentarios en persa.
- Sistemas de preguntas y respuestas factuales sobre Irán: entrenado con 9,7 M tokens de Q&A multiángulo y 7,6 M de conocimiento iraní, adecuado para bases de conocimiento locales (historia, geografía, literatura, cine).
- Despliegue en edge o entornos con recursos limitados: al ser un modelo de 4B con variantes GGUF y MLX 8-bit, puede ejecutarse en GPU de consumo y en Apple Silicon.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (research preview). Se comparan con el modelo base de 4B y con otros modelos de la familia Ferdowsi; la tabla original incluye también un modelo MoE de 35B cuya fila está parcialmente cortada en la información disponible.

| Modelo | Params | MasalBench (ACL '26, 1.700) | PQuAD-test (F1 / EM) | WMT24++ (chrF++) | Global-MMLU-fa (CS, 792) | Persian Conv (5-dim) | Truncs @640 | Loops | Thinking (120) | HumanEval (164) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ferdowsi 9B v1 | 9B | 82,1 % (ctx 95,7 %) | 85,5 % / 61,8 % | 48,2 (0,0 bleed) | 60,2 % | 43,6 % (8/8 dom) | 1,2 % | 9,3 % | 85,0 % | 136 (+3) |
| Ferdowsi 4B v1 | 4B | 76,8 % (ctx 90,3 %) | 85,2 % / 63,0 % | 46,9 (0,0 bleed) | 53,9 % | 33,0 % (2,0×) | 1,0 % | 14,7 % | 79,2 % | 128 |
| Ferdowsi 2B v1 | 2B | 62,5 % (+6,7 pp) | 69,5 % / 32,8 % | 41,4 (0,0 bleed) | 41,0 % | 16,5 % (5,0×) | 2,0 % | 11,3 % | 53,3 % | 84 |
| Qwen4-35B-A3B (fila parcial) | 35B MoE | 83,7 % (ctx 93,1 %) | 87,2 % / 64,2 % | 48,0 (0,26 bleed) | 66,3 % | 36,0 % (Nat 22 %) | 37,5 % | 12,0 % | — | — |

Datos adicionales reportados en el texto de la model card para Ferdowsi 4B v1: Ferdowsi-Conv150 con 33,0 % frente a 16,8 % del Stock 4B (66,3 % de preferencia ciega), Thinking Gate 120 con 79,2 % frente a 66,7 % (-52 % de bucles), Tool-Inject-60 con 48/60 frente a 42/60 y 0 acciones fabricadas, HumanEval-164 con 128/164 (Q8: 129/164) y Vision-30 con 29/30. No se han publicado resultados de benchmarks adicionales fuera de los indicados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB de pesos más overhead de activaciones y caché KV; se recomienda al menos 12 GB de VRAM para contexto moderado.
- En cuantización Q8 (GGUF o MLX 8-bit): alrededor de 5-6 GB de VRAM, apto para GPU de consumo de gama alta.
- En cuantización Q4_K_M (GGUF, disponible en el repo GGUF del 4B): aproximadamente 3-4 GB, apto para RTX 3060/4060 y Apple Silicon con 8 GB unificados.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con vLLM o SGLang; RTX 4090 y RTX 3090 para inferencia local en BF16; RTX 4070/4080 o Apple M-series para cuantizaciones.
- Opciones de despliegue: transformers, vLLM, SGLang (BF16 canónico); llama.cpp, Ollama y LM Studio mediante GGUF; mlx-lm y oMLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento persa (Persian Conv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 4B v1 | 4,66 B | No disponible | 33,0 % (2,0× sobre stock 4B) | Apache 2.0 | HF: BF16, GGUF, MLX 8-bit |
| Ferdowsi 9B v1 | 9 B | No disponible | 43,6 % (8/8 dominios) | Apache 2.0 | HF: BF16, GGUF, MLX 8-bit/4-bit |
| Ferdowsi 2B v1 | 2 B | No disponible | 16,5 % (5,0× sobre stock 2B) | Apache 2.0 | HF: BF16, GGUF, MLX 8-bit |
| Qwen/Qwen3.5-4B (base) | ~4 B | No disponible | 16,8 % (referencia stock) | No disponible en la información | HF |

La comparativa se limita a la familia Ferdowsi y al modelo base, ya que la información proporcionada no incluye otros modelos abiertos comparables de tamaño similar con soporte persa. No disponible para modelos externos.

## Limitaciones y advertencias

- Es un research preview: el autor lo etiqueta como primera publicación pública y no garantiza estabilidad para producción sin validación propia.
- Riesgo de alucinación: aunque se entrenó con 1,0 M tokens de abstención y se reporta 0 acciones fabricadas en Tool-Inject-60, no se dispone de tasas de alucinación generales.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el entrenamiento con corpus persas abiertos puede heredar sesgos de esas fuentes.
- Limitaciones de idioma: solo persa e inglés; no se garantiza calidad en otras lenguas.
- Limitaciones de contexto: la longitud de contexto no está especificada; los truncamientos se midieron a 640 tokens (1,0 % en Ferdowsi 4B v1), lo que sugiere problemas en respuestas muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de producción: los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; las cifras de "preferencia ciega" (66,3 %) y de bucles (-52 %) provienen de evaluaciones propias.
- Modo de razonamiento: el modo con etiquetas think puede generar bucles (14,7 % en la métrica Loops del 4B), por lo que conviene activarlo solo cuando sea necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Repositorio GGUF del 4B: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Repositorio MLX 8-bit del 4B: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Página de la organización: https://huggingface.co/ClueyLabs
- Web del autor: https://clueylabs.com/
- Modelos relacionados: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1 y https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
