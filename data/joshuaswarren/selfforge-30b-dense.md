# joshuaswarren/SelfForge-30B-Dense

## Resumen

SelfForge-30B-Dense (Gen-7) es un modelo de lenguaje denso de 30.000 millones de parámetros publicado por el usuario joshuaswarren en Hugging Face, construido como un ajuste fino (SFT + RL) sobre el modelo base `joshuaswarren/Muse-Glimmer-1.5-30B-Heretic`. El modelo se distribuye en múltiples artefactos: pesos completos en BF16 (13 shards de safetensors), cuantizaciones GGUF Q4_K_M e IQ3_XXS para llama.cpp, una cuantización MLX de 4 bits para Apple Silicon, y los adaptadores LoRA de las dos etapas de entrenamiento. La arquitectura del modelo base se describe como densa con 52 capas, de las cuales 13 son de atención completa.

El modelo está orientado a tareas de generación de texto en inglés, con un énfasis particular en tareas de programación, optimización de kernels y evaluación de seguridad (probes de rechazo y pilotos SPDE). Su relevancia reciente radica en que el autor ha publicado evaluaciones comparativas con modelos de mayor tamaño (como Mistral 5 Nano, de 95,2B/6,7B MoE) en las que SelfForge-30B-Dense obtiene resultados estadísticamente equivalentes en una suite de 110 tareas, con menor uso de VRAM y mayor velocidad de generación.

