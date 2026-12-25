# IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6

## Resumen
QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6 es una cuantización EXL3 de 4,00 bits por peso (bpw) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Intrinsic Bits Research (IBR). El checkpoint empaqueta el tronco lingüístico a 4,00 bpw, mantiene embed_tokens y lm_head a 6 bpw y conserva el codificador de visión integrado a 6 bpw, todo en formato ExLlamaV3 (exl3) listo para inferencia en una única RTX 4090 de 24 GB.

El objetivo es reducir la huella en disco y VRAM sin degradar de forma medible la calidad respecto al modelo BF16: el tronco lingüístico ocupa 13,62 GiB y el total de safetensors 14,97 GiB (frente a 55,463 GiB del BF16 completo), una compresión de 3,81× sobre los pesos de lenguaje. El modelo destaca por su contexto largo (evaluado hasta 128K), soporte de decodificación especulativa con DFlash-2 y capacidad image-text-to-text, aunque las evaluaciones publicadas son únicamente de texto.

Es relevante ahora porque demuestra que un modelo de ~30B nominales (25,16B de proyecciones densas más 1,34B de parámetros de embedding) puede ejecutarse a 128K tokens en una GPU de consumo con un pico de 18,79 GiB, lo que facilitaría despliegues locales de agentes y razonamiento de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con tronco denso de 52 capas; no MoE |
| Parametros totales | ~25,16B de proyecciones densas del backbone + 1,34B de embedding + 1,34B de lm_head (tamaño del checkpoint cuantizado: 8.038.337.536 parámetros reportados en metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128K (evaluado en ventanas de 8K a 128K; MMLU-Pro a 8K y 16K) |
| Tipos de cuantizacion | EXL3: 4,00 bpw en el tronco lingüístico, 6 bpw en embed_tokens, 6 bpw en lm_head, 6 bpw en el codificador de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato EXL3 de ExLlamaV3, 2 shards, 14,97 GiB / 16,08 GB) |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal denso con 52 capas, vocabulario de 202.048 tokens y tablas de entrada/salida sin atar (untied) de 6.656 dimensiones (B = 25.163.726.848 parámetros de proyección y E = 1.344.831.488 parámetros por tabla de embedding). Incluye un codificador de visión que se conserva a 6 bpw en este checkpoint; el pipeline declarado es image-text-to-text.

La cuantización se generó con ExLlamaV3 1.7.0 y la configuración 4.00-eb6: tronco a 4,00 bpw, embed_tokens y lm_head a 6 bpw, códec de cuantización mul1 y out_scales automáticos, calibrada con 256 secuencias de 2.048 tokens (524.288 tokens). Reducir embed_tokens de 16 a 6 bits libera 1,566 GiB, lo que permite bien mantener el tronco a 4,00 bpw (este repositorio) o subirlo a 4,50 bpw en el repositorio hermano 4.50-eb6. No se detallan datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF/DPO) en la información disponible.

## Capacidades
- Razonamiento y comprensión de texto (evaluado con MMLU-Pro en subconjuntos de 1.400 y 10.200 preguntas).
- Generación de código: el autor reporta LCB182@16K (58,79% en el hermano 4.50-eb6; no confirmado para este checkpoint).
- Capacidad multimodal image-text-to-text por el codificador de visión integrado, aunque el autor indica explícitamente que no se ha probado el camino multimodal.
- Contexto largo: ventanas evaluadas de 8K a 128K con 16 prompts.
- Decodificación especulativa mediante DFlash-2 (opción ON/OFF).
- Etiquetas de razonamiento (etiquetas think) mencionadas en las capacidades del modelo base a través de la nomenclatura de tareas (reasoning).
- Soporte de agentes y tool calling/coding declarado en las etiquetas del modelo, sin detalle técnico en la model card.
- Multilingüe: no disponible (no se listan idiomas soportados).

## Casos de uso
- Despliegue local en RTX 4090 24GB: el checkpoint cabe en una GPU de consumo con un pico de 18,79 GiB a 128K con DFlash-2 activado; útil para prototipos de agentes en solitario sin infraestructura en la nube.
- Razonamiento de contexto largo: con 128K tokens evaluados, puede procesar bases de código completas, documentación técnica o expedientes extensos en una única llamada.
- Asistencia de programación y revisión de código: usa el conocimiento en MMLU-Pro y coding del modelo base; uso en IDE local o pipelines de revisión de PR.
- Chat conversacional con contexto extendido: despliegue mediante ExLlamaV3 (exl3) para conversaciones multi-turno de hasta 128K tokens.
- Evaluación comparativa de cuantizaciones: como referencia para elegir entre este 4.00-eb6 y el hermano 4.50-eb6 según prioridad (tamaño/velocidad frente a fidelidad).
- Procesamiento de documentos con texto e imágenes (OCR/comprensión visual): pendiente de validación, ya que el autor no ha probado el camino multimodal.
- Investigación en decodificación especulativa: base para experimentos con DFlash-2 y el 80/80 de coincidencia greedy reportado en el hermano 4.50-eb6.

## Benchmarks y rendimiento
Evaluaciones únicamente de texto. BF16 y 4.00 dq (BF16 de-cuantizado) se ejecutaron en vLLM 0.35.0 (TP2); los checkpoints EXL3 en ExLlamaV3. El autor no reclama superar a BF16.

