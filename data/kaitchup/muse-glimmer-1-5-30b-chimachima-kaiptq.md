# kaitchup/Muse-Glimmer-1.5-30B-chimachima-kaiPTQ

## Resumen

Muse-Glimmer-1.5-30B-chimachima-kaiPTQ es una cuantización de tipo GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kaitchup (autor del motor de inferencia kaiLLM). El checkpoint reduce el peso en VRAM a 11,5 GB mediante cuantización trellis por matriz (kaiPTQ, ITQ V=2, t=10) aplicada a las 156 matrices FFN de las 52 capas, manteniendo las proyecciones de atención en GGML de precisión mixta y el embedding de tokens en BF16 (2,69 GB) en RAM del sistema.

El modelo está pensado para servir conversaciones de texto con contexto muy largo (hasta 262.144 tokens según el comando de lanzamiento incluido en la model card) en GPUs de gama alta para consumidor, y no es compatible con llama.cpp: requiere kaiLLM, que admite decodificación especulativa DFlash-2 con el modelo asistente Muse-Glimmer-1.5-30B-assistant. La relevancia actual reside en que permite ejecutar un modelo de 30B (15,2 mil millones de parámetros en los pesos publicados) con una fidelidad medida frente al BF16 oficial (KL@10 de 0,1407 en el corpus hc2 y 88,9 % en GPQA Diamond) en un presupuesto de VRAM de 11,5 GB.

