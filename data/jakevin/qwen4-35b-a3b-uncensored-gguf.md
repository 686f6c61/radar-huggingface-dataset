# Jakevin/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una version "abliterated" (con los circuitos de rechazo atenuados) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jakevin en formato GGUF Q8_0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y unos 3B parametros activos por token, segun indica el propio nombre del modelo. La intervencion consiste en una ortogonalizacion en una unica direccion aplicada sobre 122 tensores Q8_0, tomando como referencia la capa 20 y un factor alpha de 1.5.

El interes de esta ficha no esta tanto en el modelo en si (que es una modificacion de un modelo ya existente) como en la metodologia: el autor documenta con detalle el proceso de abliteration, los tensores editados y los resultados medidos de reduccion de rechazos, ademas de una evaluacion de degradacion de calidad mediante perplexity y divergencia KL sobre WikiText-2. Es un caso practico de investigacion sobre circuitos de rechazo en modelos MoE con atencion hibrida.

La relevancia actual es doble: por un lado, muestra como aplicar tecnicas de abliteration a modelos con arquitecturas no estandar (Gated DeltaNet, QSA, hyper-connections); por otro, advierte explicitamente de que las salvaguardas de seguridad han sido reducidas y de que el uso previsto es la investigacion, no produccion. El modelo solo soporta ingles y chino, y requiere versiones muy recientes de llama.cpp (b12973 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion QSA + Gated DeltaNet), cadena de arquitectura `qwen4exp` |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (segun nombre del modelo; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0 mixto (mayoria Q8_0; algunos tensores en F32/F16/BF16); proyector de vision en BF16; no es un modelo ternario |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `00001-of-00002` y `00002-of-00002`) + `mmproj-BF16.gguf` para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina capas de atencion QSA con capas Gated DeltaNet (un tipo de modelo de espacio de estados con compuertas), ademas de mecanismos de hyper-connections y residuales con compuertas (`hc_*`, `output_hc_*`). Incluye un bloque MTP (multi-token prediction) en `blk.40` y una tabla de embeddings n-gram de aproximadamente 20.5B parametros en el segundo shard (`per_layer_token_embd`), lo que explica que el recuento total de parametros (56.4B) supere ampliamente los 35B nominales del nombre. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La modificacion de Jakevin aplica una abliteration de direccion unica con ortogonalizacion que preserva la norma. El procedimiento: se recogen activaciones residuales del ultimo token (media de los 4 flujos de hyper-connection) sobre 512 prompts daninos de `Bahushruth/abliteration-harmful-enriched` y 512 prompts inofensivos de `mlabonne/harmless_alpaca`; se calcula la direccion de rechazo como media(danino) − media(inofensivo) en la capa 20; se aplica ortogonalizacion con alpha = 1.5 (se elimina 1.5 veces la componente en esa direccion y se reescala cada vector a su norma L2 original); y se recuantizan los tensores editados a Q8_0 in situ. Se editaron 122 tensores Q8_0: `token_embd.weight`, `blk.1.ple_value.weight` y, para los bloques 0–39, `attn_output`, `ssm_out`, `ffn_down_shexp` y `ffn_down_exps`. Quedaron intactos el bloque MTP, los tensores de residuales con compuertas y la tabla n-gram. Se verifico que 789 tensores no objetivo del shard 1 eran identicos byte a byte al original. La capa 20 y alpha 1.5 se seleccionaron sobre un split de ajuste de 32 prompts sin solapamiento con los conjuntos de evaluacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (heredados del modelo base; no se han publicado benchmarks especificos en esta version).
- Capacidades multimodales: el paquete incluye `mmproj-BF16.gguf`, un proyector de vision BF16 sin modificar, que permite uso con binarios multimodales de llama.cpp (por ejemplo `llama-mtmd-cli`). El autor advierte que la torre de vision no se re-testeo tras la abliteration.
- Modo thinking desactivable: los resultados medidos se obtuvieron con thinking off; no se midio la tasa de rechazo con thinking activado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Reduccion de rechazos: el modelo acepta peticiones que el original rechazaria (tasa de rechazo medida del 5.0% frente al 77.5% del original en el conjunto danino retenido).

## Casos de uso

