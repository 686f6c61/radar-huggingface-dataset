# naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA

## Resumen

LUNA-R4-66L-v2-Reasoning-LoRA es un conjunto de adaptadores LoRA publicados por el usuario naksyu sobre el modelo base google/gemma-4-E4B-it. No se trata de un modelo completo, sino de un parche de pesos (adaptadores Core LoRA más módulos InklingMessageGate) que implementa una arquitectura de crecimiento recursivo por profundidad denominada LUNA-R4. La idea central es reutilizar el bloque central del transformer base varias veces (hasta tres pasadas) sin incrementar el coste de la caché KV, lo que permite escalar la profundidad efectiva de 42 a 66 capas (y potencialmente hasta 150) manteniendo fija la memoria de atención.

El entrenamiento se realizó sobre el modelo base congelado y afecta únicamente a 64,83 millones de parámetros, con 1112 pasos y unos 26,3 millones de tokens supervisados del dataset stage2_70reasoning_30replay6gb. La pérdida de validación primaria final fue de 0,527546, y el autor documenta una mejora de profundidad (depth gain) de 0,01197 entre la primera y la tercera pasada.

Es relevante ahora porque propone una vía poco habitual para aumentar la capacidad de razonamiento de un modelo pequeño sin reentrenar el backbone ni multiplicar la caché KV: la recursión por bloques con transiciones que preservan el estado ancla. El repositorio ocupa 0,5 GB e incluye los pesos raíz copiados desde best/, junto con la configuración luna_config.json y los adaptadores luna_adapters.safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recursión por bloques (LUNA-R4): prelude congelado (24 capas), núcleo compartido recursivo (12 capas x R pasadas) y coda congelada (6 capas) |
| Parametros totales | No disponible (el modelo base es google/gemma-4-E4B-it; los adaptadores suman 64,83 M entrenables) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (entrenamiento con max_seq_len=3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (luna_adapters.safetensors) y configuración JSON (luna_config.json) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres tramos. El prelude (capas L0 a L23, 24 capas) permanece congelado y conserva atención con caché KV independiente, preservando el estado ancla h0 y poblando una DynamicCache estándar una sola vez. El núcleo compartido (L24 a L35, 12 capas) se ejecuta repetidamente en R pasadas reutilizando los mismos estados KV, por lo que no añade bytes adicionales a la caché, y aplica adaptadores Core LoRA de la forma W_r = W_shared + B_r A_r junto con transiciones Message + Gate de estilo Inkling que preservan el ancla. La coda (L36 a L41, 6 capas) es un bloque congelado de refinamiento de salida. Con R=3 la profundidad efectiva pasa de 42 a 66 capas.

El entrenamiento afectó solo a los 64,83 M de parámetros de los adaptadores (Core LoRA e InklingMessageGate), con 1112 pasos, 26 278 440 tokens supervisados y 210,83 minutos de cómputo sobre el dataset stage2_70reasoning_30replay6gb (24 000 ejemplos de entrenamiento, 400 de validación, longitud máxima de secuencia 3072). La pérdida de validación primaria bajó de 0,820682 en el paso 0 (identidad) a 0,527546 al final. La auditoría de regresión por dominios muestra mejoras notables en kodcode_r1 (de 1,03989 a 0,65757), openr1_math (de 0,72432 a 0,42598) y bespoke_stratos (de 0,76154 a 0,43407), con ligeros incrementos de pérdida en dominios de agente y persona. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con el modo de razonamiento reforzado por el dataset stage2_70reasoning.
- Razonamiento matemático y resolución de problemas, con mejora de pérdida documentada en openr1_math.
- Generación y comprensión de código, con mejora de pérdida documentada en kodcode_r1.
- Rastreo de trazas de ingeniería de software (open_swe_traces) y flujos de agente (agent_lime_v1).
- Metacognición y autorreflexión, con mejora de pérdida documentada en el dominio metacognition.
- Escalado de profundidad en inferencia: el número de pasadas del núcleo compartido es configurable, lo que permite ajustar el coste computacional al presupuesto disponible.
- Capacidades heredadas del modelo base google/gemma-4-E4B-it (no detalladas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el adaptador mejora la pérdida en el dominio openr1_math, por lo que resulta adecuado para pipelines de resolución de problemas paso a paso donde se prioriza la precisión del razonamiento sobre la latencia.
- Generación de código en entornos de desarrollo: la mejora documentada en kodcode_r1 lo hace útil para asistentes de completado y revisión de código que operan sobre el modelo base Gemma-4-E4B-it.
- Agentes autónomos con trazas largas: el dominio agent_lime_v1 mantiene pérdidas estables, y la reutilización de la caché KV permite gestionar conversaciones multi-turno sin crecimiento de memoria por pasada.
- Investigación sobre escalado de profundidad: sirve como banco de pruebas para estudiar cómo afecta el número de pasadas del núcleo compartido a la calidad de la salida, con métricas de depth gain ya publicadas.
- Análisis de trazas de ingeniería de software: el dominio open_swe_traces conserva su rendimiento, lo que permite usar el modelo para resumir y razonar sobre registros de ejecución de pipelines.
- Experimentación con metacognición: la mejora en el dominio metacognition lo hace adecuado para tareas de autorreflexión y verificación de respuestas en entornos de investigación.
- Ajuste fino posterior sobre dominios específicos: al ser un adaptador LoRA sobre un backbone congelado, se puede combinar con otros adaptadores o continuar el entrenamiento con datasets propios sin tocar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo proporciona pérdidas de validación por profundidad y por dominio:

| Metrica | Pass 1 (42L) | Pass 2 (54L) | Pass 3 (66L) | Depth gain (p1 - final) |
|---|---|---|---|---|
| Pérdida validación, paso 0 (identidad) | 0,820682 | 0,818195 | 0,819031 | 0,001651 |
| Pérdida validación, final | 0,53914 | 0,531601 | 0,52717 | 0,01197 |

| Dominio (Pass 3, 66L) | Stage 1 | Stage 2 | Delta (S2-S1) | Estado |
|---|---|---|---|---|
| agent_lime_v1 | 0,59678 | 0,62051 | +0,02373 | OK |
| metacognition | 0,18439 | 0,09567 | -0,08872 | Mejorado |
| open_perfectblend | 0,77762 | 0,80952 | +0,03190 | OK |
| open_swe_traces | 0,50227 | 0,50704 | +0,00477 | OK |
| persona_weighted | 0,83625 | 0,85683 | +0,02058 | OK |
| bespoke_stratos | 0,76154 | 0,43407 | -0,32747 | Mejorado |
| kodcode_r1 | 1,03989 | 0,65757 | -0,38232 | Mejorado |
| openr1_math | 0,72432 | 0,42598 | -0,29834 | Mejorado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio de adaptadores ocupa 0,5 GB, pero el modelo base google/gemma-4-E4B-it debe cargarse adicionalmente en bfloat16, por lo que el requisito real depende del tamaño del backbone.
- GPU recomendadas: no disponibles. El código de ejemplo usa device_map='auto' y torch.bfloat16, lo que permite repartir el modelo entre varias GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende del tamaño del modelo base.
- Opciones de despliegue: el autor solo documenta el uso con transformers mediante las clases LunaRecursiveConfig y LunaRecursiveGemma4 del paquete experiments.luna_recursive_e4b. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cualitativamente, cada pasada adicional del núcleo compartido añade cómputo sin incrementar la caché KV, por lo que el coste crece con el número de pasadas configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA | 64,83 M entrenables sobre Gemma-4-E4B-it | No disponible (entrenado a 3072) | LoRA con recursión por bloques | No disponible | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (modelo base) | No disponible | No disponible | Transformer estándar | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores de recursión por profundidad sobre Gemma) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado el 5 de diciembre de 2026, por lo que no cuenta con validación externa de la comunidad.
- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; además, hereda las restricciones del modelo base google/gemma-4-E4B-it, que deben verificarse por separado.
- El código de uso hace referencia al paquete experiments.luna_recursive_e4b, que no forma parte del repositorio de Hugging Face según la información disponible; es necesario obtenerlo por otra vía.
- La longitud de contexto real no está documentada; el entrenamiento se realizó con max_seq_len=3072, por lo que secuencias más largas no están validadas.
- No hay datos de benchmarks estándar ni evaluaciones de alucinación, sesgos o seguridad.
- La auditoría de dominios muestra incrementos de pérdida en agent_lime_v1 (+0,02373), open_perfectblend (+0,03190) y persona_weighted (+0,02058), lo que sugiere un posible deterioro en tareas de agente y de mezcla generalista.
- El mecanismo de recursión por pasadas añade latencia proporcional al número de pasadas configurado, lo que puede ser problemático en producción con requisitos de baja latencia.
- Al ser un adaptador, cualquier cambio en el modelo base (versión, tokenizador o configuración) puede romper la carga con strict=True.

## Enlaces

- Hugging Face: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
