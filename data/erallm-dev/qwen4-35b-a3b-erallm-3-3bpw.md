# erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw

## Resumen

Qwen4-35B-A3B-EraLLM-3.3bpw es una cuantizacion de 3,3030 bits por peso del modelo MoE Qwen4-35B-A3B de Qwen, publicada por erallm-dev (proyecto EraLLM) el 9 de diciembre de 2026. El checkpoint ocupa 21,70 GiB en disco (38,7 GB de repositorio completo) y esta disenado para ejecutarse de forma nativa en una unica RTX 4090 de 24 GB por CUDA o en Apple Silicon de 32 GB por Metal.

La relevancia de esta variante reside en su relacion tamano-fidelidad: segun el autor, supera a GGUF Q4_K_M en -12,0 % de KL sobre el conjunto Public 530k y -18,7 % de KL macro en chat, siendo 11,84 GiB mas pequena (13,04 GiB incluyendo MTP). Frente a cuantizaciones mas grandes como Unsloth UD-Q4_K_XL o ExLlamaV3 4,17bpw queda por detras en fidelidad, pero deja mas margen de cache KV para contexto largo.

Se distribuye bajo licencia Apache-2.0, con el formato propietario del runtime `erallm`, que no es compatible con `transformers`. El proyecto ofrece variantes hermanas de 4,2, 5,1 y 6,1 bpw para quienes dispongan de mas VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, con RMSNorm de convencion zero-centred |
| Parametros totales | 35B (segun nomenclatura del modelo base; no se detalla en la ficha) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no se detalla en la ficha) |
| Longitud de contexto | No disponible (el autor menciona mediciones de VRAM a 512 tokens y a 4k, sin declarar la ventana maxima) |
| Tipos de cuantizacion | 3,3030 bpw medidos (trellis-w15); familia disponible en 4,2 / 5,1 / 6,1 bpw |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; no se enumera la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint nativo `erallm` (no legible por `transformers`); reparto en shards non-PLE (14,38 GiB) + PLE (7,30 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta ficha corresponde a una cuantizacion post-entrenamiento realizada por erallm-dev mediante cuantizacion trellis-w15 (codificacion en trellis con ventana de 15), que alcanza una tasa medida de 3,3030 bits por peso y un almacenamiento de 21,70 GiB. El checkpoint v2 introduce pesos de RMSNorm con convencion zero-centred y separa los shards en dos grupos: non-PLE (14,38 GiB) y PLE (7,30 GiB).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de datos ni si se aplicaron etapas de RLHF o DPO. La evaluacion de la cuantizacion se realizo contra el profesor BF16 evaluado en FP32 (`base_fp32`, TF32 desactivado), con reduccion completa de vocabulario en FP64 y enrutado Hard Top-8. El manifiesto del checkpoint es `efee59b2`.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts en un unico turno o multi-turno.
- Razonamiento de tipo cadena de pensamiento y respuesta directa, heredado de la familia Qwen4.
- Soporte multilingue segun la etiqueta del repositorio (lista concreta de idiomas no disponible).
- Ruta de enrutado MoE con Top-8 expertos por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B.
- Compatibilidad con decodificacion especulativa en el runtime `erallm` (desactivada en las mediciones reportadas).
- Formato de chat conversacional y servidor HTTP compatible con la API OpenAI (`/v1/chat/completions`).
- Capacidades de vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en estacion de trabajo local: el checkpoint cabe en una RTX 4090 con 14,51 GiB de VRAM pico a 512 tokens y 14,83 GiB a 4k, lo que permite mantener conversaciones largas con la cache KV en GPU sin offload.
- Despliegue en macOS con Apple Silicon de 32 GB: segun el autor, esta es la variante recomendada para esa clase de memoria (mediciones v1 de aproximadamente 23,1 GiB de RSS pico en Metal).
- Servicio de inferencia local con API OpenAI: el comando `erallm serve --backend cuda` expone `/v1/chat/completions`, integrable en aplicaciones existentes sin reescribir clientes.
- Evaluacion de cuantizaciones: los datos de KL (0,082364 en Public 530k y 0,069777 en chat 152i macro) permiten comparar esta variante con otras cuantizaciones del mismo modelo base para elegir el compromiso tamano-fidelidad.
- Procesamiento batch en GPU consumer: la tasa de 215,6 tok/s medida en la RTX 4090 (media de 2 repeticiones en caliente, 128 tokens generados, sin decodificacion especulativa) es adecuada para tareas por lotes sin requisitos estrictos de latencia.
- Prototipado e investigacion en entornos sin acceso a GPU enterprise: permite trabajar con un MoE de 35B en hardware de escritorio o portatil de gama alta, algo inviable con el modelo en BF16.
- Aplicaciones con contexto largo en una unica GPU de 24 GB: al consumir 14,83 GiB a 4k frente a los 18,51 GiB de la variante 4,2 bpw, deja mas espacio para la cache KV.

## Benchmarks y rendimiento

| Metrica | 3.3bpw | 4.2bpw | 5.1bpw | 6.1bpw |
|---|---:|---:|---:|---:|
| Tasa medida | 3,3030 bpw | 4,2401 bpw | 5,0988 bpw | 6,1430 bpw |
| Disco | 21,70 GiB | 27,85 GiB | 33,48 GiB | 40,33 GiB |
| KL Public 530k | 0,082364 | 0,047462 | 0,033720 | 0,026333 |
| KL macro chat 152i | 0,069777 | 0,035512 | 0,024894 | 0,017965 |
| RTX 4090 CUDA (Hard) | 215,6 tok/s · 14,51 GiB VRAM | 213,2 tok/s · 18,18 GiB | 147,3 tok/s · 21,50 GiB | >24 GiB VRAM |

Segun el autor, la variante 3.3bpw obtiene un resultado agrupado de 85,24 % (84,62 % macro) en una evaluacion pareada de 5 benchmarks con EvalScope 1.15.1 (n=4.958 items comunes en Global-MMLU-Lite, GSM8K, IFEval, MATH-500 y GPQA Diamond), estadisticamente empatada con los otros 8 checkpoints evaluados. La informacion proporcionada esta truncada en ese punto, por lo que no se dispone del resto del parrafo ni del desglose por benchmark. El prefill medido en RTX 4090 se situa entre 11,0k y 12,5k tok/s.

## Requisitos de hardware

- VRAM pico en RTX 4090: 14,51 GiB a 512 tokens y 14,83 GiB a 4k, suficiente para una GPU de 24 GB con margen para cache KV.
- Apple Silicon: recomendado para 32 GB; los Mac de 24 GB son insuficientes para cualquier variante de la familia, segun el autor. Mediciones v1 reportaron alrededor de 23,1 GiB de RSS pico en Metal; las de v2 no se han re-medido.
- GPU recomendadas: RTX 4090 (24 GB) con `--backend cuda`; Apple Silicon de 32 GB con `--backend metal`. No se indican requisitos para A100, H100 u otras GPU de datacenter.
- Backends de despliegue: exclusivamente `erallm` (v0.1.5 minimo, v0.3.0 recomendado por CUDA nativo en Windows x64 y coalescing de slabs MoE); no es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Rendimiento medido: 215,6 tok/s de generacion en RTX 4090 con `erallm v0.3.0` (commit `93ac691`), sin offload, 40 capas nativas, `--speculative off`, media de 2 repeticiones en caliente y 128 tokens generados.
- Requisito de version: versiones anteriores a v0.1.5 no pueden cargar checkpoints v2 por el cambio a RMSNorm zero-centred.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Observaciones |
|---|---|---|---|---|
| Qwen4-35B-A3B-EraLLM-3.3bpw | 21,70 GiB (3,30 bpw) | erallm | Apache-2.0 | Mejor KL que GGUF Q4_K_M con 11,84 GiB menos |
| GGUF Q4_K_M del mismo base | 33,54 GiB (34,74 con MTP) | GGUF | Apache-2.0 (heredada) | KL Public 530k 12,0 % peor y macro chat 18,7 % peor que 3.3bpw |
| Unsloth UD-Q4_K_XL | 33,75 GiB | GGUF | Apache-2.0 | +12,06 GiB mayor; mejor fidelidad que 3.3bpw segun el autor |
| ExLlamaV3 4,17bpw | 38,28 GiB | ExLlamaV3 | Apache-2.0 | +16,58 GiB mayor; mejor fidelidad que 3.3bpw segun el autor |
| EraLLM 4.2 / 5.1 / 6.1 bpw | 27,85 / 33,48 / 40,33 GiB | erallm | Apache-2.0 | Variantes hermanas con menor KL y mayor consumo de VRAM |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K desagregados para este checkpoint, ni comparaciones frente a cuantizaciones AWQ, GPTQ o EXL2 de otros modelos.

## Limitaciones y advertencias

- El formato de pesos es propietario de `erallm`: `transformers` no puede leerlo, y el ecosistema de herramientas habitual (vLLM, llama.cpp, Ollama, TGI) no lo soporta.
- Se requiere `erallm >= v0.1.5` de forma obligatoria; las versiones anteriores fallan al cargar el checkpoint v2.
- Los Mac de 24 GB de memoria unificada son insuficientes para cualquier variante de la familia.
- Las mediciones de Metal de la version v2 no se han vuelto a realizar; las cifras de 23,1 GiB de RSS pico corresponden a la v1.
- La fidelidad es inferior a la de checkpoints mas grandes (UD-Q4_K_XL, ExLlamaV3 4,17bpw) y de forma monotona a las variantes 4.2, 5.1 y 6.1 bpw del mismo proyecto.
- La evaluacion con EvalScope queda estadisticamente empatada con los demas checkpoints evaluados; el desglose por benchmark no esta completo en la informacion disponible.
- No se especifica la longitud maxima de contexto, la lista de idiomas cubiertos ni los sesgos del modelo base.
- La model card no aporta datos sobre alucinacion, filtraciones de seguridad ni evaluaciones de robustez en produccion.
- La licencia Apache-2.0 permite uso comercial, pero no cubre la disponibilidad de herramientas del ecosistema para despliegue en infraestructura estandar.
- El repositorio registra 273 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada.

## Enlaces

- [Hugging Face: erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw](https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Variante 4.2bpw](https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw)
- [Variante 5.1bpw](https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw)
- [Variante 6.1bpw](https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw)
- [Coleccion EraLLM Qwen4-35B-A3B](https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589)
- [Sitio del proyecto erasllm.dev](https://erallm.dev)
- [Repositorio GitHub](https://github.com/erallm/erallm)
- [Releases](https://github.com/erallm/erallm/releases)
- [Paquete en crates.io](https://crates.io/crates/erallm)
- [Paquete en PyPI](https://pypi.org/project/erallm/)
- [ADR-0004: single-brand public surface](https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md)
