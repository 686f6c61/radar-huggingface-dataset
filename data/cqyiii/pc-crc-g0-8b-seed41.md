# Cqyiii/PC-CRC-G0-8B-seed41

## Resumen

PC-CRC-G0-8B-seed41 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, publicado por el autor Cqyiii dentro del proyecto Tail-CRC. No se trata de un modelo de lenguaje completo e independiente, sino de un solver congelado (etapa G0, semilla 41) entrenado para razonamiento matematico bajo un presupuesto de tokens estricto. Forma parte de la investigacion descrita en el paper "Decoupling Solving from Abstention: Single-Rollout Conformal Risk Control for Hard-Budget LLM Reasoning" de Qianyi Chen y Bo Li (arXiv:2611.31065).

La propuesta metodologica, denominada Solve-then-Calibrate, separa dos problemas que habitualmente se abordan de forma conjunta: aprender a resolver problemas bajo un limite duro de tokens y decidir si se debe entregar una respuesta ya completada. El solver se entrena con ExtBF-GRPO y recompensas binarias verificables; una vez congelados sus pesos, el mecanismo Tail-CRC calcula una puntuacion de sorpresa sobre la respuesta (media de los mayores ⌈L/10⌉ surprisales de token, `tail10_nll`) y aplica un umbral ajustado sobre familias de calibracion reservadas. Solo se entrega la respuesta si la puntuacion cae por debajo del umbral, controlando asi la probabilidad marginal de enviar una respuesta incorrecta.

El interes de esta publicacion es fundamentalmente de investigacion: ofrece un artefacto reproducible (adaptador congelado en el paso 50, verificacion criptografica y codigo de reproduccion) para estudiar control de riesgo conformal en razonamiento con presupuesto acotado. El repositorio pesa 0,7 GB y contiene unicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (presupuesto de entrenamiento de 4096 tokens con cierre en el token 2048) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout PEFT; 506 tensores de factores) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8 mil millones de parametros. El adaptador LoRA usa rango y alpha de 32. La exportacion mapea los factores de unembedding aprendidos sobre la proyeccion de salida, y el repositorio conserva dos representaciones: los ficheros raiz con la convencion de nombres PEFT y los ficheros bajo `original/` con los factores y la configuracion exactos de la exportacion de entrenamiento. El export original contiene 506 tensores de factores y el layout PEFT tambien 506.

El entrenamiento emplea ExtBF-GRPO con recompensa binaria y forzado externo de presupuesto: una respuesta correcta entregada obtiene 1, y una respuesta incorrecta o una no-entrega obtiene 0. Se usaron 400 familias de entrenamiento DAPO, 50 pasos de optimizador, 16 prompts y 8 rollouts por prompt, tasa de aprendizaje 1e-5 y un presupuesto de 4096 tokens con cierre en el token 2048. El paper promedia las semillas 41 y 73 dentro de cada familia; este adaptador de semilla unica no codifica el filtro de calibracion ni el estimando agrupado. Los adaptadores se entrenaron con Tinker.

## Capacidades

- Razonamiento matematico bajo presupuesto duro de tokens, con cierre forzado de la generacion en el token 2048.
- Generacion de respuestas con recompensa binaria verificable (correccion de la respuesta final).
- Produccion de senales de sorpresa por token utilizables para calibracion de riesgo (puntuacion `tail10_nll` sobre el span de respuesta).
- Integracion con el pipeline Solve-then-Calibrate: el adaptador genera, y el codigo companero decide la entrega mediante umbral conformal.
- Capacidades heredadas del modelo base Qwen3-8B (generacion de texto, codigo, matematicas, multilingue) en la medida en que el ajuste LoRA no las degrade; no se documentan evaluaciones especificas de estas capacidades para el adaptador.
- No se documenta soporte de tool calling, function calling ni modo agente especifico para este adaptador.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Investigacion en control de riesgo conformal: el adaptador sirve como solver congelado para reproducir los experimentos de Tail-CRC y ajustar umbrales de entrega sobre familias de calibracion reservadas, usando el dataset numerico de observaciones.
- Razonamiento matematico con presupuesto acotado: en entornos donde el coste por token esta limitado, el solver esta entrenado para cerrar la respuesta en el token 2048 y maximizar la probabilidad de acierto dentro de ese limite.
- Sistemas con abstención calibrada: integrado con el codigo de Tail-CRC, permite construir un pipeline que decide no entregar respuesta cuando la puntuacion de sorpresa supera el umbral, controlando la tasa marginal de respuestas incorrectas.
- Reproducibilidad y auditoria de resultados: los ficheros `verification.json` y `SHA256SUMS.txt` permiten verificar la integridad del adaptador y de la revision del modelo base, util en entornos de investigacion que exigen trazabilidad.
- Estudio de transferencia de dominio: el paper evalua la perdida de cobertura observada en transferencia, por lo que el adaptador es adecuado para medir como se degrada el control de riesgo al cambiar de dominio o de presupuesto de despliegue.
- Base para experimentos de RL con recompensas verificables: el adaptador G0 puede servir como punto de partida o linea base para comparar variantes de entrenamiento (por ejemplo, otras semillas o etapas) dentro del mismo marco.
- Analisis de portabilidad entre backends: el release documenta rutas fijadas de HF PEFT y vLLM y mediciones historicas de paridad en DEV, lo que permite estudiar diferencias de generacion entre backends de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones de paridad de serializacion y proyeccion: un MAE de log-probabilidad de token crudo de 0,00216043 sobre 32 tokens DEV para la comprobacion historica del modelo fusionado en A100, y de 0,00116661 sobre 32 tokens DEV para la carga directa PEFT historica en la semilla 41. Se mencionan ademas los excesos de riesgo DAPO para 8B y la perdida de cobertura observada en transferencia, pero sin cifras en la informacion proporcionada.

