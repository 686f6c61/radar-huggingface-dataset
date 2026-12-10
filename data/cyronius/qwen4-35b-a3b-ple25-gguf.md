# Cyronius/Qwen4-35B-A3B-PLE25-GGUF

## Resumen

Cyronius/Qwen4-35B-A3B-PLE25-GGUF es una cuantizacion GGUF modificada del modelo Qwen4-35B-A3B de Qwen, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La modificacion consiste en sustituir el shard de embeddings n-gram por capa (PLE, per-layer n-gram embedding) del checkpoint original UD-Q4_K_M de Unsloth por una tabla reducida al 25% de sus filas, acompanada de un indice de lookup compacto. No se ha aplicado ningun entrenamiento adicional: es una poda selectiva de filas seguida de una sustitucion de pesos.

El objetivo es reducir el tamano del checkpoint de inferencia de 35,18 GB a 26,56 GB (un 24,5% menos) manteniendo el shard principal intacto (atencion, expertos enrutados, router y experto compartido). El autor reporta una perdida de calidad moderada en WikiText-2 (perplejidad de 9,542 a 10,548) y una diferencia de 1 caso sobre 30 en un panel BFCL v3 de tool calling (24/30 frente a 23/30). Es relevante para quienes necesitan desplegar Qwen4-35B-A3B en hardware con VRAM ajustada sin renunciar al soporte de function calling.

La ficha de Hugging Face declara 5.120.072.448 parametros en safetensors, cifra que no coincide con los 35B nominales del modelo base y probablemente refleja solo el shard sustituido o un conteo parcial; el repositorio ocupa 2,9 GB. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con embeddings n-gram por capa (PLE); shard n-gram podado al 25% |
| Parametros totales | 35B (nominal del modelo base); 5.120.072.448 reportados en safetensors |
| Parametros activos | ~3B (A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `--ctx-size 4096`) |
| Tipos de cuantizacion | IQ4_NL para las filas n-gram; Q4_K_M para el shard principal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos shards: principal de Unsloth + shard n-gram de Cyronius) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y ~3B activos. La particularidad de esta release es el tratamiento del shard PLE (per-layer n-gram embedding), que en el checkpoint original ocupa 11,52 GB y se sustituye por una tabla de 40.000.550 filas IQ4_NL con un indice bitmap que mapea buckets retenidos a su fila empaquetada; los buckets ausentes devuelven la media de su head. La seleccion inicial de filas uso un conteo de aciertos balanceado por dominio, y la tabla final intercambio 30.937 filas por filas donantes obtenidas de 120 prompts de calibracion con esquemas de herramientas (tool schemas).

No hubo entrenamiento, RLHF ni DPO: es puramente una operacion de poda e indexacion sobre pesos ya cuantizados por Unsloth. El runtime requiere un parche (`patch_runtime.py`) sobre llama.cpp en una revision fijada (`0a069810e605f3d5486bfea489164dba46647614`) que preserva el hash original y traduce su resultado antes de buscar la fila empaquetada. Es imprescindible usar el bitmap que acompana a este shard exacto y el primer shard de Unsloth en la revision `00b08184c5b2e4e98cb4c306ac95f86375950aa4`, ya que upstream ha actualizado tensores draft desde que se copio el checkpoint fuente.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Tool calling / function calling: es la capacidad sobre la que se optimizo la seleccion de filas (prompts de calibracion con esquemas de herramientas) y la que se evaluo con BFCL v3.
- Soporte de agentes y razonamiento multi-paso, sujeto a las capacidades del modelo base.
- Capacidades multilingues: no verificadas en esta release; el autor declara explicitamente que las mediciones multilingues quedan fuera de su evaluacion.
- Capacidades de codigo, vision y contexto largo: no evaluadas en esta release; el autor las excluye de su panel de pruebas.
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en GPUs con VRAM limitada: el checkpoint completo baja de 35,18 GB a 26,56 GB, lo que permite cargarlo en configuraciones donde el original no entraba, a costa de una perdida de perplejidad de ~1 punto en WikiText-2.
- Servicio de agentes con tool calling: la tabla n-gram se selecciono con 120 prompts de esquemas de herramientas y rindio 23/30 en BFCL v3 frente a 24/30 del original, por lo que es adecuada para pipelines de function calling donde el ahorro de memoria prima sobre el ultimo punto de acierto.
- Backend de asistente con llama.cpp: el ejemplo oficial arranca `llama-server` con `--jinja` y contexto de 4096, un escenario valido para chat multi-turno con plantillas de herramientas.
- Prototipado e investigacion sobre poda de embeddings n-gram: el repositorio documenta el metodo (bitmap, head mean para buckets ausentes, filas donantes) y sirve como referencia reproducible para estudiar el compromiso tamano-calidad en PLE.
- Entornos de un solo nodo con GPU de 24-32 GB: al reducir el shard n-gram a 2,90 GB, el conjunto principal + n-gram + indice cabe en 26,56 GB, lo que abre el despliegue en tarjetas consumer de gama alta o profesionales de 32 GB.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la poda en perplejidad y KL forward (0,312 frente a la tabla completa) antes de adoptar la variante en produccion.

