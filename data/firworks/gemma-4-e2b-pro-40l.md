# Firworks/gemma-4-E2B-pro-40L

## Resumen

`Firworks/gemma-4-E2B-pro-40L` es un ajuste fino del modelo multimodal `google/gemma-4-E2B-it` de Google, desarrollado por el usuario Firworks. Se trata de un "Pro Tune" que expande el modelo base de 35 a 40 capas mediante la clonación de un superbloque de atención y su reinserción en la cola de compartición de KV del modelo, añadiendo 324,8 millones de parámetros activos de razonamiento sin incrementar en absoluto el coste de caché KV. El checkpoint resultante tiene 5.766.644.256 parámetros totales y mantiene intactas las torres de visión y audio del modelo original.

La relevancia de este modelo radica en su estrategia de entrenamiento: utiliza inicialización a cero específica para Gemma 4 (Post-RMSNorm Zero-Initialization) y regularización de bucle multi-profundidad simultánea (Simultaneous Multi-Depth Loop Regularization), técnicas que permiten un arranque estable del entrenamiento y una mejora medible en razonamiento STEM y GPQA sin datos de entrenamiento específicos de GSM8K. El modelo está pensado para investigación y evaluación comparativa de técnicas de expansión de bloques en arquitecturas con compartición de KV.

