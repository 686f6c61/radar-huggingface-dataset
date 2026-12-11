# Firworks/gemma-4-E4B-pro-48L

## Resumen

Firworks/gemma-4-E4B-pro-48L es un ajuste fino (pro-tune) del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario Firworks. Se trata de una expansión de bloques por la cola (back-end block expansion) que incrementa el número de capas de texto de 42 a 48 sin añadir bytes adicionales de caché KV, manteniendo intactas las torres de visión y audio del modelo base. El objetivo es mejorar el razonamiento STEM, matemáticas e instrucciones manteniendo la huella de memoria del modelo original.

El modelo parte de la arquitectura Gemma 4 E4B, con 8.900.888.608 parámetros totales según los pesos en safetensors, y añade 553,2 millones de parámetros activos de texto mediante un superbloque de atención 5:1 (capas L30..35) insertado en la cola de compartición de KV. Incorpora innovaciones como la inicialización a cero post-RMSNorm de Gemma 4 y la regularización de bucles multi-profundidad simultánea, entrenado en menos de 3 horas en una única A100-40GB.

Es relevante porque demuestra que es posible aumentar la profundidad efectiva de un modelo multimodal sin incrementar la caché KV, con mejoras medibles en GSM8K, GPQA y RQA respecto al modelo oficial, y con un checkpoint 100% estándar de HuggingFace que carga de forma nativa en transformers sin parches.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con expansión de bloques back-end; atención 5:1 sliding:full, superbloque añadido L30..35 |
| Parámetros totales | 8.900.888.608 |
| Parámetros activos | +553,2M parámetros activos de texto añadidos (no es MoE) |
| Longitud de contexto | no disponible (evaluado a 2K de contexto en benchmarks) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-E4B-it, cuyas 42 capas de texto se dividen en dos zonas: las capas 0–23 (24 capas) computan y almacenan la caché KV (51,96 MB a 2K de contexto), mientras que las capas 24–41 (18 capas) forman tres superbloques de 6 capas (5:1 sliding:full) sin pesos k_proj/v_proj, reutilizando KVs compartidas. El ajuste congela las 42 capas originales, las torres de visión y audio y los embeddings, e inserta un superbloque de atención 5:1 (L30..35, 6 capas) justo después de L35 como nuevas capas entrenables L36..41, desplazando la coda original L36..41 a L42..47. Esto añade +553,2M parámetros de razonamiento de rango completo con cero bytes extra de caché KV.

El entrenamiento emplea inicialización a cero post-RMSNorm de Gemma 4 (post_attention_layernorm, post_feedforward_layernorm y post_per_layer_input_norm a 0, layer_scalar = 1.0) y regularización de bucles multi-profundidad simultánea. Se entrenó sobre datos curados STEM, matemáticas e instrucciones de Gemmafy en menos de 3 horas en una sola A100-40GB. El checkpoint es 100% estándar de HuggingFace y carga de forma nativa en transformers sin parches (Gemma4ForConditionalGeneration), con las torres de visión y audio congeladas e intactas; se verificó una diferencia máxima absoluta de pesos de 0.00000000 y de logits de 0.000000 frente al runtime de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento nativo (enable_thinking=True) y etiquetas think.
- Razonamiento matemático (GSM8K) y científico de nivel posgrado (GPQA Diamond, RQA-Gen, RQA-Think).
- Conocimiento general preservado (ARC-Challenge, MMLU-Pro STEM).
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de visión intacta.
- Torre de audio intacta y congelada.
- Soporte de tool calling / function calling (verificado en gBench tool_use 2/2).
- Soporte de salida estructurada (structured_output verificado).
- Capacidades multilingües limitadas al inglés (language: en).
- Refusal limpio verificado en pruebas de seguridad directas.

## Casos de uso

- Razonamiento matemático en producción: el modelo alcanza 87,50% en GSM8K NoThink y 91,25% con pensamiento activado, adecuado para pipelines de resolución de problemas aritméticos con contexto de 2K y sin bucles de repetición.
- Evaluación científica automatizada: con 39,58% en GPQA Diamond CoT y 45,31% en RQA-Gen held-out, sirve para asistentes de investigación que requieren razonamiento STEM de nivel graduado.
- Asistentes multimodales imagen-texto: al conservar la torre de visión intacta, puede integrarse en flujos de descripción de imágenes, VQA o extracción de información visual combinada con razonamiento textual.
- Agentes con tool calling: el soporte verificado de function calling y salida estructurada permite integrarlo en pipelines de CI/CD o automatización de tareas con llamadas a herramientas.
- Atención al cliente técnica: su conocimiento preservado (ARC-C 89,40%, MMLU-Pro STEM 40,87%) y su refusal limpio lo hacen apto para conversaciones multi-turno en dominios técnicos en inglés.
- Despliegue con memoria restringida: su caché KV de 51,96 MB a 2K de contexto, idéntica a la del E4B de 42 capas, permite servir el modelo en GPUs con poca VRAM adicional frente al base.
- Modo de razonamiento controlado: la alternancia entre NoThink y Thinking permite ajustar latencia y precisión según la tarea, útil en sistemas que necesitan respuestas rápidas o razonamiento profundo.

