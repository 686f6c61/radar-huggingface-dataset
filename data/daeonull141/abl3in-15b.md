# daeonull141/AbL3In-15B

## Resumen

AbL3In-15B es un modelo de lenguaje de tipo transformer denso de aproximadamente 15.000 millones de parámetros, desarrollado por el usuario daeonull141 (conocido también como TheSkullery en el Open LLM Leaderboard). Se trata de un modelo experimental creado mediante la técnica de fusión de capas "passthrough" de mergekit, aplicada sobre una única fuente: failspy/Meta-Llama-3-8B-Instruct-abliterated-v3, un Llama-3-8B-Instruct al que se le ha aplicado "abliteration" para eliminar los mecanismos de rechazo (refusal) del modelo original.

El modelo resuelve un problema muy específico en el ecosistema open source: explorar si es posible escalar un modelo de 8B a ~15B duplicando bloques de capas intermedias (concretamente las capas 8 a 24) sin necesidad de un entrenamiento adicional, manteniendo el comportamiento conversacional y las capacidades del modelo base. La técnica de "zeroing" empleada (anular los pesos de o_proj y down_proj en las capas duplicadas) está inspirada en el trabajo previo de elinas/Llama-3-15B-Instruct-zeroed.

Es relevante ahora como caso de estudio de las técnicas de model merging y expansión de profundidad sin coste de entrenamiento, aunque el propio autor lo describe explícitamente como "solo un experimento" y advierte de que, si funciona como espera, lo "curará" (heal) y volverá a subirlo con una model card personalizada. Tiene cero descargas y cero likes en el momento de la consulta, lo que confirma su carácter experimental y no validado por la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama-3 (derivado por fusión de capas) |
| Parámetros totales | 15.009.845.248 (~15B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el base Llama-3-8B-Instruct soporta 8.192 tokens, pero no se confirma para este merge) |
| Tipos de cuantización | No especificados por el autor; existe versión GGUF de mradermacher (cuantizaciones típicas GGUF no detalladas) |
| Idiomas soportados | No disponibles en metadatos (el modelo base Llama-3 está orientado principalmente a inglés y multilingüe limitado) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (repo de 30,0 GB en bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso derivado de Llama-3-8B-Instruct-abliterated-v3. No hay entrenamiento adicional: el modelo se construye exclusivamente mediante un merge de tipo "passthrough" con mergekit, en el que se concatenan rangos de capas del mismo modelo fuente. Según la configuración YAML publicada, la composición de capas es: capas [0, 24] del modelo original, seguidas de dos bloques duplicados de las capas [8, 24] con escala 0.0 aplicada a los filtros `o_proj` y `down_proj` (y escala 1.0 al resto), y finalmente las capas [24, 32] del original. El resultado son 32 + 16 + 16 = 64 capas aproximadamente, lo que explica el crecimiento de 8B a ~15B parámetros.

La innovación técnica es precisamente el método de "zeroing": al anular las proyecciones de salida y de bajada de las capas duplicadas, se intenta que los bloques insertados actúen como capas residuales casi identidad, preservando el comportamiento del modelo original mientras se aumenta la profundidad efectiva. No hay datos sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF ni DPO, ya que no hubo fase de entrenamiento. El modelo hereda las características de abliteration del base (eliminación de direcciones de rechazo mediante manipulación de pesos).

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama-3-8B-Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (comportamiento Instruct del base).
- Razonamiento y conocimiento general (ver benchmarks: MMLU 66,57; ARC-Challenge 61,77).
- Aritmética y resolución de problemas matemáticos de primaria (GSM8k 70,74 con 5-shot).
- Comprensión lectora y sentido común (HellaSwag 78,42; Winogrande 74,74).
- Comportamiento "abliterated": el modelo base ha sido modificado para reducir los rechazos ante peticiones sensibles, lo que puede incrementar la adherencia a instrucciones que el modelo original rechazaría.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada; el base Llama-3-Instruct tiene plantilla de chat, pero no se documenta soporte de herramientas para este merge.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; el base Llama-3-8B-Instruct tiene soporte multilingüe limitado (principalmente inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de model merging: el caso de uso principal y explícito es servir como banco de pruebas para investigar si la duplicación de capas con zeroing escala capacidades sin reentrenamiento. Un investigador podría comparar sus benchmarks (MMLU 66,57) con los del Llama-3-8B-abliterated base para medir el efecto del aumento de profundidad.
- Investigación sobre abliteration y seguridad: al combinar abliteration con expansión de capas, el modelo permite estudiar cómo interactúan ambas técnicas y si la duplicación de capas afecta a la eficacia de la eliminación de rechazos.
- Generación de texto creativo sin restricciones: para usuarios que buscan un modelo conversacional con menor tasa de rechazos en tareas de escritura creativa o roleplay, aunque con las advertencias de seguridad correspondientes.
- Experimentos de destilación o fine-tuning posterior: el modelo puede servir como punto de partida para fine-tuning con LoRA/QLoRA en dominios específicos, aprovechando su mayor profundidad.
- Benchmarking de infraestructura de inferencia: con 15B parámetros en bfloat16 (30 GB), es útil para probar despliegues en vLLM, TGI o llama.cpp con cuantización GGUF y medir latencia y throughput en GPUs de gama alta.
- Docencia y formación en técnicas de mergekit: como ejemplo práctico de configuración YAML de merge passthrough con filtros de escala, útil para explicar cómo funciona mergekit en cursos o talleres.
- Pruebas de cuantización: la existencia de una versión GGUF de mradermacher permite estudiar la degradación de calidad al cuantizar un modelo de profundidad aumentada frente a uno estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (fuente: Open LLM Leaderboard, no verificados):

| Benchmark | Configuración | Métrica | Valor |
|---|---|---|---|
| AI2 Reasoning Challenge | ARC-Challenge, 25-shot | acc_norm | 61,77 |
| HellaSwag | 10-shot | acc_norm | 78,42 |
| MMLU | all, 5-shot | acc | 66,57 |
| TruthfulQA | multiple_choice, 0-shot | mc2 | 52,53 |
| Winogrande | winogrande_xl, 5-shot | acc | 74,74 |
| GSM8k | main, 5-shot | acc | 70,74 |
| Media (Avg.) | — | — | 67,46 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni benchmarks adicionales (HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~30 GB solo para pesos, más overhead de KV cache; se recomienda al menos 32-40 GB para contexto moderado.
- VRAM estimada con cuantización GGUF Q4_K_M: ~9-10 GB; Q5_K_M: ~11-12 GB; Q8_0: ~16 GB (estimaciones basadas en el tamaño de 15B parámetros, no confirmadas por el autor).
- GPUs recomendadas: A100 40GB/80GB, H100 80GB, L40S 48GB para bfloat16 sin cuantizar; RTX 4090 24GB viable con cuantización Q4/Q5/Q8.
- Cabe en GPU de consumo: sí, con cuantización GGUF en RTX 3090/4090 (24 GB) o incluso GPUs de 12-16 GB con Q4.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM (compatible con arquitectura Llama), llama.cpp/Ollama a través de la versión GGUF de mradermacher.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbL3In-15B | ~15B | no disponible | 66,57 (5-shot) | llama3 | Hugging Face (0 descargas) |
| failspy/Meta-Llama-3-8B-Instruct-abliterated-v3 | ~8B | 8.192 tokens (Llama-3) | no disponible en la información | llama3 | Hugging Face (modelo base) |
| elinas/Llama-3-15B-Instruct-zeroed | ~15B | no disponible en la información | no disponible en la información | llama3 | Hugging Face (inspiración del método) |
| Meta-Llama-3-8B-Instruct | ~8B | 8.192 tokens | ~68-69 (referencia pública típica) | llama3 | Hugging Face (oficial) |

La comparativa se basa únicamente en los datos disponibles; no se han publicado resultados de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento es limitada.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe explícitamente como "solo un experimento" y advierte de que no está curado ni validado.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación independiente de su calidad.
- Riesgo de degradación por la duplicación de capas: el método de zeroing puede introducir artefactos o comportamientos erráticos no documentados; los benchmarks declarados no están verificados (verified: false en el model-index).
- Abliteration: el modelo base ha eliminado los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en producción sin filtros adicionales.
- Sesgos conocidos: hereda los sesgos de Llama-3-8B-Instruct y los posibles efectos de la abliteration; no hay evaluación de sesgos publicada.
- Riesgo de alucinación: no evaluado específicamente; TruthfulQA mc2 de 52,53 sugiere una veracidad moderada, similar a modelos de su tamaño.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto efectiva tras el merge; el soporte multilingüe es limitado (herencia de Llama-3-8B).
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), que impone condiciones de uso comercial (incluida la cláusula de 700 millones de usuarios mensuales y requisitos de atribución); revisar antes de uso comercial.
- Tamaño del repo: 30 GB en bfloat16, lo que dificulta su descarga y despliegue en entornos con recursos limitados.
- Sin model card personalizada: la documentación es mínima y no incluye detalles de contexto, cuantizaciones oficiales ni guía de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daeonull141/AbL3In-15B
- Modelo base: https://huggingface.co/failspy/Meta-Llama-3-8B-Instruct-abliterated-v3
- Versión GGUF (mradermacher): https://huggingface.co/mradermacher/AbL3In-15B-GGUF
- Modelo de inspiración del método (elinas): https://huggingface.co/elinas/Llama-3-15B-Instruct-zeroed
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- Resultados detallados del leaderboard: https://huggingface.co/datasets/open-llm-leaderboard/details_TheSkullery__AbL3In-15B
- Consulta en el leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=TheSkullery/AbL3In-15B
