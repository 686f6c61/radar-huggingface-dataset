# IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6

## Resumen

QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6 es una cuantización EXL3 (formato de ExLlamaV3) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Intrinsic Bits Research (IBR). El objetivo es comprimir el modelo base para que quepa y opere en una GPU de consumo de 24 GB (RTX 4090) preservando la mayor fidelidad posible respecto al modelo en BF16. El checkpoint emplea 4,50 bits por peso (bpw) en el tronco del lenguaje y 6 bpw en embed_tokens, lm_head y el codificador de visión incluido.

El modelo base es un transformer denso de 52 capas con vocabulario de 202.048 tokens, tablas de entrada/salida sin compartir de 6.656 dimensiones (1.344.831.488 parámetros cada una) y 25.163.726.848 parámetros de proyección en el backbone. El repo resultante pesa 17,7 GB totales (16,44 GiB en los safetensors, incluida la visión), con un presupuesto de pesos de lenguaje de 15,08 GiB. Los metadatos del Hub informan de 8.823.852.032 parámetros en el checkpoint cuantizado; este dato convive con la cifra de 30B del nombre y con los ~27,6 mil millones de parámetros del backbone y embeddings descritos en la model card, por lo que el recuento exacto de parámetros totales del modelo base no está confirmado en la información disponible.

