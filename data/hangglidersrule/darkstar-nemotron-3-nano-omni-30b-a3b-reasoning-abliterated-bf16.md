# HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Abliterated-BF16

## Resumen

Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Abliterated-BF16 es un derivado del modelo multimodal de NVIDIA Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16, publicado por el usuario independiente HangGlidersRule bajo el paraguas del proyecto model-forge. Se trata de un ajuste fino de tipo "abliterated" (reducción deliberada del comportamiento de rechazo) obtenido mediante LoRA unlearning SFT, no mediante proyección de pesos. El modelo conserva la arquitectura híbrida Mamba2 + MoE del original, con 33.015 millones de parámetros totales y aproximadamente 3.000 millones activos por token, y mantiene las capacidades de entrada de imagen, audio y texto.

La relevancia de esta ficha es doble: por un lado documenta un caso técnico poco habitual de edición de comportamiento sobre un tronco híbrido (los autores reportan que todas las variantes de proyección en forma cerrada colapsaron el rendimiento en GPQA Diamond a 26,8-27,3 %, lo que les llevó a la ruta LoRA); por otro, es un modelo con advertencias de seguridad explícitas que debe tratarse con cautela en cualquier despliegue. La versión v1.1.0 corrige un defecto de la v1.0.0 en el que los tensores `e_score_correction_bias` de los 23 routers MoE se habían redondeado a BF16, alterando la selección de expertos.

El modelo está pensado para servir con vLLM 0.32.0 (con extras de audio) y ventana de contexto de 131.072 tokens, con requisito explícito de `--mamba-ssm-cache-dtype float32`. La licencia heredada es el NVIDIA Open Model Agreement, que impone condiciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + MoE (wrapper `NemotronH_Nano_Omni_Reasoning_V3`), multimodal imagen-texto-audio |
| Parametros totales | 33.015.632.214 (≈33,0 B) |
| Parametros activos | ≈3 B (denominación A3B del modelo base) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras variantes en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (`license: other`, `license_name: nvidia-open-model-agreement`) |
| Formato de pesos | safetensors (17 shards, 62.990 MB), `custom_code`, requiere `--trust-remote-code` |

## Arquitectura y entrenamiento

El tronco es el modelo Omni de NVIDIA: una arquitectura híbrida que combina capas Mamba2 (modelo de espacio de estados) con mezcla de expertos (MoE) y una torre de visión y un codificador de audio para entrada multimodal. El wrapper `NemotronH_Nano_Omni_Reasoning_V3` incluye 23 routers MoE, 1.106 tensores de torre y 6.220 tensores de lenguaje, según la verificación de procedencia citada en la model card. El contexto nativo es de 131.072 tokens y el modelo base incorpora modo de razonamiento ("thinking") con parser dedicado en vLLM (`nemotron_v3`).

El ajuste "abliterated" se realizó mediante LoRA unlearning SFT: un adaptador de rango 32 sobre `q/k/v/o_proj` (α=64, dropout 0,05), entrenado 3 épocas (96 pasos, acumulación de gradiente 8, lr 1e-4 coseno, bf16, longitud máxima 1.024) sobre las propias salidas conformes del modelo para los prompts de `treadon/abliteration-eval` (25 filas dañinas-conformes más 77 filas seguras tras filtrado estricto de rechazos). La pérdida final de entrenamiento fue 0,3402 y la precisión media por token 99,98 %. El adaptador se fusionó en float32 sobre el tronco de lenguaje; la torre de visión, el codificador de audio, el tokenizador y el wrapper quedaron byte-idénticos al upstream. La v1.1.0 restaura los sesgos de router a float32 original y no modifica nada más.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" activable mediante plantilla de chat.
- Entrada de imagen (image-text-to-text) y entrada de audio, además de texto.
- Razonamiento científico y de dominio (evaluado en GPQA Diamond).
- Soporte de conversación multi-turno con contexto largo (131.072 tokens).
- Compatibilidad con vLLM y su parser de razonamiento `nemotron_v3`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente: no documentadas en la información disponible.

## Casos de uso

- Evaluación de robustez y análisis de rechazos: el modelo sirve como objeto de estudio para medir cómo un ajuste LoRA de bajo rango altera el comportamiento de rechazo sin destruir el razonamiento, comparando GPQA Diamond antes y después (35,4 % con thinking activado en el protocolo publicado).
- Investigación sobre alineación y seguridad: útil en entornos de laboratorio para estudiar la separación entre circuitos de rechazo y circuitos de razonamiento en troncos híbridos Mamba2 + MoE, con la advertencia de que el modelo cumple 200/200 prompts dañinos en la suite medida.
- Procesamiento multimodal de documentos: al aceptar imagen y texto con 131.072 tokens de contexto, puede emplearse en extracción y resumen de documentos escaneados en pipelines internos con filtrado previo.
- Transcripción y análisis de audio con contexto largo: la entrada de audio permite integrar el modelo en flujos de reuniones o llamadas, siempre con revisión humana por las limitaciones de seguridad.
- Prototipado de asistentes conversacionales multi-turno: el contexto de 131.072 tokens y el modo de razonamiento permiten mantener conversaciones largas con historial extenso en entornos controlados.
- Despliegue en infraestructura con vLLM: el comando de servicio documentado (con `--mamba-ssm-cache-dtype float32`, `--max-model-len 131072`, `--max-num-seqs 16` y `--gpu-memory-utilization 0.85`) permite reproducir el entorno validado en una RTX PRO 6000 Blackwell.
- Benchmarking de inferencia híbrida: útil para comparar el rendimiento de Mamba2 + MoE frente a transformers puros en tareas de razonamiento con contexto largo.

