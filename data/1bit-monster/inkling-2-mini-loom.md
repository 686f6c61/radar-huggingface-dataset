# 1bit-MONSTER/Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini-loom es una ficha de despliegue (Loom card) publicada por 1bit-MONSTER para el modelo Inkling-2-Mini de Thinking Machines, un modelo MoE con mecanismo de bucle (looped MoE) de 26 000 millones de parametros y licencia Apache-2.0. No es un modelo nuevo ni un reentrenamiento: es un paquete de inferencia que lee los pesos cuantizados UD-Q4_K_XL de `unsloth/Inkling-2-Mini-GGUF` (revision `8078d149`) sobre el motor `hrx-loom` 0.3.0, orientado a GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395 / Radeon 8060S).

Su relevancia es practica: permite ejecutar un MoE de 26 B en hardware AMD de consumo con decodificacion especulativa mediante el drafter DSpark, obteniendo 52-60 tok/s de decodificacion y 2 085-2 094 tok/s de prefill a 16k tokens, con una divergencia KL media de 0,004571 frente a una referencia bf16 de Hugging Face. El repo tiene un tamano de 0,0 GB porque la tarjeta no redistribuye pesos: referencia el GGUF upstream y anade configuracion, kernels y metadatos de procedencia.

La ficha esta pensada para desarrolladores que quieran servir el modelo en local con `loom-serve` o evaluar su calidad frente a la version nativa NVFP4/MXFP8, tambien de 1bit-MONSTER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE, layout `inkling2_loop`) |
| Parametros totales | 26 B (segun la model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1 M tokens en el modelo base; esta tarjeta esta limitada al contexto que fija su preset |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de unsloth); capas 20-23 en Q8_0 en esta tarjeta; drafter DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta ademas a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (referenciado, no incluido en el repo) + configuracion Loom (`model.json`) |
| Biblioteca | hrx-loom |
| Modelo base | thinkingmachines/Inkling-2-Mini y unsloth/Inkling-2-Mini-GGUF |
| Relacion con el base | quantized |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 306 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE con mecanismo de bucle: el bloque se repite un numero configurable de veces y el control del bucle se gestiona con tensores dedicados (`loop_{q,k,v,ffn}_ctrl_*`, 48 tensores renombrados respecto a la release r8 de loom-fun sin cambios en sus bytes). Esta tarjeta es una variante "mainline" que lee el GGUF `Inkling-2-Mini-UD-Q4_K_XL.gguf` (17 629 760 736 bytes, sha256 `e6427665...`) y divide dos tensores globales de loop-query en 12 tensores `loop_msg_query` por bloque.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card de Thinking Machines y no aparece en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es el uso de decodificacion especulativa con el drafter DSpark (`dspark-Inkling-2-Mini-Q8_0_Old.gguf`) y kernels nativos Loom para las capas 20-23 en Q8_0, con una divergencia KL media de 0,004571 y un 97,99 % de coincidencia en top-1 frente a la referencia bf16.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 26 B con bucle, orientado a respuestas de hasta 256 tokens en las mediciones publicadas.
- Decodificacion especulativa integrada mediante el drafter DSpark, con ganancia de throughput en respuestas cortas (hasta ~91 tok/s en el prompt de gate del motor).
- Soporte de contexto largo en el modelo base (hasta 1 M tokens), aunque esta tarjeta queda limitada al contexto de su preset.
- Capacidad de entrada de imagen en el modelo base (40-4096 px por lado), aunque esta tarjeta Loom es solo texto.
- Servido mediante `loom-serve` con backend `amdgpu://` y `pool_backing=fixed`.
- Compatibilidad con el ecosistema GGUF de llama.cpp para las variantes `Inkling-2-Mini-GGUF-quants` del mismo autor.
- Tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos Strix Halo: servir el modelo con `loom-serve` sobre una Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) para obtener 52-60 tok/s de decodificacion sin GPU dedicada, aprovechando el drafter DSpark para respuestas interactivas.
- Asistentes de chat de contexto largo: el modelo base admite hasta 1 M tokens, por lo que esta tarjeta sirve para resumir documentos extensos o mantener conversaciones multi-turno siempre que el preset de contexto configurado lo permita.
- Evaluacion de calidad de cuantizacion: usar la metrica KLD publicada (0,004571 frente a bf16) para decidir entre esta tarjeta y la variante nativa NVFP4/MXFP8 en funcion del equilibrio calidad/velocidad requerido.
- Pipelines de generacion de codigo en local: integrar `loom-serve` como endpoint HTTP en un flujo de CI/CD o en un IDE, con la ventaja de no enviar codigo a servicios externos.
- Prototipado de agentes con decodificacion especulativa: medir el impacto del drafter DSpark en tareas de varios pasos comparando el throughput de respuestas cortas (~91 tok/s) frente a respuestas de 256 tokens (mediana 53,5 tok/s).
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0, el modelo puede incorporarse a productos comerciales respetando la Model Acceptable Use Policy de Thinking Machines.
- Comparativa de motores de inferencia: usar esta tarjeta como referencia para evaluar `hrx-loom` frente a llama.cpp en la misma arquitectura, dado que la colocacion de este MoE en llama.cpp sobre HRX aun no esta completa (issue engine#3491).

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, hrx-loom 0.3.0):

