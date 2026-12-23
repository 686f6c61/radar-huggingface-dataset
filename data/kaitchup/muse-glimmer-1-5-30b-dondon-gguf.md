# kaitchup/Muse-Glimmer-1.5-30B-dondon-GGUF

## Resumen

Muse-Glimmer-1.5-30B-dondon-GGUF es una cuantización GGUF de precisión mixta del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kaitchup dentro de su serie de cuantizaciones "dondon". El checkpoint único, en formato Q3_K_S, ocupa 16,0 GB en disco y requiere 13,3 GB de VRAM para los pesos, ya que el embedding de tokens de 2,69 GB en BF16 permanece en RAM del sistema en lugar de en la GPU. Está pensado para llama.cpp y kaiLLM.

El modelo base tiene 27.854.794.240 parámetros (unos 27,85 mil millones) y es un transformer de texto con 52 bloques. La cuantización aplica cuantización post-entrenamiento (PTQ) progresiva con información Hessiana, manteniendo capas de atención y embeddings de tokens en alta precisión mientras distribuye IQ4_XS, IQ3_S, Q4_K, Q5_K y Q6_K entre los bloques. Es relevante porque permite ejecutar un modelo de ~28B con contexto de hasta 262.144 tokens en GPUs de consumo de gama alta (24 GB) con pérdida mínima de fidelidad respecto al BF16 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto, 52 bloques (detalle interno no disponible) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | Hasta 262.144 tokens (según configuración de kaiLLM; 32.768 en el ejemplo de llama.cpp) |
| Tipos de cuantizacion | Q3_K_S (checkpoint publicado); precision mixta IQ4_XS / IQ3_S / Q4_K / Q5_K / Q6_K por capa |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 bloques con ~27,85B de parámetros y ventana de contexto configurable de hasta 262.144 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la model card del checkpoint cuantizado no lo detalla.

La innovación destacable está en la cuantización: PTQ progresiva con conciencia Hessiana que preserva capas sensibles (atención y embeddings de tokens) en alta precisión y asigna precisiones mixtas (IQ4_XS, IQ3_S, Q4_K, Q5_K, Q6_K) a lo largo de los 52 bloques. El embedding BF16 de 2,69 GB se fija en CPU para reducir la huella de VRAM. El checkpoint es compatible con decodificación especulativa DFlash-2 en kaiLLM usando meta-models/Muse-Glimmer-1.5-30B-assistant con 15 tokens especulativos.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de largo alcance y modo de razonamiento elevado (reasoning_effort="high" en las evaluaciones).
- Generación de código, incluido código 3D/voxel (evaluado en voxel-dev).
- Matemáticas y razonamiento científico (evaluado en GPQA Diamond).
- Soporte de tool calling / function calling con parser dedicado muse_glimmer en kaiLLM (--enable-auto-tool-choice, --tool-call-parser muse_glimmer).
- Soporte de agentes y razonamiento multi-paso mediante parser de razonamiento muse_glimmer.
- Contexto largo de hasta 262.144 tokens.
- Decodificación especulativa opcional con modelo asistente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Razonamiento científico y QA técnico: con 91,4% en GPQA Diamond (198 preguntas, reasoning_effort high, contexto 262k), es adecuado para preguntas de nivel doctorado en física, química y biología en entornos de investigación con GPU de 24 GB.
- Generación de código en producción: el soporte de tool calling y parser muse_glimmer permite integrarlo en pipelines de CI/CD y agentes de código que editan repositorios con contexto largo.
- Programación 3D y voxel: el 96,88% EAR@10 en voxel-dev lo hace apto para tareas de generación de mallas o volúmenes en herramientas de diseño 3D.
- Atención al cliente multi-turno: la ventana de 262.144 tokens permite mantener historiales extensos de conversación sin truncar, con despliegue en llama-server o kaiLLM.
- Agentes autónomos multi-paso: el parser de razonamiento y la decodificación especulativa DFlash-2 reducen latencia en bucles de agente con 15 tokens especulativos por paso.
- Análisis de documentos largos: razonamiento sobre informes extensos o bases de código completas aprovechando el contexto de 262k y el modo de razonamiento alto.
- Despliegue en estación de trabajo con GPU de consumo: 13,3 GB de VRAM más embedding en RAM permite servir el modelo en una RTX 4090 o RTX 5090 sin cuantización adicional.

## Benchmarks y rendimiento

Evaluación held-out frente al BF16 oficial (KL@10 menor es mejor; EAR@10 mayor es mejor; VRAM excluye el embedding fijado en CPU):

