# AmaLS367/Phi-4-mini-instruct-AmaFloat

## Resumen

Phi-4-mini-instruct-AmaFloat es una redistribucion del modelo Phi-4-mini-instruct de Microsoft (3.8 B parametros) empaquetada en el formato propietario AmaFloat, desarrollado por el usuario AmaLS367. No es un finetune ni una cuantizacion: los pesos BF16 son identicos bit a bit a los del modelo original, pero se almacenan comprimidos mediante codificacion Huffman canonica del byte alto de cada valor BF16, mientras que el byte bajo se guarda sin comprimir. El resultado es una reduccion del 32,3 % en disco (de 7,672 GB a 5,193 GB) y del 31 % en VRAM para los pesos (de 7316 MiB a 5024 MiB), con logits identicos.

El modelo base Phi-4-mini-instruct es un transformer de 32 capas con grouped-query attention, RoPE aplicado sobre 96 de las 128 dimensiones de cabeza, vocabulario de 200k tokens con embedding atado y una ventana de contexto de 4096 tokens en las mediciones publicadas. La relevancia de esta variante radica en que permite ejecutar el modelo completo en 5938 MiB de VRAM (frente a 8050 MiB en BF16), lo que lo acerca al umbral de GPUs consumer de 8 GB, a costa de una penalizacion del 13 % en velocidad de decodificacion en una Tesla T4.

El proyecto esta en fase temprana: el repositorio tiene 0 descargas y 0 likes, la libreria `amafloat` es un runtime propio en Rust que no es compatible con `transformers`, y todas las mediciones publicadas provienen de una unica GPU (Tesla T4, sm_75).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4), 32 capas, grouped-query attention, RoPE en 96 de 128 dims de cabeza, longrope |
| Parametros totales | 3,8 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en las mediciones publicadas) |
| Tipos de cuantizacion | No es cuantizacion: compresion lossless de BF16 (Huffman canonico sobre el byte alto, byte bajo crudo). Formato `.amaf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.amaf` (formato propietario AmaFloat, shards); el modelo base usa safetensors |

Datos adicionales del empaquetado: tamano del repo 5,2 GB; pesos en disco 5,193 GB (67,7 % del BF16 original de 7,672 GB); pesos en VRAM 5024 MiB; modelo completo en VRAM 5938 MiB (8050 MiB en BF16); vocabulario de 200k tokens con embedding atado.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-4-mini-instruct de Microsoft: un transformer decoder-only de 3,8 B parametros y 32 capas con grouped-query attention, RoPE aplicado sobre las primeras 96 dimensiones de cada cabeza de 128 y longrope con factores de frecuencia por par y cos/sin escalados por el factor de atencion. El vocabulario es de 200k tokens con embedding atado a la capa de salida. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO, ya que la model card de esta redistribucion no los detalla.

La innovacion tecnica de esta variante es el esquema de compresion AmaFloat. Cada valor BF16 se descompone en byte alto (signo, exponente y bit superior de mantisa), que en redes entrenadas presenta una entropia de aproximadamente 2,6 bits y se codifica con un codigo Huffman canonico con longitud limitada y decodificacion por tabla LUT, y byte bajo (cola de mantisa), que se almacena crudo en orden natural. La decodificacion se realiza en registros dentro del kernel GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza logits identicos. El modo `--hz` mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificacion en un unico kernel CUDA persistente que integra las particularidades de Phi-3: `qkv_proj` y `gate_up_proj` fusionados, RoPE en las primeras 96 dimensiones y longrope. El comando `amafloat verify` permite comprobar que la decodificacion reproduce los bytes originales.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (los idiomas concretos no estan listados en la informacion disponible).
- Razonamiento y matematicas, heredados de Phi-4-mini-instruct.
- Generacion de codigo, con soporte de tool calling y function calling segun las capacidades del modelo base.
- Modo conversacional con plantilla de chat de la familia Phi-3/Phi-4.
- Ejecucion con pesos comprimidos en VRAM mediante el modo `--hz` del runtime AmaFloat.
- Cache KV comprimida opcional (`--kvz`), que reduce el cache de 512 a 406 MiB con contexto de 4096 tokens.
- No incluye vision, audio ni modo de razonamiento explicito (etiquetas think) segun la informacion disponible.

## Casos de uso

- Despliegue en GPUs de 8 GB: el modelo completo ocupa 5938 MiB con `--hz`, frente a 8050 MiB en BF16, lo que permite ejecutar Phi-4-mini en tarjetas consumer de 8 GB donde la version BF16 no cabe.
- Asistentes conversacionales locales: con 4096 tokens de contexto y un modelo de 3,8 B, es adecuado para chatbots de proposito general en equipos sin GPU dedicada de gran memoria, siempre que se instale el runtime AmaFloat.
- Generacion de codigo en entornos con memoria limitada: el modelo base soporta tool calling, por lo que puede integrarse en pipelines de asistencia de codigo donde la VRAM sea la restriccion principal.
- Prototipado en Colab gratuito: el proyecto incluye un notebook para T4 gratuita donde el modelo cabe con margen (5938 MiB de 15360 MiB) y decodifica a 29,1 tok/s.
- Servicio de inferencia con cache KV comprimida: el modo `--kvz` reduce el cache de 512 a 406 MiB a contexto 4096, util para servir varias peticiones concurrentes en una T4.
- Evaluacion de tecnicas de compresion lossless: el repositorio sirve como banco de pruebas reproducible para comparar logits y perplejidad entre `.amaf` y `.safetensors` en el mismo hardware.
- Distribucion con menor huella en disco: el formato reduce el peso en disco un 32,3 %, relevante para despliegues con almacenamiento o ancho de banda limitados.