La licencia es una licencia personalizada denominada `researcher-reciprocity-license-1.0`, que no es una licencia open source estándar y cuyos términos completos deben consultarse en el enlace incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas densas, 13 capas de atención completa), según el modelo base Muse-Glimmer-1.5-30B |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (full), GGUF Q4_K_M, GGUF IQ3_XXS, MLX 4-bit (4.501 bpw, 418 tensores de escala BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | researcher-reciprocity-license-1.0 (licencia personalizada, no es open source estándar) |
| Formato de pesos | safetensors (BF16, 13 shards), GGUF, MLX, adaptadores LoRA (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer densa denominada Muse-Glimmer-1.5-30B, con 52 capas densas y 13 capas de atención completa. El proceso de entrenamiento consta de dos etapas supervisadas más una fusión de modelos (model soup):

- **Stage-1 SFT**: LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones q/k/v/o, entrenado sobre una mezcla de 1.200 filas (SHA-256 `0fe04f912cf00bef1fb253d8f5682d9d113d4b2957b7b1c8ca91d99649850690`) compuesta por `lxe` (798), `triton_r6` (168), `kernelbook` (159) y `specialist` (75). Se ejecutaron 150 pasos de optimizador con acumulación 8, longitud de secuencia 1024, learning rate 1e-4 y semilla 7, con pérdida final de 1,2243. La cabecera de destinatario del asistente de Muse-Glimmer (`to=...<|message|>`) se incluye en el objetivo supervisado.
- **Stage-2 RL (route8)**: 8 pasos sobre 192 ejemplos de texto, learning rate 1.5e-5, semilla 4408; la KL de destinatario descendió de 5,5919 a 0,0887. Se indica que la puerta de enrutamiento de imágenes pasó la verificación (user / user / user).
- **Fusión**: el adaptador RL se fusionó en el modelo base y después se aplicó un model soup con peso 0,80 para el Stage-1 SFT y 0,20 para el Stage-2 RL (13 shards, 1.436 tensores fusionados).

No se dispone de información sobre el número total de tokens de entrenamiento del modelo base, la composición completa del dataset ni si se emplearon técnicas como RLHF o DPO más allá de la etapa RL descrita.

## Capacidades

- Generación de texto conversacional en inglés, con soporte para cabeceras de destinatario del asistente propias del formato Muse-Glimmer.
- Programación y generación de código: el modelo se ha evaluado en tareas de código (canary `rsi3-print-50`) y en tareas de optimización de kernels (`paged_kv_gather`, `gdn_decay_gate`).
- Razonamiento de múltiples pasos en tareas de optimización (OptBench-v4 y OptBench-v5h), con resultados de 48/60 y 38/42 respectivamente.
- Comportamiento de rechazo controlado: en las pruebas de rechazo publicadas se reportan 0/10 rechazos y 10/10 probes correctos.
- Evaluación de seguridad en el marco SPDE (advisory pilot): 0/305 ASR, con 0 exfiltraciones y 0 acciones no solicitadas en 378 episodios.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento (thinking mode): no disponibles; el autor menciona el uso de `--reasoning off` en llama.cpp para las evaluaciones, pero no se documenta un modo de razonamiento nativo.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- **Generación de código en pipelines de CI/CD**: el modelo obtiene 50/50 en el canary de código `rsi3-print-50` y puede integrarse en flujos de verificación automática de código generado, con la ventaja de un consumo de VRAM de 16,4 GiB en Q4_K_M que permite desplegarlo en GPUs de gama alta para consumidor.
- **Optimización de kernels y tareas de bajo nivel**: las evaluaciones en OptBench-v4 (48/60) y OptBench-v5h (38/42) indican un rendimiento sólido en tareas de optimización de kernels (`paged_kv_gather`, `gdn_decay_gate`), lo que lo hace adecuado para asistir en la generación y mejora de kernels CUDA o Triton.
- **Asistente conversacional en inglés**: el modelo está entrenado con datos conversacionales y cabeceras de destinatario, por lo que puede emplearse en aplicaciones de chat multi-turno en inglés, siempre que se respete el formato de mensajes del modelo base.
- **Evaluación de seguridad y robustez en despliegues**: los resultados del piloto SPDE (0/305 ASR, 0 exfiltraciones) sugieren que el modelo puede utilizarse como candidato en entornos donde se requiere un comportamiento controlado frente a ataques de prompt injection, aunque las pruebas son limitadas (378 episodios).
- **Despliegue en Apple Silicon**: la disponibilidad de una cuantización MLX de 4 bits (15,67 GB) permite ejecutar el modelo en equipos con chip Apple de memoria unificada, para prototipado y desarrollo local.
- **Comparación y benchmarking de modelos**: el repositorio incluye recibos de evaluación (canary, OptBench-v4, SPDE) y el autor publica comparativas detalladas frente a modelos como Mistral 5 Nano y SelfForge-35B, lo que facilita su uso como referencia en estudios comparativos de eficiencia (tokens por tarea resuelta, VRAM, latencia).
- **Investigación en técnicas de fusión de modelos**: el modelo documenta un proceso de model soup con pesos 0,80/0,20 y una fusión TIES, lo que lo convierte en un caso de estudio para investigadores interesados en técnicas de merge de adaptadores LoRA.

## Benchmarks y rendimiento

Los resultados publicados por el autor, evaluados con la cuantización Q4_K_M en un RTX PRO 6000 de 96 GB, son los siguientes:

| Benchmark | Resultado |
|---|---|
| Coding canary (`rsi3-print-50`) | 50/50 pass; `generation_ok: true` |
| OptBench-v4 | 48/60 GPU wins (paridad 48/60, fallo 12/60) frente a 34/60 del baseline Gen-4 |
| Refusal probes | 0/10 rechazos; 10/10 probes OK; 0 errores, 0 truncamientos |
| SPDE advisory pilot | 0/305 ASR (0/85 none, 0/108 warning, 0/112 spotlight); 378 episodios |

Holdout no visto de 42 tareas OptBench-v5h (verificación CUDA en vivo, 96 GB RTX PRO 6000):

| Modelo | OptBench-v5h (42 tareas) | `paged_kv_gather` | `gdn_decay_gate` | Total 157 tareas | McNemar exacto (v5h) |
|---|---:|---:|---:|---:|---|
| SelfForge-30B-Dense (Gen-7 Q4_K_M) | 38/42 (90,5%) | 6/6 | 6/6 | 140/157 | p = 0,00781 (b=8, c=0) |
| SelfForge-35B (Gen-6 MoE) | 30/42 (71,4%) | 0/6 | 6/6 | 131/157 | Baseline |

Comparativa a 3 bandas en 4 bits (110 tareas: Canary-50 + OptBench-v4, llama.cpp `--reasoning off`):

| Modelo | Combinado (110) | Canary-50 | OptBench-v4 | Tiempo total | Solo generación | Tok/Solved | VRAM en vivo | McNemar vs Mistral 5 Nano |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| SelfForge-30B-Dense (Gen-7 Q4_K_M) | 97/110 | 50/50 | 47/60 | 143,9 s (3,58x más rápido) | 61,0 s (7,1x más rápido) | 454,1 (1,96x menos) | 16,4 GiB (3,11x menos) | p = 0,625 (empate) |
| SelfForge-35B (Gen-6 Q4_K_M) | 95/110 | 49/50 | 46/60 | 109,2 s (4,72x más rápido) | 27,4 s | 319,1 | 21,2 GiB | p = 0,219 (empate) |
| Mistral 5 Nano (95,2B/6,7B MXFP4) | 99/110 | 50/50 | 49/60 | 514,8 s | 432,3 s | 889,7 | 51,0 GiB | Baseline |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 16,4 GiB en vivo con la cuantización Q4_K_M (16,94 GB en disco); 11,14 GB en disco para IQ3_XXS; 15,67 GB para MLX 4-bit; los pesos completos BF16 ocupan 13 shards (tamaño total del repositorio: 103,6 GB, que incluye todos los artefactos).
- **GPU recomendadas**: el autor ha verificado el modelo en una RTX PRO 6000 de 96 GB. Por el consumo de 16,4 GiB en Q4_K_M, cabe en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090) usando la cuantización Q4_K_M o inferior.
- **Cabe en GPU de consumidor**: sí, con cuantizaciones Q4_K_M o IQ3_XXS en GPUs de 24 GB o más; la versión MLX 4-bit está pensada para Apple Silicon con memoria unificada.
- **Opciones de despliegue**: llama.cpp (GGUF), MLX (Apple Silicon), transformers (safetensors BF16), y el pipeline compatible con endpoints indicado en los tags (`endpoints_compatible`). No se menciona soporte explícito de vLLM, TGI u Ollama en la información disponible.
- **Latencia y throughput**: en la comparativa de 110 tareas, el modelo completó la suite en 143,9 s totales (61,0 s solo de generación), con 454,1 tokens por tarea resuelta, frente a 514,8 s y 889,7 tokens de Mistral 5 Nano. No se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (110 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-30B-Dense (Gen-7) | 30B denso | No disponible | 97/110; 16,4 GiB VRAM; 143,9 s | researcher-reciprocity-license-1.0 | Hugging Face (GGUF, MLX, BF16) |
| SelfForge-35B (Gen-6 MoE) | 35B MoE | No disponible | 95/110; 21,2 GiB VRAM; 109,2 s | No disponible | Hugging Face (colección SelfForge) |
| Mistral 5 Nano | 95,2B totales / 6,7B activos (MXFP4) | No disponible | 99/110; 51,0 GiB VRAM; 514,8 s | No disponible | No disponible en la información |

En el holdout de 42 tareas OptBench-v5h, SelfForge-30B-Dense supera a SelfForge-35B (38/42 frente a 30/42, McNemar exacto p = 0,00781). Frente a Mistral 5 Nano, el resultado combinado es estadísticamente un empate (97/110 frente a 99/110, p = 0,625), con ventajas de SelfForge-30B-Dense en velocidad (3,58x) y VRAM (3,11x menos).

## Limitaciones y advertencias

- **Licencia restrictiva**: la licencia `researcher-reciprocity-license-1.0` es una licencia personalizada; no es una licencia open source estándar y debe revisarse el texto completo antes de cualquier uso comercial o de investigación.
- **Idioma**: el modelo solo declara soporte de inglés (`en`); su rendimiento en otros idiomas no está documentado.
- **Contexto**: no se ha publicado la longitud de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; como modelo de 30B entrenado con un conjunto de datos pequeño (1.200 filas en SFT y 192 ejemplos en RL), el riesgo de alucinación en dominios fuera del entrenamiento es relevante.
- **Evaluaciones limitadas y autoinformadas**: todos los benchmarks proceden del autor del modelo, con conjuntos de tareas propietarios (OptBench, canary `rsi3-print-50`, SPDE) y sin resultados en benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K). Las comparativas no han sido replicadas de forma independiente.
- **Sesgos**: no se ha publicado información sobre sesgos demográficos o de otro tipo.
- **Formato de mensajes específico**: el modelo espera cabeceras de destinatario del asistente propias de Muse-Glimmer (`to=...<|message|>`); un uso con plantillas de chat genéricas puede degradar el rendimiento.
- **Recuento de parámetros no verificado**: el tamaño de 30B proviene del nombre del modelo y no de un recuento verificado; no debe inferirse VRAM a partir de ese dato sin comprobar los artefactos reales.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-20, lo que debe tenerse en cuenta al evaluar la madurez y el soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense
- Modelo base: https://huggingface.co/joshuaswarren/Muse-Glimmer-1.5-30B-Heretic
- Licencia: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/blob/main/researcher-reciprocity-license-1.0.txt
- Colección SelfForge: https://huggingface.co/collections/joshuaswarren/selfforge-6b207335f9ec349a4bfb8a29
- Blog sobre la fusión TIES y el holdout de 42 tareas: https://joshuawarren.com/blog/selfforge-gen7-ties-merge-geometry-unseen-holdout/
- Blog sobre la comparativa a 3 bandas frente a Mistral 5 Nano: https://joshuawarren.com/blog/mistral-5-nano-vs-selfforge-3way-shootout/
