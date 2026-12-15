# HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2

## Resumen

RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2 es un derivado de cuantizacion NVFP4 del modelo Qwen4 35B-A3B, publicado por HostedPower sobre el checkpoint de RadixArk. El modelo mantiene intacto el cuerpo cuantizado en NVFP4 (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) y sustituye unicamente la cabeza de salida (lm_head) en BF16 mediante una fusion determinista de la LoRA multilingual de LPFchan, version v3.2, con rango 37, alpha 37 y escala 1.0. El unico tensor modificado es `lm_head.weight`, con forma `[248320, 2048]` y dtype BF16, reescrito en el shard `model-00010-of-00011.safetensors`.

El objetivo del derivado es mitigar la mezcla indeseada de idiomas (language leakage) en la generacion, sin alterar el resto del checkpoint ni recuantizar el cuerpo del modelo. Es relevante porque demuestra un patron de personalizacion quirurgica de modelos cuantizados: se puede ajustar el comportamiento linguistico modificando solo la cabeza de salida, manteniendo la integridad byte a byte del resto de los 21.229 tensores del shard reescrito y de todos los demas ficheros del artefacto base.

El modelo esta pensado para despliegue con vLLM sobre GPU Blackwell (verificado en NVIDIA RTX PRO 6000 Blackwell) y conserva la licencia Apache-2.0 del checkpoint original. No es un modelo BF16 completo: el cuerpo sigue cuantizado en NVFP4 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts), cuerpo cuantizado en NVFP4, cabeza de salida en BF16 |
| Parametros totales | 35B (segun nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (cuerpo) + BF16 (lm_head); etiquetado como 8-bit en metadatos |
| Idiomas soportados | no disponible (etiqueta multilingual, sin listado explicito) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards; shard modificado: model-00010-of-00011.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE (mixture of experts) de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El cuerpo del modelo esta cuantizado en NVFP4 mediante ModelOpt, mientras que la cabeza de salida (`lm_head.weight`, forma `[248320, 2048]`) permanece en BF16. El vocabulario implicito de la cabeza es de 248.320 tokens.

El entrenamiento del modelo base Qwen4 no se detalla en la informacion disponible. La modificacion de este derivado consiste en una fusion determinista de la LoRA multilingual de LPFchan v3.2 sobre la cabeza de salida, con la formula `new_lm_head = BF16(float32(base_lm_head) + 1.0 * (float32(B) @ float32(A)))`, donde el multiplicador efectivo `alpha / rank = 37 / 37 = 1.0`. No se recuantiza el cuerpo ni se modifica ningun otro tensor: los otros 21.229 tensores del shard reescrito son identicos byte a byte a la revision fijada de RadixArk (`b5e5f103d0413640b83981af5b9cb932fd0e6d53`). La configuracion, tokenizer, procesadores y demas ficheros se conservan del artefacto base.

## Capacidades

- Generacion de texto y razonamiento en arquitectura MoE con activacion dispersa (3B activos de 35B totales).
- Capacidad multimodal de entrada imagen-texto, segun el pipeline declarado `image-text-to-text`.
- Soporte multilingue con mitigacion de mezcla de idiomas mediante la cabeza de salida ajustada (LoRA multilingual v3.2).
- Compatibilidad con runtime Qwen4 y despliegue en vLLM con `--trust-remote-code`.
- Capacidades heredadas del modelo base Qwen4 (codigo, matematicas, tool calling, agentes) no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Servicio de generacion de texto multilingue en produccion: el derivado reduce la mezcla de idiomas en la salida gracias a la cabeza ajustada, y puede servirse con vLLM fijando una revision inmutable del repositorio para garantizar reproducibilidad.
- Despliegue en GPU Blackwell con cuantizacion NVFP4: el cuerpo NVFP4 reduce el footprint de memoria frente a BF16, permitiendo servir un MoE de 35B en hardware de una sola GPU de gama profesional (verificado en RTX PRO 6000 Blackwell).
- Aplicaciones de vision-lenguaje: al declarar pipeline `image-text-to-text`, el modelo puede usarse en tareas de descripcion de imagenes o respuesta a preguntas visuales, siempre que el runtime Qwen4 y los procesadores del checkpoint base esten disponibles.
- Pipelines de inferencia con requisitos de estabilidad: el autor reporta 772 peticiones exitosas, 309.286 tokens de salida y 75.381 tokens de prompt sin errores, abortos, OOM ni reinicios, lo que respalda su uso en servicios con cargas sostenidas.
- Evaluacion comparativa de tecnicas de ajuste de cabeza de salida: el derivado sirve como referencia reproducible (hashes SHA-256 publicados) para estudiar el impacto de modificar solo `lm_head` en modelos cuantizados.
- Integracion en entornos con licencia permisiva: al conservar Apache-2.0, puede incorporarse en productos comerciales respetando las condiciones de la licencia y las consideraciones de los modelos upstream.
- Auditoria de integridad de artefactos: el manifiesto `derivation-manifest.json` y los hashes publicados permiten verificar la provenance del checkpoint en cadenas de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son de estabilidad en servicio: 772 peticiones exitosas, 309.286 tokens de salida generados a partir de 75.381 tokens de prompt, 450 finalizaciones naturales por `stop` y 322 finalizaciones esperadas por `length`, con cero errores de peticion, abortos, paradas por repeticion, OOM, GPU Xids, muertes de motor o reinicios. Estas metricas validan integridad y estabilidad, no calidad por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 46,9 GB en safetensors; el cuerpo NVFP4 reduce el peso respecto a BF16, pero no se proporciona una cifra de VRAM de inferencia.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sistema en el que el autor verifico el artefacto y realizo las pruebas de servicio). No se documentan otras GPU.
- Cabe en consumer GPU: no disponible; no se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue: vLLM, con el comando `vllm serve HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2 --revision <immutable-hub-commit> --trust-remote-code`. Requiere runtime y manejo de tokenizer compatibles con Qwen4.
- Latencia y throughput estimados: no disponibles. Los flags de runtime, tamano de contexto, formato de KV-cache, decodificacion especulativa y muestreo quedan como decisiones de despliegue no prescritas por el derivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2 | 35B totales / 3B activos (sin verificar) | no disponible | NVFP4 + BF16 (lm_head) | apache-2.0 | Derivado con cabeza multilingue ajustada |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (sin verificar) | no disponible | NVFP4 | no disponible en la informacion | Checkpoint base sin ajuste de cabeza |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible | no disponible | LoRA (adaptador) | no disponible en la informacion | Adaptador de cabeza de salida, rango 37, alpha 37 |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El derivado hereda las capacidades, limitaciones y riesgos del modelo base Qwen4 y de la cuantizacion de RadixArk; no se documentan sesgos especificos.
- La cabeza de salida ajustada puede cambiar la seleccion de tokens en tareas mas alla de la seleccion de idioma, no solo en el idioma; hay que validar correccion, seguridad, tool use, salida estructurada y comportamiento en contexto largo antes de desplegar.
- El autor declara explicitamente que las mediciones no prueban que la mezcla de idiomas sea imposible ni que el derivado sea universalmente mejor en todos los idiomas o tareas; se recomienda evaluarlo con prompts y ajustes de muestreo propios.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias generales de modelos generativos.
- Limitaciones de contexto e idioma: la longitud de contexto y el listado de idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache-2.0 en el repositorio, pero se recomienda revisar las paginas del modelo base y del adaptador upstream por consideraciones adicionales de uso.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No es un modelo BF16 completo; el cuerpo sigue cuantizado en NVFP4 y no se recuantiza.
- En produccion con vLLM se recomienda fijar una revision inmutable del repositorio en lugar de seguir `main` implicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Adaptador LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Perfil del autor del checkpoint base: https://huggingface.co/RadixArk
- Perfil del autor del adaptador: https://huggingface.co/LPFchan
- Hosted Power: https://www.hosted-power.com/
- Manifiesto de derivacion: https://huggingface.co/HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2/blob/main/derivation-manifest.json
