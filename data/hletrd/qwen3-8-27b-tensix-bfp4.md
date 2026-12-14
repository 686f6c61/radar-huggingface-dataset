# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3.8-27B de Qwen (Alibaba) realizada por hletrd/Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio empaqueta los pesos en formato block floating point (bfloat4_b para atencion, DeltaNet y MLP; bfloat8_b para la cabeza LM) almacenados como tiles Tensix, lo que permite cargar el modelo directamente en hardware Tenstorrent mediante la herramienta tensix-runner, sin pasar por GPUs convencionales.

El modelo base Qwen3.8-27B es un transformer multimodal (image-text-to-text) de la familia Qwen3.8, sucesora de Qwen3.5 y Qwen3.6, orientada a codigo, trabajo profesional e investigacion. La cuantizacion BFP4 reduce el peso empaquetado a 19,414 GB frente a los 32,770 GB de la variante BFP8, con una degradacion medida de KL de 0,02894 respecto a BF16 (frente a 0,00074 en BFP8).

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de un modelo de ~27B en aceleradores de inferencia alternativos a NVIDIA/AMD, con metricas de rendimiento publicadas en Blackhole (TT-QuietBox 2) y una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion, DeltaNet y MLP; cuantizado en block floating point para Tensix |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no inferir tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la version alojada en Qwen Cloud anuncia 1M por defecto, pero no se confirma para estos pesos) |
| Tipos de cuantizacion | bfloat4_b (atencion, DeltaNet, MLP) + bfloat8_b (LM head) en `bfp4-packed/`; bfloat8_b (atencion, DeltaNet, MLP) + bf16 resto en `bfp8-packed/`; resto en bf16 |
| Idiomas soportados | no disponible de forma explicita; los conjuntos de evaluacion KL incluyen ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con componentes de atencion, capas DeltaNet y bloques MLP, segun se desprende de las carpetas de cuantizacion descritas en la model card. La cuantizacion aplicada por Xylolabs usa block floating point (BFP), un esquema en el que bloques de valores comparten un exponente y cada elemento conserva una mantisa reducida; de ahi las variantes bfloat4_b y bfloat8_b. Los pesos se almacenan como tiles Tensix, el formato nativo de las NPU de Tenstorrent, y se cargan mediante tensix-runner (version e4361257 o posterior). Alternativamente, `tensix_bfp.packed` de tensix-bfp-gptq permite desempaquetar a un checkpoint bf16 compatible con Transformers.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base. La model card cita el informe tecnico Qwen3 (arXiv:2505.09388) como referencia de la familia, pero no describe el proceso de entrenamiento de Qwen3.8-27B. La innovacion tecnica destacable de esta publicacion es el propio pipeline de cuantizacion BFP para Tensix: la carpeta empaquetada conserva valores identicos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0), y en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos, con PCC de al menos 0,99999 en las capas 0, 32 y 63.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de la familia Qwen3.8 orientada a codigo, trabajo profesional e investigacion.
- Procesamiento multimodal image-text-to-text: el pipeline declarado es image-text-to-text; no obstante, la torre de vision no se ejecuta todavia en el dispositivo Tensix segun la model card.
- Codigo y matematicas: la familia Qwen3.8 se presenta con mejoras sustanciales en codigo e investigacion, aunque no se aportan cifras concretas en la informacion disponible.
- Capacidades multilingues: los conjuntos de evaluacion KL incluyen textos en ingles y coreano; no se detalla la lista completa de idiomas.
- Tool calling / function calling: no confirmado para estos pesos en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar `bfp4-packed/` o `bfp8-packed/` con tensix-runner en Wormhole o Blackhole para servir inferencia de texto sin GPU. Es el caso de uso principal del repositorio y el unico documentado con metricas.
- Evaluacion de cuantizacion BFP: comparar la degradacion KL de BFP4 (0,02894) frente a BFP8 (0,00074) y frente a la referencia Q4_K_M para decidir el equilibrio precision/tamano en produccion.
- Servicio de chat de texto en Blackhole: con 1.303 tok/s de prefill pp512 y 10,9 tok/s de decodificacion tg128 en TT-QuietBox 2, es adecuado para asistentes conversacionales de baja concurrencia (batch 1) en entornos con restricciones energeticas (107,4 W de decodificacion).
- Investigacion en aceleradores alternativos: usar el modelo como banco de pruebas para estudiar el rendimiento de transformers multimodales en NPU Tensix, comparando prefill, decodificacion y consumo.
- Conversion a bf16 para pipelines Transformers: desempaquetar con `tensix_bfp.packed unpack` y reutilizar el checkpoint en vLLM, SGLang o TokenSpeed si se dispone de GPU, manteniendo la fidelidad medida.
- Generacion de codigo y tareas profesionales en un entorno de bajo consumo: aprovechar las capacidades del modelo base Qwen3.8-27B en un despliegue Tensix cuando el objetivo sea reducir el consumo electrico frente a GPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), dos chips p300c en tensor parallel, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner 5fd3503 sobre TT-NN 0.83.0:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 1.303 | 393,0 | 10,9 | 10,8 | 107,4 |