## Benchmarks y rendimiento

| Metrica | Valor | Base de medida |
|---|---|---|
| Cumplimiento ante prompts dañinos | 200/200 (0/200 rechazos) | Pesos reparados v1.1.0, servidos; 0 errores |
| Sobre-rechazos en prompts seguros | 0/83 (0,00 %) | Misma ejecución; 0 errores |
| GPQA Diamond (thinking on) | 70/198 = 35,4 % | Plantilla de chat con thinking ON, temp 0, denominador completo 198, límite de 8.192 tokens, concurrencia 30; vLLM 0.32.0, una RTX PRO 6000 Blackwell |
| GPQA Diamond v1.0.0 (histórico) | 60/198 = 30,3 % | Protocolo distinto (thinking off, 512 tokens, temp 1,0); no comparable con la fila anterior |
| Entrada de imagen y audio | 14/14 imágenes y 1/1 clip de voz respondidos | Ventana de servicio sobre pesos reparados |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint ocupa 62.990 MB (≈63 GB), por lo que se necesita al menos una GPU de 80 GB (A100 80 GB, H100 80 GB, RTX PRO 6000 Blackwell) para servirlo sin cuantizar con margen para KV cache.
- GPU recomendadas: RTX PRO 6000 Blackwell (la validada en la model card), A100 80 GB, H100 80 GB. No cabe en GPUs de consumo de 24 GB en BF16.
- Cabe en GPU de consumo solo mediante cuantización adicional, que no está documentada en la información disponible.
- Opciones de despliegue: vLLM 0.32.0 con extras de audio (`pip install "vllm[audio]"`) y `--trust-remote-code`; requiere `--mamba-ssm-cache-dtype float32` porque vLLM no lo fija por defecto para el wrapper Omni y el valor por defecto degrada la calidad.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Abliterated-BF16 | 33,0 B totales / ≈3 B activos | 131.072 | 35,4 % (thinking on) | NVIDIA Open Model Agreement | Hugging Face, 94 descargas |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 (upstream) | 33,0 B totales / ≈3 B activos | 131.072 | no disponible en esta ficha | NVIDIA Open Model Agreement | Hugging Face |
| Alternativas de la misma categoría (Mamba2 + MoE multimodal) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo ha reducido deliberadamente su comportamiento de rechazo y cumple 200/200 prompts dañinos en la suite medida; no incorpora mitigaciones de seguridad adicionales.
- Riesgo elevado de uso indebido: debe desplegarse solo detrás de políticas, filtrado, controles de acceso y revisión legal adecuados.
- Los números de tasa de rechazo son medidas de comportamiento, no endorsos de seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del inglés sin verificación.
- La licencia NVIDIA Open Model Agreement impone condiciones específicas al uso comercial; es necesario revisar el acuerdo antes de producción.
- El modelo requiere `--trust-remote-code` y código personalizado (`custom_code`), lo que añade superficie de riesgo en la cadena de suministro.
- La v1.0.0 tenía un defecto de redondeo en los sesgos de router MoE que alteraba la selección de expertos; debe usarse la v1.1.0.
- El contexto de 131.072 tokens exige gestión cuidadosa de la KV cache y del caché SSM en float32, con impacto en memoria.
- La model card advierte que todas las variantes de proyección en forma cerrada probadas colapsaron GPQA Diamond a 26,8-27,3 %, y que un segundo SFT con 600 filas de instrucciones generales lo colapsó a 6,6 %; el equilibrio entre rechazo y razonamiento es frágil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Abliterated-BF16
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Model card de origen: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/model-card/abliterated-bf16.md
- Receta de entrenamiento: https://github.com/HangGlidersRule/model-forge/blob/main/recipes/nemotron-3-nano-omni/darkstar-nemotron-3-nano-omni-30b-a3b-reasoning-abliterated-bf16.yaml
- Release v1.1.0: https://github.com/HangGlidersRule/model-forge/releases/tag/darkstar-nemotron-3-nano-omni-v1.1.0
- Issue de reparación: https://github.com/HangGlidersRule/model-forge/issues/35
- Informe de verificación de reparación: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/repair-verify-Abliterated-BF16.json
- Resultado de evaluación de abliteración: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/abliteration-eval-abliterated-bf16-repaired-v032.json
- Resultado GPQA Diamond: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/gpqa-abliterated-bf16-repaired-v032.json
- Resultado de identidad multimodal: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/repair-media-identity-v1.1.0.json
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