| Metrica | Valor |
|---|---|
| Decodificacion con drafter DSpark | 52-60 tok/s (mediana 53,5 en tres respuestas greedy de 256 tokens) |
| Decodificacion en respuestas cortas (prompt de gate) | ~91 tok/s |
| Prefill a 16k tokens | 2 085-2 094 tok/s |
| KLD media vs referencia bf16 | 0,004571 |
| Coincidencia top-1 vs referencia bf16 | 97,99 % (variante nativa NVFP4/MXFP8) |
| KLD media de la variante NVFP4-attention | 0,018259 (top-1 95,07 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF UD-Q4_K_XL ocupa 17,63 GB en disco; con overhead de runtime y drafter Q8_0 se recomienda al menos 20-24 GB de memoria unificada o VRAM.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo declarado. No hay datos de rendimiento en A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, en equipos Strix Halo con memoria unificada; no hay confirmacion para GPUs consumer NVIDIA.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`loom-fetch` + `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`); variantes GGUF para llama.cpp en `Inkling-2-Mini-GGUF-quants`.
- Latencia y throughput: 52-60 tok/s de decodificacion con drafter y 2 085-2 094 tok/s de prefill a 16k tokens en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-loom (esta ficha) | 26 B (MoE con bucle) | Preset de la tarjeta (base hasta 1 M) | 0,004571 | Apache-2.0 | Hugging Face, hrx-loom 0.3.0 |
| Inkling-2-Mini-NVFP4-MXFP8-loom | 26 B (MoE con bucle) | Preset de la tarjeta | 0,004583 (top-1 97,99 %) | Apache-2.0 | Hugging Face, hrx-loom 0.3.0 |
| Inkling-2-Mini-NVFP4-attention | 26 B (MoE con bucle) | Preset de la tarjeta | 0,018259 (top-1 95,07 %) | Apache-2.0 | Hugging Face, hrx-loom 0.3.0 |
| unsloth/Inkling-2-Mini-GGUF | 26 B (MoE con bucle) | no disponible | no disponible | Apache-2.0 | Hugging Face, llama.cpp |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Esta tarjeta es solo texto: no expone la entrada de imagen que si soporta el modelo base.
- El contexto queda limitado al preset de la tarjeta, no a los 1 M tokens del modelo base.
- El repo no contiene pesos (0,0 GB): depende de descargar el GGUF de `unsloth/Inkling-2-Mini-GGUF` en la revision `8078d149`; cualquier cambio upstream puede romper la reproducibilidad.
- Uso comercial permitido por Apache-2.0, pero sujeto a la Model Acceptable Use Policy de Thinking Machines, que anade restricciones de uso.
- La colocacion de esta arquitectura MoE con bucle en llama.cpp sobre HRX no esta completa (issue engine#3491), por lo que el soporte fuera de `hrx-loom` puede ser parcial.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones multilingues en la informacion disponible.
- El rendimiento medido corresponde a un unico hardware (Ryzen AI Max+ 395); no hay datos para otras GPUs.
- La variante NVFP4-attention tiene una KLD notablemente mayor (0,018259) y debe tratarse como opt-in de velocidad, no como sustituto por defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF upstream: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Coleccion Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- Variante nativa NVFP4/MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Variante GGUF-quants: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Variante NVFP4-attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Variante MXFP8-experts: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Release r8 de loom-fun: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Motor hrx-loom / ROCm: https://github.com/ROCm/hrx-system
- Issue de referencia engine#3158: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue engine#3333: https://github.com/1bit-MONSTER/engine/issues/3333
- Issue engine#3491: https://github.com/1bit-MONSTER/engine/issues/3491
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