El modelo se distribuye bajo licencia Gemma, soporta únicamente inglés y está orientado a tareas de imagen-texto-a-texto y conversación. Su tamaño de repositorio es de 11,6 GB y emplea el formato de pesos safetensors, cargable de forma nativa en `transformers` sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con separación encoder-decoder estilo YOCO y compartición de KV; 40 capas tras expansión (35 base + 5 clonadas) |
| Parametros totales | 5.766.644.256 |
| Parametros activos | No es MoE; +324,8M de parámetros activos añadidos por la expansión de bloques |
| Longitud de contexto | No disponible (evaluado a 2.048 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 E2B, que presenta una separación encoder-decoder estilo YOCO: las capas 0-14 (564M parámetros, `mlp_inter=6144`) escriben la caché KV (L13 deslizante y L14 completa), mientras que las capas 15-34 (1.299M parámetros, MLPs de doble ancho con `mlp_inter=12288`) no contienen pesos `k_proj`/`v_proj` y consultan exclusivamente las KVs compartidas de L13/L14. La expansión clona el superbloque de atención 4:1 de L25..29 (4 deslizantes + 1 completa) y lo inserta tras L29, desplazando la cola original L30..34 a L35..39. Esto añade 324,8M de parámetros de rango completo sin ningún byte adicional de caché KV: la caché medida a 2.048 de contexto es de 17,99 MB (15 capas KV activas), idéntica a la del E2B de 35 capas y 2,89 veces menor que la del `google/gemma-4-E4B-it` (51,96 MB, 24 capas KV).

El entrenamiento emplea dos innovaciones técnicas destacables. Primero, una inicialización a cero específica para Gemma 4: en lugar de inicializar a cero `o_proj` y `down_proj` como en LLaMA-Pro (lo que provoca una explosión en el paso 1 con `gnorm=6664` debido a que Gemma 4 aplica `post_attention_layernorm`/`post_feedforward_layernorm` después de esas proyecciones), se mantienen intactas las proyecciones clonadas y se inicializan a cero las escalas Post-RMSNorm (`post_attention_layernorm.weight`, `post_feedforward_layernorm.weight`, `post_per_layer_input_norm.weight = 0`, `layer_scalar = 1.0`) con una tasa de aprendizaje 10 veces mayor (2e-3 frente a 2e-4), logrando identidad exacta en el paso 0 y un despertar monotónico capa por capa (L34 > L33 > L32 > L31 > L30). Segundo, una regularización de bucle multi-profundidad simultánea que entrena las 5 capas insertadas no solo a profundidad T=1, sino con un control recurrente ligero. Las 35 capas originales, las torres de visión y audio y los embeddings permanecieron completamente congelados durante el entrenamiento. El checkpoint es 100% estándar y carga nativamente en `transformers` sin parches (`Gemma4ForConditionalGeneration`), con una diferencia máxima de logits verificada de 0.000000 frente al runtime de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento nativo (etiquetas think) y modo directo sin pensamiento.
- Razonamiento matemático y STEM: resolución de problemas de nivel graduado (GPQA) y aritmética (GSM8K).
- Capacidades multimodales de visión: pipeline image-text-to-text con torre de visión intacta.
- Capacidades de audio: torre de audio intacta según la model card.
- Soporte de tool calling / function calling (verificado en el Golden Set: `tool_use (2/2)`).
- Soporte de agentes y razonamiento multi-paso con plantilla de chat (`chat_template (2/2)`).
- Generación estructurada JSON (`structured_json` verificado).
- Capacidades multilingües limitadas al inglés.
- Identificación de entidades y localizaciones (`entity_identification`, `location_identification` verificados).
- Traducción y conocimiento exacto (`translation`, `exact_knowledge` verificados).

## Casos de uso

- Evaluación comparativa de técnicas de expansión de bloques: el modelo sirve como referencia reproducible para investigar el impacto de añadir capas en la cola de compartición de KV sin coste de caché, gracias a su checkpoint estándar y a los benchmarks publicados con splits disjuntos.
- Razonamiento STEM en producción con restricciones de memoria: su caché KV de 17,99 MB a 2.048 tokens permite desplegar razonamiento de nivel GPQA en GPUs de consumo con VRAM limitada, donde el E4B oficial requeriría 51,96 MB de caché.
- Asistentes conversacionales multimodales: al mantener intactas las torres de visión y audio, puede gestionar conversaciones multi-turno que combinen imagen, audio y texto en inglés.
- Pipelines de function calling y agentes: el soporte verificado de `tool_use` y `structured_json` lo hace adecuado para orquestación de herramientas en flujos automatizados.
- Investigación en regularización de bucles: las técnicas de Multi-Depth Loop Regularization y Post-RMSNorm Zero-Initialization documentadas permiten reproducir y extender el método en otros modelos con arquitecturas similares.
- Fine-tuning sobre un backbone eficiente: al ser un checkpoint estándar de `transformers` con solo 5,77B de parámetros y 9,91 GB en bf16 para texto, es un punto de partida manejable para ajustes posteriores en una RTX 4090.
- Evaluación de olvido catastrófico: los datos de ARC-Challenge (78,80% → 79,00%) permiten estudiar la retención de capacidades tras la expansión de capas.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (`temperature=0.0`), `gBench` oficial de Google (v0.6.0) y splits disjuntos, con el modo de pensamiento desactivado.

| Modelo | KV cache @ 2K | VRAM texto (bf16) | MMLU-Pro STEM (504) | ARC-C (500) | RQA-Gen held-out (64) | GSM8K gBench (80) | GPQA Direct (198) | GPQA CoT (96) | Golden Set |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `google/gemma-4-E2B-it` (35L base) | 17,99 MB (15L) | 9,26 GB | 22,22% | 78,80% | 18,75% | 68,75% | 28,28% | 20,83% | 11/11 |
| Control LoRA SFT (200 st) | 17,99 MB (15L) | 9,26 GB | 23,02% | 77,20% | 34,38% | 68,75% | 29,29% | 27,08% | 11/11 |
| `pro-40L` estándar (1.250 st) | 17,99 MB (15L) | 9,91 GB | 20,83% | 78,80% | 37,50% | 71,25% | 31,31% | 23,96% | 9/11 |
| **`Firworks/gemma-4-E2B-pro-40L`** | 17,99 MB (15L) | 9,91 GB | 21,83% | 79,00% | 35,94% | 73,75% | **33,33%** | 29,17% | 10/11 |
| `Firworks/gemma-4-E2B-pro-45L` | 17,99 MB (15L) | 10,56 GB | 22,02% | 79,00% | 34,38% | 75,00% / Think: 80,0% | 30,30% | 30,21% | 11/11 |
| `google/gemma-4-E4B-it` (42L) | 51,96 MB (24L) | 13,90 GB | 42,46% | 90,40% | 23,44% | 75,00% | 31,82% | 31,25% | — |
| `Nanbeige/Nanbeige4.3-3B` (22L×2) | 352,00 MB (44L) | 7,77 GB | 40,48% | 84,60% | 34,38% | 85,00% | 29,80% | 52,08% | 9/9 |

El modelo destaca en GPQA Direct con 33,33% (+5,05 pp sobre el E2B base y por encima del E4B oficial con 31,82%), en GPQA CoT con 29,17% (+8,34 pp sobre el base) y en RQA-Gen con 35,94% (+17,19 pp). En GSM8K alcanza 73,75% sin datos de entrenamiento de GSM8K, cerrando el 80% de la brecha E2B→E4B. En el Golden Set obtiene 10/11, fallando solo `math_canonical`.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: 9,91 GB para texto (medido en RTX 4090).
- Caché KV: 17,99 MB a 2.048 tokens de contexto (15 capas KV activas).
- GPU recomendadas: RTX 4090 (usada en la evaluación oficial), A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16; en GPUs con menos VRAM requeriría cuantización (no se especifican tipos de cuantización disponibles).
- Opciones de despliegue: `transformers` sin parches (`Gemma4ForConditionalGeneration`); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | KV cache @ 2K | GPQA Direct | GSM8K | Licencia | Multimodal |
|---|---|---:|---:|---:|---:|---|---|
| `Firworks/gemma-4-E2B-pro-40L` | 5,77B | 40 | 17,99 MB | 33,33% | 73,75% | Gemma | Sí (visión + audio) |
| `google/gemma-4-E2B-it` | ~5,44B (base) | 35 | 17,99 MB | 28,28% | 68,75% | Gemma | Sí |
| `google/gemma-4-E4B-it` | ~8,3B (estimado) | 42 | 51,96 MB | 31,82% | 75,00% | Gemma | Sí |
| `Nanbeige/Nanbeige4.3-3B` | ~3B (6,3B efectivos) | 22×2 | 352,00 MB | 29,80% | 85,00% | No disponible | No (solo texto) |

Frente al E2B base, el pro-40L mejora GPQA Direct en 5,05 pp y GSM8K en 5 pp con solo 0,65 GB más de VRAM. Frente al E4B oficial, iguala o supera GPQA Direct y se queda a 1,25 pp en GSM8K con una caché KV 2,89 veces menor. Frente a Nanbeige4.3-3B, este último gana en GSM8K y GPQA CoT pero requiere una caché KV 19,6 veces mayor y no es multimodal.

## Limitaciones y advertencias

- Solo soporta inglés; no se han validado capacidades en otros idiomas.
- El Golden Set no es perfecto: falla `math_canonical` (10/11), lo que indica posibles deficiencias en canonicalización de expresiones matemáticas.
- MMLU-Pro STEM es bajo (21,83%), muy por debajo del E4B oficial (42,46%), lo que sugiere conocimiento general limitado pese a las mejoras en razonamiento.
- Riesgo de alucinación inherente a modelos de 5,77B; no se han publicado evaluaciones específicas de factualidad.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de producción.
- El modelo está entrenado con las 35 capas base congeladas; no se ha realizado ajuste de las torres de visión o audio, por lo que su rendimiento multimodal es el del E2B original.
- La longitud máxima de contexto no está documentada; los benchmarks se realizaron a 2.048 tokens.
- No se especifican tipos de cuantización soportados ni resultados con cuantización, lo que limita el despliegue en GPUs con menos de 10 GB de VRAM.
- El autor recomienda el sucesor de 45 capas (`gemma-4-E2B-pro-45L`) con mejores resultados en GSM8K y Golden Set (11/11), lo que sugiere que este modelo de 40 capas es una iteración intermedia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/gemma-4-E2B-pro-40L
- Sucesor de 45 capas: https://huggingface.co/Firworks/gemma-4-E2B-pro-45L
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo de referencia E4B: https://huggingface.co/google/gemma-4-E4B-it
- Modelo comparativo Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
