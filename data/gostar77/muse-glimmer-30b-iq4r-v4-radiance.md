# gostar77/muse-glimmer-30b-iq4r-v4-radiance

## Resumen

Muse Glimmer 30B IQ4R-V4 Radiance es una cuantizacion derivada del modelo base Meta Muse Glimmer 30B, publicada por el usuario gostar77 en Hugging Face. Se distribuye como contenedor de inferencia nativo de Radiance (`.rad`), no como checkpoint de Transformers, GGUF ni safetensors, y esta pensada para ejecutarse con el runtime Radiance 2.1.0 o superior usando la arquitectura `museglimmer_ct` y los kernels `libr4d`.

El contenedor ocupa 26.207.633.408 bytes (24,40 GiB) e incluye 1.261 tensores, de los cuales 395 estan cuantizados y 866 se mantienen en su forma original. La cuantizacion combina trellises calculados `fwht128` con `tcq=16` y act-order: U4 para Q/K/V/gate y las lineales gate/up/down del MLP, y U5 para la salida de atencion. Ademas incorpora un drafter DFlash2 local para decodificacion especulativa, con atencion y lineales FC en U4 y MLP en U3.

Su relevancia radica en que ofrece una via de despliegue de bajo nivel de memoria para un modelo de 30B en una unica GPU AMD RDNA4 (Radeon AI PRO R9700), con soporte de cache KV en i8 y una perdida de fidelidad medida frente a BF16 de solo un 0,45% en perplejidad sobre el corpus de validacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Meta Muse Glimmer 30B (`museglimmer_ct` en Radiance), con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado como `max-model-len` en el ejemplo de serving) |
| Tipos de cuantizacion | IQ4R-V4: trellises `fwht128` con `tcq=16`, U4 para Q/K/V/gate y MLP gate/up/down, U5 para salida de atencion; DFlash2 en U4 (atencion y FC) y U3 (MLP); cabeza de salida, embeddings, normas, torre de vision, selector/codebooks y convoluciones en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base; el repositorio no concede derechos adicionales) |
| Formato de pesos | Contenedor `.rad` nativo de Radiance (no es Transformers, GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es Meta Muse Glimmer 30B, un transformer de 30.000 millones de parametros con torre de vision y un vocabulario de 202.048 tokens. La cuantizacion IQ4R-V4 aplica trellises calculados `fwht128` con `tcq=16` y act-order donde esta configurado. Las lineales gate/up y down del MLP se ajustaron con GPTQ usando las Hessianas RADGRAM2 de Muse TP2 correspondientes; las Hessianas de atencion no se capturaron, por lo que esas reglas de receta usan el fallback de redondeo mas cercano sin Gram.

El contenedor incorpora un drafter DFlash2 local para decodificacion especulativa. Sus lineales de atencion y FC usan U4 y las del MLP usan U3, todas con el fallback sin Gram. La cabeza de salida del DFlash2 permanece en BF16 porque el vocabulario de 202.048 tokens no esta soportado por los kernels de cabeza cuantizada rotada. La cabeza de salida del modelo objetivo, los embeddings, las normas, la torre de vision, el selector/codebooks y los pesos de convolucion se mantienen en BF16 o en su forma original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 131.072 tokens.
- Decodificacion especulativa mediante drafter DFlash2 con ventana adaptativa (`draft-window: adaptive`) y numero de tokens especulativos en modo `auto`.
- Soporte de cache KV en i8 (E4M3/fp8 no esta soportado por el plugin de este contenedor).
- Capacidad multimodal de vision heredada del modelo base (torre de vision en BF16), aunque el autor indica que el serving de imagenes no esta cubierto por las mediciones publicadas y recomienda `mm-max-patches: 0` para serving solo de texto.
- Serving con batching limitado: el ejemplo de configuracion usa `max-num-seqs: 1` y `max-num-batched-tokens: 4096`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Serving de texto de un solo flujo en GPU AMD RDNA4: el contenedor esta validado en una Radeon AI PRO R9700 con TP1, lo que permite desplegar un modelo de 30B en una unica tarjeta de gama profesional con 30.000 MiB de memoria asignada.
- Generacion de texto con contexto largo: la configuracion admite `max-model-len: 131072`, adecuada para tareas de resumen de documentos extensos o analisis de codigo de gran tamano en una sola pasada.
- Decodificacion de baja latencia con especulacion: el drafter DFlash2 con ventana adaptativa acelera la fase de decode; en la medicion del autor se aceptaron 1.587 de 4.259 borradores (37,3%) y se alcanzaron 70,24 tok/s en decode tras un prefill de 32.495 tokens.
- Evaluacion de cuantizaciones en pipelines de investigacion: el repositorio incluye la receta exacta de conversion (`data/recipes/museglimmer-30b-iq4r-v4.recipe`) y el dataset de calibracion, lo que permite reproducir la conversion desde el modelo BF16 y comparar fidelidad frente a la referencia.
- Despliegue en entornos con restricciones de memoria: el contenedor de 24,40 GiB es una alternativa al BF16 completo para maquinas con 30 GB de VRAM, manteniendo una perplejidad solo un 0,45% superior a la referencia BF16 en el corpus de validacion.
- Integracion en servicios de inferencia basados en Radiance: el ejemplo de YAML de configuracion facilita el arranque con `radiance --config FILE`, con parametros de memoria, cache KV y batching ya definidos.
- Uso como base para variantes mas agresivas: el autor publica variantes IQ4R-S-V4 de 17,84-19,60 GiB en un repositorio hermano, utiles cuando la VRAM disponible es menor que la requerida por este contenedor.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento y fidelidad, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

Rendimiento en TP1 sobre Radeon AI PRO R9700 (dispositivo fisico 2), con cache KV i8, sin prefix cache, DFlash2 adaptativo y prompt de registros numerados unicos:

| Test | Resultado |
|---|---:|
| Prefill de 32.495 tokens | 2.295 tok/s |
| Decode posterior de 2.048 tokens | 70,24 tok/s |
| Borradores DFlash2 aceptados | 1.587 / 4.259 (37,3%) |
| Tiempo total | 43,3 s |

Fidelidad con teacher forcing sobre 271.810 posiciones de 568 documentos con plantilla de Muse, frente a la referencia BF16 (512 tokens top de referencia mas cola), con cache KV i8:

| Metrica | Valor |
|---|---:|
| KL media (BF16 vs. candidato) | 0,012134 |
| Acuerdo top-1 | 96,099% |
| Perplejidad del candidato | 4,2289 |
| Perplejidad de referencia BF16 | 4,2099 |

La perplejidad del candidato es un 0,45% superior a la de la referencia BF16. El autor advierte que estas mediciones de fidelidad son especificas del corpus y no constituyen afirmaciones sobre benchmarks de tareas generales, y que el resultado de velocidad corresponde a esta configuracion exacta de una tarjeta y no es una comparacion equivalente con mediciones previas con cache KV en FP8.

## Requisitos de hardware

- VRAM estimada: el ejemplo de configuracion de Radiance asigna `gpu-memory-mib: 30000` (aproximadamente 30 GB) para el contenedor de 24,40 GiB con cache KV i8 y contexto de 131.072 tokens.
- GPU recomendadas: el autor valida el contenedor en una AMD Radeon AI PRO R9700 (RDNA4) con TP1. No se documentan validaciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no hay datos publicados. El tag `amd-rdna4` sugiere soporte para la arquitectura RDNA4, pero no se especifica que modelos concretos de consumo estan soportados.
- Opciones de despliegue: runtime Radiance 2.1.0 o superior con arquitectura `museglimmer_ct` y kernels `libr4d`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` no es GGUF ni safetensors.
- Latencia y throughput: 2.295 tok/s en prefill de 32.495 tokens y 70,24 tok/s en decode de 2.048 tokens, medidos en TP1 sobre una Radeon AI PRO R9700 con cache KV i8 y DFlash2 adaptativo.
- Restricciones de configuracion: `max-num-seqs: 1`, `max-num-batched-tokens: 4096`, `kv-cache-dtype: i8` (E4M3/fp8 no soportado por el plugin); para serving solo de texto se recomienda `mm-max-patches: 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 30B IQ4R-V4 Radiance (este) | 30B | 131.072 tokens | `.rad` (Radiance) | Apache-2.0 | 24,40 GiB, drafter DFlash2, validado en RDNA4 |
| Muse Glimmer 30B IQ4R-S-V4 Radiance (`gostar77/muse-glimmer-30b-iq4r-s-v4-radiance`) | 30B | no disponible | `.rad` (Radiance) | Apache-2.0 | Variante mas agresiva: `bf16vision/` 19,60 GiB e `i8vision/` 17,84 GiB (requiere Radiance 2.3.0+) |
| Meta Muse Glimmer 30B (modelo base) | 30B | no disponible | BF16 (Transformers) | Apache-2.0 | Referencia de fidelidad; requiere mucha mas memoria que el contenedor cuantizado |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento de este contenedor con el modelo base u otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El contenedor no es un checkpoint de Transformers, GGUF ni safetensors; solo puede ejecutarse con Radiance 2.1.0 o superior y los kernels `libr4d`. No es utilizable en vLLM, llama.cpp, Ollama ni TGI.
- La cache KV en i8 es la unica soportada por el plugin; E4M3/fp8 no esta soportado.
- El serving de imagenes no esta cubierto por las mediciones publicadas; el autor recomienda `mm-max-patches: 0` para serving solo de texto.
- Las mediciones de fidelidad (KL media 0,012134, perplejidad 4,2289 frente a 4,2099) son especificas del corpus de 568 documentos con plantilla de Muse y no constituyen una evaluacion de tareas generales.
- Las mediciones de velocidad corresponden a una configuracion exacta de una tarjeta (Radeon AI PRO R9700, dispositivo fisico 2, TP1, cache KV i8, sin prefix cache, DFlash2 adaptativo) y no son comparables de forma equivalente con mediciones previas con cache KV en FP8.
- El modelo base puede presentar sesgos y riesgo de alucinacion propios de los modelos de lenguaje de su clase; no se documentan analisis especificos de sesgo en la informacion disponible.
- La licencia Apache-2.0 se hereda del modelo base; el repositorio no concede derechos adicionales y remite a `LICENSE` y `USAGE_POLICY.md` del lanzamiento upstream de Muse Glimmer.
- El dataset de calibracion asociado contiene solo los ficheros RADGRAM2 finales y no incluye los prompts de calibracion en bruto, lo que limita la reproducibilidad completa de la calibracion.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, por lo que la validacion independiente por parte de la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/muse-glimmer-30b-iq4r-v4-radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante IQ4R-S-V4: https://huggingface.co/gostar77/muse-glimmer-30b-iq4r-s-v4-radiance
- Dataset de calibracion: https://huggingface.co/datasets/gostar77/muse-glimmer-30b-iq4r-v4-calibration