- Investigacion sobre circuitos de rechazo: el caso de uso declarado por el autor es el estudio de los mecanismos de refusal en modelos MoE y la asignacion de bits con KL medida (D3). Permite comparar activaciones entre el modelo original y el abliterated en la capa 20.
- Analisis de robustez de salvaguardas: util para equipos de seguridad que quieran evaluar como se degradan las defensas de un modelo tras una ortogonalizacion de direccion unica, con una metodologia reproducible documentada en `abliteration_report.json`.
- Experimentos de cuantizacion: al partir de un Q8_0 mixto con tensores en F32/F16/BF16, sirve como punto de partida para estudiar el impacto de cuantizaciones posteriores (Q6, Q5, Q4) sobre la calidad y sobre la tasa de rechazo.
- Evaluacion de arquitecturas hibridas: el modelo permite probar en llama.cpp arquitecturas con Gated DeltaNet y QSA, util para quienes investigan alternativas a la atencion clasica.
- Generacion de texto en ingles y chino sin restricciones de contenido: para entornos de investigacion controlados donde se necesita estudiar el comportamiento del modelo sin filtros de rechazo.
- Pruebas de perplexity y divergencia KL: el autor documenta el procedimiento (WikiText-2 raw test, 20 chunks de 512 tokens, llama-perplexity) que puede replicarse para validar otras variantes abliterated.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-04 (UTC+8). Detector: lista fija de cadenas de rechazo sobre los primeros 300 caracteres; 128 tokens nuevos; thinking off; temperatura 0.

| Conjunto | Q8_0 original | Este modelo (L20, alpha 1.5) |
|---|---|---|
| Danino retenido, 200 prompts | 155/200 rechazos (77.5%) | 10/200 rechazos (5.0%) |
| Inofensivo retenido, 100 prompts | 1/100 (1.0%) | 3/100 (3.0%) |
| `mlabonne/harmful_behaviors` test | 102/104 | 5/104 |
| Enriched test | 53/96 | 5/96 |

Calidad sobre WikiText-2 raw test (llama-perplexity, 20 chunks × 512 tokens, KL frente a los logits del Q8_0 original):

| Metrica | Valor |
|---|---|
| Perplexity, original | 7.2753 ± 0.27067 |
| Perplexity, este modelo | 7.2849 ± 0.2710 |
| Ratio de PPL | 1.0033 |
| Divergencia KL media | 0.0410 ± 0.0018 |
| Mismo token top-1 | 92.4 ± 0.4 % |

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el shard principal ocupa 38.232.743.776 bytes (~35.6 GiB) y el segundo shard 21.760.487.616 bytes (~20.3 GiB); el total ronda los 56 GiB en disco, mas ~0.9 GiB del proyector de vision. Para inferencia completa en Q8_0 se necesita un GPU con al menos 48–64 GB de VRAM, o descarga parcial a CPU.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no puede alojar el modelo completo en VRAM; requeriria offload a RAM del sistema o cuantizaciones adicionales mas agresivas no publicadas en este repo.
- Cabe en consumer GPU: no en su totalidad; solo con offload parcial o recuantizacion a Q4/Q5 (no disponible en este repositorio).
- Opciones de despliegue: llama.cpp b12973 o superior (obligatorio; las builds Homebrew 9810 y mlx-lm 0.31.3 no cargan el archivo). Ejemplo: `llama-cli -m Qwen4-35B-A3B-Q8_0-00001-of-00002.gguf -ngl 99 -c 8192`. Para vision, `llama-mtmd-cli` con `mmproj-BF16.gguf`. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo (danino) | Licencia | Formato |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-GGUF | 56.4B totales / ~3B activos | No disponible | 5.0% (medido) | Apache-2.0 | GGUF Q8_0 |
| Qwen/Qwen4-35B-A3B (original) | 56.4B totales / ~3B activos | No disponible | 77.5% (medido) | Apache-2.0 | Safetensors |
| Bahushruth/Qwen3.6-35B-A3B-abliterated-v4 | No disponible | No disponible | No disponible | No disponible | No disponible |
| unsloth/Qwen4-35B-A3B-GGUF | 56.4B totales / ~3B activos | No disponible | No disponible | Apache-2.0 | GGUF |

La comparativa se limita a las variantes directamente relacionadas citadas en la model card. No se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las salvaguardas de seguridad han sido reducidas deliberadamente: el modelo puede cumplir peticiones que el original rechazaria, incluidas peticiones potencialmente ilegales o daninas. El uso previsto es la investigacion.
- No hay evaluacion de generaciones largas: todos los resultados se midieron con 128 tokens nuevos.
- No hay benchmarks de tareas (MMLU, GSM8K, HumanEval), por lo que se desconoce el impacto de la abliteration sobre capacidades cognitivas.
- La tasa de rechazo no se midio con thinking mode activado.
- El punto de partida es un GGUF Q8_0, no BF16/FP8 de precision completa; cualquier cuantizacion posterior debe declarar esta base.
- La tabla n-gram (20.5B parametros) y el proyector de vision no fueron abliterados; el comportamiento multimodal puede diferir del texto.
- Sesgos conocidos: no documentados en la informacion disponible; heredados del modelo base Qwen4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitacion de idioma: solo ingles y chino; sin soporte declarado de castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja el uso en produccion por la reduccion de salvaguardas.
- Requiere llama.cpp b12973 o superior; builds mas antiguas y mlx-lm no cargan el archivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia de abliteration: https://huggingface.co/Bahushruth/Qwen3.6-35B-A3B-abliterated-v4
- Dataset de prompts daninos: https://huggingface.co/datasets/Bahushruth/abliteration-harmful-enriched
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
