# mseo3/klear8b-planswap-pcdpo-r1big-v1-s75

## Resumen

klear8b-planswap-pcdpo-r1big-v1-s75 es un ajuste fino por DPO de contraste de planes (plan-contrast DPO, abreviado pcdpo) sobre el modelo klear8b, un transformer denso de 8.190.735.360 parametros derivado de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo parte de un checkpoint intermedio (klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800) y aplica una etapa de preferencia orientada a que el modelo respete el plan que se le indica, en lugar de derivar hacia un plan alternativo.

La innovacion concreta de esta version es el uso de pares contrastivos de plan: para un mismo cuerpo de respuesta verificado por un juez, se presenta como elegido (chosen) bajo el plan que efectivamente sigue y como rechazado (rejected) bajo un plan de contraste. Se entrenaron 5.427 pares durante 75 pasos con beta 2.0, learning rate constante de 1e-6 y 32 pares por paso, sin termino KL. El resultado es un modelo de 8B orientado a tareas de planificacion y ejecucion estructurada de agentes.

Es relevante ahora porque ejemplifica una linea de trabajo emergente: el alineamiento no sobre respuestas sueltas, sino sobre la coherencia entre un plan declarado y la ejecucion posterior. Esto ataca directamente el fallo tipico de los agentes LLM, que anuncian un plan y luego lo abandonan a mitad de trayectoria. El contexto, los idiomas y los benchmarks no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3 con 8.190 millones de parametros. El checkpoint publicado es el resultado de una etapa de DPO de contraste de planes aplicada sobre el modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez acumula etapas previas de SFT y formateo de planes. El entrenamiento se realizo con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh en modo replay de agente con respuesta fija) sobre 4 GPU H200 en configuracion brewster.

Los datos de preferencia son 5.427 pares construidos a partir del dataset privado klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d). Cada par enfrenta el mismo cuerpo de respuesta verificado por un juez bajo el plan que realmente sigue (elegido) frente al mismo cuerpo bajo un plan de contraste (rechazado). La perdida cubre el cuerpo completo mas su marcador de fin. Hiperparametros: beta 2.0, learning rate 1e-6 constante, normalizacion plan_dpo_norm=mean, tokens plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoca equivalente a 169 pasos, de los cuales se publican los primeros 75. Los pesos se fusionaron de FSDP a Hugging Face en CPU con verl.model_merger en bf16 exacto y se publica un MANIFEST.md5 con el checksum de cada fichero.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3 de 8B.
- Planificacion estructurada: el modelo esta entrenado para adherirse al plan que se le especifica y no desviarse hacia alternativas.
- Ejecucion de agentes con formato de plan explicito y marcadores de fin de cuerpo.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card, pero plausible por herencia de Qwen3; no confirmado.
- Razonamiento multi-paso: el objetivo del entrenamiento pcdpo es precisamente mantener coherencia entre plan y pasos.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados.

## Casos de uso

- Agentes de planificacion con plan fijado por el orquestador: el modelo recibe un plan concreto y debe ejecutarlo sin sustituirlo por otro; el entrenamiento pcdpo penaliza precisamente esa sustitucion, lo que lo hace adecuado para pipelines donde el plan lo decide un sistema externo.
- Ejecucion de tareas multi-paso en entornos con herramientas: al mantener el cuerpo de respuesta alineado con el plan declarado, reduce el riesgo de que el agente abandone pasos intermedios.
- Generacion de trazas de razonamiento auditables: el formato de plan con marcador de fin de cuerpo facilita el parseo y la verificacion automatica de que la respuesta sigue el plan.
- Evaluacion de adherencia a instrucciones estructuradas: util como modelo de referencia para medir si otros modelos respetan planes impuestos.
- Sustitucion de planes en pipelines de investigacion: el modelo puede usarse para estudiar como varia la ejecucion cuando se cambia el plan manteniendo el cuerpo, dado que fue entrenado con ese tipo de pares.
- Fine-tuning posterior sobre dominios especificos: al ser un checkpoint intermedio de 8B con licencia Apache 2.0, sirve como base para SFT adicional en tareas de agente.
- Prototipado en investigacion de alineamiento: la receta pcdpo es replicable y el checkpoint permite comparar con el modelo base sin la etapa DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 18-20 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones por tamano, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, H200 para entrenamiento o inferencia en bf16 sin cuantizar; el entrenamiento se realizo en 4x H200.
- Consumer GPU: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF; el checkpoint se publica en safetensors bf16, por lo que la conversion a GGUF corre a cargo del usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-r1big-v1-s75 | 8,19B | no disponible | Apache 2.0 | DPO de contraste de planes sobre base Qwen3 |
| Qwen3 8B (base de la familia) | ~8B | no disponible en esta ficha | Apache 2.0 | Modelo generalista; sin la etapa pcdpo |
| Modelos de agente de 7-8B (p. ej. variantes SFT de Qwen/Llama) | 7-8B | variable | variable | No hay datos de rendimiento comparables en la informacion disponible |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion con 22 descargas y 1 like: sin validacion externa ni benchmarks publicados.
- Riesgo de alucinacion: no evaluado; el entrenamiento DPO no elimina el riesgo de contenidos incorrectos.
- La adherencia al plan puede derivar en respuestas rigidas o en rechazo a replanificar cuando el plan inicial es erroneo.
- Idiomas soportados y longitud de contexto no documentados; no asumir cobertura multilingue.
- El dataset de preferencia es privado y no reproducible; la receta descrita no permite auditar la calidad de los pares.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El checkpoint corresponde al paso 75 de 169; puede no ser el punto optimo de la curva de entrenamiento.
- Verificar los checksums del MANIFEST.md5 antes de usar los pesos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-r1big-v1-s75
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de referencia (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
