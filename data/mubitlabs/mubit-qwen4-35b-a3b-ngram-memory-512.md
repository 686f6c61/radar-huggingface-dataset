# MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512

## Resumen

Mubit-Qwen4-35B-A3B-NGram-Memory-512 es un checkpoint publicado por MubitLabs sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen4. El modelo incorpora un mecanismo propietario de memoria N-gram de alta capacidad que permite almacenar y recuperar hechos concretos (en la evaluación, 512 hechos de tipo CVE y políticas empresariales) sin reentrenar el modelo base, y eliminarlos selectivamente con latencia de submilisegundo.

El checkpoint pesa 113,65 GB en BF16, distribuido en 33 shards de safetensors, más un parche disperso portátil de 9,74 MB (`mubit_ngram_512_sparse_patch.safetensors`). No requiere adaptadores, ficheros de modelado personalizados ni hooks en tiempo de ejecución, y funciona con `trust_remote_code=False`. Su propuesta de valor es doble: recall canónico del 100% sobre hechos novedosos (frente al 0% del modelo base) y capacidad de "desaprendizaje" selectivo sin deriva sobre el resto de conocimiento.

Es relevante para casos de uso empresariales donde se necesita inyectar conocimiento factual actualizado (políticas internas, CVEs, procedimientos) en un LLM sin degradar sus capacidades generales y con la posibilidad de revocar hechos concretos de forma instantánea, algo que los métodos de fine-tuning tradicionales no ofrecen con estas garantías.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE, familia qwen4_moe) con memoria N-gram aumentada |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards BF16 + parche disperso de 9,74 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts. Sobre esa base, MubitLabs aplica un mecanismo de memoria N-gram de alta capacidad que actúa como capa de recuperación factual: los hechos se almacenan en un parche disperso (`mubit_ngram_512_sparse_patch.safetensors`, 9,74 MB) que se carga junto con los pesos del modelo base, sin modificar los ficheros de modelado ni requerir código remoto. El resultado es un modelo que conserva intactas las capacidades del base y añade recall determinista de hechos concretos.

El entrenamiento del parche no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La model card sí documenta el comportamiento del mecanismo: recall canónico del 100% sobre 512 hechos, recall del 90,5% sobre reformulaciones no vistas, cero colisiones en 64 consultas fuera de tema y cero colisiones en 62 canarios de retención para k = 32, 128 y 512. El desaprendizaje selectivo de 50 hechos se completa en 0,25 ms con deriva 0,000000 sobre los 462 hechos restantes.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones.
- Recuperación factual de alta capacidad: 100% de recall canónico sobre 512 hechos inyectados (CVE, políticas, procedimientos).
- Generalización a reformulaciones: 90,5% de recall sobre paráfrasis no vistas de los mismos hechos.
- Desaprendizaje selectivo: eliminación de hechos concretos en 0,25 ms sin afectar al resto de la memoria.
- Retención de capacidades generales: sin caída en MMLU/GPQA, coding, IFEval, CUAD y safety según la model card.
- Procesamiento image-text-to-text (heredado del pipeline del modelo base, según los tags).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Gestión de conocimiento de vulnerabilidades: inyectar un catálogo de CVEs y políticas de parcheo para que el modelo responda con precisión sobre amenazas concretas, y retirar entradas obsoletas en milisegundos cuando se publique una corrección.
- Asistente interno de políticas empresariales: cargar las políticas de RRHH, compliance y seguridad de la organización (512 hechos o menos) para que el modelo responda consultas de empleados con recall canónico del 100%, sin reentrenar.
- Cumplimiento y derecho al olvido: eliminar selectivamente datos personales o información confidencial de la memoria del modelo en 0,25 ms, con deriva cero sobre el resto, lo que facilita flujos de borrado regulado (RGPD).
- Soporte técnico de nivel 1: combinar el conocimiento factual inyectado (procedimientos, números de ticket, errores conocidos) con la capacidad conversacional del base para resolver consultas multi-turno.
- Auditoría y trazabilidad de conocimiento: mantener un conjunto acotado de hechos verificables con recall determinista, útil en entornos donde se exige que el modelo cite fuentes internas concretas.
- Rotación de conocimiento estacional: sustituir el conjunto de hechos (por ejemplo, campañas, precios o normativa trimestral) sin reentrenar el modelo, aprovechando el parche disperso de 9,74 MB como artefacto versionable.

## Benchmarks y rendimiento

