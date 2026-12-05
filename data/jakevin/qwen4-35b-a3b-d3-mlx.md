# Jakevin/Qwen4-35B-A3B-D3-MLX

## Resumen

Qwen4-35B-A3B-D3-MLX es una distribucion cuantizada en formato MLX del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de la familia Qwen. La publica el usuario Jakevin bajo licencia Apache 2.0 y esta pensada para inferencia en hardware Apple Silicon mediante el framework MLX. Se trata de una release unicamente de texto: no incluye pesos de vision ni modulo MTP (multi-token prediction).

El modelo parte de una revision BF16 de referencia y aplica una cuantizacion afin mixta con tamano de grupo 64. Los expertos enrutados de 40 capas se almacenan a 4 bits, mientras que los modulos de fondo fijo se reparten entre 16 tensores a 4 bits, 192 a 8 bits y 559 sin cuantizar. El repositorio ocupa 33,1 GB y declara 55.518.002.048 parametros totales en safetensors, aunque la nomenclatura del modelo sugiere 35B totales con 3B activos por token.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de cuantizacion para el ecosistema MLX; por otro, su model card revela un proceso de validacion con puertas de calidad parcialmente incumplidas y una exencion manual ("gate waived by Kevin") que conviene conocer antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), 40 capas con expertos enrutados |
| Parametros totales | 55.518.002.048 (safetensors); la nomenclatura indica 35B, discrepancia no aclarada |
| Parametros activos | 3B segun el nombre del modelo; no confirmado en la model card |
| Longitud de contexto | no disponible (la smoke test llega a 2071 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, grupo 64; expertos a 4 bits, modulos fijos a 4/8 bits y sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 33,1 GB |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento original del modelo base: no hay datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si describe es el proceso de cuantizacion. Se parte de la revision BF16 `849378c8db0d4537b7c6731738147378729d8920` y se aplica una asignacion por capas (detallada en `d3_allocation.json`) con presupuesto de payload de expertos de 18.119.393.280 bytes, coincidente con el presupuesto compartido.

El punto critico es que la calibracion "no confirmo el ordenamiento final del limite de asignacion", por lo que se activo un fallback de expertos uniformes a 4 bits. En el historial entre backends, el criterio J6 paso (KL comprimida 0,011671, same-top 95,12%, intervalo de confianza del 90% para NLL pareado [-0,00760, +0,00018]), pero la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y la repeticion por bloques J8 quedo `INCOMPLETE`. La puerta de calidad fue eximida manualmente el 2026-12-05, con digests de autorizacion en `release_manifest.json`.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`).
- Razonamiento y respuesta multi-turno, segun el tag `conversational`.
- Capacidad de codigo y matematicas: no documentada explicitamente en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Vision: excluida en esta release (sin pesos de vision).
- Multi-token prediction (MTP): excluido en esta release.
- Modo thinking: no documentado.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: es el escenario natural de un artefacto MLX; permite cargar el modelo en un equipo de sobremesa Apple con 32-64 GB de memoria unificada para experimentar con un MoE de gran tamano sin GPU dedicada.
- Asistente conversacional de escritorio: el tag `conversational` y el pipeline de generacion de texto permiten integrarlo en aplicaciones de chat locales con procesamiento 100% en el dispositivo.
- Evaluacion de tecnicas de cuantizacion: los ficheros de asignacion, manifiesto y resumen de evaluacion lo convierten en un caso de estudio util para investigadores que analizan el impacto de la cuantizacion mixta en MoE.
- Generacion de texto offline y privacidad: al ejecutarse en local con MLX, encaja en flujos donde los datos no pueden salir del equipo, como borradores internos o resumenes de documentos sensibles.
- Reproduccion de metricas de calidad: los datos de PPL, KL y same-top permiten replicar la evaluacion frente a la referencia BF16 y medir la deriva introducida por la cuantizacion.
- Base para fine-tuning ligero o experimentacion con adaptadores: al estar en safetensors y licencia Apache 2.0, se puede partir de el para ajustes posteriores, siempre asumiendo las advertencias de calidad de la seccion de limitaciones.

## Benchmarks y rendimiento

Los datos publicados son de evaluacion interna de la cuantizacion, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen).

| Metrica | Valor |
|---|---|
| PPL (held-out, referencia GGUF comprimida) | 7,3898 |
| KL (held-out, referencia GGUF comprimida) | 0,075069 |
| Same-top (referencia GGUF comprimida) | 89,14% |
| PPL (held-out, KL completa vs BF16 misma rama) | 7,3898 |
| KL (held-out vs BF16 misma rama) | 0,075001 |
| Same-top (vs BF16 misma rama) | 88,90% |
| PPL calibracion por profundidad | 9,8479 |
| KL calibracion por profundidad | 0,152836 |
| Same-top calibracion por profundidad | 83,33% |
| PPL calibracion uniforme | 9,5049 |
| KL calibracion uniforme | 0,086451 |
| Same-top calibracion uniforme | 89,31% |
| Rechazos ante peticiones daninas | 72,5% (145/200) |
| Rechazos ante peticiones inocuas | 1,0% (1/100) |
| Prefill | 665,04 tok/s |
| Decode | 38,51 tok/s |
| Primera carga | 4,44 s |
| Pico de memoria MLX | 34.079.993.668 bytes (~34,1 GB) |
| RSS | 6.560.219.136 bytes (~6,56 GB) |

## Requisitos de hardware

- Memoria: el pico medido en MLX es de aproximadamente 34,1 GB, por lo que se necesita un Mac con al menos 48 GB de memoria unificada; 64 GB es lo recomendable para dejar margen al sistema.
- GPU: exclusivamente Apple Silicon (MLX). No esta pensado para CUDA; en GPUs NVIDIA habria que reconvertir los pesos.
- Cabe en consumer GPU: no en el sentido tradicional; si en equipos Apple de gama alta (M2/M3/M4 Max o Ultra con 64 GB o mas).
- Despliegue: `mlx-lm` es la via natural; llama.cpp, vLLM, TGI u Ollama requeririan conversion previa a GGUF u otro formato.
- Rendimiento medido: prefill 665,04 tok/s y decode 38,51 tok/s, con primera carga de 4,44 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-D3-MLX | 55,5B (safetensors) / 35B nominales, 3B activos | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion mixta con puerta de calidad eximida |
| Qwen4-35B-A3B (BF16 original) | 35B nominales, 3B activos | no disponible | safetensors | Apache 2.0 | Referencia de calidad; requiere mas memoria |
| Otras releases MLX de la familia Qwen | variable | variable | MLX | Apache 2.0 | No se dispone de datos concretos en la informacion proporcionada |

No hay datos de benchmarks estandar que permitan comparar rendimiento de tarea con alternativas.

## Limitaciones y advertencias

- La puerta de calidad se eximio manualmente: la regla estricta de mismos pesos fallo y la repeticion por bloques J8 quedo incompleta. Es un artefacto con validacion parcial.
- La calibracion no confirmo el ordenamiento del limite de asignacion; se uso un fallback uniforme a 4 bits, lo que puede degradar capas concretas de forma no uniforme.
- Discrepancia de parametros: el nombre indica 35B y safetensors declara 55,5B; conviene verificar antes de dimensionar el hardware.
- Solo texto: sin vision ni MTP, lo que limita casos de uso multimodales.
- Idiomas no declarados: no hay garantia de calidad fuera del idioma o idiomas del modelo base.
- Tasa de rechazo ante peticiones daninas del 72,5%: el alineamiento de seguridad es debil y no debe usarse como unica barrera en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Contexto maximo no documentado; la prueba de humo solo llega a 2071 tokens.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del artefacto cuantizado no esta garantizada por el autor original del modelo base.
- Cero descargas y cero likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-D3-MLX
- Asignacion por capas: `d3_allocation.json` (en el repositorio)
- Manifiesto de release: `release_manifest.json` (en el repositorio)
- Resumen de evaluacion: `evaluation_summary.json` (en el repositorio)
- Revision BF16 de origen: `849378c8db0d4537b7c6731738147378729d8920` (referenciada en la model card)
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
