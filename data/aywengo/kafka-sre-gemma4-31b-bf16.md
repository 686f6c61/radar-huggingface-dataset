# aywengo/kafka-sre-gemma4-31b-bf16

## Resumen

`aywengo/kafka-sre-gemma4-31b-bf16` es un ajuste fino de `google/gemma-4-31B-it` orientado a tareas de SRE (Site Reliability Engineering) sobre Apache Kafka, Strimzi, Kubernetes y Argo CD. Lo publica el usuario `aywengo` como parte del proyecto kafka-sre-llm, en su versión v5.0.0-preview.1, y está pensado para funcionar dentro de un runtime de recuperación (RAG) propio: el mensaje del usuario incluye extractos de documentación, fichas de consulta y entradas de hechos, y el modelo responde a partir de ellos.

El checkpoint publicado es `dpo_e2`, resultado de aplicar SFT y después DPO durante 2 épocas sobre el modelo base, fusionado en BF16. El repositorio contiene el layout de Transformers (`Gemma4ForConditionalGeneration`, safetensors, 13 shards, 1.188 tensores, unos 62,5 GB de datos de tensor). Los 832 tensores de texto son los del checkpoint fusionado y los 356 tensores de visión son los del modelo base, sin modificar: solo se entrenó y evaluó texto, y la entrada de imagen no se probó.

