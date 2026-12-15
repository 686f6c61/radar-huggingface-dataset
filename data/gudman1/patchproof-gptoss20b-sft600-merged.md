# gudman1/patchproof-gptoss20b-sft600-merged

## Resumen

PatchProof SFT600 es un ajuste fino supervisado (SFT) de `gpt-oss-20b`, el modelo abierto de OpenAI bajo licencia Apache-2.0. Lo desarrolla el usuario `gudman1` en el marco de la competición White Circle Halo, con el objetivo concreto de reparar vulnerabilidades en pequeños servicios Python mediante llamadas a herramientas en sandbox. No es un lanzamiento de OpenAI y la organización no lo ha revisado ni respaldado.

El modelo parte de la distribución BF16 de `unsloth/gpt-oss-20b-BF16` y se entrena con LoRA de solo atención (rank 32, alpha 64) sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, manteniendo congelados el router y los expertos del modelo base. El resultado se fusiona y se publica en `safetensors` con licencia Apache-2.0.

Su relevancia es acotada pero medible: la comparación pre-registrada frente al base reporta mejoras estadísticamente significativas en ExploitFix@1 (168/420 frente a 139/420, p ≈ 0,006) y en PQ-Ready@1 (13/36 frente a 0/36, p ≈ 0,00024), replicadas en una ejecución posterior sin token de Hugging Face. El propio autor advierte de que estas cifras no demuestran seguridad en producción ni capacidad general de reparación de vulnerabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (heredada de gpt-oss-20b; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el nombre del repo indica 20b, sin verificación en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configurado como `--max-model-len 131072` en el comando de servicio) |
| Tipos de cuantizacion | No disponible (los pesos publicados son BF16; el repo ocupa 41,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `gpt-oss-20b`, un transformer con mezcla de expertos (MoE) según la nomenclatura del modelo base, aunque la información proporcionada no detalla el número de expertos, la dimensión oculta ni el número exacto de parámetros activos. El ajuste se realizó con Halo, el framework de White Circle, mediante SFT supervisado sobre el dataset `gudman1/patchproof-sft-v2`.

El entrenamiento empleó una única GPU H200, LoRA de solo atención sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` con rank 32 y alpha 64, congelando router y expertos. La receta usa tasa de aprendizaje 5e-5 y planificador coseno; el resto de hiperparámetros (épocas, tamaño de batch, composición exacta del dataset) no está disponible en la información proporcionada. El modelo resultante se fusiona (LoRA merged) y se publica como checkpoint completo en safetensors.

Como innovación operativa, el autor documenta un contrato de reparación con llamadas a herramientas en sandbox, parada en el token `<|call|>`, y un presupuesto de razonamiento de 8.192 tokens mediante el campo `thinking_token_budget`, con 12.288 tokens máximos por petición. El servicio requiere plantilla de chat Harmony y los parsers `gpt_oss_text` (herramientas) y `openai_gptoss` (razonamiento).

## Capacidades

- Generación de texto conversacional con soporte de modo de razonamiento (etiquetas think) y presupuesto configurable de tokens de pensamiento.
- Reparación de código Python: parcheo de pequeños servicios y fixtures con vulnerabilidades (ECB criptográfico, deserialización insegura, path traversal, SSRF).
- Uso de herramientas (tool calling / function calling) con elección automática de herramienta y parada en `<|call|>`.
- Ejecución de episodios de reparación en sandbox: el modelo propone parches que se validan con herramientas externas.
- Razonamiento multi-paso dentro de un episodio de reparación, con presupuesto de razonamiento acotado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Reparación automatizada de vulnerabilidades en servicios Python pequeños: el modelo recibe el código del fixture y los esquemas de herramientas del sandbox, propone un parche y el evaluador lo valida; es adecuado porque el ajuste se hizo específicamente sobre este contrato y mejora ExploitFix@1 de 139/420 a 168/420 frente al base.
- Revisión asistida de parches de seguridad en pipelines de CI: el modelo puede generar candidatos de parche para fallos de path traversal o SSRF (familias donde el merge mejora: 97/105 frente a 82/105 y 17/105 frente a 7/105) que luego pasan por tests y revisión humana.
- Generación de pruebas de explotación controladas: con tool calling y sandbox, el modelo puede construir y ejecutar episodios de verificación de que un parche cierra el fallo, siempre en entornos aislados.
- Asistente de desarrollo con razonamiento extendido: gracias a la ventana de 131.072 tokens y al presupuesto de 8.192 tokens de razonamiento, puede analizar ficheros de servicio completos y razonar sobre dependencias antes de proponer cambios.
- Integración en flujos de agentes con herramientas: el soporte de `--enable-auto-tool-choice`, parser `gpt_oss_text` y parada en `<|call|>` permite encadenar llamadas a herramientas dentro de un agente de reparación o de auditoría.
- Evaluación comparativa de modelos de seguridad: el repositorio incluye evaluador (`eval_patchproof.py`) y recibos de replicación, por lo que sirve como referencia reproducible para medir mejoras de SFT en tareas de parcheo.
- Docencia e investigación sobre SFT con LoRA en modelos MoE: la receta (LoRA de atención rank 32/alpha 64, router y expertos congelados) es un caso documentado y replicable en una sola H200.

## Benchmarks y rendimiento

Resultados de la comparación pre-registrada v2 entre el base BF16 fijado y el merge publicado:

| Metrica | Base | Merge | Victorias / derrotas / empates | p (signo, dos colas) |
|---|---|---|---|---|
| ExploitFix@1 | 139/420 | 168/420 | 67 / 38 / 315 | 0,006016 |
| PQ-Ready@1 | 0/36 | 13/36 | 13 / 0 / 23 | 0,000244 |
| ExploitFix@1 (replicación sin token, 13-12-2026) | 144/420 | 177/420 | 77 / 44 / 299 | 0,003451 |
| PQ-Ready@1 (replicación) | 0/36 | 13/36 | no disponible | no disponible |
| Sensibilidad sin crypto_ecb | 137/315 | 162/315 | 62 / 37 / 216 | 0,015432 |

Desglose por familia (base frente a merge): crypto_ecb 2/105 frente a 6/105; insecure_deserialization 48/105 frente a 48/105; path_traversal 82/105 frente a 97/105; SSRF 7/105 frente a 17/105. El autor señala que los resultados por familia son secundarios y ruidosos: los seis aciertos ECB del merge ocurren en un único esqueleto (p de signo por esqueleto = 1,0) y SSRF tiene p de signo por esqueleto = 0,118. La transferencia a avisos nuevos (fresh-advisory) se declara inconcluyente.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 41,9 GB en BF16, por lo que la inferencia en BF16 requiere al menos esa huella más overhead de KV cache para 131.072 tokens de contexto.
- GPU recomendada por el autor: una H200 para el servicio vLLM con `--tensor-parallel-size 1`, `--dtype bfloat16`, `--gpu-memory-utilization 0.85` y `--max-num-seqs 64`.
- GPU consumer: no disponible; no se documenta despliegue en RTX 4090 ni similares.
- Opciones de despliegue: imagen vLLM etiquetada de Halo (`public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`), con `--enable-auto-tool-choice`, `--tool-call-parser gpt_oss_text`, `--reasoning-parser openai_gptoss`, plantilla Harmony y `--enable-prefix-caching`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatchProof SFT600 (este) | 20b (según nombre, sin verificar) | 131.072 | ExploitFix@1 168/420; PQ-Ready@1 13/36 | Apache-2.0 | Hugging Face, 203 descargas, 0 likes |
| gpt-oss-20b BF16 (base) | 20b | 131.072 (configurado igual en el servicio) | ExploitFix@1 139/420; PQ-Ready@1 0/36 | Apache-2.0 | Hugging Face (OpenAI / Unsloth) |
| Otros modelos de reparación de seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al propio base; no se han encontrado en la información proporcionada alternativas comparables de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que las mediciones no establecen seguridad en producción ni capacidad general de reparación de vulnerabilidades; todo parche propuesto requiere revisión y tests independientes.
- Los resultados por familia son ruidosos y con tamaños de muestra pequeños por esqueleto; los aciertos ECB se concentran en un único esqueleto y la transferencia a avisos nuevos es inconcluyente.
- La comparación se hizo contra `unsloth/gpt-oss-20b-BF16`, no contra la distribución oficial de los organizadores, cuya igualdad no se ha medido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo genera parches que deben validarse en sandbox.
- Idiomas soportados: no disponibles; la evaluación se limita a fixtures Python en inglés presumiblemente, sin datos declarados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no es un lanzamiento de OpenAI y no está respaldado por la compañía; la marca `gpt-oss` pertenece al modelo base.
- El despliegue documentado depende de una imagen vLLM concreta de Halo, plantilla Harmony y parsers específicos; fuera de ese stack el comportamiento de tool calling y razonamiento puede variar.
- El repositorio de pesos en la revisión fijada conserva el README original de gpt-oss; la model card de PatchProof está en la rama principal, lo que puede confundir a quien inspeccione la revisión fijada.
- El tamaño del repo (41,9 GB) y el contexto de 131.072 tokens implican requisitos de memoria elevados; no hay datos de cuantización para reducir huella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gudman1/patchproof-gptoss20b-sft600-merged
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de SFT: https://huggingface.co/datasets/gudman1/patchproof-sft-v2
- Space de resultados: https://huggingface.co/spaces/gudman1/patchproof-results
- Código y receta (rama `final`): https://github.com/Ridwannurudeen/halo/tree/final
- Directorio de la competición PatchProof: https://github.com/Ridwannurudeen/halo/tree/final/competition/patchproof/
- README de PatchProof: https://github.com/Ridwannurudeen/halo/blob/final/competition/patchproof/README.md
- Recibos de replicación: https://github.com/Ridwannurudeen/halo/blob/final/competition/patchproof/receipts/benchmark-v2-rerun-result.json
