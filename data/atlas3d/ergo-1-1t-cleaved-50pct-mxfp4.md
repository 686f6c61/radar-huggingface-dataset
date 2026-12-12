# Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4

## Resumen

Ergo-1.1T-Cleaved-50pct-MXFP4 es un checkpoint derivado de `Amazon-FMR/Ergo`, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Amazon FMR. Este checkpoint concreto, publicado por Atlas3D, aplica una poda física del 50 % de los expertos enrutadores (de 256 a 128 por capa) sobre las 63 capas MoE del modelo original, y cuantiza los pesos a MXFP4 (aproximadamente 4 bits en formato microscaling). El resultado es un modelo de 564.252.925.824 parámetros totales (frente al billón aproximado del original) con un payload de pesos de 338,10 GB repartido en 65 shards safetensors.

El problema que aborda es el coste de despliegue del Ergo original: reducir a la mitad los expertos enrutadores y cuantizar a MXFP4 busca hacer viable el servicio en clústeres de 4 a 8 GPUs de gama alta (H200, B200, B300, H100), manteniendo el comportamiento de las capas densas y de los expertos conservados. La model card es inusualmente explícita sobre el alcance de la validación: la paridad de pesos se ha medido en una sola capa MoE real (L31) y mediante tests sintéticos, pero no se ha ejecutado una pasada completa de 64 capas sobre el checkpoint repackado ni un servicio real con vLLM o SGLang.

La relevancia actual radica en su enfoque metodológico: separa afirmaciones falsables (checksums, conteos de tensores, paridad de slicing) de decisiones de ingeniería no falsables (estrategia de poda, ausencia de fine-tuning de recuperación), y documenta la degradación medida en prosa (KLD de 1,30393, precisión next-token del 43,59 % frente al 66,23 % original). Es, por tanto, un artefacto de investigación sobre compresión de MoE más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 64 capas, 63 capas MoE |
| Parametros totales | 564.252.925.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base se asocia a tareas de 1M tokens según la model card, sin confirmación en este checkpoint) |
| Tipos de cuantizacion | MXFP4 (8-bit en tags, microscaling de 4 bits); sin otras variantes publicadas en este repo |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors (65 shards, 1.275 tensores) |

## Arquitectura y entrenamiento

El modelo base `Amazon-FMR/Ergo` es un transformer MoE con 64 capas, de las cuales 63 son capas MoE (L1..L63) y una es densa. Este checkpoint no reentrena ni hace fine-tuning: parte de la revisión `5700ec7df58ec686f71aff5705e640c03aa530f9` del modelo original y aplica una poda física de expertos. La única diferencia en `config.json` respecto al upstream es `num_experts: 256 -> 128`, según la afirmación falsable declarada por el autor. La selección de expertos se realizó con la estrategia `low_orth_cm`, que prioriza la retención de capacidades de código y matemáticas sobre prosa; se conservan 128 expertos por capa y se descartan 128 disjuntos, con conjuntos estrictamente ascendentes y sin solapamiento en las 63 capas MoE.

