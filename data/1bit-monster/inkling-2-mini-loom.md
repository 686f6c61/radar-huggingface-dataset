# 1bit-MONSTER/Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini-loom es una tarjeta de despliegue (formato Loom) para el modelo Inkling-2-Mini de Thinking Machines, un transformer con arquitectura MoE con bucles (looped MoE) de 26.000 millones de parametros y licencia Apache-2.0. La publica el usuario 1bit-MONSTER como parte de su familia de artefactos para el motor hrx-loom, orientado a ejecutar modelos en GPUs AMD (en concreto Strix Halo / gfx1151). No es un modelo nuevo: es una reempaquetado de los pesos cuantizados de `unsloth/Inkling-2-Mini-GGUF` (UD-Q4_K_XL) con el layout mainline `inkling2_loop`, junto con el drafter DSpark para decodificacion especulativa.

El interes practico de esta ficha esta en que documenta como correr un MoE de 26B en hardware AMD consumer con cuantizacion de 4 bits y decodificacion especulativa, con metricas de calidad (KLD frente a una referencia bf16) y de rendimiento (tok/s de decode y prefill) medidas sobre una Ryzen AI Max+ 395 con Radeon 8060S. El repo pesa 0,0 GB porque la tarjeta no contiene los pesos: los referencia y los descarga mediante `loom-fetch`.

La relevancia actual es doble: por un lado, el modelo base Inkling-2-Mini soporta hasta 1M de tokens de contexto y entrada de imagen segun su model card original; por otro, esta tarjeta concreta es solo texto y esta limitada al contexto que fija su preset. Conviene no confundir las capacidades del modelo upstream con las de este artefacto de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE), layout `inkling2_loop` |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens en el modelo base; esta tarjeta esta limitada al contexto de su preset (valor concreto no disponible) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF), Q8_0 para capas 20-23, NVFP4/MXFP8 en la variante nativa; Q8_0, Q5_K, Q4_K_M en el repo de cuants planos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta ademas a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (referenciado, no incluido en el repo) y formato Loom (`model.json`) |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucles: los bloques se reutilizan en varias pasadas, con tensores de control de bucle (`loop_{q,k,v,ffn}_ctrl_*`) y tensores de consulta de mensaje por bloque (`loop_msg_query`). Esta tarjeta reescribe 48 tensores de control de bucle con nombres nuevos pero bytes identicos, y divide dos tensores globales de consulta de bucle en 12 tensores por bloque; el resto de kernels y ficheros no cambia respecto a la release r8 de `loom-fun/unsloth-Inkling-2-Mini-loom`. Los pesos leidos son el fichero `Inkling-2-Mini-UD-Q4_K_XL.gguf` (17.629.760.736 bytes, sha256 `e6427665...f3cd3`) de `unsloth/Inkling-2-Mini-GGUF` en la revision `8078d149`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica documentada en esta tarjeta es la decodificacion especulativa con el drafter DSpark (`dspark-Inkling-2-Mini-Q8_0_Old.gguf`) y la lectura de expertos en NVFP4/MXFP8 sobre kernels nativos de Loom en la variante por defecto. La variante nativa reemplaza las capas 20-23 (que en esta tarjeta se leen del GGUF en Q8_0) por sus pesos MXFP8 originales.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con el modelo base Inkling-2-Mini.
- Entrada de imagen en el modelo base (40-4096 px por lado segun su model card); esta tarjeta concreta es solo texto.
- Contexto largo: hasta 1M tokens en el modelo base, limitado por el preset de esta tarjeta.
- Decodificacion especulativa con drafter DSpark para acelerar la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: la tarjeta esta pensada para `loom-serve` sobre gfx1151, con 52-60 tok/s de decode medidos, lo que permite usar el modelo de forma interactiva en una maquina de sobremesa sin GPU dedicada de datacenter.
- Prototipado de aplicaciones de contexto largo: el modelo base admite hasta 1M de tokens, util para resumir documentacion extensa o mantener conversaciones largas, siempre que el preset de contexto de la tarjeta se ajuste al caso.
- Evaluacion de cuantizaciones: el repo incluye metricas de KLD por variante (0,004583 en la nativa, 0,004571 en esta, 0,018259 en la variante NVFP4 de atencion), lo que sirve para decidir que compromiso calidad/velocidad adoptar en produccion.
- Servicio de chat en local para equipos pequenos: con Apache-2.0 y sin dependencia de API externa, se puede montar un endpoint interno con `loom-serve` y el drafter activado.
- Benchmarking de decodificacion especulativa: el par modelo+drafter DSpark permite medir el impacto del speculative decoding sobre el mismo modelo y hardware, comparando con la variante sin kernels nativos.
- Investigacion sobre arquitecturas MoE con bucles: los tensores de control de bucle y las consultas por bloque quedan documentados en `PROVENANCE.json`, lo que facilita estudiar o modificar el enrutado de expertos.
- Pipeline de CI para validacion de cuantizaciones: el repo de cuants planos con KLD por nivel permite automatizar la comprobacion de que una nueva cuantizacion no degrada la distribucion de salida respecto a la referencia bf16.

