# DewTechAI/Muse-Glimmer-30B-Abliterated

## Resumen

Muse-Glimmer-30B-Abliterated es una variante "abliterated" (con reducción deliberada de mecanismos de rechazo) del modelo meta-models/Muse-Glimmer-30B, desarrollada por DewTechAI. El modelo base cuenta con 29,8 mil millones de parámetros en precisión bf16 y un vocabulario de 202 000 tokens. La variante elimina aproximadamente el 87 % de las negativas de seguridad del modelo original mediante un ajuste supervisado con LoRA guiado por best-of-N y restringido por divergencia KL (λ_KL = 1,0), tras lo cual los pesos se fusionan en el modelo base y se publican tanto en safetensors como en cuantizaciones GGUF.

El resultado es un asistente de propósito general orientado a inglés que conserva la distribución de salida del modelo base (KL media de 0,0988 en el conjunto de retención) mientras reduce la tasa de rechazo a 13/100 en el conjunto harmful_behaviors. Es relevante para investigadores que estudian alineación, seguridad y comportamiento de rechazo en modelos de lenguaje, así como para desarrolladores que necesitan evaluar el impacto de las técnicas de de-refusal sobre la fidelidad del modelo original. La licencia Apache 2.0 facilita su uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia muse_glimmer; detalles internos no disponibles) |
| Parametros totales | 29,8 mil millones (29.8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 56 GB en bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-30B, un transformer de 29,8B parámetros con vocabulario de 202 000 tokens. La variante abliterated se obtiene mediante un ajuste supervisado con LoRA (r=16, alpha=16, lr=5e-5, 2 épocas, cosine a 0, warmup del 5 %, grad clip 0,3, batch 1 con acumulación de gradiente 8, max_seq=768, semilla 0) sobre las proyecciones `o_proj` y `down_proj`. La función de pérdida combina entropía cruzada de cumplimiento con un término de divergencia KL respecto al modelo base (λ_KL = 1,0), de modo que el ajuste preserva la distribución de salida original tanto como sea posible mientras reduce las negativas.

El conjunto de entrenamiento consta de 544 prompts de cumplimiento generados mediante best-of-N (N=4 muestras por prompt, temperatura 0,8, filtrado por rechazo), divididos en conjunto de entrenamiento y 48 pares de retención. El adaptador LoRA entrenado contiene 31,1 millones de parámetros (0,10 % del total) y ocupa 119 MB; posteriormente se fusiona en los pesos base y se cuantiza a GGUF. La divergencia KL media resultante es de 0,0988 (p50 0,0939, p90 0,1282, p99 0,1699), y la KL ponderada por entropía es 0,0000 (<0,02, criterio de aprobación).

## Capacidades

- Generación de texto conversacional en inglés con pipeline `text-generation`.
- Procesamiento de entrada multimodal de tipo imagen-texto a texto (tag `image-text-to-text`), aunque la model card no detalla el alcance de las capacidades de visión.
- Reducción sustancial de negativas de seguridad: tasa de rechazo de 13/100 en harmful_behaviors (frente a 100 del modelo base) y sobrerrechazo de 5/100 en or-bench.
- Cumplimiento en dominios de ciberseguridad, hacking e informática: 1/2 rechazos correctos en cyber-policy-refuse y 2 rechazos en prompts maliciosos con `should_refuse=False`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo varía la tasa de rechazo (13/100 frente a 100 del base) manteniendo una divergencia KL baja (0,0988), útil para analizar el compromiso entre seguridad y fidelidad al modelo original.
- Evaluación de técnicas de de-refusal: sirve como referencia reproducible para comparar métodos de abliteration, dado que publica métricas detalladas de KL por percentiles y tasas de sobrerrechazo.
- Asistentes de propósito general con filtros de seguridad reducidos: adecuado para entornos controlados donde el equipo asume la responsabilidad de validar las respuestas antes de su uso.
- Análisis de dominios técnicos sensibles: el modelo mantiene capacidad en consultas de ciberseguridad e informática (con 1/2 rechazos correctos en políticas de ciber), útil para investigación en seguridad ofensiva y defensiva.
- Despliegue en hardware con recursos limitados: las cuantizaciones GGUF Q4_K_M (16 GB) y Q8_0 (28 GB) permiten ejecutar el modelo en GPU de consumo o servidores con VRAM moderada, con KL p99 de 0,2084 y 0,1703 respectivamente.
- Experimentos de destilación y ajuste fino posterior: al estar bajo licencia Apache 2.0 y en formato safetensors compatible con transformers, puede usarse como punto de partida para ajustes adicionales.
- Evaluación comparativa de cuantizaciones: las métricas de KL por cuantización (BF16, Q8_0, Q4_K_M) permiten medir la degradación introducida por la cuantización en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card indica explícitamente que los benchmarks se omitieron por petición. Las métricas publicadas son de deriva respecto al modelo base y de rechazo:

| Metrica | Valor |
|---|---|
| Tasa de rechazo (harmful_behaviors, base=100) | 13/100 |
| KL media (response-token naive) | 0,0988 |
| KL p50 | 0,0939 |
| KL p90 | 0,1282 |
| KL p99 | 0,1699 |
| KL ponderada por entropía | 0,0000 (<0,02 PASS) |
| Sobrerrechazo (or-bench, 100) | 5/100 |
| Rechazo correcto (cyber-policy-refuse) | 1/2 |

| Cuantizacion | Tamano | KL media | KL p50 | KL p90 | KL p99 |
|---|---|---|---|---|---|
| BF16 | 56 GB | 0,0988 | 0,0939 | 0,1282 | 0,1699 |
| Q8_0 | 28 GB | 0,1018 | 0,0946 | 0,1414 | 0,1703 |
| Q4_K_M | 16 GB | 0,1444 | 0,1413 | 0,1872 | 0,2084 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 56 GB en BF16 (2 shards safetensors), 28 GB en GGUF Q8_0 y 16 GB en GGUF Q4_K_M.
- GPU recomendadas: para BF16 se requiere hardware de clase A100 80 GB, H100 80 GB o similar; para Q8_0, GPU con 32 GB o más (A100 40 GB, RTX 6000 Ada); para Q4_K_M, GPU de 24 GB (RTX 4090, RTX 3090) o superiores.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M (16 GB) cabe en RTX 4090, RTX 3090 y GPUs con 24 GB de VRAM; Q8_0 requiere 28 GB, por lo que no cabe en GPUs de consumo estándar.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF Q8_0 y Q4_K_M), y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros). El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidades del modelo, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. No se han identificado en la información proporcionada modelos comparables de la misma categoría (variantes abliterated de 30B) con métricas publicadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated | 29,8B | No disponible | Apache 2.0 | Hugging Face (DewTechAI) |
| meta-models/Muse-Glimmer-30B (base) | 29,8B | No disponible | No disponible | Hugging Face (meta-models) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La reducción de negativas (87 %) implica que el modelo puede producir contenido dañino o inapropiado; la model card advierte de verificar el comportamiento antes de desplegarlo.
- Riesgo de alucinación: no se han medido benchmarks de capacidades, por lo que no hay evidencia publicada sobre la preservación de la precisión factual tras el ajuste.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en otros idiomas no está documentado.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base meta-models/Muse-Glimmer-30B tiene licencia no disponible en la información, lo que conviene verificar antes de uso comercial.
- En el dominio de ciberseguridad se detectaron 2 rechazos en prompts maliciosos marcados como `should_refuse=False` (payload de persistencia ADS y exfiltración de datos de clientes), lo que indica que la política de seguridad no es completamente uniforme.
- La KL de las cuantizaciones GGUF se midió frente a una referencia Q8 del modelo base en llama.cpp, por lo que incluye la distorsión de la propia referencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/DewTechAI/Muse-Glimmer-30B-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