## Benchmarks y rendimiento

Mediciones publicadas en Tesla T4 (16 GB, sm_75, Colab gratuito, driver 580.82, CUDA 13.0, contexto 4096):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 7,672 GB | 5,193 GB (67,7 %) |
| Pesos GEMV en VRAM | 7316 MiB | 5024 MiB (−31 %) |
| VRAM, modelo completo | 8050 MiB | 5938 MiB |
| Decodificacion (batch 1, 400 tokens, media de 3 rondas) | 33,7 tok/s (33,61–33,70) | 29,1 tok/s (28,91–29,40) |
| Perplejidad WikiText-2 (1023 tokens) | 6,3268 | 6,3268 (logits identicos) |
| Tiempo de carga (2 nucleos CPU) | 24–36 s | 50–62 s |

Con cache KV comprimida (`--hz --kvz`): cache de 512 a 406 MiB, modelo completo 5874 MiB, decodificacion 28,3 tok/s, mismos tokens greedy (logits dentro de 0,25 del cache BF16). Frente a `transformers` 5.24.1 en BF16 con atencion eager en la misma T4: mismo siguiente token, logits dentro de 0,375 (media 0,045), perplejidad 6,3303 frente a 6,3268 (NLL −0,03 %). La decodificacion con `--hz` es un 13 % mas lenta en la T4 porque el cuello de botella es la decodificacion Huffman y no el ancho de banda; el autor afirma que en GPUs memory-bound como las RTX 30/40 de portatil los mismos kernels decodifican entre un 7 y un 20 % mas rapido que BF16 en otros modelos, pero no se aportan mediciones de esos casos. El modelo no cabe en 4 GB ni con `--hz`. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5938 MiB para el modelo completo con `--hz`; 5874 MiB con `--hz --kvz`; 8050 MiB en BF16 sin compresion.
- GPU recomendadas: Tesla T4 (unica GPU medida), GPUs con sm_75 o superior segun el badge CUDA sm_75+.
- GPUs consumer: cabe en tarjetas de 8 GB con `--hz`; no cabe en 4 GB ni con compresion.
- Despliegue: exclusivamente mediante el runtime AmaFloat (Rust, `cargo build --release`), con `hf download` para obtener los pesos y `amafloat-run --hz` para inferencia. `transformers`, vLLM, llama.cpp, Ollama y TGI no pueden cargar el formato `.amaf` directamente.
- Latencia y throughput: 29,1 tok/s en T4 con `--hz` (33,7 tok/s en BF16), 28,3 tok/s con `--hz --kvz`; carga en 50–62 s con 2 nucleos CPU frente a 24–36 s en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | VRAM modelo completo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phi-4-mini-instruct-AmaFloat | 3,8 B | 4096 (medido) | `.amaf`, lossless BF16 | 5938 MiB (`--hz`) | MIT | Hugging Face, runtime AmaFloat |
| Phi-4-mini-instruct (BF16) | 3,8 B | no disponible en la informacion | safetensors BF16 | 8050 MiB | MIT | Hugging Face, `transformers` |
| Otros modelos de ~3-4 B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.amaf` no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere compilar el runtime AmaFloat en Rust, lo que anade friccion operativa y un riesgo de mantenimiento al ser un proyecto con 0 descargas y 0 likes.
- La compresion es lossless en logits, pero la decodificacion con `--hz` es un 13 % mas lenta en T4; el beneficio de velocidad en GPUs memory-bound es una afirmacion del autor sin mediciones publicadas.
- El tiempo de carga se duplica aproximadamente (50–62 s frente a 24–36 s con 2 nucleos CPU).
- La cache KV comprimida (`--kvz`) introduce diferencias de logits de hasta 0,25 respecto al cache BF16 por el reordenamiento de claves en la atencion.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- Los idiomas soportados no estan listados; el modelo base esta orientado principalmente al ingles.
- La ventana de contexto medida es de 4096 tokens; no se documenta soporte para contextos mayores en esta variante.
- Licencia MIT, sin restricciones de uso comercial conocidas, heredada del modelo base.
- Proyecto muy reciente (creado en diciembre de 2026) y sin comunidad: no hay garantias de soporte ni de estabilidad del formato.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Phi-4-mini-instruct-AmaFloat
- Repositorio GitHub del runtime: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#phi-4-mini-and-phi-35-mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/blob/main/LICENSE
