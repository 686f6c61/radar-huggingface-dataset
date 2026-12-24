# axiomorph-research/Axiomorph-RM-Qwen3-8B-v2

## Resumen

Axiomorph-RM-Qwen3-8B-v2 es un modelo de recompensa (reward model) para clasificación de secuencias, desarrollado por axiomorph-research como un fine-tuning del checkpoint Skywork/Skywork-Reward-V2-Qwen3-8B. Su propósito es puntuar pares de conversaciones o respuestas generadas por un LLM para su uso en pipelines de RLHF, DPO y evaluación automática de candidatos. El modelo mantiene la arquitectura Qwen3 original (7.568.409.600 parámetros, sin parámetros adicionales) y el tokenizador del modelo base, entregando un único escalar como logit por cada secuencia evaluada.

La versión v2 se posiciona como una mejora equilibrada frente al modelo base: según la model card, sube en RewardBench 2 (78,33 frente a 77,67) y en RM-Bench (83,14 frente a 82,71) bajo evaluación cold-reload en bfloat16 con contexto de 4096 tokens. Frente a la v1 del mismo autor, que maximizaba RewardBench 2 (79,49) sacrificando RM-Bench (81,76), la v2 busca mejoras conjuntas en ambos ejes.

Es relevante porque ofrece una alternativa Apache 2.0, de pesos safetensors estándar y compatible con `trust_remote_code=False`, para equipos que necesitan un recompensador listo para usar con `transformers>=4.51` y el chat template de Qwen3, sin dependencias de código remoto ni cambios en el pipeline de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder) con cabeza de clasificación de secuencia, `num_labels=1` |
| Parámetros totales | 7.568.409.600 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en las evaluaciones publicadas |
| Tipos de cuantización | no disponible (el autor publica pesos en bfloat16; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en bfloat16 |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Skywork/Skywork-Reward-V2-Qwen3-8B: un transformer decoder Qwen3 con tokenizador idéntico y una cabeza `AutoModelForSequenceClassification` con `num_labels=1` que devuelve un logit escalar por secuencia. El autor indica que no hay parámetros extra y que el layout de safetensors en bfloat16 es idéntico al del base, lo que permite un reemplazo directo en el pipeline de inferencia.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO durante el fine-tuning ni hiperparámetros). El autor tampoco documenta innovaciones técnicas adicionales más allá de la mejora en los resultados de evaluación respecto al modelo base. Se requiere `transformers>=4.51` y `torch`.

## Capacidades

- Puntuación de pares de conversaciones mediante el chat template de Qwen3, devolviendo un logit escalar por secuencia.
- Ranking de candidatos y preference scoring para selección de respuestas.
- Reward modeling para RLHF y DPO dentro de pipelines de alineamiento.
- Evaluación automática de instrucciones y respuestas generadas por LLMs.
- Clasificación binaria o comparativa de calidad entre respuestas buenas y malas (ejemplo incluido en la model card con aserciones de score).
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Soporte multilingüe: limitado a inglés según el campo `language` de la model card.

## Casos de uso

- Ranking de respuestas en pipelines de RLHF: el modelo puntúa múltiples candidatos generados por una política y ordena según el logit, integrándose en la etapa de reward scoring de PPO o DPO.
- Evaluación automática en QA de productos: clasificar respuestas generadas por un asistente para detectar alucinaciones o respuestas incorrectas en lotes de prompts antes de liberar un modelo.
- Filtrado de datos de entrenamiento: puntuar pares pregunta-respuesta de datasets sintéticos para eliminar ejemplos de baja calidad en pipelines de SFT o instrucción.
- Benchmarks internos de alineamiento: usar el modelo como juez comparativo en evaluaciones de modelos propios, aprovechando su calibración dentro del prompt y su contexto de 4096 tokens.
- Scoring de código y matemáticas: los resultados de RM-Bench (Code 73,73, Math 75,22) permiten usarlo como reward signal en tareas de razonamiento y generación de código.
- Detección de contenido inseguro: la puntuación Safety de 96,80 en RM-Bench lo hace apto como filtro adicional en sistemas de moderación antes de entregar respuestas.
- Integración en endpoints compatibles: al declarar compatibilidad con text-embeddings-inference y endpoints, puede desplegarse como servicio de scoring en infraestructura existente sin `trust_remote_code`.

