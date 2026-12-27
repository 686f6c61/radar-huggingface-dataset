# Mbelli1/GLM-5.4-FITQ2-2.82bpw

## Resumen

GLM-5.4-FITQ2-2.82bpw es una cuantización de precisión mixta en formato FITQ 2.0 del modelo `zai-org/GLM-5.4`, un transformer con mezcla de expertos (MoE) de tipo "Loop Transformer" publicado por Z.ai (zai-org). La ha creado el usuario Mbelli1 (autor también del motor de inferencia `r80`) y reduce el peso del modelo original a unos 294,28 GB mediante códigos trellis de 2,82 bits por peso (bpw) de media en las capas MoE, manteniendo sin cuantizar las 666 capas densas y el `lm_head`.

Su relevancia práctica está en el despliegue: permite ejecutar un modelo de 754B de parámetros (83,4B de parámetros en los metadatos del Hub) en configuraciones heterogéneas de GPUs de consumo profesional o centro de datos de generaciones anteriores, como 2× V100 32GB + 3× A100 80GB o nodos de 4× 80GB Ampere/Hopper, con un contexto anunciado de hasta 524K tokens gracias a KV en tarjeta e HiCache en RAM. El propio autor reporta métricas de fidelidad frente a la API FP8 (KL de 0,0378–0,0398, top-1 del 96,5%) y resultados de HumanEval (161/164) y Aider Polyglot (31/34) ejecutados sobre su stack `r80`.