## Benchmarks y rendimiento

Medidas sobre AMD Ryzen AI Max+ 395, Radeon 8060S, gfx1151, hrx-loom 0.3.0:

| Metrica | Esta tarjeta | Variante nativa NVFP4-MXFP8 |
|---|---|---|
| Decode con drafter (mediana, 3 respuestas greedy de 256 tokens) | no disponible | 53,5 tok/s (rango 52-60) |
| Decode en respuestas cortas (gate prompt engine#3158) | no disponible | ~91 tok/s |
| Prefill a 16k tokens | no disponible | 2.085-2.094 tok/s |
| KLD medio vs referencia bf16 HF | 0,004571 | 0,004583 |
| Same top-1 | no disponible | 97,99 % (nativa); 95,07 % (variante NVFP4 de atencion) |

La variante NVFP4 de atencion presenta KLD medio 0,018259 y same top-1 95,07 %, frente a 0,004583 y 97,99 % en la precision por defecto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF UD-Q4_K_XL ocupa 17,63 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead del motor y del drafter.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el hardware de referencia medido. Otras GPU AMD con soporte hrx-loom: no disponible.
- Cabe en GPU consumer: si, en APUs con memoria unificada como Strix Halo; en GPUs discretas de 24 GB (RTX 4090) el soporte depende del motor, no documentado para esta tarjeta.
- Opciones de despliegue: `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`; para GGUF plano, llama.cpp (aunque la colocacion para esta arquitectura no esta completa segun engine#3491).
- Latencia y throughput: 52-60 tok/s de decode con drafter y 2.085-2.094 tok/s de prefill a 16k tokens en la variante nativa; para esta tarjeta el dato de decode y prefill es el mismo en la fila de gate segun la model card, aunque el valor numerico concreto no se reproduce.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-loom (esta tarjeta) | 26B (MoE con bucles) | Limitado por preset (base: 1M) | Apache-2.0 | Loom + GGUF referenciado | Sin kernels nativos; capas 20-23 en Q8_0 |
| Inkling-2-Mini-NVFP4-MXFP8-loom | 26B | Limitado por preset (base: 1M) | Apache-2.0 | Loom nativo | Variante por defecto del motor; 53,5 tok/s decode, KLD 0,004583 |
| Inkling-2-Mini-GGUF-quants | 26B | Limitado por preset | Apache-2.0 | GGUF (Q8_0, Q5_K, Q4_K_M) | Uso estilo llama.cpp; colocacion incompleta en HRX |
| Modelos de ~26B densos comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas equivalentes en la informacion disponible |

## Limitaciones y advertencias

- Esta tarjeta es solo texto; no hereda la entrada de imagen del modelo base.
- El contexto esta limitado al preset de la tarjeta, no a los 1M tokens del modelo base.
- El repo no contiene pesos (0,0 GB): requiere descarga via `loom-fetch` y conexion a Hugging Face.
- Depende de hrx-loom 0.3.0 y de hardware AMD gfx1151; el soporte en otras GPU no esta documentado.
- La licencia Apache-2.0 del modelo va acompanada de la Model Acceptable Use Policy de Thinking Machines, que hay que cumplir en uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- La variante NVFP4 de atencion degrada la calidad (KLD 0,018259 frente a 0,004583); no usarla si la fidelidad es critica.
- El drafter DSpark es un fichero Q8_0 adicional que hay que descargar y servir junto al modelo.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante nativa: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Cuants planos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Variante NVFP4 de atencion: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Release r8 de referencia: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Coleccion Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio del motor: https://github.com/ROCm/hrx-system
- Issue de calidad (engine#3158): https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue de colocacion (engine#3491): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de variante NVFP4 (engine#3333): https://github.com/1bit-MONSTER/engine/issues/3333
