# Firworks/gemma-4-E2B-pro-45L

## Resumen

`Firworks/gemma-4-E2B-pro-45L` es un ajuste fino del modelo multimodal `google/gemma-4-E2B-it` de Google, desarrollado por el usuario independiente Firworks. Se trata de una expansión de bloques ("block expansion") que añade 10 capas nuevas de tipo transformer al backbone original de 35 capas, alcanzando 45 capas y 6.428.991.008 parámetros totales. El modelo mantiene intactas las torres de visión y audio del modelo base y se presenta como un checkpoint estándar de Hugging Face cargable con `transformers` sin parches.

La innovación principal es la técnica "Zero-KV": las 10 capas añadidas se insertan dentro de la cola de compartición de KV del Gemma 4 E2B (elevando `num_kv_shared_layers` de 20 a 30), de modo que no añaden ni un byte adicional de caché KV. El resultado es un modelo de 45 capas con el mismo coste de caché KV que el E2B de 35 capas (17,99 MB a 2K de contexto) y 2,89 veces menos que el E4B de Google. El autor reporta paridad con el E4B oficial en GSM8K (75,00% en modo NoThink) y un 80,00% activando el modo de razonamiento nativo.

El modelo está especializado en razonamiento STEM, matemáticas y pensamiento nativo, entrenado con datos "Pure Gemmafy" (sin WildChat), y combina dos ejecuciones especialistas mediante un merge de pesos 50/50. Es relevante para quienes buscan un modelo pequeño (6,4B parámetros) con capacidades de razonamiento mejoradas sin incrementar el coste de memoria de la caché KV, aunque su adopción es aún incipiente (0 descargas en el momento de la ficha).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con block expansion; 45 capas de texto, torres de visión y audio congeladas |
| Parámetros totales | 6.428.991.008 |
| Parámetros activos | No aplica (no es MoE); +649,7M parámetros de texto activos añadidos respecto al base |
| Longitud de contexto | No disponible (el modelo base Gemma 4 E2B-it define la ventana; el autor reporta evaluaciones a 2K de contexto) |
| Tipos de cuantización | No disponible (checkpoint en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer multimodal con 35 capas de texto que divide su pila en dos zonas: las capas 0–14 (con `mlp_inter=6144`) calculan y almacenan la caché KV, mientras que las capas 15–34 (con MLPs de doble anchura, `mlp_inter=12288`) no tienen pesos `k_proj`/`v_proj` y reutilizan las KV compartidas de las capas 13 y 14. El autor congela las 35 capas originales, las torres de visión y audio y los embeddings, y empalma dos superbloques de atención 4:1 (capas 20–29, 10 capas en total) justo después de la capa 29 como nuevas capas 30–39, desplazando la cola original 30–34 a 40–44. Esto añade 649,7M parámetros de razonamiento de rango completo sin coste adicional de caché KV.

El entrenamiento emplea una inicialización a cero específica para Gemma 4 Post-RMSNorm: en lugar de poner a cero `o_proj`/`down_proj` (que el autor indica que explota en Gemma 4 por la renormalización posterior), se mantienen los pesos de proyección clonados intactos y se inicializan a cero `post_attention_layernorm`, `post_feedforward_layernorm` y `post_per_layer_input_norm`, con `layer_scalar = 1.0` y una tasa de aprendizaje de norma 10 veces mayor (2e-3 frente a 1,5e-4). Se aplica supervisión de bucle multi-profundidad simultánea (`0.35·L(T=1) + 0.65·L(T=2)`) y se exporta como checkpoint estándar de un solo paso (T=1). Los dos especialistas (STEM Science y Math/Native Thinking) se entrenaron con datos 100% Pure Gemmafy (cero WildChat) y se fusionaron con un merge de pesos 50/50 en el mismo "basin". Todo el entrenamiento se realizó en una única RTX 4090.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Razonamiento matemático (GSM8K) con modo de pensamiento nativo activable (`enable_thinking=True`).
- Razonamiento científico STEM (GPQA, ARC-Challenge, RQA-Gen).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión congelada e intacta.
- Procesamiento de audio (torre de audio congelada e intacta, según la model card).
- Soporte de tool calling / function calling (validado en el Golden Set de gBench).
- Salida estructurada en JSON (validada en el Golden Set).
- Capacidad de rechazo seguro ante peticiones inseguras (safety refusal, validado en el Golden Set).
- Traducción (validada en el Golden Set).
- Identificación de entidades y localizaciones (validada en el Golden Set).
- Modo de pensamiento nativo con etiquetas think, sin fugas de razonamiento reportadas (0/80 en GSM8K).

## Casos de uso

- Razonamiento matemático en producción: el modelo alcanza 75,00% en GSM8K en modo NoThink y 80,00% con pensamiento nativo, por lo que es adecuado para resolver problemas aritméticos de varios pasos en asistentes educativos o herramientas de cálculo, con la ventaja de mantener el coste de caché KV de un modelo de 35 capas.
- Asistencia científica y STEM: con 30,21% en GPQA Diamond CoT y 34,38% en RQA-Gen retenido, puede emplearse como tutor o asistente de investigación en dominios científicos, respondiendo con cadenas de razonamiento explícitas.
- Agentes con tool calling: al validar 11/11 en el Golden Set de gBench (que incluye tool calling y JSON estructurado), es apto para orquestar llamadas a APIs y pipelines de agentes multi-paso en entornos con restricciones de memoria.
- Procesamiento multimodal imagen-texto: la torre de visión intacta permite tareas de descripción de imágenes, respuesta a preguntas visuales y extracción de información de documentos escaneados, sin necesidad de un modelo de visión separado.
- Despliegue en hardware de consumo: al entrenarse en una RTX 4090 y mantener el mismo coste de caché KV que el E2B base, puede ejecutarse en GPUs de consumo para prototipado y aplicaciones de borde con presupuesto de VRAM limitado.
- Clasificación y extracción de entidades: la validación en identificación de entidades y localizaciones del Golden Set lo hace útil para tareas de extracción de información estructurada en documentos.
- Moderación y rechazo seguro: la validación de safety refusal permite usarlo como primera capa de filtrado en sistemas conversacionales que requieren respuestas seguras ante peticiones dañinas.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados en una RTX 4090 con decodificación greedy (`temperature=0.0`), gBench v0.6.0 de Google y particiones de evaluación disjuntas:

| Modelo | Caché KV @ 2K | MMLU-Pro STEM (504) | ARC-C (500) | RQA-Gen retenido (64) | GSM8K gBench (80) | GPQA Direct (198) | GPQA CoT (96) | Golden Set |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `google/gemma-4-E2B-it` (35L base) | 17,99 MB (15L) | 22,22% | 78,80% | 18,75% | 68,75% (5,0%) | 28,28% | 20,83% | 11/11 |
| `Firworks/gemma-4-E2B-pro-40L` (40L) | 17,99 MB (15L) | 21,83% | 79,00% | 35,94% | 73,75% (10,0%) | 33,33% | 29,17% | 10/11 |
| Parent A: 45L STEM Science (T=1) | 17,99 MB (15L) | 21,23% | 79,20% | 37,50% | 68,75% (21,25%) | 31,31% | 33,33% | 11/11 |
| Parent B: 45L Math + Thinking (T=1) | 17,99 MB (15L) | 22,62% | 79,00% | 34,38% | 71,25% (2,5%) / Think: 77,50% | 28,28% | 29,17% | 11/11 |
| **`Firworks/gemma-4-E2B-pro-45L` (NoThink)** | 17,99 MB (15L) | 22,02% (nll 2,798) | 79,00% | 34,38% | 75,00% (12,5%) | 30,30% | 30,21% | 11/11 |
| **`Firworks/gemma-4-E2B-pro-45L` (Thinking ON)** | 17,99 MB (15L) | — | — | RQA-Think: 15,62% | 80,00% (22,5%, 0 bucles) | — | — | — |
| *Referencia: `google/gemma-4-E4B-it` (42L)* | *51,96 MB (24L)* | *42,46%* | *90,40%* | *23,44%* | *75,00% (3,75%)* | *31,82%* | *31,25%* | *—* |

Los valores entre paréntesis en GSM8K corresponden a `strict-match`; los valores principales son `flexible-extract`. El GSM8K con pensamiento activo se ejecutó con `--thinking --max-output-tokens 1024`; las ejecuciones NoThink usaron el límite oficial de 256 tokens de `lm-eval`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6.428.991.008 parámetros, en FP16 requiere aproximadamente 12,9 GB solo para pesos, más overhead de activaciones y caché KV (17,99 MB a 2K de contexto).
- GPU recomendadas: el autor entrenó en una RTX 4090; para inferencia en FP16 se necesita al menos una GPU con 16 GB o más (RTX 4090, A100, H100). En cuantización de 8 bits o 4 bits cabría en GPUs de consumo de gama media-alta, aunque el autor no publica cuantizaciones oficiales.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16; en GPUs de 12–16 GB requeriría cuantización no publicada por el autor.
- Opciones de despliegue: `transformers` sin parches (`Gemma4ForConditionalGeneration`), según la model card. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | GPQA CoT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Firworks/gemma-4-E2B-pro-45L` | 6,43B | No disponible | 75,00% (NoThink) / 80,00% (Thinking) | 30,21% | Gemma | Hugging Face (0 descargas) |
| `google/gemma-4-E2B-it` (base) | No disponible (35 capas) | No disponible | 68,75% | 20,83% | Gemma | Hugging Face (oficial) |
| `google/gemma-4-E4B-it` | No disponible (42 capas) | No disponible | 75,00% | 31,25% | Gemma | Hugging Face (oficial) |
| `Firworks/gemma-4-E2B-pro-40L` | No disponible (40 capas) | No disponible | 73,75% | 29,17% | Gemma | Hugging Face |

El modelo supera al E2B base en GSM8K (+6,25 pp) y GPQA CoT (+9,38 pp), iguala al E4B oficial en GSM8K NoThink (75,00%) con mayor strict-match (12,5% frente a 3,75%) y queda por debajo del E4B en MMLU-Pro STEM (22,02% frente a 42,46%) y ARC-C (79,00% frente a 90,40%). Frente al `pro-40L`, mejora en GSM8K (75,00% frente a 73,75%) y Golden Set (11/11 frente a 10/11), aunque baja en GPQA Direct (30,30% frente a 33,33%).

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se reporta soporte multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan evaluaciones específicas de factualidad.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validación independiente de los resultados reportados por el autor.
- Los benchmarks provienen del propio autor con su harness local; no hay verificación por terceros.
- La licencia Gemma impone restricciones de uso comercial definidas por Google; es necesario revisar los términos de la licencia Gemma antes de un despliegue en producción.
- El modelo base es `google/gemma-4-E2B-it`, por lo que hereda los sesgos y limitaciones del mismo.
- El contexto máximo no está documentado en la información disponible; las evaluaciones se realizaron a 2K de contexto.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de baja VRAM.
- La técnica de block expansion y el merge de pesos son específicos del autor; la reproducibilidad exacta depende de los detalles de entrenamiento no completamente publicados.
- El modo de pensamiento nativo puede incrementar la latencia y el consumo de tokens de salida (hasta 1024 tokens en las evaluaciones GSM8K con thinking).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/gemma-4-E2B-pro-45L
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo predecesor: https://huggingface.co/Firworks/gemma-4-E2B-pro-40L
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