El repositorio tiene licencia Apache 2.0, está etiquetado como text-generation y conversational, y se publicó en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 capas y 156 matrices FFN (detalles de atención no disponibles) |
| Parametros totales | 15.218.593.436 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según el comando de lanzamiento de la model card) |
| Tipos de cuantizacion | IQ2_M (kaiPTQ trellis, ITQ V=2, t=10 en FFN; proyecciones de atención en GGML de precisión mixta; embedding BF16 en RAM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF de archivo único (14,2 GB en disco; 11,5 GB en VRAM + 2,69 GB de embedding en RAM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base meta-models/Muse-Glimmer-1.5-30B, no un modelo entrenado desde cero. La arquitectura del base es un transformer de 52 capas con 156 matrices FFN y un embedding de tokens de 2,69 GB en BF16; la model card no detalla el mecanismo de atención ni si existe mezcla de expertos. La cuantización aplica kaiPTQ con cuantización trellis por matriz (ITQ V=2, t=10) exclusivamente a las matrices FFN, mientras que las proyecciones de atención se conservan en GGML de precisión mixta y el embedding queda fijado en BF16 en RAM del sistema. El resultado es un GGUF de archivo único de 14,2 GB que ocupa 11,5 GB de VRAM en pesos.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card cita como referencias técnicas los papers de SLQ (métrica EAR), YAQA y QTIP, que corresponden a métodos de cuantización y evaluación, no al entrenamiento del modelo. Como innovación destacable del ecosistema de despliegue, kaiLLM soporta decodificación especulativa DFlash-2 con el modelo asistente Muse-Glimmer-1.5-30B-assistant (15 tokens especulativos configurados en el ejemplo).

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados (la model card no lista idiomas).
- Razonamiento de largo alcance: la evaluación incluye el corpus hc2-L de razonamiento largo y código, y el ajuste reasoning_effort="high" en GPQA Diamond.
- Generación de código, incluido código 3D (corpus voxel-dev con 96,16 % de EAR@10).
- Soporte de tool calling y function calling: el comando de kaiLLM activa --enable-auto-tool-choice con los parsers muse_glimmer para tool calls y razonamiento.
- Modo de razonamiento con parser dedicado (--reasoning-parser muse_glimmer); la model card no menciona etiquetas think explícitas.
- Contexto largo de hasta 262.144 tokens con KV cache de precisión automática (--kv-cache-dtype auto).
- Decodificación especulativa opcional con el modelo asistente Muse-Glimmer-1.5-30B-assistant.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo admite hasta 262.144 tokens de ventana, lo que permite mantener conversaciones multi-turno con documentos extensos o historiales largos sin truncar, con 11,5 GB de VRAM en pesos.
- Generación de código en producción: el soporte de tool calling con parser muse_glimmer y el rendimiento medido en el corpus de código voxel-dev (96,16 % EAR@10) lo hacen apto para integrarse en pipelines que invocan herramientas externas, compiladores o linters.
- Razonamiento matemático y científico de alta dificultad: en GPQA Diamond obtiene 88,9 % frente al 91,5 % del BF16 oficial, con reasoning_effort="high" y contexto de 262k, lo que lo sitúa como alternativa económica para tareas de razonamiento profundo.
- Agentes multi-paso: la combinación de tool calling, parser de razonamiento y contexto largo permite construir agentes que planifican, ejecutan herramientas y revisan resultados en una sola sesión.
- Despliegue en estación de trabajo con GPU de consumidor: al caber en 11,5 GB de VRAM más 2,69 GB de RAM, puede ejecutarse en GPUs de 16 GB o 24 GB (por ejemplo, RTX 4080/4090) mediante kaiLLM, sin necesidad de hardware de centro de datos.
- Evaluación comparativa de cuantizaciones: el checkpoint incluye métricas KL@10, EAR@10 y GPQA Diamond frente a otras cuantizaciones públicas (dondon, Unsloth, ggml-org, ISTA-DASLab), útil para decidir qué checkpoint desplegar según el presupuesto de VRAM.
- Servicio de inferencia con decodificación especulativa: con el asistente DFlash-2 y 15 tokens especulativos se puede reducir la latencia en cargas interactivas de texto.

## Benchmarks y rendimiento

La model card publica una evaluación held-out frente al BF16 oficial de Muse-Glimmer-1.5-30B. KL@10 (menor es mejor) y EAR@10 (mayor es mejor) miden la fidelidad respecto al BF16 en los corpus hc2 (texto general), hc2-L (razonamiento largo y código) y voxel-dev (código 3D). Los tamaños de VRAM excluyen el embedding de tokens fijado en CPU.

| Checkpoint | VRAM (GB) | hc2 KL@10 ↓ | hc2 EAR@10 ↑ | hc2-L EAR@10 ↑ | voxel-dev EAR@10 ↑ | GPQA Diamond ↑ |
|---|---:|---:|---:|---:|---:|---:|
| chimachima IQ2_M | 11,5 | 0,1407 | 91,41 % | 93,91 % | 96,16 % | 88,9 % |
| dondon Q3_K_S | 13,3 | 0,1235 | 92,14 % | 94,53 % | 96,88 % | 91,4 % |
| unsloth UD-IQ2_XXS | 10,1 | 0,2925 | 85,76 % | 90,26 % | 94,16 % | 88,4 % |
| ISTA-DASLab GSQ-RCO IQ3_S | 10,7 | 0,2692 | 86,93 % | 90,96 % | 94,43 % | — |
| unsloth UD-IQ2_M | 11,5 | 0,2432 | 87,89 % | 92,06 % | 95,41 % | 88,9 % |
| unsloth UD-Q3_K_XL | 13,3 | 0,1818 | 90,24 % | 93,30 % | 96,60 % | 90,9 % |
| ggml-org Q4_K_M | 17,8 | 0,1465 | 90,79 % | 94,17 % | 97,07 % | 88,9 % |
| unsloth UD-Q5_K_XL | 20,3 | 0,0467 | 95,87 % | 97,03 % | 98,75 % | 89,4 % |
| ggml-org Q8_0 | 28,2 | 0,0339 | 96,99 % | 97,86 % | 99,27 % | 90,9 % |
| Muse-Glimmer-1.5-30B (BF16 oficial) | — | — | — | — | — | 91,5 % |

Diferencias emparejadas de GPQA Diamond (198 preguntas, reasoning_effort="high", contexto de 262k) frente al BF16 oficial (± 1 error estándar): chimachima IQ2_M −2,7 ± 1,3 puntos; dondon Q3_K_S −0,1 ± 1,5; ggml-org Q8_0 −0,6 ± 1,3; unsloth UD-Q5_K_XL −2,1 ± 1,3; ggml-org Q4_K_M −2,7 ± 1,7; unsloth UD-Q3_K_XL −0,6 ± 1,6; unsloth UD-IQ2_M −2,7 ± 1,4; unsloth UD-IQ2_XXS −3,2 ± 1,6.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,5 GB para los pesos en GPU más 2,69 GB del embedding BF16 en RAM del sistema (total en disco 14,2 GB).
- GPU recomendadas: no se especifican modelos concretos en la model card; por presupuesto de VRAM encaja en GPUs de 16 GB o 24 GB (por ejemplo, RTX 4080, RTX 4090, A5000) y en GPUs de centro de datos (A100, H100) con margen amplio para el KV cache de 262k tokens.
- Cabe en GPU de consumidor: sí, en modelos con 16 GB de VRAM o más; los 11,5 GB de pesos dejan poco margen en GPUs de 12 GB.
- Opciones de despliegue: exclusivamente kaiLLM (https://github.com/the-kaitchup/kaiLLM); la model card indica explícitamente que no es compatible con llama.cpp. El lanzamiento usa argumentos compatibles con vLLM (--extra-vllm-args con --language-model-only, --dtype bfloat16 y --trust-remote-code).
- Latencia y throughput: no disponibles. La model card no publica cifras, pero el comando de ejemplo activa decodificación especulativa DFlash-2 con el asistente Muse-Glimmer-1.5-30B-assistant y 15 tokens especulativos, orientada a reducir la latencia.

## Comparativa con modelos similares

La comparativa natural es con otras cuantizaciones GGUF del mismo modelo base Muse-Glimmer-1.5-30B, ya que la model card no ofrece comparación con modelos de otros autores.

| Modelo | Parametros | Contexto | Rendimiento (GPQA Diamond / hc2 EAR@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chimachima IQ2_M (este) | 15,2 mil millones | 262.144 tokens | 88,9 % / 91,41 % | Apache 2.0 | Hugging Face (kaiLLM) |
| dondon Q3_K_S | 15,2 mil millones | 262.144 tokens | 91,4 % / 92,14 % | Apache 2.0 | Hugging Face (compatible con llama.cpp) |
| unsloth UD-IQ2_M | 15,2 mil millones | 262.144 tokens | 88,9 % / 87,89 % | Apache 2.0 | Hugging Face (Unsloth) |
| ggml-org Q4_K_M | 15,2 mil millones | 262.144 tokens | 88,9 % / 90,79 % | Apache 2.0 | Hugging Face (ggml-org) |
| ggml-org Q8_0 | 15,2 mil millones | 262.144 tokens | 90,9 % / 96,99 % | Apache 2.0 | Hugging Face (ggml-org) |

Frente a dondon Q3_K_S (13,3 GB de VRAM), chimachima ahorra 1,8 GB con una pérdida de fidelidad (KL@10 0,1407 frente a 0,1235) y de 2,5 puntos en GPQA Diamond, a cambio de requerir kaiLLM en lugar de llama.cpp. Frente a unsloth UD-IQ2_M, con el mismo presupuesto de 11,5 GB, chimachima obtiene mejor KL@10 (0,1407 frente a 0,2432) y mejor EAR@10 en los tres corpus. Frente a ggml-org Q4_K_M (17,8 GB) y Q8_0 (28,2 GB), chimachima ocupa entre 6 y 17 GB menos de VRAM con fidelidad inferior, especialmente en KL@10.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: el checkpoint solo funciona en kaiLLM, lo que limita las opciones de despliegue y el soporte de la comunidad.
- Fidelidad inferior al BF16 oficial: KL@10 de 0,1407 en hc2 y una caída de 2,7 ± 1,3 puntos en GPQA Diamond frente al modelo original; la cuantización a IQ2_M introduce degradación medible en tareas de razonamiento.
- El embedding de tokens en BF16 (2,69 GB) se mantiene en RAM del sistema, por lo que el requisito real de memoria incluye RAM además de VRAM.
- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni composición del dataset del modelo base.
- Riesgo de alucinación: no cuantificado en la model card; el modelo base no incluye datos sobre tasas de alucinación.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de atribución de la licencia.
- El checkpoint se publicó en diciembre de 2026 con 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad en producción.
- La model card advierte explícitamente de que los números de evaluación son del autor y recomienda probar el modelo antes de confiar en ellos.
- El contexto máximo de 262.144 tokens exige un KV cache muy grande; la model card no detalla el consumo de memoria del KV cache con esa ventana.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente para decodificación especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor de inferencia kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Checkpoint compatible con llama.cpp (dondon): https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-dondon-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- GGUF de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Paper SLQ (métrica EAR): https://arxiv.org/abs/2605.02404
- Paper YAQA: https://arxiv.org/abs/2505.22988
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Repositorio SLQ: https://github.com/IST-DASLab/SLQ
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