## Requisitos de hardware

- El adaptador pesa 0,7 GB; para inferencia hay que cargar ademas el modelo base Qwen3-8B completo.
- VRAM estimada: no disponible de forma explicita. Como referencia orientativa para un transformer de 8B, la carga en precision completa requiere del orden de 16 GB solo para pesos, y en cuantizacion de 4 bits del orden de 5-6 GB, mas memoria para KV cache y activaciones; estas cifras no las proporciona la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entorno historico de portabilidad uso PyTorch 2.7.1+cu128, Transformers 4.51.3 y PEFT 0.15.2 sobre A100.
- Encaje en GPU de consumo: no confirmado por el autor; depende del modelo base y de la cuantizacion elegida, no del adaptador.
- Opciones de despliegue: carga via PEFT sobre Transformers (ejemplo incluido en la model card) y rutas fijadas de vLLM documentadas en el codigo de reproduccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PC-CRC-G0-8B-seed41 | Adaptador sobre Qwen3-8B | No disponible (presupuesto de entrenamiento 4096) | LoRA + Solve-then-Calibrate (Tail-CRC) | Apache-2.0 | Hugging Face, 80 descargas |
| PC-CRC-G0-8B-seed73 | Adaptador sobre Qwen3-8B | No disponible | Misma metodologia, semilla 73 | Apache-2.0 | Hugging Face |
| PC-CRC-G0-4B-seed41 / seed73 | Adaptador sobre Qwen3.5-4B | No disponible | Misma metodologia, modelo base menor | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion proporcionada | Modelo base generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3-8B en la revision especificada (b968826d9c46dd6066d109eabc6255188de91218) junto con el adaptador.
- El adaptador de semilla unica no codifica el filtro de calibracion ni el estimando agrupado del paper; los umbrales dependen del dominio y del presupuesto de despliegue y deben ajustarse con datos de calibracion.
- El paper promedia dos semillas (41 y 73) por familia; usar una sola semilla no reproduce ese promedio.
- Entrenado con solo 50 pasos de optimizador y 400 familias DAPO, lo que limita la generalizacion fuera del dominio de razonamiento matematico contemplado.
- Riesgo de alucinacion no cuantificado para este adaptador; el mecanismo Tail-CRC esta disenado precisamente para mitigar la entrega de respuestas incorrectas, pero solo cuando se usa con el codigo de calibracion.
- Idiomas soportados no documentados; las capacidades multilingues heredadas del modelo base no han sido evaluadas para el adaptador.
- Las generaciones end-to-end pueden variar segun el renderer y el backend de inferencia; la verificacion publica es solo de serializacion y proyeccion, no de calidad de generacion.
- Uso comercial permitido por la licencia Apache-2.0, tanto del adaptador como del modelo base, pero sin garantias de idoneidad para produccion.
- Orientado a investigacion: el autor no reporta benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed41
- Paper (arXiv): https://arxiv.org/abs/2611.31065
- PDF del paper: https://arxiv.org/pdf/2611.31065
- Codigo de reproduccion de Tail-CRC: https://github.com/Cqyiiii/tail-crc
- Guia de adaptadores: https://github.com/Cqyiiii/tail-crc/blob/main/ADAPTERS.md
- Dataset numerico de observaciones: https://huggingface.co/datasets/Cqyiii/tail-crc-observations
- Modelo base Qwen3-8B (revision fijada): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Adaptador hermano (semilla 73): https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed73
- Adaptador 4B (semilla 41): https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed41
- Adaptador 4B (semilla 73): https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed73
