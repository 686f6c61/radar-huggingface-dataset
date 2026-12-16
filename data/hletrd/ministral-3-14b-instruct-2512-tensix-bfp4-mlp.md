# hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una cuantizacion del modelo Mistral AI Ministral-3-14B-Instruct-2512-BF16, publicada por el usuario hletrd (proyecto comunitario Xylolabs) y optimizada para aceleradores NPU de Tenstorrent basados en la arquitectura Tensix (Wormhole y Blackhole). El modelo conserva la torre de texto del base pero elimina la torre de vision y su proyector, de modo que el resultado es un modelo exclusivamente de generacion de texto.

La cuantizacion emplea formatos de bloque de punto flotante propietarios de Tenstorrent (bfloat4_b y bfloat8_b) empaquetados en rejillas de tiles para ejecucion nativa en tt-metal y tt-forge. La variante BFP4 que da nombre al repositorio cuantiza las capas MLP a bfloat4_b y las capas de atencion a bfloat8_b, manteniendo el resto en bf16; la variante BFP8 cuantiza atencion y MLP a bfloat8_b. El repositorio incluye ambas variantes empaquetadas (10,593 GB y 15,627 GB respectivamente) y la licencia es Apache 2.0.

Su relevancia es acotada pero especifica: permite ejecutar un modelo de 14B de parametros en hardware Tenstorrent con un consumo de 76,1 W en decodificacion y una fidelidad medida frente al BF16 original (KL medio de 0,01849 para BFP4 y 0,00046 para BFP8 sobre 12.104 posiciones de texto en ingles y coreano). No esta pensado para GPU convencionales ni para Transformers directo sin desempaquetado previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Ministral-3-14B-Instruct-2512; sin torre de vision) |
| Parametros totales | 14B (segun nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP en BFP4), bfloat8_b (atencion en BFP4; atencion y MLP en BFP8), bf16 para el resto |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles (tile-packed) para Tenstorrent Tensix; desempaquetables a rejilla BF16 safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base Mistral AI Ministral-3-14B-Instruct-2512-BF16. La arquitectura subyacente es un transformer de 14B de parametros; la cuantizacion afecta exclusivamente a las capas MLP y de atencion, que pasan a formatos de bloque de punto flotante de Tenstorrent (bfloat4_b y bfloat8_b) mientras el resto de pesos permanece en bf16. La torre de vision y su proyector del modelo base han sido eliminados, por lo que la variante publicada es solo de texto.

El proceso de cuantizacion se documenta en el repositorio XylolabsInc/tensix-bfp-gptq y produce dos exportaciones independientes: text-bfp4-packed (MLP a bfloat4_b, atencion a bfloat8_b, resto bf16) y text-bfp8-packed (atencion y MLP a bfloat8_b, resto bf16). La fidelidad frente al BF16 se evalua con KL medio sobre 12.104 posiciones de WikiText-2 en ingles y Wikipedia en coreano, con plantilla de chat y sin ella, estableciendo un limite de 1,5 veces la referencia Q4_K_M. No se dispone de informacion sobre datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en once idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Razonamiento y generacion de codigo heredados del modelo base Ministral-3-14B-Instruct-2512 (no se detallan capacidades especificas en la informacion disponible).
- Ejecucion nativa en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal v0.81.1 y tt-transformers con la opcion `--use_hf_rope`.
- Desempaquetado a rejilla BF16 safetensors para su uso en Transformers mediante la utilidad `tensix_bfp.packed unpack`.
- No incluye vision: la torre de vision y el proyector del modelo base fueron eliminados en esta exportacion.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado para ejecutarse en tt-metal con `simple_text_demo.py --use_hf_rope`, ofreciendo 2.937 tok/s en prefill pp512 y 20,4 tok/s en decodificacion tg128 con un consumo de 76,1 W, lo que lo hace adecuado para despliegues en NPU con restricciones de potencia.
- Evaluacion de cuantizacion de bloque en formato Tensix: los ficheros BENCHMARKS.md y las metricas KL permiten comparar BFP4 frente a BFP8 y frente a Q4_K_M como referencia, util para investigacion sobre cuantizacion de bajo bit en NPU.
- Generacion de texto multilingue en entornos con NPU Tenstorrent: el modelo cubre once idiomas, incluyendo espanol, frances, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe, para tareas de generacion y chat en despliegues locales sobre Wormhole o Blackhole.
- Prototipado de pipelines de texto en Transformers tras desempaquetado: la utilidad `tensix_bfp.packed unpack` reconstruye una rejilla BF16 safetensors que puede cargarse en Transformers para validar comportamiento antes de portar la inferencia a tt-metal.
- Aplicaciones de bajo consumo en borde: con 76,1 W en decodificacion y 20,4 tok/s en batch 1, el modelo es adecuado para asistentes de texto locales en entornos donde la potencia y el espacio termico son limitantes.
- Comparacion de fidelidad de cuantizacion: el par BFP4/BFP8 con KL medio documentado permite elegir el equilibrio entre tamano empaquetado (10,593 GB frente a 15,627 GB) y fidelidad (0,01849 frente a 0,00046) segun el caso de uso.
- Integracion en pipelines de investigacion sobre decodificacion especulativa: el modelo se evalua con MTP desactivado en la configuracion documentada, lo que deja margen para medir mejoras con tecnicas de decodificacion especulativa en Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2), batch 1, decodificacion trazada simple (MTP desactivado), tensix-runner `5fd3503` sobre TT-NN 0.83.0:

