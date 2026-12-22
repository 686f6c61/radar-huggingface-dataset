# ClueyLabs/ferdowsi-2b-v1-GGUF

## Resumen

Ferdowsi 2B v1 GGUF es la variante cuantizada en formato GGUF del modelo Ferdowsi 2B v1 de Cluey Labs, un modelo de lenguaje bilingüe (persa/farsi e inglés) de aproximadamente 1.943 millones de parámetros construido sobre la base de Qwen3.5. Se distribuye como research preview con licencia Apache 2.0 y está pensado para su uso en Ollama, LM Studio y llama.cpp, incluyendo un proyector de visión (`mmproj`) que habilita la entrada de imagen y texto.

El modelo aborda un problema concreto: los modelos multilingües de pesos abiertos como Qwen3.5 rinden bien en código, razonamiento y visión, pero en persa iraní cotidiano producen traducciones artificiales, fallan en modismos coloquiales (*ta'arof*, abreviaturas de toman/rial) y generan respuestas excesivamente largas que se truncan. Ferdowsi v1 se ajusta con datos persas curados (16,8 millones de tokens para la variante de 2B) para corregir estos comportamientos sin perder capacidades previas.

Según la model card, el modelo multiplica por 5,0 la puntuación conversacional en persa de un modelo 2B estándar en el conjunto `Ferdowsi-Conv150` (16,5 % frente a 3,3 %), reduce los truncamientos de 471/600 a 12/600 y mantiene 29/30 de precisión en visión. Es relevante ahora porque ofrece una alternativa ligera (1,9 GB en Q8) para despliegue en el borde con capacidades de tool calling y modo de razonamiento con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles de capas y atención no disponibles) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (recomendada, sin pérdida según el autor); proyector de visión en BF16 |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ferdowsi-2b-v1-q8_0.gguf` + `ferdowsi-2b-v1-mmproj-bf16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 2B parámetros derivado de Qwen3.5, del que hereda las capacidades de código, razonamiento, visión y tool calling. La model card no detalla el número de capas, la configuración de atención ni si se aplicaron técnicas como decodificación especulativa o atención lineal; esos datos figuran como no disponibles. La cuantización GGUF se generó con `llama-quantize` nativo en C++.

El ajuste se realizó con 16,8 millones de tokens persas curados para las variantes de 2B y 4B (33,6 millones para la de 9B), procedentes de corpus persas abiertos y profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de evaluación. La composición incluye conocimiento iraní y prosa limpia (7,6M tokens, con normalización estricta de ZWNJ), preguntas y respuestas factuales multángulo (9,7M), diálogos iraníes multiturno (3,1M, en ocho dominios cotidianos), incertidumbre honesta y abstención (1,0M) y razonamiento bilingüe con modo dual de pensamiento y retención de herramientas (12,1M, con trazas de razonamiento en etiquetas think, código Python, problemas STEM y esquemas estructurados de tool calling). El autor declara garantías de "cero olvido" verificadas con pesos independientes y sin RAG en tiempo de ejecución.

## Capacidades

- Generación de texto conversacional en persa iraní cotidiano e inglés, con registro natural y manejo de *ta'arof* y abreviaturas de moneda.
- Razonamiento en modo dual: respuesta rápida (`NOTHINK`) y razonamiento opcional con etiquetas think.
- Generación de código Python (HumanEval de 164 problemas: 84 resueltos en la variante 2B según la tabla comparativa).
- Tool calling y function calling con esquemas estructurados; el autor reporta 40/45 en Tool30 (NT y TH) y 41/45 en Q8 NT.
- Razonamiento multiturno y memoria de conversación en ocho dominios cotidianos iraníes.
- Capacidad multimodal de imagen a texto mediante el proyector `mmproj-bf16`, con 29/30 de precisión en Vision-30 según la model card.
- Abstención ante premisas falsas y prompts ambiguos para reducir alucinaciones.
- Bilingüe persa-inglés; no se mencionan otros idiomas.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multiturno con registro coloquial y *ta'arof* gracias al ajuste en 3,1M de tokens de diálogos iraníes, lo que reduce respuestas traduccionales y truncamientos (2,0 % a 640 tokens).
- Asistente de escritorio o móvil en el borde: con 1,9 GB en Q8_0 puede ejecutarse en equipos con pocos recursos mediante Ollama o llama.cpp, ofreciendo respuestas rápidas en modo `NOTHINK`.
- Extracción y análisis de documentos con imagen: el proyector de visión permite procesar capturas, formularios o documentos escaneados en persa e inglés (29/30 en Vision-30).
- Agentes con tool calling: los 40/45 en Tool30 y la retención de esquemas estructurados lo hacen adecuado para pipelines de agentes que invocan APIs o funciones en entornos persa-inglés.
- Tutoría y resolución de problemas STEM: el modo de razonamiento con etiquetas think y los datos de matemáticas y ciencia permiten explicaciones paso a paso en persa.
- Generación de código en producción: con 84/164 en HumanEval puede asistir en autocompletado y scripts Python dentro de flujos de CI/CD, aunque con menor fiabilidad que modelos mayores.
- Moderación de contenido y detección de premisas falsas: los 1,0M de tokens de incertidumbre honesta y abstención ayudan a evitar respuestas inventadas en consultas ambiguas.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la familia Ferdowsi v1; la tabla siguiente recoge la fila de 2B junto con las variantes mayores para contexto. No se han publicado resultados específicos de la versión GGUF Q8 más allá de las notas de Tool30 (41/45 NT en Q8).

