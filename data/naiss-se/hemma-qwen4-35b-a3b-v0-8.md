# naiss-se/hemma-qwen4-35b-a3b-v0.8

## Resumen

Hemma Qwen4-35B-A3B v0.8 es un checkpoint de post-entrenamiento en sueco del modelo `Qwen/Qwen4-35B-A3B`, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre la infraestructura Berzelius con GPUs NVIDIA H200. El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, e incorpora una torre de vision multimodal completa. Su proposito es dotar al sector publico sueco de un modelo con competencia real en derecho administrativo (*förvaltningsrätt*) y en el uso de herramientas via JSON en ingles.

La version 0.8 corrige la deriva de las versiones previas (v0.5) arrancando limpiamente desde el modelo base y aplicando un entrenamiento de refuerzo verificable (RLVR con GRPO) con una restriccion KL estricta sobre un conjunto filtrado por DAPO de 295 prompts no saturados. Estos prompts combinan un corpus abierto de derecho administrativo sueco de 28,1 millones de caracteres con esquemas de herramientas MCP en JSON ingles y una puerta de pureza lexica sueca determinista.

El checkpoint conserva intactas las 1.466 claves de pesos del modelo base, incluidas las 31 matrices de prediccion multi-token (`mtp.*`) que habilitan decodificacion especulativa nativa en vLLM. Es relevante ahora porque demuestra un flujo completo de post-entrenamiento con RL verificable sobre datos publicos de dominio legal, con licencia Apache-2.0 y sin deriva respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision multimodal y prediccion multi-token (MTP) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 131.072 tokens (segun configuracion de servicio recomendada) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | Sueco (sv) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo hereda del base `Qwen/Qwen4-35B-A3B` una arquitectura MoE con 35B de parametros totales y 3B activos, torre de vision completa y 31 tensores de prediccion multi-token (`mtp.*`) que permiten decodificacion especulativa nativa. El post-entrenamiento de NAISS no modifica ninguna de las 1.466 claves de pesos del base: parte de un arranque limpio (sin SFT/DPO previos) y aplica LoRA GRPO con restriccion KL ajustada (β = 0.15, lr = 3e-7, lora_r = 8, temperatura 0.6, 4 generaciones por prompt, longitud maxima de prompt 4096 y de completado 1024), fusionando desde el checkpoint 225.

Los datos de entrenamiento son 295 prompts filtrados por DAPO con tasas de exito no saturadas (0/4 y 1/4–3/4 sobre el base). Proceden de un corpus abierto de *förvaltningsrätt* sueco de 28,1 millones de caracteres (18 estatutos SFS, 6 proposiciones del Regeringskansliet y 500 referats del HFD anonimizados y depurados de PII, bajo CC0-1.0 y URL 9 §), combinados con esquemas de herramientas MCP en JSON ingles. La recompensa incluye una puerta determinista de pureza lexica sueca, lo que orienta al modelo a mantener registro y ortografia suecos correctos durante el razonamiento y las llamadas a herramientas.

## Capacidades