Fidelidad de cuantizacion (KL medio respecto a BF16):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 | Cobertura de la evaluacion KL |
|---|---:|---:|---|
| Xylolabs BFP4 `bfp4-packed/` | 19,414 | 0,02894 | 16.240 posiciones, cuatro textos (Wikipedia ingles, Wikipedia coreano, respuesta del modelo a "Write an encyclopedia article."), secuencias de hasta 1.024 tokens |
| Xylolabs BFP8 `bfp8-packed/` | 32,770 | 0,00074 | 4.094 posiciones de texto ingles y coreano (WikiText-2 test, Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se aportan cifras de rendimiento para la variante BFP4 en dispositivo.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No esta pensado para GPU NVIDIA/AMD en su formato empaquetado.
- VRAM estimada: no aplica en el formato nativo; el modelo reside en memoria de la NPU. Como referencia de tamano, `bfp4-packed/` ocupa 19,414 GB y `bfp8-packed/` 32,770 GB empaquetados.
- GPU recomendadas: no aplica para el formato Tensix. Tras desempaquetar a bf16, el checkpoint resultante requiere GPU con memoria suficiente para un modelo de ~27B en bf16 (no se especifica el tamano exacto).
- Cabe en GPU de consumo: no en formato Tensix. El checkpoint bf16 desempaquetado no cabe en GPUs de consumo tipicas; se requeriria cuantizacion adicional.
- Opciones de despliegue: tensix-runner (obligatorio, version e4361257 o posterior) para Tensix; transformers, vLLM, SGLang o TokenSpeed solo tras desempaquetar a bf16 con tensix-bfp-gptq.
- Latencia y throughput: en Blackhole TT-QuietBox 2, primer token en 393,0 ms con prompt de 512 tokens, 10,9 tok/s de decodificacion a batch 1 y 107,4 W de consumo en decode. No hay datos publicados para Wormhole ni para BFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 (este) | no disponible | no disponible | Tensix BFP4/BFP8 (19,4 / 32,8 GB) | Apache 2.0 | Hugging Face, 153 descargas |
| Qwen3.8-27B (base) | ~27B (segun nombre) | no disponible | safetensors Transformers, vLLM, SGLang, TokenSpeed | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5 / Qwen3.6 (generaciones previas) | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a la familia Qwen porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con cuantizacion para Tensix. No se dispone de cifras de benchmarks de tareas para establecer una comparacion de rendimiento con alternativas.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en el dispositivo Tensix: solo se admiten prompts de texto en la ruta documentada, pese a que el pipeline declarado sea image-text-to-text.
- El rendimiento publicado corresponde unicamente a `bfp8-packed/` en Blackhole; no hay metricas en dispositivo para BFP4 ni para Wormhole.
- La cuantizacion BFP4 introduce una degradacion KL de 0,02894 respecto a BF16, muy superior a la de BFP8 (0,00074); conviene validar la calidad en la tarea concreta antes de produccion.
- Dependencia estricta de tensix-runner e4361257 o posterior y de TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0) para reproducir los resultados.
- El recuento de parametros del Hub no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- No se detalla la lista completa de idiomas soportados ni el contexto maximo de estos pesos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada para el modelo base; se heredan los del modelo Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE con los cambios realizados.
- El modelo base referencia Qwen Cloud como servicio gestionado con contexto de 1M por defecto, pero esa cifra no se confirma para estos pesos cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card upstream (commit referenciado): https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de tensix-runner usado en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Benchmarks completos del repositorio: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4/blob/main/BENCHMARKS.md