| Modelo | Parametros | MasalBench (ACL '26, 1.700) | PQuAD-test (F1 / EM) | WMT24++ (chrF++) | Global-MMLU-fa (CS, 792) | Persa Conv (5-dim) | Truncs @640 | Loops | Thinking (120) | HumanEval (164) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ferdowsi 2B v1 | 2B | 62,5 % (+6,7 pp) | 69,5 % / 32,8 % | 41,4 (0,0 bleed) | 41,0 % | 16,5 % (5,0x) | 2,0 % | 11,3 % | 53,3 % | 84 |
| Ferdowsi 4B v1 | 4B | 76,8 % (ctx 90,3 %) | 85,2 % / 63,0 % | 46,9 (0,0 bleed) | 53,9 % | 33,0 % (2,0x) | 1,0 % | 14,7 % | 79,2 % | 128 |
| Ferdowsi 9B v1 | 9B | 82,1 % (ctx 95,7 %) | 85,5 % / 61,8 % | 48,2 (0,0 bleed) | 60,2 % | 43,6 % (8/8 dom) | 1,2 % | 9,3 % | 85,0 % | 136 (+3) |

Otros datos declarados en la model card para 2B: 5,0x la puntuación conversacional en persa de un 2B estándar en `Ferdowsi-Conv150` (16,5 % frente a 3,3 %), 69,7 % de preferencia ciega, truncamientos reducidos de 471/600 a 12/600, Thinking Gate 120 con +20,8 pp (53,3 % frente a 32,5 %), Tool30 con 40/45 (NT y TH) y 41/45 en Q8 NT, y 29/30 en Vision-30.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para el archivo Q8_0 (1,9 GB) más el proyector de visión BF16; el repositorio completo ocupa 2,8 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); en servidor, A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para lotes grandes.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más; también en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (incluye `Modelfile` listo para usar), LM Studio, llama.cpp; el formato GGUF no es compatible con vLLM ni TGI en su configuración estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento persa (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 2B v1 GGUF | 2B | no disponible | Persa Conv 16,5 %; MasalBench 62,5 %; HumanEval 84 | Apache 2.0 | GGUF (Ollama, LM Studio, llama.cpp) |
| Ferdowsi 4B v1 | 4B | no disponible | Persa Conv 33,0 %; MasalBench 76,8 %; HumanEval 128 | Apache 2.0 | BF16, GGUF, MLX 8-bit |
| Ferdowsi 9B v1 | 9B | no disponible | Persa Conv 43,6 %; MasalBench 82,1 %; HumanEval 136 | Apache 2.0 | BF16, GGUF, MLX 8/4-bit |
| Qwen4-35B-A3B | 35B MoE | no disponible | MasalBench 83,7 % (ctx truncado en la fuente) | no disponible | no disponible |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada; la model card solo incluye la fila parcial de Qwen4-35B-A3B y referencias a un "Stock 2B" sin nombre ni resultados completos.

## Limitaciones y advertencias

- Es un research preview: el autor lo etiqueta como primera publicación pública y no garantiza estabilidad para producción.
- Riesgo de alucinación: aunque se entrenó con 1,0M de tokens de abstención, un modelo de 2B tiene capacidad limitada para razonamiento factual complejo (Global-MMLU-fa 41,0 %).
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el ajuste se centra en persa iraní, lo que puede introducir sesgos culturales o de registro.
- Limitaciones de idioma: solo persa e inglés; no hay soporte declarado para otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está disponible; los truncamientos a 640 tokens (2,0 %) indican que respuestas largas pueden cortarse.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones de campo de uso, pero el estado de research preview aconseja validación propia.
- Caveat de cuantización: solo se ofrece Q8_0 en este repositorio; no hay Q4_K_M ni otras cuantizaciones para 2B en la información disponible, lo que limita el despliegue en equipos con menos de 2 GB de VRAM.
- El proyector de visión es un archivo separado (`mmproj-bf16.gguf`); sin él, el modelo solo procesa texto.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Variante MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 9B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Ferdowsi 9B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Ferdowsi 9B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Ferdowsi 9B v1 MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Página de la organización: https://huggingface.co/ClueyLabs
- Sitio web de Cluey Labs: https://clueylabs.com/