La relevancia práctica es que permite ejecutar en una RTX 4090 un modelo de ~30B con ventana de contexto de hasta 128K, lo que la model card valida experimentalmente: pico de 20,09 GiB en 128K con DFlash-2 activo y 40,990 s de tiempo total en una batería de 16 prompts. Es una alternativa orientada a agentes, programación y razonamiento de contexto largo en hardware de consumo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas), multimodal (codificador de visión incluido); cuantización EXL3 para ExLlamaV3 |
| Parametros totales | No disponible de forma directa. Backbone + embeddings según la model card: 25.163.726.848 (backbone) + 2 × 1.344.831.488 (embed_tokens y lm_head) ≈ 27,85 mil millones; metadatos del Hub del checkpoint cuantizado: 8.823.852.032; el nombre del modelo indica 30B (dato no confirmado) |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | Validado experimentalmente hasta 128K (barrido de 5 ventanas entre 8K y 128K en la model card) |
| Tipos de cuantizacion | EXL3 4.50-eb6: tronco del lenguaje a 4,50 bpw (atención a 5 bits según el plan de asignación), embed_tokens a 6 bits, lm_head a 6 bits, codificador de visión a 6 bits; calibración de 256 × 2.048 = 524.288 tokens; codebook mul1 / out_scales auto |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | Apache-2.0 (heredada del modelo base meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | safetensors, en 3 shards (16,44 GiB / 17,65 GB en total con visión); requiere ExLlamaV3 1.7.0 para inferencia EXL3 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un vocabulario de 202.048 tokens y embeddings de entrada y salida sin compartir (tamaño E = 1.344.831.488 parámetros cada uno) de 6.656 dimensiones. El backbone contiene B = 25.163.726.848 parámetros de proyección. En BF16, el payload de lenguaje ocupa 51,884 GiB y el codificador de visión 3,580 GiB, para un total de 55,463 GiB. La model card no detalla datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que esta información no está disponible.

La innovación de este checkpoint es el presupuesto de bits: la cuantización convierte el presupuesto teórico en una asignación explícita. Fijando lm_head a 6 bits y reduciendo embed_tokens de 16 a 6 bits se liberan 1,5656 GiB, lo que financia +0,52 GiB para atención (a 5 bits) y +0,95 GiB para las MLP feedforward, dejando un ahorro neto de 0,10 GiB frente al checkpoint de referencia "aktor 4.00". El límite teórico del presupuesto es b <= 4 + 10E/B = 4,5344 bits. Además, la model card reporta compatibilidad experimental con decodificación especulativa DFlash-2: 80/80 coincidencias exactas en modo greedy comparando DFlash-2 activado y desactivado con max_new=256 en 16 prompts × 5 contextos (8K–128K) en una RTX 4090 de 24 GB sin contención.

## Capacidades

- Generación de texto y razonamiento: la model card incluye evaluaciones de razonamiento tipo MMLU-Pro y una métrica LCB182 (LiveCodeBench) con contexto de 16K, lo que indica razonamiento y resolución de problemas de programación en contexto largo.
- Programación: el tag "coding" y la métrica LCB182@16K (58,79% para este checkpoint) respaldan generación y evaluación de código.
- Contexto largo: validado experimentalmente hasta 128K tokens en la mayor de las ventanas probadas.
- Capacidades multimodales: el pipeline es image-text-to-text y el repo incluye un codificador de visión cuantizado a 6 bpw, pero la model card advierte explícitamente de que "text-only evaluations reported — multimodal has not yet been tested". No debe asumirse calidad fiable en visión.
- Decodificación especulativa: compatible con DFlash-2 según la model card (con coincidencia exacta greedy 80/80 en la configuración probada).
- Agentes y herramientas: los tags incluyen "agentic", "speculative-decoding", "reasoning" y "long-context", pero la model card no documenta soporte de tool calling ni function calling.
- Conversación multi-turno: el tag "conversational" está presente; no hay detalles adicionales.
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Codificación asistida con contexto de repositorio completo: con una ventana validada de hasta 128K tokens, el modelo puede recibir ficheros completos y documentación de un proyecto en el prompt para tareas de refactor, generación de tests o explicación de código, algo que en la práctica exige más de 32K tokens de contexto.
- Agentes de programación en local sobre una RTX 4090: el checkpoint cabe en 24 GB con pico de 20,09 GiB en 128K, por lo que un desarrollador con una sola GPU de consumo puede ejecutar un modelo de ~30B para bucles de edición y evaluación de código sin depender de APIs externas.
- Razonamiento de contexto largo (análisis de documentos extensos): la model card valida evaluación a 8K, 16K y hasta 128K; un uso realista es el análisis de informes, expedientes o documentación técnica que ocupan decenas de miles de tokens en una única ventana.
- Evaluación e investigación de cuantización: este checkpoint es un punto de comparación específico frente a BF16 y al hermano 4.00-eb6 en términos de KL, acuerdo Top-1, MMLU-Pro y LCB182, útil para estudiar hasta dónde se puede comprimir un modelo multimodal con soporte de contexto largo.
- Despliegue con decodificación especulativa en producción: la compatibilidad verificada con DFlash-2 (80/80 coincidencias greedy) permite acelerar la generación manteniendo el mismo resultado greedy, relevante para servicios con latencia sensible.
- Alternativa local a APIs en entornos con requisitos de privacidad de datos: al ejecutarse en una única RTX 4090 con licencia Apache-2.0, se puede desplegar en estaciones de trabajo internas sin enviar código o documentos a servicios externos.

## Benchmarks y rendimiento

Los resultados siguientes son de evaluaciones solo de texto. BF16 y "4.00 dq" (BF16 de-cuantizado) se ejecutaron en vLLM 0.35.0 (TP2); los checkpoints EXL3, en ExLlamaV3. La model card aclara que no se reivindica superar a BF16.

| Benchmark | Protocolo / notas | BF16 (vLLM) | aktor 4.00 | 4.50-eb6 (este) | 4.00-eb6 (hermano) | 4.00 dq (vLLM) |
|---|---|---:|---:|---:|---:|---:|
| MMLU-Pro @ 8K (subconjunto de 1.400) | Bootstrap de 13 clústeres, B=4.000 | 81,50% (1.141) | 79,79% (1.117) | 81,29% (1.138; Δ=−0,21; p=0,7265) | 81,43% (1.140; Δ=−0,07; p=0,9575) | 80,64% (1.129; Δ=−0,86; p=0,2420) |
| MMLU-Pro @ 16K (subconjunto de 1.400) | n=1.400 emparejado | 81,43% (1.140) | 80,07% (1.121) | 81,50% (1.141; Δ no disponible en el extracto) | no disponible | no disponible |
| LCB182 @ 16K | LCB182 = LiveCodeBench | no disponible | no disponible | 58,79% | no disponible | no disponible |

Otros datos de calidad y rendimiento reportados en la model card:

- Fidelidad frente a referencias: 14,9% menos de KL P99 que aktor 4.00, mayor acuerdo Top-1 (97,75%) y menor desplazamiento de entropía cruzada (+0,00264).
- Tiempo en 128K con 16 prompts y DFlash-2 activado: 40,990 s (factor 1,921×) frente a 38,472 s (1,856×) del hermano 4.00-eb6; el 4.00-eb6 es más rápido en las cinco ventanas reservadas, según la model card.
- Consistencia con decodificación especulativa: 80/80 coincidencias exactas greedy (DFlash-2 ON vs OFF) en 16 prompts × 5 contextos (8K–128K) con max_new=256 en RTX 4090 de 24 GB sin contención. Con max_new=512/1024 en ejecuciones separadas en 4 GPU la coincidencia fue de 10–14 de 32.
- Presupuesto GPU sin KV cache: 14,179 GiB en este checkpoint (frente a 12,882 GiB en 4.00-eb6).

## Requisitos de hardware

- VRAM de inferencia: 16,44 GiB de pesos en safetensors (incluida visión); asignación GPU sin KV cache de 14,179 GiB. Pico medido en una RTX 4090 de 24 GB con contexto de 128K y DFlash-2 activo: 20,09 GiB.
- Estimación publicada: Q4 con contexto de 8K, aproximadamente 16.913 MiB en un tier de 24 GB.
- GPU recomendadas: RTX 4090 de 24 GB es el objetivo declarado ("24 GB higher-fidelity checkpoint on one RTX 4090") y la plataforma donde están hechas las mediciones. La model card también menciona ejecuciones separadas en 4 GPU para pruebas con max_new=512/1024, pero no identifica los modelos de GPU; no hay datos para A100/H100.
- Cabe en GPU de consumo: sí, en 24 GB (RTX 4090, 3090 de 24 GB). No en 16 GB de forma recomendada: la model card cita como condición del hermano 4.00-eb6 una prueba headless con límite de subproceso de 16.000 MiB en la 4090, sin GPU física de 16 GB probada, y este checkpoint recomienda el tier de 24 GB y estima 16.913 MiB en Q4@8K.
- Opciones de despliegue: EXL3 requiere ExLlamaV3 (versión 1.7.0 según la model card); para comparar con BF16 se usó vLLM 0.35.0 con TP2. No se mencionan GGUF, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: 40,990 s para 16 prompts en contexto de 128K con max_new=256 y DFlash-2 activado (factor 1,921× frente al tiempo de referencia), en RTX 4090 de 24 GB sin contención. No se publican tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Cuantización / formato | Pesos de lenguaje | Total safetensors (con visión) | Shards | Pico 128K en RTX 4090 (DFlash-2 ON) | Tiempo 128K (16 prompts) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---:|---|---|
| QuantFirefly 4.50-eb6 (este) | EXL3 4,50 bpw (6 bpw embed/lm_head/visión) | 15,08 GiB (3,44× vs BF16) | 16,44 GiB (17,65 GB) | 3 | 20,09 GiB | 40,990 s (1,921×) | Apache-2.0 | Hugging Face, 4 descargas y 0 likes en el momento de la consulta |
| QuantFirefly 4.00-eb6 (hermano) | EXL3 4,00 bpw (6 bpw embed/lm_head/visión) | 13,62 GiB (3,81× vs BF16) | 14,97 GiB (16,08 GB) | 2 | 18,79 GiB | 38,472 s (1,856×) | Apache-2.0 | Hugging Face |
| aktor 4.00 (referencia) | 4,00 bpw del mismo modelo base, embed_tokens a 16 bits | 15,18 GiB | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (el del modelo base) | No disponible en la información, salvo la mención en la model card |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | BF16 | 51,884 GiB | 55,463 GiB con visión | no disponible | no ejecutable en 24 GB | No aplica | Apache-2.0 | Hugging Face |

Alternativas de otros autores (Llama, Qwen, Gemma, etc.): no disponibles en la información proporcionada. La comparativa se limita a los checkpoints del mismo modelo base.

## Limitaciones y advertencias

- Multimodalidad sin validar: todas las evaluaciones son de solo texto; el codificador de visión está incluido a 6 bpw pero no se ha probado. El pipeline declarado es image-text-to-text, de modo que el uso con imágenes entraña riesgo de calidad desconocida.
- Sin superación de BF16: la model card declara explícitamente que no se reivindica superar a BF16; los resultados de MMLU-Pro están en el mismo rango con diferencias dentro de la incertidumbre estadística.
- Sesgos y alucinación: no hay información específica en la model card ni en los metadatos suministrados. Al tratarse de un modelo de lenguaje generativo, cabe esperar alucinación; no hay datos cuantitativos.
- Idiomas: el campo de idiomas está marcado como no disponible; no se puede asumir cobertura multilingüe.
- Dependencia de software: los pesos EXL3 requieren ExLlamaV3 (1.7.0 según la model card). No se documentan exportaciones a GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato de cuantización.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; sin embargo, la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) es la que se hereda y conviene verificarla directamente antes de producción.
- Memoria en 24 GB: el pico reportado de 20,09 GiB en 128K deja margen reducido en una RTX 4090 de 24 GB; cargas añadidas (KV cache mayor, batch, otros procesos gráficos) pueden provocar OOM.
- Decodificación especulativa: la coincidencia 80/80 se midió con max_new=256; con salidas más largas (max_new=512/1024 en ejecuciones en 4 GPU) la coincidencia bajó a 10–14 de 32.
- Adopción muy baja: el repo tiene 4 descargas y 0 likes en el momento de la consulta, lo que no permite inferir fiabilidad de producción a partir de uso comunitario.
- Recuento de parámetros inconsistente: el nombre (30B), la descripción del backbone (~27,85 mil millones) y los metadatos del Hub (8.823.852.032) no coinciden; el dato de 30B no está confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint hermano 4.00-eb6: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Página del autor: https://huggingface.co/IntrinsicBitsResearch
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