Es un artefacto muy reciente (creado el 27 de diciembre de 2026), con 0 descargas y 0 likes en el momento de redactar esta ficha, y su uso requiere tanto el motor `r80` como el CLI `fitq` para verificar la integridad de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop Transformer con mezcla de expertos (MoE), multimodal image-text-to-text con torre de visión |
| Parámetros totales | 83.422.465.598 (metadatos del Hub); el modelo base `zai-org/GLM-5.4` se describe en la model card como de 754B |
| Parámetros activos | no disponible |
| Longitud de contexto | 524K tokens medidos en ejecución (310K de KV en tarjeta + HiCache en CPU RAM) |
| Tipos de cuantización | FITQ 2.0 de precisión mixta: 2,00 / 2,50 / 3,00 / 3,50 / 4,00 bpw en los expertos (presupuesto global 2,82 bpw); activaciones bloque-128 dinámicas A8; capas densas y `lm_head` en precisión exacta (reconstruidos desde MXFP8) |
| Idiomas soportados | no disponible |
| Licencia | `other`, con `license_name: glm-5.4` (heredada del modelo base `zai-org/GLM-5.4`) |
| Formato de pesos | safetensors (`model.safetensors` de un solo shard, 294,28 GB / 274,07 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Loop Transformer con arquitectura MoE: 75 capas MoE con 38.400 matrices de expertos en total (512 matrices por capa de media), más un bloque inicial denso (L0–L2 MLP), expertos compartidos, capas de atención e indexador densas, y una torre de visión multimodal. La cuantización redistribuye el presupuesto de bits por sensibilidad: las capas 3–17 usan 2,8000 bpw y las capas 18–77 usan 2,8300 bpw, con una distribución de códigos que va de 3.591 matrices a 2,00 bpw (11,2% del peso) hasta 1.498 matrices a 4,00 bpw (3,2%). El 70% del peso de expertos queda en 2,50–3,00 bpw.

La asignación de bits se calculó con QBG iterado en bucle y una importancia híbrida de Fisher con `beta = 0,8`, junto con una codificación de `down_proj` con `H_out` compartido a dos lados. Las 666 capas lineales densas se reconstruyeron desde el MXFP8 publicado sin cuantización adicional, y los 878 tensores no-expertos de la torre de visión son byte a byte idénticos al modelo original. La integridad está verificada con `fitq verify .` (59.220 de 59.220 hashes de payload, prefijo SHA-256 de los pesos `353f4873`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; la model card de esta cuantización no los detalla.

## Capacidades

- Generación de texto y razonamiento en modo thinking (el autor ejecuta Aider con `--thinking high`).
- Generación y edición de código, con resultados medidos en HumanEval y Aider Polyglot.
- Procesamiento multimodal image-text-to-text mediante la torre de visión, que se mantiene intacta respecto al modelo original.
- Contexto muy largo: 524K tokens con KV en tarjeta y HiCache en RAM de CPU.
- Decodificación especulativa compatible con el drafter `Inferact/GLM-5.4-DFlash2`.
- Compatibilidad nativa con tensor parallelism `TP=1, 2, 3 (irregular), 4, 8, 16`.
- No se documenta en la ficha el soporte de tool calling, function calling ni razonamiento multi-paso con agentes; el autor menciona el uso vía Pi, pero no detalla capacidades de agente.

## Casos de uso

- Inferencia de código en homelab: con 294 GB de pesos y 524K de contexto, el modelo cabe en 2× V100 32GB + 3× A100 80GB y permite ejecutar HumanEval completo en 128 s (31.727 tokens de salida), adecuado para evaluación continua de código sin depender de APIs externas.
- Asistente de programación con Aider Polyglot: el autor documenta 31/34 ejercicios resueltos con `--thinking high` y 577/584 tests ocultos superados, por lo que es viable como copiloto local para tareas de programación en Python con verificación automática.
- Procesamiento de documentos extensos: la ventana de 524K tokens con prefill frío de 2.400–2.973 tok/s permite analizar repositorios enteros o informes largos (un prompt de 400K se procesa en 150 s).
- Investigación sobre cuantización de MoE: el repo incluye la distribución exacta de bits por capa y la verificación de integridad, lo que lo convierte en una referencia reproducible para estudiar el compromiso entre bpw y divergencia KL.
- Servicio multimodal de descripción de imágenes: la torre de visión se conserva byte a byte respecto al original, por lo que se pueden mantener las capacidades image-text-to-text del modelo base.
- Despliegue en nodos de 4× 80GB Ampere/Hopper: el formato está pensado para TP=4 y para configuraciones heterogéneas, útil en clústeres con GPUs de varias generaciones.
- Generación de texto largo con copia de pasajes: el autor mide hasta 445 tok/s en copia de pasajes largos y 75–84 tok/s en prosa, adecuado para tareas de resumen y reescritura.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| KL vs API FP8 (`Ornn`, top-20 logprobs) | 0,0378–0,0398 | 24 prompts / 1.886 tokens; top-1 = 96,5% |
| KL en código (8 HumanEval) | 0,0041 | top-1 = 99,83% (7/8 prompts al 100%) |
| KL en texto técnico (8 prompts) | 0,0352 | top-1 = 96,9% |
| KL en prosa (8 prompts) | 0,0781 | top-1 = 92,8% |
| NLL de vocabulario completo | 1,097 vs 1,091 nats | +0,006 nats, KL mediana 0,0046, sobre 8.061 tokens |
| HumanEval | 161/164 (98,2%) | Greedy `low`, 128 s, 31.727 tokens |
| Aider Polyglot | 31/34 (91,2%) | 2 intentos, 577/584 tests ocultos (98,8%) |
| Throughput (1 usuario) | 147–151 tok/s código; 130–147 razonamiento; 75–84 prosa; hasta 445 copia | `T=1.0`, `top_p=0.95` |
| Prefill frío | 2.400–2.973 tok/s | Prompt de 400K en 150 s |

## Requisitos de hardware

- 294,28 GB (274,07 GiB) de pesos en un único shard `model.safetensors`, más KV cache de 310K tokens en tarjeta y desbordamiento a CPU RAM mediante HiCache.
- Configuración de referencia del autor: 2× Tesla V100 32GB + 3× NVIDIA A100 80GB.
- Alternativa documentada: nodo de 4× GPU de 80GB Ampere/Hopper.
- No cabe en una GPU de consumo (RTX 4090 24GB, RTX 5090 32GB) ni en un par de GPUs de consumo.
- Motor de inferencia: `mattbelli/r80` (fork de `1CatAI/1CatRT`, Apache-2.0). La ficha no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad TP: 1, 2, 3 (irregular), 4, 8 y 16.
- Latencia y throughput medidos en la configuración de 5 GPUs: 147–151 tok/s en código y 2.400–2.973 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| GLM-5.4-FITQ2-2.82bpw | 83,4B (754B según model card del base) | 524K (medido) | `other` / `glm-5.4` | Hugging Face, 0 descargas | safetensors FITQ 2.0 |
| `zai-org/GLM-5.4` (base) | 754B | no disponible en esta ficha | `glm-5.4` | Hugging Face | MXFP8 |
| `Inferact/GLM-5.4-DFlash2` | no disponible | no disponible | no disponible | Hugging Face | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al FP8 original, especialmente en prosa (KL 0,0781, top-1 92,8%), mayor que en código (KL 0,0041, top-1 99,83%).
- No hay datos de sesgos ni de idiomas soportados; la model card no documenta la cobertura multilingüe, por lo que no se puede garantizar el comportamiento en castellano.
- La licencia `glm-5.4` heredada del modelo base puede imponer restricciones al uso comercial; debe revisarse el archivo `LICENSE` antes de desplegar en producción.
- El artefacto tiene 0 descargas y 0 likes, con menos de una hora de vida en el momento de los metadatos: no hay validación independiente de la comunidad.
- El despliegue depende de herramientas concretas (`r80` como motor y `fitq` para la verificación de integridad); no se documenta compatibilidad con motores estándar como vLLM o llama.cpp.
- Riesgo de alucinación no cuantificado en la información disponible.
- El requisito de 294 GB de pesos y de una configuración heterogénea de GPUs de 32–80 GB limita su uso a entornos con hardware especializado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mbelli1/GLM-5.4-FITQ2-2.82bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Motor de inferencia `r80`: https://github.com/mattbelli/r80
- Perfil de despliegue: https://github.com/mattbelli/r80/blob/main/profiles/glm54-fitq2-2xv100-3xa100.conf
- Motor original `1CatRT`: https://github.com/1CatAI/1CatRT
- Herramienta de cuantización FITQ 2.0: https://github.com/Morrowmake/fitq
- Drafter especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- API de referencia FP8 (`Ornn`): `z-ai/glm-5.4` (sin enlace directo en la información disponible)