No hay recuperación mediante fine-tuning tras la poda, ni RLHF ni DPO adicionales en este checkpoint. La innovación técnica principal es la separación entre poda en tiempo de ejecución (runtime `mask_router` al 50 %) y repackado físico de los shards: el autor verifica que el slicing físico reproduce el enmascaramiento en runtime con `max_abs_diff` de 0,0 y coincidencia top-k de 128/128 en la capa L31 (16 tokens, 69/128 expertos activos conservados) y en tests sintéticos multi-shard. La procedencia de la poda se guarda en `cleave_manifest.json` (no en `config.json` ni en las cabeceras safetensors), una decisión de compatibilidad de esquema. La cuantización a MXFP4 se aplica sobre los pesos podados, dando el total de 338.102.943.232 bytes.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation` y tag `conversational`.
- Razonamiento y generación de código: el tag `coding` y la estrategia de poda orientada a Code+Math indican que la retención de capacidades de programación fue un objetivo explícito.
- Capacidades matemáticas: incluidas en el conjunto de anclas de evaluación Code+Math (4.862 tokens de diagnóstico).
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card advierte que los guardrails agénticos pueden cambiar tras la eliminación del 50 % de expertos.
- Capacidades multilingües: limitadas a inglés (`language: en`); no se ha evaluado en dominios no ingleses.
- Modo thinking: no disponible (no se mencionan etiquetas think en la información proporcionada).
- Visión y audio: no disponible.

## Casos de uso

- Investigación en compresión de MoE: servir como checkpoint de referencia para reproducir y auditar la metodología de poda `low_orth_cm` al 50 % y la paridad entre slicing físico y `mask_router` en runtime, usando `cleave_manifest.json` y `SHA256SUMS.txt` como base de verificación.
- Evaluación de cuantización MXFP4 en modelos de gran escala: comparar la degradación medida (KLD de 0,08776 en Code+Math, 1,30393 en prosa) con otras estrategias de cuantización sobre el mismo modelo base, siempre que se disponga de la infraestructura de 4 a 8 GPUs.
- Generación de código asistida en pipelines internos: el sesgo de retención hacia Code+Math (precisión next-token del 62,61 % en el conjunto de anclas) lo hace adecuado para tareas de autocompletado y generación de fragmentos en inglés, con revisión humana obligatoria por la ausencia de evaluación en SWE-bench.
- Experimentos de serving distribuido: validar el arranque de `vllm serve` (imagen `vllm/vllm-openai:amazon-fmr-ergo`, PR #71117) y `sglang.launch_server` (PR #54467) en configuraciones TP4/EP4 sobre 4× H200/B200/B300 o TP8/EP8 sobre 8× H100, un escenario que el autor declara explícitamente no probado.
- Estudio de degradación por poda sin recuperación: usar la caída documentada en prosa (de 66,23 % a 43,59 % de precisión next-token) como caso de control para investigar técnicas de recuperación mediante fine-tuning ligero.
- Docencia y divulgación sobre licencias de pesos abiertos: analizar las implicaciones de la `amazon-ergo-open-weight-license` en un artefacto derivado, dado que `LICENSE.md` es byte-idéntico al upstream según los checksums declarados.

## Benchmarks y rendimiento

Los datos disponibles son métricas de diagnóstico internas del autor, medidas con `mask_router` al 50 % sobre el modelo base `Amazon-FMR/Ergo`, no sobre el checkpoint repackado. No son comparables con benchmarks estándar.

| Metrica | Valor medido | Notas |
|---|---|---|
| Code+Math KLD (held-out) | 0,08776 | 240 anclas de diagnóstico, 4.862 tokens Code+Math |
| Code+Math next-token accuracy | 62,61 % | mismo conjunto |
| Prose KLD (held-out) | 1,30393 | 2.076 tokens de prosa |
| Prose next-token accuracy | 43,59 % | frente a 66,23 % del modelo sin podar |
| Micro-eval (24 prompts, greedy 16 tokens) | 23/24 | 12 Code+Math, 12 Prose |
| Paridad de slicing físico (L31) | max_abs_diff 0,0; top-k 128/128 | 16 tokens, 69/128 expertos activos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, SWE-bench, Terminal-Bench) en la información disponible. El autor declara explícitamente que este checkpoint no ha sido evaluado en SWE-bench, Terminal-Bench, tareas de contexto largo de 1M tokens, dominios no ingleses ni el Frontier Model Safety Framework de Amazon.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de pesos es de 338,10 GB en MXFP4; el total en memoria debe sumar pesos más caché KV, cuyo tamaño no está documentado en la información disponible.
- GPU recomendadas según el autor: 4× H200, 4× B200 o 4× B300 en TP4/EP4; 8× H100 de 80 GB en TP8/EP8. Estas configuraciones están declaradas como no probadas en este repositorio.
- Consumer GPU: no cabe en ninguna GPU de consumo actual; el tamaño mínimo viable exige un clúster multi-GPU de gama alta.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:amazon-fmr-ergo`, PR #71117) y SGLang (PR #54467). No hay soporte documentado para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible; no se han publicado mediciones de rendimiento en serving.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Estado de validacion |
|---|---|---|---|---|---|
| Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4 | 564.252.925.824 | no disponible | amazon-ergo-open-weight-license | safetensors MXFP4 | Paridad en 1 capa real y tests sinteticos; serving sin probar |
| Amazon-FMR/Ergo (base) | no disponible (aprox. 1,1T segun el nombre del checkpoint) | no disponible | amazon-ergo-open-weight-license | safetensors | Modelo upstream de referencia |
| Alternativas de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Degradación medida en prosa sin recuperación: KLD de 1,30393 y caída de precisión next-token del 66,23 % al 43,59 %. No usar para tareas de generación de prosa de calidad sin evaluación propia.
- Validación incompleta: no se ha ejecutado una pasada completa de 64 capas sobre el checkpoint repackado; la paridad solo se midió en la capa L31 y en tests sintéticos. El propio autor marca `certifies_zero_unknowns: false`.
- Serving no probado: el arranque de vLLM y SGLang en 4× H200/B200/B300 y 8× H100, así como el ajuste de VRAM y caché KV, están declarados como no testeados.
- Sin evaluación de seguridad: no se ha aplicado el Frontier Model Safety Framework de Amazon; el comportamiento de rechazo y los guardrails agénticos pueden haber cambiado tras eliminar el 50 % de expertos.
- Idiomas: solo inglés; sin evaluación en dominios no ingleses.
- Contexto largo: no evaluado en tareas de 1M tokens, pese a la asociación del modelo base con esa ventana.
- Riesgo de alucinación: no cuantificado en la información disponible; la poda sin fine-tuning de recuperación incrementa el riesgo en dominios fuera de Code+Math.
- Licencia: `amazon-ergo-open-weight-license` (license: other); es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la información proporcionada.
- Integridad de checksums: `SHA256SUMS.txt` incluye una entrada para un `README.md` anterior; editar la documentación sin regenerar el fichero deja ese digest desactualizado, aunque los 65 shards y los 10 ficheros companion permanecen intactos.
- Procedencia de la poda en fichero separado: `cleave_manifest.json` contiene los expertos conservados por capa; las herramientas que solo lean `config.json` no verán el detalle de la poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio de tests de repackado (referenciado en la model card): `Atlas3D/ergo-1t-cleave-atlas` (ruta del repositorio no disponible como URL completa en la información proporcionada)
- vLLM PR #71117 (imagen `vllm/vllm-openai:amazon-fmr-ergo`): no disponible como URL en la información proporcionada
- SGLang PR #54467: no disponible como URL en la información proporcionada