| Checkpoint | VRAM (GB) | hc2 KL@10 ↓ | hc2 EAR@10 ↑ | hc2-L EAR@10 ↑ | voxel-dev EAR@10 ↑ | GPQA Diamond ↑ |
|---|---:|---:|---:|---:|---:|---:|
| dondon Q3_K_S | 13,3 | 0,1235 | 92,14% | 94,53% | 96,88% | 91,4% |
| chimachima IQ2_M | 11,5 | 0,1407 | 91,41% | 93,91% | 96,16% | 88,9% |
| unsloth UD-IQ2_XXS | 10,1 | 0,2925 | 85,76% | 90,26% | 94,16% | 88,4% |
| ISTA-DASLab GSQ-RCO IQ3_S | 10,7 | 0,2692 | 86,93% | 90,96% | 94,43% | — |
| unsloth UD-IQ2_M | 11,5 | 0,2432 | 87,89% | 92,06% | 95,41% | 88,9% |
| unsloth UD-Q3_K_XL | 13,3 | 0,1818 | 90,24% | 93,30% | 96,60% | 90,9% |
| ggml-org Q4_K_M | 17,8 | 0,1465 | 90,79% | 94,17% | 97,07% | 88,9% |
| unsloth UD-Q5_K_XL | 20,3 | 0,0467 | 95,87% | 97,03% | 98,75% | 89,4% |
| ggml-org Q8_0 | 28,2 | 0,0339 | 96,99% | 97,86% | 99,27% | 90,9% |
| Muse-Glimmer-1.5-30B (BF16 oficial) | — | — | — | — | — | 91,5% |

Diferencia pareada en GPQA Diamond frente a BF16 oficial (± 1 EE): dondon Q3_K_S −0,1 ± 1,5 pts; ggml-org Q8_0 −0,6 ± 1,3 pts; unsloth UD-Q3_K_XL −0,6 ± 1,6 pts; unsloth UD-Q5_K_XL −2,1 ± 1,3 pts; chimachima IQ2_M −2,7 ± 1,3 pts; ggml-org Q4_K_M −2,7 ± 1,7 pts; unsloth UD-IQ2_M −2,7 ± 1,4 pts; unsloth UD-IQ2_XXS −3,2 ± 1,6 pts.

## Requisitos de hardware

- VRAM para inferencia: 13,3 GB para los pesos en Q3_K_S; el embedding de tokens (2,69 GB, BF16) se fija en RAM con -ot token_embd.weight=CPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A100 40/80 GB, H100; cabe holgadamente en cualquier GPU de 16 GB o superior.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 5090 y GPUs de 16 GB o más.
- Opciones de despliegue: llama.cpp (llama-server), kaiLLM.
- Comando llama-server de referencia: llama-server -m Muse-Glimmer-1.5-30B-dondon-Q3_K_S.gguf -ngl 999 -fa on --jinja -c 32768 -ot token_embd.weight=CPU --temp 1.0 --top-p 0.95 --top-k 64 --port 8080.
- Decodificación especulativa: DFlash-2 en kaiLLM con meta-models/Muse-Glimmer-1.5-30B-assistant y 15 tokens especulativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | VRAM (GGUF) | GPQA Diamond |
|---|---|---|---|---|---|
| dondon Q3_K_S (este) | ~27,85B | 262.144 | Apache-2.0 | 13,3 GB | 91,4% |
| chimachima IQ2_M (kaiPTQ) | ~27,85B | 262.144 | Apache-2.0 | 11,5 GB | 88,9% |
| unsloth UD-Q3_K_XL | ~27,85B | 262.144 | Apache-2.0 | 13,3 GB | 90,9% |
| ggml-org Q4_K_M | ~27,85B | 262.144 | Apache-2.0 | 17,8 GB | 88,9% |
| ggml-org Q8_0 | ~27,85B | 262.144 | Apache-2.0 | 28,2 GB | 90,9% |

Todas las alternativas son cuantizaciones del mismo modelo base, por lo que la comparación relevante es fidelidad frente a BF16 a igual VRAM. En 13,3 GB, dondon Q3_K_S obtiene mejor KL@10 (0,1235 frente a 0,1818) y mejor EAR@10 que unsloth UD-Q3_K_XL; en 11,5 GB, chimachima IQ2_M supera a unsloth UD-IQ2_M en KL@10 (0,1407 frente a 0,2432).

## Limitaciones y advertencias

- Alucinaciones: riesgo inherente a modelos de lenguaje; la cuantización Q3_K_S introduce una degradación medible (KL@10 de 0,1235 frente al BF16) que puede aumentar errores en tareas sensibles.
- Idiomas: no se han publicado los idiomas soportados; verificar antes de desplegar en producción multilingüe.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base meta-models/Muse-Glimmer-1.5-30B.
- Precisión de 3 bits: aunque el esquema mixto preserva atención y embeddings, las capas intermedias en IQ3_S/IQ4_XS pueden degradar tareas de razonamiento numérico o código de nicho; el propio autor recomienda probar el modelo antes de confiar en las cifras.
- Contexto largo: el ejemplo de llama-server usa -c 32768; el contexto de 262.144 solo está documentado en kaiLLM y puede requerir ajustes de KV cache y memoria.
- Dependencia de llama.cpp/kaiLLM: el checkpoint GGUF no es directamente compatible con vLLM o TGI en su forma actual.
- Decodificación especulativa: requiere descargar el modelo asistente adicional (meta-models/Muse-Glimmer-1.5-30B-assistant) y solo está soportada en kaiLLM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-dondon-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Checkpoint chimachima (kaiPTQ): https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-chimachima-kaiPTQ
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- GGUF de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Paper SLQ (métrica EAR): https://arxiv.org/abs/2605.02404
- Paper YAQA: https://arxiv.org/abs/2505.22988
- Repositorio SLQ: https://github.com/IST-DASLab/SLQ