## Benchmarks y rendimiento

RewardBench 2 (evaluación cold-reload en bfloat16, contexto 4096, scoring oficial n-way):

| Modelo | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|
| Skywork/Skywork-Reward-V2-Qwen3-8B (base local 4096) | 77,67 | 79,79 | 96,36 | 75,41 | **47,50** | 94,00 | 72,94 |
| axiomorph-research/Axiomorph-RM-Qwen3-8B-v2 | **78,33** | **81,47** | **97,17** | **77,05** | 46,25 | **94,67** | **73,37** |

Otros benchmarks (contexto 4096):

| Benchmark | Axiomorph-RM-Qwen3-8B-v2 | Notas |
|---|---|---|
| RM-Bench (Mean / Hard / Normal / Easy / Macro) | **83,14** / **72,49** / 85,81 / 91,11 / **82,82** | Chat 85,53; Code 73,73; Math 75,22; Safety 96,80 (base: 82,71; v1: 81,76) |
| JudgeBench (Overall / GPT / Claude) | **66,13** / 70,29 / 60,74 | Evaluado a 4096 de contexto |

Comparativa con la versión v1 del mismo autor: v1 priorizaba RewardBench 2 (79,49) con RM-Bench inferior (81,76); v2 mejora ambos respecto al base. Precise IF (46,25) queda ligeramente por debajo del base local (47,50).

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 15 GB en bfloat16 para los pesos (7,568 M de parámetros × 2 bytes), más overhead de activaciones para contexto de 4096 tokens; el tamaño del repo es de 15,1 GB.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más de VRAM para bfloat16 con contexto completo.
- Cabe en consumer GPU: sí, en tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB solo con cuantización no documentada o contextos reducidos.
- Opciones de despliegue: `transformers>=4.51` con `AutoModelForSequenceClassification` y `device_map="auto"`; compatible con text-embeddings-inference y endpoints según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor no publica mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| axiomorph-research/Axiomorph-RM-Qwen3-8B-v2 | 7.568 M | 4096 (evaluación) | Apache 2.0 | RewardBench 2: 78,33; RM-Bench: 83,14 | Hugging Face, safetensors bfloat16 |
| Skywork/Skywork-Reward-V2-Qwen3-8B (base) | 7.568 M | 4096 (evaluación) | Apache 2.0 (heredada) | RewardBench 2: 77,67; RM-Bench: 82,71 | Hugging Face |
| axiomorph-research/Axiomorph-RM-Qwen3-8B-v1 | no disponible (mismo base) | no disponible | no disponible | RewardBench 2: 79,49; RM-Bench: 81,76 | Hugging Face (mismo autor) |

No se dispone de comparativas con otros reward models de la misma categoría (por ejemplo, otros Qwen3-based o modelos de 7-8B orientados a recompensa) en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está orientado únicamente a inglés según la model card (`language: en`); no se documenta rendimiento en otros idiomas.
- Alcance de evaluación: los resultados publicados cubren hasta 4096 tokens; el comportamiento con contextos más largos no está documentado.
- Calibración: el autor advierte de que las puntuaciones son señales relativas dentro del prompt y deben calibrarse antes de aplicar umbrales fijos entre dominios en producción.
- Precise IF por debajo del base: 46,25 frente a 47,50 en RewardBench 2, por lo que podría degradar ligeramente la evaluación de instrucciones precisas.
- Riesgo de sesgo: no se publica análisis de sesgos en la información disponible.
- Riesgo de alucinación del modelo subyacente: no se documenta, pero el modelo puntúa textos generados; un score alto no garantiza veracidad absoluta fuera de dominio.
- Licencia: Apache 2.0 con herencia del base Skywork; el uso comercial está permitido sin restricciones adicionales documentadas.
- Adopción temprana: el repo tiene 24 descargas y 0 likes en el momento de la consulta; la validación por terceros es limitada.
- No hay cuantizaciones publicadas (GGUF, AWQ, etc.) en la información disponible, lo que limita su uso en GPUs de menos de 24 GB sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v2
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-8B
- Contacto de feedback: feedback@axiomorph-research.org
- Bluesky del autor: @axiomorph-research.bsky.social
