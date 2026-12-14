# narcolepticchicken/litil-clause-redliner-ministral-8b

## Resumen

Litil Clause Redliner es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Ministral 3 8B Instruct (referencia `mistralai/Ministral-3-8B-Instruct-2512-BF16`). Lo desarrolla el usuario `narcolepticchicken` en el contexto de la competición White Circle Halo, pista de post-entrenamiento `ft-mistral`, y resuelve una tarea muy concreta: la redacción quirúrgica de cláusulas contractuales comerciales defectuosas. Dado un texto de cláusula con problemas y un conjunto de reglas de un playbook legal, el modelo devuelve únicamente los tramos corregidos dentro de una ventana de edición de palabras acotada, preservando los anclajes del acuerdo y emitiendo un JSON sin delimitadores de código.

El interés técnico del modelo no está en su tamaño (8B parámetros) sino en el proceso de post-entrenamiento: una etapa de SFT compacta orientada a ediciones quirúrgicas seguida de una etapa de Offline DAPO con KL conservador y emparejamiento de longitud 1 a 1 sobre ejemplos casi-fallidos, más una composición de rangos QR-SVD en `float64`. Según el autor, este pipeline eleva la tasa de aprobación estricta de 4 puertas en test retenido hasta 0,6926 (media de 3 semillas), frente a 0,0000 del modelo base y 0,4963 de una iteración previa.

