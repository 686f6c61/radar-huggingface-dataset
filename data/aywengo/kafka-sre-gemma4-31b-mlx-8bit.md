# aywengo/kafka-sre-gemma4-31b-mlx-8bit

## Resumen

kafka-sre-gemma4-31b-mlx-8bit es una compilación cuantizada a 8 bits en formato MLX del checkpoint `dpo_e2`, un fine-tuning de Gemma 4 31B-it (`google/gemma-4-31B-it`) orientado a responder preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperación (RAG) propio del proyecto kafka-sre-llm. Lo publica el usuario aywengo como parte de la versión v5.0.0-preview.1, la primera del proyecto con pesos ajustados. El modelo base se sometió a supervisión fina (SFT) y a DPO durante 2 épocas, y después se fusionó en BF16 antes de cuantizarse.

La pieza es deliberadamente experimental y su propia model card lo declara así: es una pre-release, no apta para uso desatendido, y el runtime solo sugiere; nunca ejecuta comandos. El autor publica el resultado con todos los fallos de sus propias barreras de calidad visibles, incluida la de P-24 (−5 puntos mecánicos), que este build de 8 bits no supera. La relevancia ahora es doble: por un lado demuestra un flujo de cuantización MLX sobre un modelo de 31B para máquinas que no pueden alojar BF16; por otro, es un ejemplo poco habitual de model card que documenta métricas fallidas en lugar de ocultarlas.

Arquitectónicamente es un transformer decoder-only de la familia Gemma 4, con 30.697.345.280 parámetros totales (unos 30,7B) y solo pesos de lenguaje, sin torre de visión. El contexto máximo no está indicado en la información disponible. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), solo pesos de lenguaje, sin torre de visión |
| Parámetros totales | 30.697.345.280 (~30,7B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits, group size 64, affine (PTQ-8 mediante `mlx_lm convert -q`); existen builds BF16 y 4 bits DWQ-4 del mismo checkpoint |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint subyacente, `dpo_e2`, parte de `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`), recibe un ajuste supervisado (SFT) y después un entrenamiento con DPO durante 2 épocas, tras lo cual se fusiona en BF16 mediante `export_hf_bf16.py` con paridad verificada. Este repositorio concreto es la conversión PTQ-8 de ese BF16: `mlx_lm convert -q` con 8 bits, group size 64 y esquema affine, y ocupa aproximadamente el 57 % de la memoria pico del BF16, según la model card.

El entrenamiento y la evaluación se hicieron sobre el formato de prompt medido del runtime (configuración RE): el mensaje de usuario incluye extractos de documentación, tarjetas de consulta y entradas de hechos, y el modelo responde a partir de ellos (freeze 1.0, P-03; 4.1, P-37). La etapa de tool calling mediante GRPO (`grpo_k1`) no superó sus barreras P-17 ni la comprobación de no regresión P-18, y ese checkpoint no se publica. Tampoco se publican los builds de 2 bits (PTQ-2, DWQ-2, QAT-2) porque su salida era degenerada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de la innovación arquitectónica interna más allá de la familia Gemma 4.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un pipeline de recuperación (RAG).
- Razonamiento sobre documentación: responde a partir de extractos, tarjetas de consulta y entradas de hechos incluidos en el prompt.
- Respuesta en formato conversacional de un solo turno efectivo dentro del runtime de recuperación (pipeline `text-generation`, `conversational`).
- Capacidad de sugerir pasos operativos, siempre como recomendación: el runtime no ejecuta comandos y el usuario debe verificar cada paso contra la fuente y el estado del clúster.
- Soporte de tool calling: la etapa GRPO correspondiente falló sus barreras y no se publica; no se debe asumir tool calling fiable en este build.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales: ninguna verificada; no hay visión (el repositorio contiene solo pesos de lenguaje), no hay modo thinking documentado y no se mencionan audio ni otras modalidades.

## Casos de uso

- Asistencia a operadores de Kafka en un runtime RAG: el modelo recibe extractos de documentación y tarjetas de consulta en el prompt y devuelve respuestas con fuentes; encaja porque fue entrenado y medido exactamente en ese formato (configuración RE).
- Triaje de incidencias en clústeres Kubernetes gestionados con Strimzi: el operador pega los eventos y la documentación relevante y el modelo propone hipótesis y pasos a verificar, sin ejecutar nada.
- Consulta de procedimientos de despliegue con Argo CD: útil para localizar el pasaje documental correcto y resumir el procedimiento, dado el enfoque del modelo a "encontrar fuentes" antes que a actuar.
- Formación de equipos SRE noveles: sirve como tutor de documentación interna con la advertencia explícita de que cada recomendación debe contrastarse con la fuente y el estado real del clúster.
- Evaluación comparativa de cuantizaciones: al publicarse junto a BF16 y DWQ-4 con métricas pareadas, es un caso de estudio para medir el impacto de PTQ-8 frente a BF16 en una tarea de recuperación concreta.
- Despliegue en estaciones de trabajo Apple Silicon con memoria limitada: al ocupar cerca del 57 % de la memoria pico del BF16, permite probar el modelo en equipos que no pueden alojar el checkpoint completo en bfloat16.
- No se recomienda para atención al cliente automatizada, generación de código en producción ni agentes autónomos: la model card lo declara pre-release, experimental y no apto para uso desatendido, y la etapa de tool calling no se publicó.