## Benchmarks y rendimiento

Evaluación en harness local RTX 4090 con decodificación greedy (temperature=0.0), gBench oficial v0.6.0 y splits disjuntos.

| Modelo | KV cache @ 2K | MMLU-Pro STEM (504) | ARC-C (500) | RQA-Gen (64) | RQA-Think (64) | GSM8K NoThink (80) | GSM8K Think (80) | GPQA Direct (198) | GPQA CoT (96) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-E2B-it (35L) | 17,99 MB (15L) | 22,22% | 78,80% | 18,75% | — | 68,75% (5,0%) | — | 28,28% | 20,83% |
| Firworks/gemma-4-E2B-pro-45L (45L) | 17,99 MB (15L) | 22,02% | 79,00% | 34,38% | 15,62% | 75,00% (12,5%) | 80,00% (22,5%) | 30,30% | 30,21% |
| google/gemma-4-E4B-it (42L base) | 51,96 MB (24L) | 42,46% | 90,40% | 23,44% | — | 75,00% (3,75%) | — | 31,82% | 31,25% |
| Nanbeige/Nanbeige4.3-3B (22L×2, solo texto) | 352,00 MB (44L) | 40,48% | 84,60% | 34,38% | — | 85,00% (51,25%) | — | 29,80% | 52,08% |
| Firworks/gemma-4-E4B-pro-48L (T=1) | 51,96 MB (24L) | 40,87% | 89,40% | 45,31% | 31,25% | 87,50% (17,5%, 0 bucles) | 91,25% (38,75%, 0 fugas) | 33,84% | 39,58% |

En el Golden Set de gBench, el modelo superó 10/10 tareas dentro del timeout de 30s por petición (chat_template 2/2, tool_use 2/2, structured_output, math, translation, entity, location, exact_knowledge). Frente a Nanbeige4.3-3B, gana en 5 de 6 benchmarks emparejados con una caché KV 6,8 veces menor, aunque pierde en GPQA CoT (39,58% vs 52,08%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 17,8 GB en safetensors, por lo que en precisión completa requiere aproximadamente esa cifra más overhead.
- GPU recomendadas: A100-40GB (usada para el entrenamiento en menos de 3 horas); RTX 4090 (usada para todos los benchmarks del harness).
- Cabe en GPU de consumo: sí, la RTX 4090 se empleó para evaluar el modelo; el tamaño del repo (17,8 GB) es compatible con GPUs de 24 GB en precisión completa.
- Opciones de despliegue: transformers sin parches (Gemma4ForConditionalGeneration); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: no disponible; se menciona un timeout de 30s por petición en el servidor Python de gBench que el modelo cumple en 10/10 tareas.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | KV cache @ 2K | GSM8K NoThink | GPQA CoT | Licencia | Modalidad |
|---|---|---|---:|---:|---:|---:|---|---|
| Firworks/gemma-4-E4B-pro-48L | 8,9B | 48 | no disponible | 51,96 MB | 87,50% | 39,58% | gemma | imagen-texto + audio |
| google/gemma-4-E4B-it | 8,9B (base) | 42 | no disponible | 51,96 MB | 75,00% | 31,25% | gemma | imagen-texto + audio |
| Nanbeige/Nanbeige4.3-3B | 3B (22L×2) | 44 | no disponible | 352,00 MB | 85,00% | 52,08% | no disponible | solo texto |
| Firworks/gemma-4-E2B-pro-45L | no disponible | 45 | no disponible | 17,99 MB | 75,00% | 30,21% | gemma | imagen-texto + audio |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Gemma 4, hereda los sesgos del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks muestran strict-match moderado en GSM8K (17,5% en NoThink, 38,75% en Think), lo que indica margen de error en la exactitud de las respuestas.
- Limitaciones de idioma: solo inglés (language: en); no se garantiza rendimiento en castellano ni otros idiomas.
- Limitaciones de contexto: los benchmarks se ejecutaron a 2K de contexto; la longitud máxima de contexto no está especificada.
- Restricciones de licencia: licencia gemma, sujeta a los términos de uso de Gemma; es necesario revisar las condiciones para uso comercial.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, sin validación comunitaria; la evaluación se realizó en un harness local propio (RTX 4090) y no en un benchmark independiente.
- Rendimiento inferior en GPQA CoT frente a Nanbeige4.3-3B (39,58% vs 52,08%), por lo que no es la mejor opción para razonamiento científico en cadena de pensamiento.
- El modelo base y el tune están orientados a inglés; el soporte multilingüe no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Firworks/gemma-4-E4B-pro-48L
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo hermano: https://huggingface.co/Firworks/gemma-4-E2B-pro-45L
- Modelo de referencia: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
