# jalenluorion/Qwen4-35B-A3B-prefetchable-store

## Resumen

Qwen4-35B-A3B-prefetchable-store es un empaquetado del modelo base Qwen/Qwen4-35B-A3B (Apache-2.0) realizado por el usuario jalenluorion, orientado a un motor de inferencia C++/Metal/Swift respaldado por SSD llamado prefetchable-store. El modelo conserva la arquitectura MoE del original (35B parametros totales, 3B activos) pero redistribuye los 10.240 expertos enrutados y una memoria n-gram de 160 millones de filas a almacenamiento SSD, manteniendo en memoria solo atencion, expertos compartidos, normas y gates del router. El objetivo es ejecutar un MoE de gran tamano en Apple Silicon con 16 GB de RAM o incluso en iPhone (12 GB y 6 GB), algo inviable si los pesos completos residieran en memoria.

La relevancia de este empaquetado radica en su estrategia de streaming asincrono: los expertos se leen bajo demanda desde ficheros binarios en SSD hacia una cache de memoria bloqueada y acotada, con dos modos de ejecucion (`exact`, sin perdida, y `fast`, con enrutado consciente de cache). El repositorio ocupa 137,2 GB e incluye perfiles diferenciados para Mac, iPhone 17 Pro e iPhone 15 Plus. Es un proyecto experimental de un autor individual, con 92 descargas y 0 likes en el momento de la consulta, y no dispone de model card convencional ni de datos de evaluacion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 capas (30 Gated DeltaNet + 10 sparse QSA, patron LLLQ), 4x hyper-connections, hidden 2048 |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base; top_k = 8 expertos de 256 por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados en 4-bit affine (`aff4_g64`, grupo 64, escala y sesgo f16); pesos residentes en 8-bit affine (`resident_q8`) o 4-bit affine calibrado (`resident_q4`); memoria n-gram en int8 con escala f16 por fila (`int8_row_ngram`) |
| Idiomas soportados | No disponible (la model card indica "Text only") |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (embeddings), ficheros binarios propios (`store/layer_00..39.bin`, `ngram/part_00..15.bin`, `derived/resident_q8...bin`, `derived/resident_q4...bin`), manifiesto `moved-store.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B y no modifica el backbone: segun la model card, los pesos del backbone permanecen congelados. La arquitectura combina 40 capas con un patron LLLQ que alterna 30 capas Gated DeltaNet y 10 capas sparse QSA, con 4x hyper-connections y dimension oculta 2048. El componente MoE consta de 256 expertos enrutados por capa (10.240 en total) con top_k = 8 activos por token. Ademas, el empaquetado anade una memoria n-gram de 160.003.584 filas de dimension 128 (16 filas por token) almacenada en SSD.

La innovacion principal no esta en el entrenamiento sino en el despliegue: los expertos enrutados y la memoria n-gram residen en SSD y se transmiten de forma asincrona a una cache de memoria bloqueada y acotada, mientras atencion, expertos compartidos, normas y gates del router permanecen residentes en RAM. El motor ofrece dos modos: `exact` (ejecucion 100% sin perdida respecto a los pesos almacenados, con 0 diferencias en `--verify-check 32`) y `fast` (politica de enrutado consciente de cache con reutilizacion sticky ponderada por profundidad, beta=0.15, numero dinamico de expertos con dynk=0.80 y descarte de expertos ausentes con w=0.15). En modo `fast` se reporta una KL de enrutado de 0.08729, un delta NLL de -0.00223 y un 89,79% de top-1.

Se mencionan palancas experimentales opt-in: gates cache-sticky (DMG2-SW + DMENG_STICKY_PF=1, con KL de modelo completo de 0.074149 y mejora de 23,45 a 29,25 tok/s en Base M4 con cache de 6,6 GB, reduciendo lecturas SSD de 41,09 a 26,89 MB/tok), un drafter de difusion por bloques DFlash v5 (5 capas, block=8, 398,5 MB, final_tau=4,016/8) y un compensador residual DMC1 (rank=128, 125,8 MB, que mejora la KL en bucle cerrado de 0,360072 a 0,321775). No se proporcionan datos sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional (`--chat`) y mediante API local compatible con OpenAI y Anthropic (integracion con OpenCode).
- Razonamiento y generacion de codigo, con decodificacion especulativa medida sobre tareas de codigo (33,80 a 37,89 tok/s en modo `fast`).
- Ejecucion MoE con streaming de expertos desde SSD, con dos modos de calidad (`exact` y `fast`).
- Memoria n-gram de 160 millones de filas como componente auxiliar de prediccion.
- Decodificacion especulativa mediante drafter DFlash v5 (opt-in).
- Soporte de perfiles de despliegue para Mac (16 GB+), iPhone 17 Pro (12 GB) e iPhone 15 Plus (6 GB) mediante la app PhoneStore.
- Solo texto: la model card indica explicitamente "Text only"; no se mencionan capacidades de vision ni audio.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en Mac con 16 GB de RAM: el perfil `mac` con pesos residentes `resident_q8` y cache de expertos de 6,6 GB permite ejecutar el modelo en Base M4 a 20,14 tok/s en modo `exact` y hasta 33,65 tok/s en modo `fast`, algo imposible cargando los 35B completos en memoria.
- Ejecucion en iPhone de gama alta: el perfil `phone` (iPhone 17 Pro, 12 GB) y `phone-small` (iPhone 15 Plus, 6 GB) con pesos residentes `resident_q4` habilitan chat de texto en dispositivo mediante la app PhoneStore.
- Servidor local compatible con OpenAI y Anthropic: `dmserve.py` expone una API en el puerto 8090 con streaming (TTFT de 3,32 s en frio y 0,68 s en caliente) para integrarse con clientes como OpenCode.
- Generacion de codigo asistida en estacion de trabajo Apple Silicon: el modo `fast` con decodificacion especulativa alcanza 37,89 tok/s en tareas de codigo sobre Base M4, adecuado para autocompletado y generacion de fragmentos.
- Experimentacion con politicas de enrutado MoE: los modos `exact` y `fast`, junto con las palancas DMG2-SW, DFlash v5 y DMC1, permiten medir el compromiso entre calidad (KL, delta NLL, top-1) y rendimiento (tok/s, MB/tok leidos de SSD).
- Investigacion sobre inferencia respaldada por SSD: el proyecto sirve como banco de pruebas para tecnicas de prefetch, cache sticky y cuantizacion affine de expertos en arquitecturas MoE de gran escala.
- Despliegue en entornos con memoria limitada y almacenamiento rapido: al mantener solo atencion, normas y gates en RAM, el consumo de memoria residente se reduce a los ficheros `resident_q8` o `resident_q4`, lo que facilita ejecutar el modelo en equipos con 6-16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones del motor en Base M4 16 GB (perfil `mac`, cache de expertos de 6,6 GB, medianas de 3 repeticiones):

| Metrica | `exact` | `fast` (q4m / q4) |
|---|---|---|
| Decodificacion simple | 20,14 tok/s | 31,16 / 33,65 tok/s |
| Decodificacion especulativa (codigo) | 23,76 tok/s | 33,80 / 37,89 tok/s (31,87 q4m chat) |
| Verificacion Metal W=8 | — | 84,67 ms (q4m) / 83,11 ms (q4) |
| Prefill Metal (2048 tokens) | 202,08 tok/s (10,13 s) | — |
| TTFT en streaming (`dmserve`) | — | 3,32 s en frio / 0,68 s en caliente |

Calidad del modo `fast`: KL de enrutado 0,08729, delta NLL -0,00223, top-1 89,79%. Con la palanca cache-sticky DMG2-SW: KL de modelo completo 0,074149, delta NLL +0,012973, top-1 86,76% y reduccion del 55,75% en fallos LRU simulados a 64. El drafter DFlash v5 alcanza final_tau=4,016/8 (acc0=0,5234, acc1=0,4961, acc2=0,4609) con 0/42 diferencias de paridad C++/Metal y 6,83 ms por pasada en Metal.

## Requisitos de hardware

- VRAM/RAM residente: los perfiles `mac` y `phone` usan pesos residentes `resident_q8` (8-bit affine, grupos de 64) y el perfil `phone-small` usa `resident_q4` (4-bit affine calibrado); la descarga de cada perfil es de 42,45 GB (`mac` y `phone`) y 41,31 GB (`phone-small`), con 69 ficheros.
- Cache de expertos: en Base M4 16 GB se midio con 6,6 GB de cache; el tamano es configurable y acotado.
- GPU/SoC recomendados: Apple Silicon (Metal), con perfiles para Mac de 16 GB o mas, iPhone 17 Pro (clase 12 GB) e iPhone 15 Plus (clase 6 GB). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni CUDA.
- Cabe en GPU consumer: si, en Apple Silicon de 16 GB (Base M4 medido); en iPhone de 12 GB y 6 GB mediante los perfiles `phone` y `phone-small`.
- Opciones de despliegue: motor propio `dmeng` (C++/Metal) con CLI, servidor local `dmserve.py` compatible con OpenAI y Anthropic, y app iOS PhoneStore (`apps/ios/MovedStore.xcodeproj`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,14 tok/s (`exact`) y hasta 33,65 tok/s (`fast`) en decodificacion simple; 37,89 tok/s con especulacion en codigo; prefill de 2048 tokens a 202,08 tok/s; TTFT de 3,32 s en frio y 0,68 s en caliente en Base M4 16 GB.
- Almacenamiento: el repo completo ocupa 137,2 GB; cada perfil requiere descargar 69 ficheros (41-42 GB) mas los ficheros de expertos y n-gram en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-prefetchable-store | 35B totales / 3B activos (MoE) | No disponible | 20,14-37,89 tok/s en Base M4 16 GB (motor propio) | Apache-2.0 | Hugging Face (92 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria. El empaquetado anade respecto al base la ejecucion respaldada por SSD, los modos `exact`/`fast`, los perfiles para Mac e iPhone y las palancas experimentales de enrutado y decodificacion especulativa.

## Limitaciones y advertencias

- Proyecto experimental de un autor individual (jalenluorion), con 92 descargas y 0 likes; no hay evidencia de validacion externa ni de soporte a largo plazo.
- Solo texto: la model card indica "Text only"; no hay vision, audio ni multimodalidad.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La longitud de contexto no esta documentada.
- El modo `fast` introduce perdida de calidad medible: KL de enrutado 0,08729, top-1 89,79% y descarte de expertos ausentes (w=0.15); no es equivalente al modo `exact`.
- Las palancas DMG2-SW, DFlash v5 y DMC1 son opt-in y experimentales; sus resultados provienen de mediciones del autor en Base M4, no de evaluaciones independientes.
- Dependencia fuerte de Apple Silicon y Metal: no se documenta soporte para CUDA ni para GPU NVIDIA; el despliegue en otros entornos requeriria adaptar el motor.
- Requiere almacenamiento SSD rapido y 41-42 GB de descarga por perfil; el rendimiento depende de la velocidad del SSD y del tamano de la cache de expertos.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el fichero LICENSE del repositorio.
- Los pesos del backbone estan congelados; el empaquetado no incluye fine-tuning adicional del modelo base.
- La fecha de creacion (2026-12-04) y actualizacion (2026-12-29) del repositorio son posteriores a la mayoria de referencias publicas; verificar la vigencia de los enlaces y del motor antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jalenluorion/Qwen4-35B-A3B-prefetchable-store
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor prefetchable-store: https://github.com/jalenluorion/prefetchable-store
- Documentacion de modelos del motor: https://github.com/jalenluorion/prefetchable-store/blob/main/docs/MODELS.md