## Benchmarks y rendimiento

La model card reporta resultados de sus propias pruebas internas, no benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Prueba | Resultado | Referencia |
|---|---|---|
| P-24 (límite mecánico de −5 puntos) | No superado: extremo inferior −0,07, n=100 pares | Build de 8 bits publicado con el fallo declarado |
| Q4 (barrera de preferencia) | Fallado en BF16 y en PTQ-4 (n=250 casos pareados) | — |
| P-27 (regla de 4 bits) | DWQ-4: 11 respuestas defectuosas frente a 8 de 50 en BF16; extremo superior del intervalo 0,00 | Límite de la regla: +3 |
| Comparación PTQ-4 frente al build 4 bits del modelo base | 24 puntos menos de respuestas con afirmación material sin soporte (intervalo del 90 %: 15 a 33 puntos), n=100 pares | Sin barrera asociada |
| P-17 / P-18 (tool calling, GRPO) | Falladas ambas; checkpoint no publicado | — |
| Builds de 2 bits (PTQ-2, DWQ-2, QAT-2) | Salida degenerada; retenidos | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 32,6 GB en safetensors MLX de 8 bits, y la model card indica que este build usa aproximadamente el 57 % de la memoria pico del BF16, por lo que se necesita un equipo con al menos esa holgura.
- GPU recomendadas: no disponibles en la información proporcionada; el formato es MLX, pensado para Apple Silicon (memoria unificada), no para CUDA.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; un modelo de ~30,7B en 8 bits ronda los 30 GB de pesos, lo que excede la VRAM de la mayoría de GPU de consumo actuales. En equipos Apple con memoria unificada de 48 GB o más es plausible, pero no está verificado en la información disponible.
- Opciones de despliegue: `mlx_lm` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; los builds GGUF se qualificarán por separado según la model card (KAF-5).
- Latencia y throughput: no disponibles; la model card menciona que los builds de 4 bits son los únicos bajo los 60 segundos de mediana, lo que sugiere que este build de 8 bits supera esa mediana en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-mlx-8bit (este) | ~30,7B | no disponible | 8 bits MLX (group 64, affine) | Apache 2.0 | Publicado con fallo P-24 declarado |
| kafka-sre-gemma4-31b-bf16 | ~30,7B | no disponible | BF16 | Apache 2.0 | Publicado; referencia de calidad |
| kafka-sre-gemma4-31b-mlx-4bit (DWQ-4) | ~30,7B | no disponible | 4 bits MLX (group 64, affine, destilado) | Apache 2.0 | Publicado; en el límite +3 de defectos |
| google/gemma-4-31B-it | ~30,7B | no disponible | BF16 original | no disponible en la información | Modelo base |

No se dispone de datos de rendimiento comparables entre estos modelos más allá de las pruebas internas del proyecto (P-24, Q4, P-27), por lo que la comparativa se limita a parámetros, formato y estado de publicación.

## Limitaciones y advertencias

- Pre-release experimental: la model card declara explícitamente que no es apta para uso desatendido; las respuestas deben usarse para localizar fuentes, no como instrucciones operativas.
- Fallo declarado en P-24: este build de 8 bits no supera el límite mecánico de −5 puntos (extremo inferior −0,07, n=100 pares), y sus respuestas no fueron leídas por jueces.
- La barrera de preferencia Q4 falló tanto en BF16 como en PTQ-4, lo que indica que el fine-tuning no alcanzó el objetivo de calidad fijado por el propio proyecto.
- Tool calling no fiable: la etapa GRPO falló P-17 y P-18 y su checkpoint no se publica; no se debe asumir function calling en producción.
- Riesgo de alucinación material: la comparación de PTQ-4 muestra una reducción de 24 puntos en respuestas con afirmaciones sin soporte frente al build 4 bits del modelo base, pero el propio modelo sigue siendo un generador de texto que puede afirmar hechos no presentes en el contexto.
- Idioma: solo inglés declarado; no hay soporte multilingüe verificado.
- Contexto: la longitud máxima no está documentada en la información disponible, lo que impide planificar prompts largos con garantías.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos de calidad documentados hacen desaconsejable su uso en producción sin una evaluación propia.
- Sin visión: el repositorio contiene solo pesos de lenguaje, aunque el modelo base Gemma 4 31B-it pudiera tener torre de visión en su versión original.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Build BF16 de referencia: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build 4 bits DWQ-4: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Commit de subida de este build: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Commit del BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Commit del DWQ-4: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
- Modelo base: `google/gemma-4-31B-it`, revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