| Benchmark | BF16 (vLLM) | aktor 4.00 | 4.00-eb6 (este) | 4.50-eb6 (hermano) | 4.00 dq (vLLM) |
|---|---:|---:|---:|---:|---:|
| MMLU-Pro @ 8K (subconjunto 1.400) | 81,50% | 79,79% | 81,43% (Δ=−0,07, p=0,9575) | 81,29% (Δ=−0,21, p=0,7265) | 80,64% (Δ=−0,86, p=0,2420) |
| MMLU-Pro @ 16K (subconjunto 1.400) | 81,43% | 80,07% | 81,29% (Δ=−0,14) | 81,50% (Δ=+0,07) | 81,43% (Δ=0,00) |
| MMLU-Pro held-out (n=10.200, cap. efectivo ~1,6K) | — | — | 80,47% | — | — |

Otros datos reportados: LCB182@16K de 58,79% para el hermano 4.50-eb6; coincidencia greedy exacta 80/80 para DFlash-2 ON frente a OFF en el barrido RTX 4090 24GB con max_new=256 (también del hermano 4.50-eb6). En tiempo de 128K con 16 prompts y DFlash-2 ON: 38,472 s (1,856×) para este checkpoint frente a 40,990 s (1,921×) para 4.50-eb6.

## Requisitos de hardware
- VRAM en inferencia (sin KV cache): 12,882 GiB en GPU para este checkpoint (14,179 GiB para 4.50-eb6); pico con KV a 128K y DFlash-2 ON: 18,79 GiB (24,09 GiB el hermano 4.50-eb6).
- GPU recomendadas: RTX 4090 24GB (perfil de referencia del autor), además de otras GPU de consumo con ≥24 GB (no validadas explícitamente). La model card menciona pruebas condicionales headless con tope de subproceso de 16.000 MiB en RTX 4090 (solo texto, DFlash-2 OFF); no hay pruebas en GPU física de 16 GB.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 24GB para ventanas de 128K con DFlash-2; en 16 GB solo mediante pruebas no oficiales y sin visión ni decodificación especulativa.
- Opciones de despliegue: ExLlamaV3 (exl3, formato nativo), en un entorno con hasta 2 shards safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: tiempo de 128K con 16 prompts y DFlash-2 ON de 38,472 s (1,856×) frente a 40,990 s (1,921×) del hermano 4.50-eb6; no se detalla latencia por token ni throughput en tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | MMLU-Pro @ 8K | Peso en disco | Licencia |
|---|---|---:|---:|---:|---:|---|
| **Este: 4.00-eb6** | ~25,16B densos + 1,34B embed | EXL3 4,00 bpw tronco, 6 bpw embed | 128K | 81,43% | 14,97 GiB (2 shards) | Apache 2.0 |
| 4.50-eb6 (hermano) | Igual | EXL3 4,50 bpw tronco, 6 bpw embed | 128K | 81,29% | 16,44 GiB (3 shards) | Apache 2.0 |
| aktor 4.00 (referencia) | Igual | EXL3 4,00 bpw tronco, embed 16 bits | 128K | 79,79% | 15,18 GiB | No disponible |
| BF16 base (Muse-Glimmer-1.5-30B) | ~52B de peso total | BF16 | 128K | 81,50% | 55,463 GiB | Apache 2.0 |

## Limitaciones y advertencias
- Todas las evaluaciones son solo de texto; el camino multimodal no está validado y el codificador de visión está cuantizado a 6 bpw sin pruebas publicadas.
- No se han publicado sesgos conocidos; el autor no reclama superar a BF16 y las diferencias de rendimiento con este son pequeñas y estadísticamente no significativas en los protocolos reportados (p>0,7 en @8K).
- El benchmark de mayor tamaño (held-out MMLU-Pro, n=10.200) se ejecutó con un tope efectivo de ~1,6K tokens, lo que limita su comparabilidad con las métricas a 8K y 16K.
- Las cifras LCB182@16K y 80/80 de DFlash-2 pertenecen al repositorio hermano 4.50-eb6, no a este checkpoint.
- Dependencia de ExLlamaV3 (exl3) para el despliegue; no se mencionan backends alternativos (vLLM, llama.cpp, Ollama, TGI) que soporten este formato.
- Dependencia del calibrado de 524.288 tokens; la precisión en dominios fuera de la distribución de calibración no está medida.
- Licencia Apache 2.0 en este checkpoint y en el modelo base, por lo que el uso comercial está permitido; revisar igualmente los términos del modelo base meta-models/Muse-Glimmer-1.5-30B.
- El número de descargas y likes al crear esta ficha (5 y 0) indica adopción muy baja; los datos de producción son escasos.
- La model card afirma pruebas condicionales en 16 GB mediante límite de subproceso, pero no hay validación en una GPU física de 16 GB.

## Enlaces
- Hugging Face (este checkpoint): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hermano 4.50-eb6: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6
- Repositorio del autor en Hugging Face: https://huggingface.co/IntrinsicBitsResearch
- ExLlamaV3 (formato exl3): no disponible (no hay URL en la información proporcionada)
