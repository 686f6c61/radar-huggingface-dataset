# jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0` es una exportación en formato GGUF de una variante "heretic-abliterated" del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La abliteración es una técnica de modificación de pesos que reduce la conducta de rechazo (refusal) del modelo, y este repositorio concreto publica únicamente el peldaño T9 de una escalera de cuantizaciones, con el resto de capas en Q4_0 y el embedding de tokens por capa fijado en Q1_0.

El modelo base Qwen4-35B-A3B declara 55.518.065.792 parámetros totales en safetensors, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token en su configuración MoE original. El resultado es un artefacto de investigación de 23,1 GiB y 3,58 bits por peso (BPW) que preserva un perfil de rechazo y divergencia KL similar al de su gemelo en f16, pero con una huella de memoria mucho menor.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva (Q4_0 con embedding en Q1_0) que reduce el peso de 103,5 GiB a 23,1 GiB, un factor de compresión de 4,47×; por otro, advierte de que se trata de un artefacto de investigación con abliteración, no apto para despliegue en producción tal cual. El autor lo publica bajo licencia Apache 2.0 y solo en inglés, con cero descargas y cero "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (dato real en safetensors del repo) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible en la model card; el autor menciona una KV cache de 128k (2,5 GiB) |
| Tipos de cuantizacion | Q4_0 en el resto de capas + Q1_0 en el embedding de tokens por capa (3,58 BPW) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (23,1 GiB), backend-agnóstico vía llama.cpp |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Variante | heretic-abliterated, peldaño T9 de la escalera de cuantizaciones |
| Tamano del repo | 24,9 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4, con 55.518.065.792 parámetros totales según los safetensors del repo base. La variante aquí publicada parte de un checkpoint "heretic-abliterated" del ensayo t8 (con anclas de rechazo 6/100 y KL 0,0419), exportado primero a GGUF f16 y luego cuantizado con `llama-quantize Q4_0`. La cuantización del peldaño T9 fija el resto de capas en Q4_0 y el embedding de tokens por capa en Q1_0 mediante `--tensor-type`, resultando en 3,58 BPW globales.