## Benchmarks y rendimiento

| Configuracion | WikiText-2 PPL (menor es mejor) | KL forward vs tabla completa (menor es mejor) | BFCL v3 (30 casos) |
|---|---:|---:|---:|
| Tabla n-gram completa | 9,542 | 0 (por definicion) | 24/30 |
| Tabla al 25% (tool prompts) | 10,548 | 0,312 | 23/30 |

Mediciones adicionales del autor: en un panel separado de 10 casos con nombres de herramientas no vistos, la tabla al 25% con prompts de herramientas obtuvo 9/10 frente a 8/10 de una tabla al 25% basada solo en frecuencia. La perplejidad y el KL se midieron sobre las primeras 24 ventanas independientes de 256 tokens de WikiText-2 test, con 3.048 predicciones puntuadas. El shard compacto reprodujo exactamente el KL por token de su representacion enmascarada de tamano completo en una rebanada de verificacion de 635 tokens. No hay datos publicados de codificacion, multilingue, multimodal, contexto largo ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto principal + n-gram + indice suma 26,56 GB en disco; en runtime la VRAM depende del contexto, backend y colocacion de la tabla, pero se necesita al menos esa cifra mas overhead de KV cache. Con contexto de 4096 el margen sobre 32 GB es ajustado.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB y RTX 6000 Ada 48 GB para despliegue comodo; tarjetas de 32 GB (RTX 5090 o V100 32 GB) como minimo practico.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) o similares con contexto corto; no en tarjetas de 24 GB sin offloading.
- Opciones de despliegue: exclusivamente llama.cpp parcheado (`llama-server`) en la revision indicada; no es compatible con vLLM, TGI ni Ollama sin adaptacion del runtime.
- Latencia y throughput: no disponibles; el autor no publica mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cyronius/Qwen4-35B-A3B-PLE25-GGUF | 35B totales / ~3B activos | no disponible | GGUF split | Apache 2.0 | Tabla n-gram al 25%; requiere llama.cpp parcheado |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B totales / ~3B activos | no disponible | GGUF split | Apache 2.0 | Referencia completa; 35,18 GB; PPL 9,542 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | safetensors | Apache 2.0 | Pesos sin cuantizar del modelo base |

## Limitaciones y advertencias

- Perdida de calidad medible: +1,006 puntos de perplejidad en WikiText-2 y KL forward de 0,312 frente a la tabla completa.
- Rendimiento en tool calling ligeramente inferior: 23/30 frente a 24/30 en BFCL v3, con dos ganancias y tres perdidas en el panel.
- Evaluacion muy limitada: sin datos de codigo, multilingue, vision, contexto largo ni throughput; los paneles de 30 y 10 casos son demasiado pequenos para conclusiones robustas.
- Dependencia fragil del runtime: exige un parche propio de llama.cpp en una revision concreta y el primer shard de Unsloth en una revision fijada; actualizar cualquiera de los dos rompe la compatibilidad.
- Riesgo de alucinacion y sesgos: no evaluados en esta release; hereda los del modelo base, no documentados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Qwen (pesos), Unsloth (cuantizacion fuente) y Cyronius (modificacion del shard n-gram).
- Cifra de parametros inconsistente: los 5.120.072.448 reportados en safetensors no cuadran con los 35B del modelo base; conviene verificar el conteo real antes de planificar el despliegue.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion independiente de los resultados del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Cyronius/Qwen4-35B-A3B-PLE25-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion fuente de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Primer shard fijado de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/00b08184c5b2e4e98cb4c306ac95f86375950aa4/UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf
- Licencia fuente: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/LICENSE
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmark BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