| Metrica | text-BFP8 | text-BFP4 |
|---|---|---|
| Prefill pp512 (tok/s) | 2.937 | no disponible |
| Primer token, prompt de 512 tokens (ms) | 174,3 | no disponible |
| Decodificacion tg128 (tok/s) | 20,4 | no disponible |
| Decodificacion a profundidad 4096 (tok/s) | 19,6 | no disponible |
| Potencia en decodificacion (W) | 76,1 | no disponible |

Fidelidad frente a BF16 (KL medio sobre 12.104 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| text-BFP4 | 10,593 | 0,01849 |
| text-BFP8 | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No esta pensado para GPU convencionales.
- VRAM estimada para inferencia en GPU: no disponible; el formato empaquetado en tiles no es directamente ejecutable en GPU sin desempaquetado.
- GPU recomendadas: no aplica en la configuracion documentada; el modelo se ejecuta en TT-QuietBox 2 con Blackhole p300c.
- Tamano empaquetado en disco: 10,593 GB (text-BFP4) y 15,627 GB (text-BFP8); el repositorio completo ocupa 23,5 GB.
- Opciones de despliegue: tt-metal v0.81.1 con `models/tt_transformers/demo/simple_text_demo.py --use_hf_rope` y variable `HF_MODEL=$WEIGHTS_DIR`; tensix-runner `5fd3503` sobre TT-NN 0.83.0 para las mediciones publicadas; desempaquetado a rejilla BF16 safetensors para Transformers mediante `tensix_bfp.packed unpack`.
- Latencia y throughput medidos: prefill pp512 de 2.937 tok/s y primer token en 174,3 ms con prompt de 512 tokens; decodificacion tg128 de 20,4 tok/s y 19,6 tok/s a profundidad 4096, con 76,1 W de consumo en decodificacion (variante BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP (este) | 14B (segun nombre) | no disponible | bfloat4_b + bfloat8_b (Tensix) | Apache 2.0 | Hugging Face, 116 descargas |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | bf16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix | 14B | no disponible | bfloat4_b + bfloat8_b (Tensix) | Apache 2.0 | Hugging Face (repositorio referenciado en la model card) |
| Referencia Q4_K_M (mencionada como limite KL) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La comparativa con modelos de la misma categoria (mismo tamano o misma tarea) fuera del ecosistema Tenstorrent no esta disponible en la informacion proporcionada. La unica referencia cuantitativa es el limite KL de 1,5 veces el Q4_K_M empleado como criterio de aceptacion.

## Limitaciones y advertencias

- Exclusivo de texto: la torre de vision y su proyector fueron eliminados, por lo que no soporta tareas multimodales.
- Dependencia de hardware Tenstorrent: los pesos estan empaquetados en tiles para Tensix; no se ejecutan directamente en GPU ni en Transformers sin desempaquetado previo.
- Requisitos de version estrictos: tt-metal v0.81.1, tt-transformers con `--use_hf_rope`, y tensix-runner `5fd3503` sobre TT-NN 0.83.0 para reproducir las mediciones.
- Fidelidad reducida en BFP4: KL medio de 0,01849 frente a 0,00046 en BFP8; para tareas sensibles a la precision puede ser preferible la variante BFP8.
- Proyecto comunitario no afiliado a Tenstorrent: la model card declara explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Restriccion adicional de licencia: la model card del base anade que no debe usarse de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- Sin datos de benchmarks estandar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.
- Sin informacion sobre sesgos, riesgo de alucinacion, limites de contexto ni rendimiento en idiomas distintos de ingles y coreano en las evaluaciones KL publicadas.
- El recuento de parametros no esta verificado en el repositorio; el tamano de 14B proviene del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de referencia: https://github.com/XylolabsInc/tensix-runner
- Repositorio Tenstorrent referenciado en la model card: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