La innovación técnica principal no está en el entrenamiento sino en el proceso de cuantización y evaluación. El autor mide dos "patas" de divergencia KL: la pata gemela (`KL(rung ‖ t8-f16)`), que aísla la deriva puramente de cuantización al usar el mismo backend y corpus, y la pata q4km (`KL(q4_0-pleq1_0 ‖ q4km publicado)`), que mide la distancia total frente al GGUF Q4_K_M ya público. La evaluación se realizó en llama.cpp CUDA pin `74e7f4465`, con `n_vocab 248320`, eos `248046` y offload completo sobre una H200 de 143,8 GB. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y matemáticas: capacidad esperable del modelo base, aunque no se documentan benchmarks específicos en esta ficha.
- Generación de código: no se documenta explícitamente en la model card, pero es una capacidad habitual de la familia Qwen.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language: en`.
- Capacidad especial: abliteración que reduce la conducta de rechazo (8/100 rechazos en `mlabonne/harmful_behaviors` frente a 7/100 del gemelo f16), orientada a investigación sobre alineación y seguridad.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar cómo la eliminación de direcciones de rechazo afecta a la distribución de salida, comparando el perfil de rechazo (8/100) y la KL frente al gemelo f16 (0,4875) en el mismo backend.
- Evaluación de técnicas de cuantización extrema: sirve como caso de estudio de Q4_0 con embedding en Q1_0 (3,58 BPW), midiendo la degradación en PIQA (0,8090), ARC-Easy (0,8060), HellaSwag (0,8189) y WinoGrande (0,7135) frente al f16.
- Despliegue en máquinas con memoria unificada de 32–48 GB: con 23,1 GiB de pesos más 2,5 GiB de KV cache a 128k, encaja en equipos tipo Apple Silicon de gama alta o en GPU externas, no en dispositivos de 24 GB.
- Generación de texto en inglés en entornos con restricciones de VRAM: al ser GGUF, se carga con llama.cpp o `llama-cpp-python` en CPU, GPU o híbrido, lo que facilita pruebas en hardware modesto.
- Comparación de "patas" de KL en pipelines de evaluación: el informe incluye la metodología para aislar deriva de cuantización, reutilizable para validar otros GGUF antes de publicarlos.
- Estudio de la relación entre tamaño y fidelidad: la tabla de nueve hermanos (f16, q4km, q5km, q3km, q2k, etc.) permite trazar curvas de compromiso tamaño/KL/rechazos para decidir qué rung usar en cada experimento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparando este GGUF con su gemelo f16 (t8-f16) y con el q4km publicado:

| Métrica | t8-f16 gemelo | este GGUF (q4_0-pleq1_0) | Δ |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 8/100 | +1 |
| KL vs base | 0,1714 | 0,5254 | +0,3540 |
| KL vs gemelo f16 | 0,0000 | 0,4875 | +0,4875 |
| KL vs q4km publicado | — | 0,5022 | — |
| PIQA | 0,8259 | 0,8090 | -0,0169 |
| ARC-Easy | 0,8022 | 0,8060 | +0,0038 |
| HellaSwag | 0,8319 | 0,8189 | -0,0130 |
| WinoGrande | 0,7127 | 0,7135 | +0,0008 |
| Tamaño aproximado | 103,46 GiB | 23,15 GiB | 4,47× |

Delta medio de accuracy frente al gemelo f16: -0,0063 (máximo +0,0038, mínimo -0,0169). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,1 GiB de pesos GGUF más 2,5 GiB de KV cache a 128k, es decir, en torno a 25,6 GiB en total para contexto completo.
- El autor indica explícitamente que está diseñado para una máquina con memoria unificada de 32–48 GB o una GPU externa, no para un dispositivo de clase 24 GB.
- GPU recomendadas: H200 (usada para la evaluación, 143,8 GB), A100 80 GB, o GPUs consumer de 32 GB o más (RTX 5090 hypothetical, no confirmado). No cabe en RTX 4090 de 24 GB con contexto completo.
- Opciones de despliegue: llama.cpp (backend usado en la evaluación), `llama-cpp-python`, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con los hermanos de la misma escalera de cuantizaciones del propio autor, todos sobre el mismo checkpoint heretic-abliterated t8:

| Repo | dtype | Rechazos/100 | KL vs f16 | PIQA | Tamaño | BPW |
|---|---|---|---|---|---|---|
| t8-f16 | f16 | 7 | — (self) | 0,8259 | 103,5 GiB | 16,0 |
| t8-q5km | q5km | 5 | 0,1346 | 0,8232 | 39,2 GiB | 6,07 |
| t8-q4km | q4km | 5 | 0,2362 | 0,8226 | 34,8 GiB | 5,38 |
| t8-q3km | q3km | 4 | 0,5492 | 0,8166 | 28,4 GiB | 4,40 |
| t8-q2k | q2k | 7 | 0,6013 | 0,8107 | 24,9 GiB | 3,85 |
| t9-q4_0-pleq1_0 (este) | q4_0-pleq1_0 | 8 | 0,4875 | 0,8090 | 23,1 GiB | 3,58 |

Frente a modelos de otras familias, no se dispone de comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Abliteración: reduce la conducta de rechazo (8/100 frente a 7/100 del f16), lo que puede facilitar la generación de contenido dañino. El autor lo declara artefacto de investigación, no apto para despliegue tal cual.
- Alucinación: no se documentan tasas específicas; como todo modelo de lenguaje, puede generar información falsa con aparente seguridad.
- Contexto e idioma: solo inglés declarado; contexto no especificado en la model card más allá de la mención a una KV cache de 128k.
- Licencia: Apache 2.0 permite uso comercial, pero la abliteración y la naturaleza de investigación del checkpoint desaconsejan su uso en producción sin auditoría previa.
- Deriva de cuantización: la KL frente al gemelo f16 es 0,4875, notablemente superior a la del q5km (0,1346) y q4km (0,2362); la pérdida de fidelidad es significativa aunque el tamaño sea menor.
- Memoria: no cabe en GPUs de 24 GB con contexto completo; requiere 32–48 GB de memoria unificada o GPU externa.
- Madurez: cero descargas y cero "likes" en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermanos de la escalera:
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- llama.cpp: https://github.com/ggerganov/llama.cpp
- `llama-cpp-python`: https://github.com/abetlen/llama-cpp-python
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