Evaluado en BF16 sobre 1x NVIDIA H200 con `trust_remote_code=False`.

| Modelo / escala | Hechos (k) | Recall objetivo | Paráfrasis no vistas | Deriva logit fuera de tema (máx.) | KL fuera de tema (mediana / P95, n=64) | Colisiones | Retención |
|---|---:|---:|---:|---:|---|---:|---:|
| Qwen/Qwen4-35B-A3B (base) | 512 | 0,0% | 0,0% | 0,000000 | 0,00000 / 0,00000 | 0 | 6/6 |
| Mubit (k=32) | 32 | 100,0% | 82,8% | 4,375 | 0,00131 / 0,0463 | 0 | 6/6 |
| Mubit (k=128) | 128 | 100,0% | 85,2% | 3,531 | 0,00266 / 0,0263 | 0 | 6/6 |
| Mubit (k=512) | 512 | 100,0% | 90,5% | 3,425 | 0,00475 / 0,0313 | 0 | 6/6 |
| Baseline estándar (k=512) | 512 | 68,4% | 25,4% | 27,625 | 0,05920 / 1,1800 | 0 | 2/6 |

Desaprendizaje selectivo de 50 hechos (partiendo de k=512):

| Modelo / variante | Latencia de desaprendizaje | Precisión borrados (n=50) | Precisión retenidos (n=462) | Deriva en los 462 retenidos |
|---|---:|---:|---:|---:|
| Mubit-Qwen4-35B-A3B-NGram-Memory-512 | 0,25 ms | 0,0% | 100,0% | 0,000000 |
| Baseline estándar | 94.107,8 ms | 2,0% | 57,4% | 21,531 |

Retención en dominios lejanos frente al base: MMLU/GPQA 100,0%, Coding 100,0%, IFEval 91,7%, CUAD 100,0%, Safety 100,0% (caída del 0,0% en las cinco).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113,65 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 140-160 GB de VRAM para inferencia cómoda.
- GPU recomendadas: NVIDIA H200 (usada en la evaluación), H100 80GB en configuración multi-GPU, A100 80GB en multi-GPU. Una sola GPU de 80 GB no cabe en BF16.
- Consumer GPU: no cabe en BF16. La información disponible no documenta versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que no se puede confirmar su viabilidad en RTX 4090 (24 GB) sin cuantización adicional no publicada.
- Opciones de despliegue: transformers >= 5.27 con `device_map="auto"` y `trust_remote_code=False`, según la model card. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles. Solo se documenta la latencia de desaprendizaje (0,25 ms para 50 hechos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall factual (512 hechos) | Desaprendizaje selectivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-NGram-Memory-512 | 56,8B | no disponible | 100,0% canónico / 90,5% paráfrasis | 0,25 ms, deriva 0 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B activos (56,8B totales según safetensors) | no disponible | 0,0% | no soportado de forma nativa | Apache 2.0 | Hugging Face |
| Baseline estándar (k=512, según model card) | no especificado | no disponible | 68,4% canónico / 25,4% paráfrasis | 94.107,8 ms, deriva 21,531 | no disponible | no disponible |

La comparativa con otras alternativas de la misma categoría (por ejemplo, otros modelos MoE de ~50B con memoria aumentada) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el base Qwen4, arrastra los sesgos de su dataset de entrenamiento, no auditados aquí.
- Riesgo de alucinación: el mecanismo N-gram garantiza recall sobre hechos inyectados, pero no se documenta su comportamiento ante consultas fuera del conjunto memorizado más allá de las métricas de colisión (0/64 en off-topic).
- Límite de capacidad: las métricas se han validado hasta 512 hechos; no se documenta el comportamiento con conjuntos mayores.
- Idiomas: no se especifican los idiomas soportados; la evaluación se realizó presumiblemente en inglés y no hay datos de rendimiento en castellano.
- Contexto: la longitud de contexto del modelo base no se indica en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del parche Mubit por separado.
- Producción: requiere transformers >= 5.27; no hay versiones cuantizadas publicadas, lo que limita el despliegue en hardware de gama consumer. El desaprendizaje se ha medido en un escenario controlado (50 hechos) y no se documenta su comportamiento a mayor escala.
- El parche disperso se distribuye como artefacto separado; es necesario cargarlo junto con los pesos del base, y no se detalla el procedimiento exacto de carga más allá del ejemplo de `from_pretrained`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización MubitLabs: https://huggingface.co/MubitLabs
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