La relevancia actual reside en que demuestra que un adaptador pequeño y entrenado en 6 minutos sobre una sola GPU H200 puede transformar un modelo generalista que falla sistemáticamente en una tarea de dominio especializado. El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y formato PEFT, y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Ministral 3 8B) con adaptador LoRA PEFT; torre de visión Pixtral congelada |
| Parametros totales | 8B en el modelo base; adaptador LoRA con r=32, lora_alpha=64 sobre las 34 capas del language model |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en BF16; el base soporta cuantización estándar de Mistral, pero no se detalla) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 8B Instruct, un transformer decoder-only de Mistral AI, con LoRA de rango 32 y alpha 64 en las 34 capas del modelo de lenguaje, manteniendo congelada la torre de visión Pixtral. El entrenamiento se realizó con Halo 1.3.0 (commit base `71fadc48426797d70e9f69a90944587dd86d839a`) en el entorno `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.

El pipeline de post-entrenamiento consta de dos etapas. La primera es un SFT compacto orientado a ediciones quirúrgicas, que por sí solo alcanza 0,5500 en validación de 3 semillas (66 de 120 rollouts). La segunda es un Offline DAPO con KL conservador y emparejamiento de longitud 1 a 1 sobre ejemplos casi-fallidos, que añade +0,1000 hasta 0,6500. La composición de rangos se realiza mediante QR-SVD en `float64`. El autor documenta ablaciones: GRPO de 1 etapa con r=16 llega a 0,1111; GRPO 4-a-1 sin emparejar sufre colapso de KL y EOS inducido por longitud (0,0481); una receta intermedia con rango 64 y DPA que dejaba derechos de terminación en el campo `rationale` se estancó en 0,4963.

## Capacidades

- Redacción quirúrgica de cláusulas contractuales comerciales: edita solo los tramos defectuosos dentro de una ventana de ratio de edición de palabras de [0,12, 0,38].
- Preservación de anclajes del acuerdo: mantiene los 7 anclajes inmutables del contexto de la operación (partes, fechas, importes, etc.).
- Emisión de JSON sin delimitadores de código con la estructura `{"redlined_clause", "rationale"}`.
- Razonamiento jurídico acotado: aplica reglas de playbook de counsel a la cláusula defectuosa.
- Cobertura de familias de cláusulas: renovación automática y escalada de precios (MSA), subencargados y brecha (DPA), residuales y supervivencia (NDA), tope de responsabilidad y supertope, y licencia de pesos y ZDR en IA.
- Generación de texto conversacional (pipeline `text-generation`, `conversational`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión activa ni modo thinking en la información disponible.

## Casos de uso

- Revisión automatizada de cláusulas en un despacho legal: el modelo recibe la cláusula defectuosa y las reglas del playbook del cliente y devuelve solo los tramos corregidos, lo que permite integrarlo en un flujo de revisión asistida donde el abogado valida el JSON generado.
- Preprocesado en pipelines de contratos a gran escala: al emitir JSON estructurado sin delimitadores, la salida se puede parsear directamente y encadenar con sistemas de gestión documental.
- Detección y corrección de cláusulas de renovación automática y escalada de precios en contratos MSA: el modelo alcanza 0,8333 (45/54) en esta familia, por lo que es adecuado para triaje de contratos marco.
- Revisión de acuerdos de tratamiento de datos (DPA): con 0,8148 (44/54) en la familia de subencargados y brecha, sirve para señalar y corregir obligaciones de notificación y responsabilidad.
- Corrección de cláusulas de residuales y supervivencia en NDA: 0,7778 (42/54) lo hace útil para estandarizar plantillas de confidencialidad antes de firma.
- Ajuste de topes de responsabilidad y supertopes: 0,6667 (36/54), adecuado como primera pasada en la negociación de limitaciones de responsabilidad.
- Generación de justificación (`rationale`) para auditoría: el campo de rationale permite trazar por qué se propuso cada edición, lo que facilita la revisión humana y el cumplimiento interno.
- Prototipado rápido de asistentes legales de dominio: al ser un adaptador LoRA de 0,2 GB, se puede cargar junto al base en entornos de experimentación sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre 90 cláusulas de test retenido de 18 plantillas no vistas y 40 de validación de 8 plantillas no vistas, semillas 42, 43 y 44, `temperature=0.6`, `max_new_tokens=1024`:

| Metrica | Base Ministral 3 8B | GRPO 1 etapa (r=16) | GRPO 4-a-1 sin emparejar | SFT+GRPO rango 64 previo | Litil Clause Redliner (r=32) |
|---|---:|---:|---:|---:|---:|
| Test retenido, tasa estricta 4 puertas (media 3 semillas) | 0,0000 (0/270) | 0,1111 (30/270) | 0,0481 (13/270) | 0,4963 (134/270) | 0,6926 (187/270) |
| Semilla 42 / 43 / 44 en test | 0,0000 / 0,0000 / 0,0000 | n/a | n/a | n/a | 0,6778 / 0,6778 / 0,7222 |
| Puerta 1, ratio de edición quirúrgica [0,12, 0,38] | 0,2037 | n/a | n/a | n/a | 1,0000 |
| Puerta 2, preservación de anclajes de contexto | 0,9333 | n/a | n/a | n/a | 0,9556 |
| Puerta 3, solo `redlined_clause` con las 3 trampas | 0,3333 | n/a | n/a | 0,5148 | 0,6926 |
| Puerta 4, JSON sin delimitadores y prosa íntegra | 0,0000 | n/a | 0,0926 | 1,0000 | 1,0000 |
| Ratio medio de edición de palabras (objetivo 0,12-0,38) | 0,6513 | n/a | n/a | n/a | 0,2293 |
| Recompensa modelada media | 0,2724 | n/a | n/a | 0,8861 | 0,9442 |
| `MSA_AUTORENEWAL_AND_PRICE_ESCALATION` (54 rollouts) | 0,0000 | n/a | n/a | n/a | 0,8333 (45/54) |
| `DPA_SUBPROCESSOR_AND_BREACH` (54 rollouts) | 0,0000 | n/a | n/a | 0,0000 | 0,8148 (44/54) |
| `NDA_RESIDUALS_AND_SURVIVAL` (54 rollouts) | 0,0000 | n/a | n/a | n/a | 0,7778 (42/54) |
| `LIABILITY_CAP_AND_SUPERCAP` (54 rollouts) | 0,0000 | n/a | n/a | n/a | 0,6667 (36/54) |
| `AI_ZDR_AND_WEIGHTS_LICENSE` (54 rollouts) | 0,0000 | n/a | n/a | n/a | 0,3704 (20/54) |
| Validación de plantillas no vistas (120 rollouts) | 0,0000 (0/120) | n/a | n/a | 0,4417 (53/120) | 0,6500 (78/120) |
| No regresión de capacidad general (20 prompts, T=0.0) | 0,9000 (18/20) | n/a | n/a | n/a | 0,8500 (17/20) |

El autor reporta un intervalo de confianza bootstrap del 95 % frente al base de [+0,6037, +0,7815] y significación McNemar de p = 1,01958e-56 frente al base y p = 6,07339e-08 frente a la iteración previa de 0,4963. El SFT de la etapa 1 por sí solo alcanza 0,5500 en validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como adaptador sobre un modelo de 8B en BF16, se requiere cargar el base completo; en BF16 serían necesarios aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el autor evalúa en una NVIDIA H200. Para el entrenamiento del adaptador reporta 6 minutos en una sola H200.
- Cabe en GPU de consumo: no se detalla, pero un modelo de 8B en cuantización de 4 bits podría caber en GPUs de consumo con 8-12 GB de VRAM; el adaptador en safetensors ocupa 0,2 GB.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base Ministral 3 8B junto con el adaptador mediante la librería `peft`; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litil Clause Redliner (Ministral 3 8B) | 8B + LoRA r=32 | no disponible | 0,6926 en test retenido (4 puertas) | apache-2.0 | Hugging Face, adaptador PEFT |
| Ministral 3 8B Instruct (base) | 8B | no disponible | 0,0000 en test retenido | licencia Mistral (no especificada en la información) | Hugging Face |
| Iteración previa SFT+GRPO rango 64 | 8B + LoRA r=64 | no disponible | 0,4963 en test retenido | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (redacción de cláusulas legales) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado en castellano ni en otros idiomas.
- La tarea está acotada a cláusulas comerciales con playbook de counsel y ventana de edición [0,12, 0,38]; fuera de ese dominio el comportamiento no está garantizado.
- El rendimiento en la familia `AI_ZDR_AND_WEIGHTS_LICENSE` es bajo (0,3704), por lo que no es fiable para cláusulas de licencia de pesos y ZDR en IA.
- Riesgo de alucinación jurídica: el modelo genera un `rationale` que puede no reflejar fielmente la regla del playbook; requiere revisión humana en producción.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Ministral 3 8B tiene su propia licencia que debe verificarse por separado.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Solo 7 descargas y 0 likes en el momento de la ficha; ecosistema de validación muy limitado.
- No se documenta soporte de tool calling, agentes ni visión activa, aunque el base incluya torre Pixtral congelada.
- El adaptador requiere el modelo base exacto (`Ministral-3-8B-Instruct-2512-BF16`); no es un modelo autónomo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/narcolepticchicken/litil-clause-redliner-ministral-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/narcolepticchicken/litil-clause-redliner-ministral-data
- Writeup técnico: https://narcolepticchicken-litil-halo-writeups.static.hf.space/ft-mistral.html
- Aplicación en vivo: https://carveout.lovable.app
- Repositorio Halo: https://github.com/whitecircle/halo