Es relevante ahora porque el autor publica el release con todos los resultados, incluidos los criterios fallidos: la barra de preferencia (Q4) no se superó ni en BF16 ni en 4 bits, las builds cuantizadas con barra P-24 fallaron el límite mecánico de −5 puntos, y las builds de 2 bits se retuvieron por salida degenerada. Es, por tanto, un modelo experimental de preview, no apto para uso desatendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, `Gemma4ForConditionalGeneration`), con torre de visión y torre de texto |
| Parametros totales | 31.273.088.876 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); builds MLX PTQ-8 (8 bits, grupo 64, affine) y DWQ-4 (4 bits, grupo 64, affine) en repos separados; PTQ-4 medido pero no publicado; 2 bits retenidos por fallo |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, layout Transformers, 62.546.177.752 bytes de datos de tensor) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`) y se entrena en dos fases: SFT y después DPO durante 2 épocas, con fusión final a BF16. El checkpoint resultante es `dpo_e2`. Solo se entrenaron y evaluaron los pesos de texto; los 356 tensores de visión provienen del modelo base sin cambios y la entrada de imagen no se ha probado.

El entrenamiento y la evaluación se hicieron sobre el formato de prompt medido del runtime de recuperación (configuración RE): el mensaje de usuario transporta extractos de documentación, fichas de consulta y entradas de hechos, y el modelo debe responder a partir de ese material. Hubo además una etapa de tool calling con GRPO (`grpo_k1`) que no superó sus dos barras (P-17) ni su comprobación de no regresión (P-18), por lo que ese checkpoint no se publica. El release incluye builds MLX derivadas de estos pesos de texto: PTQ-8 y DWQ-4, esta última con escalas y sesgos destilados desde el checkpoint BF16 mediante `scripts/m8_dwq.py`.

## Capacidades

- Generación de texto en inglés orientada a preguntas técnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD.
- Respuesta condicionada a contexto recuperado (RAG): el modelo responde a partir de extractos de documentación, fichas de consulta y entradas de hechos incluidos en el prompt.
- Razonamiento sobre estado de clúster y recomendaciones operativas, siempre como sugerencia verificable contra la fuente y el estado real del clúster.
- Capacidad multimodal declarada por el pipeline (`image-text-to-text`) y por la presencia de la torre de visión, pero la entrada de imagen no se ha probado en este ajuste.
- Tool calling: la etapa GRPO correspondiente no superó sus barras y su checkpoint no se publica; no se debe asumir soporte fiable de function calling en este release.
- Agentes y razonamiento multi-paso: no disponible como capacidad validada; el runtime sugiere y el operador ejecuta cada paso.
- Multilingüe: solo inglés.

## Casos de uso

- Asistente de documentación de Kafka en un runtime RAG: el modelo recibe extractos de la documentación oficial y fichas de consulta en el prompt y devuelve una respuesta con la fuente; encaja porque el ajuste se entrenó y midió exactamente sobre ese formato (configuración RE).
- Diagnóstico de problemas de clústeres gestionados con Strimzi: el operador pega el estado relevante y las entradas de hechos y el modelo propone hipótesis y pasos de verificación, que el operador comprueba antes de actuar.
- Soporte a operaciones de Argo CD: consultas sobre sincronización, estados de aplicación y despliegues, con la respuesta anclada a los extractos recuperados.
- Formación y onboarding de equipos SRE: el modelo explica conceptos de Kafka, Strimzi y Kubernetes a partir de documentación seleccionada, con la ventaja de que cada afirmación material puede rastrearse a la fuente incluida en el prompt.
- Revisión de runbooks y procedimientos: contrastar un procedimiento escrito contra extractos de documentación y señalar discrepancias, usando el modo de respuesta con fuentes.
- Evaluación de pipelines de recuperación: al estar publicado con todos los resultados, incluidos los fallos, sirve como referencia para medir si un cambio en el recuperador mejora o empeora las respuestas (por ejemplo, la comparación de 100 casos pareados frente al modelo base servido en 4 bits).
- Banco de pruebas de cuantización: las builds BF16, PTQ-8 y DWQ-4 permiten estudiar el efecto de la cuantización en un dominio técnico concreto, con métricas publicadas (Q4, P-24, P-27).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí publica resultados de sus propias barras internas, que se resumen a continuación tal como aparecen en la model card:

| Prueba | Resultado |
|---|---|
| Barra de preferencia Q4 (n = 250 casos pareados) | Fallida en BF16 y en 4 bits (PTQ-4) |
| Barra P-24, límite mecánico de −5 puntos (n = 100 ítems pareados) | Fallida en 8, 4 y 2 bits; DWQ-4 no tiene barra P-24 y su extremo inferior también queda por debajo del límite |
| Regla de 4 bits, P-27 | DWQ-4: 11 respuestas defectuosas frente a 8 de 50 en BF16 (límite +3); extremo superior del intervalo frente a BF16 = 0,00, en el borde de la marca de regresión |
| Builds de 2 bits (PTQ-2, DWQ-2, QAT-2) | Retenidas por salida degenerada |
| Etapa de tool calling GRPO (P-17, P-18) | Fallidas ambas barras y la comprobación de no regresión; checkpoint no publicado |
| Comparación sin barra, 100 casos pareados | PTQ-4 de este checkpoint dio 24 puntos menos de respuestas con afirmación material sin respaldo que el modelo base servido en 4 bits (intervalo del 90 %: 15 a 33 puntos); PTQ-4 no se publica y DWQ-4 no entró en Q4 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 62,6 GB y los datos de tensor suman 62.546.177.752 bytes, por lo que se necesita del orden de 63 GB solo para pesos, más KV cache y activaciones; no cabe en GPUs de consumo.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o H200; también configuraciones multi-GPU.
- Alternativas cuantizadas: la build MLX PTQ-8 ocupa aproximadamente el 57 % de la memoria pico de BF16 (según la model card), y DWQ-4 es la build más pequeña publicada. Ambas son builds MLX, orientadas al ecosistema de Apple Silicon.
- Cabe en GPU de consumo: no en BF16; las builds MLX de 8 y 4 bits están pensadas para máquinas que no pueden sostener BF16.
- Opciones de despliegue: Transformers (layout `Gemma4ForConditionalGeneration`, safetensors) para este repositorio; MLX (`mlx_lm`) para las builds cuantizadas. No hay builds GGUF, NVFP4 ni FP8 en este release.
- Latencia y throughput: no disponible. La model card menciona que DWQ-4 y PTQ-4 son las únicas builds por debajo de los 60 segundos de mediana, sin especificar más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aywengo/kafka-sre-gemma4-31b-bf16` | 31,27 B | no disponible | Resultados propios publicados con barras fallidas (ver sección de benchmarks) | apache-2.0 | Hugging Face, preview experimental |
| `google/gemma-4-31B-it` (modelo base) | 31 B | no disponible | No disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| `aywengo/kafka-sre-gemma4-31b-mlx-8bit` | 31 B (8 bits) | no disponible | Falló el límite P-24, publicado con el fallo declarado | apache-2.0 | Hugging Face |
| `aywengo/kafka-sre-gemma4-31b-mlx-4bit` (DWQ-4) | 31 B (4 bits) | no disponible | En el límite de la regla de 4 bits (11 defectos frente a 8 de BF16 en P-27) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Versión preview experimental: la propia model card indica que no es apta para uso desatendido y que el runtime sugiere, nunca ejecuta comandos; el operador debe verificar cada recomendación contra la fuente y el estado del clúster.
- El release no superó sus propias barras: falló la barra de preferencia Q4 en BF16 y en 4 bits, y las builds cuantizadas con barra P-24 fallaron el límite de −5 puntos.
- La build de 4 bits publicada (DWQ-4) está en el borde de la regla de 4 bits, con 11 respuestas defectuosas frente a 8 de 50 en BF16.
- Las builds de 2 bits se retuvieron por salida degenerada; no están disponibles.
- El checkpoint de tool calling (GRPO) no superó sus barras y no se publica: no hay soporte validado de function calling.
- Solo se entrenó y evaluó texto; la entrada de imagen no se ha probado, pese a que el pipeline declarado es `image-text-to-text`.
- Idioma único: inglés. No hay soporte multilingüe declarado.
- La torre de visión proviene del modelo base sin cambios y no se ha validado en este ajuste.
- Riesgo de alucinación: la model card recomienda usar las respuestas para localizar fuentes y verificar cada afirmación material; la métrica de afirmaciones sin respaldo es una de las que se miden en el proyecto.
- Licencia apache-2.0 declarada en el repositorio; conviene revisar los términos del modelo base `google/gemma-4-31B-it`, no disponibles en la información proporcionada.
- No hay builds GGUF, NVFP4 ni FP8 en este release, lo que limita las opciones de despliegue fuera de Transformers y MLX.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Build MLX 4 bits (DWQ-4): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Modelo base: `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- Commit de subida del BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Commit de subida de MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Commit de subida de MLX 4 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