- Generacion de texto en sueco con registro administrativo y legal, y en ingles.
- Razonamiento con trazas internas (etiquetas think) y parser de razonamiento `qwen4` en vLLM.
- Llamada a herramientas / function calling con esquemas JSON en ingles (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Capacidades multimodales heredadas del base (torre de vision completa preservada).
- Prediccion multi-token para decodificacion especulativa nativa.
- Competencia especifica en derecho administrativo sueco (estatutos SFS, proposiciones, jurisprudencia del HFD).
- Control de pureza lexica y colocacion de caracteres suecos (Å/Ä/Ö) segun las metricas internas.
- Soporte de contexto largo (hasta 131.072 tokens en configuracion recomendada).

## Casos de uso

- Asistencia juridica en administracion publica sueca: el modelo puede redactar y revisar textos sobre *förvaltningsrätt* citando estatutos SFS y jurisprudencia del HFD, gracias al corpus de entrenamiento y a su control de registro administrativo.
- Tramitacion de expedientes con contexto largo: con 131.072 tokens de ventana puede procesar expedientes completos, proposiciones y multiples referats en una sola pasada sin truncar.
- Agentes con tool calling en pipelines publicos: los esquemas MCP en JSON ingles y el parser `qwen4` permiten integrarlo en flujos automatizados de consulta a bases de datos administrativas (Kolada, SCB) con verificacion de respuestas.
- Generacion de resumenes y textos administrativos con legibilidad controlada: la metrica LIX MAE de 0.53 indica capacidad de ajustar la complejidad sintactica al nivel deseado, util para comunicaciones ciudadanas.
- Atencion al ciudadano multilingue sueco-ingles: conversaciones multi-turno con contexto largo y temperatura baja para reducir deslizamientos de tokens raros.
- Procesamiento de documentos con componente visual: al conservar la torre de vision, puede extraer y razonar sobre formularios o documentos escaneados en flujos administrativos.
- Evaluacion e investigacion en NLP sueco: sirve como referencia de post-entrenamiento RLVR sobre datos publicos con licencia permisiva para experimentos academicos.

## Benchmarks y rendimiento

Resultados de verificacion interna publicados por el autor (Berzelius H200):

| Benchmark / metrica | Qwen4-35B base | hemma-qwen4 v0.5 | hemma-qwen4 v0.8 |
|---|---:|---:|---:|
| `StructProxy` compuesto (13 sondas) | 87,8 % | 86,6 % | 89,1 % (85,7 % en re-ejecucion) |
| `LIX` MAE (menor es mejor) | 1,30 | 0,93 | 0,53 |
| `ADD` sintactico (verbo principal sueco) | 100,0 % | 100,0 % | 100,0 % |
| Colacion sueca Å/Ä/Ö | 99,5 % | 100,0 % | 99,5 % |
| Flujo de entropia en prosa (`FlatTV` → 1,0) | 1,254 | 1,228 | 1,160–1,185 |
| Entropia relativa vs. sueco humano (D_KL) | 0,073 | 0,036 | 0,029–0,040 |
| `sv-open-data` (30 items Kolada/SCB RAG) | 86,7 % | 83,3 % | 86,7–90,0 % |

Resultados parciales de `EuroEval-Quick-SV` (n_iter=1) para v0.8: `swedish-facts` 53,13; `suc3` 79,26; `scala-sv` 70,59; `multi-wiki-qa-sv` 68,39. El autor indica que la evaluacion completa de 27 tareas EuroEval SV y la prueba de estres de 26.000 tokens sobre derecho administrativo estan pendientes de ejecucion en Berzelius.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo (113,7 GB) corresponde a los pesos en safetensors y no debe usarse para inferir requisitos exactos de VRAM.
- GPU recomendadas: NVIDIA H200 (entorno de entrenamiento y validacion del autor). Para el base de 35B con 3B activos, se requieren GPUs de centro de datos con memoria suficiente para pesos y cache KV en BF16/FP16.
- GPU de consumo: no disponible; el autor no publica resultados en GPUs consumer.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--reasoning-parser qwen4`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--max-model-len 131072`, aprovechando los tensores MTP para decodificacion especulativa. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas por el autor.
- Latencia y throughput: no disponibles.
- Recomendaciones de servicio del autor: cache KV en precision completa (BF16/FP16), temperatura ≤ 0.2 o `min_p = 0.05` para suprimir deslizamientos de tokens raros, y `max_tokens ≥ 4096` cuando el razonamiento esta activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hemma-qwen4-35b-a3b-v0.8 | 35B totales / 3B activos (MoE) | 131.072 tokens | Apache-2.0 | Especializado en sueco administrativo y tool calling; vision y MTP preservados |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | Modelo base sin post-entrenamiento sueco; referencia de los benchmarks internos |
| hemma-qwen4 v0.5 | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | Version previa con deriva SFT/DPO; superada en LIX MAE y D_KL por v0.8 |

No se dispone de datos publicados de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El alcance del recuento de parametros (35B/3B) no esta verificado por el autor en la informacion disponible; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Modelo especializado en sueco e ingles: el rendimiento en otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion en materia legal: las citas de estatutos o jurisprudencia deben verificarse contra fuentes oficiales antes de cualquier uso en produccion.
- Las metricas de `EuroEval-Quick-SV` son parciales (n_iter=1) y la evaluacion completa esta pendiente; los resultados deben tratarse como preliminares.
- El `StructProxy` compuesto muestra una re-ejecucion inferior (85,7 %) frente a la medicion inicial (89,1 %), lo que sugiere variabilidad entre ejecuciones.
- Entrenado sobre un corpus legal acotado (18 estatutos, 6 proposiciones, 500 referats del HFD): puede no cubrir otras ramas del derecho sueco.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre idoneidad legal de las salidas.
- El despliegue recomendado exige vLLM con `--trust-remote-code`; otras herramientas de inferencia no estan validadas.
- Temperaturas altas pueden producir deslizamientos de tokens raros en sueco; el autor recomienda temperatura ≤ 0.2 o `min_p = 0.05`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NAISS (organizacion): https://huggingface.co/naiss-se
- Infraestructura Berzelius (NVIDIA H200): no disponible en la informacion proporcionada
- Paper o blog de entrenamiento: no disponible en la informacion proporcionada
