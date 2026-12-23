# dionaditya/sensenova-loop-9b-loopmax

## Resumen

SenseNova-Loop-9B LoopMax es una cabeza borrador (draft head) para decodificacion especulativa sobre el modelo objetivo SenseNova-Loop-9B, publicada por el usuario dionaditya. No es un modelo de lenguaje completo: el repositorio solo contiene `drafter.safetensors`, metadatos del contrato LoopMax v2 y `draft_config.json`, mientras que el backbone objetivo (9B) no se distribuye aqui y debe obtenerse por separado en la revision `ca05fa026b14e19a897afaa0c38d07809e84aabb` de `sensenova/SenseNova-Loop-9B`.

La cabeza es un transformer causal ligero de 2 capas, dimension 1024, 8 cabezas y 33,6 millones de parametros, condicionada por el estado oculto final congelado del objetivo en el ultimo token cacheado y por los embeddings de tokens congelados del objetivo, proyectados a traves de la LM head tambien congelada (vocabulario de 248.320 tokens). Se entreno con destilacion KL + CE contra estados ocultos y logits del profesor forzado, en 1200 pasos sobre 120 filas de open-perfectblend con longitud maxima 384.

Su relevancia es practica: permite acelerar la inferencia del objetivo de forma sin perdidas (lossless) en decodificacion voraz, con una ganancia medida de 1,14x en V100-SXM3-32GB (de 7,09 a 8,05 tok/s con gamma=2) y equivalencia exacta verificada para gamma 2, 4, 6 y 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal ligero (draft head), 2 capas, dim 1024, 8 cabezas |
| Parametros totales | 33,6 M (solo la cabeza borrador; el objetivo de 9B no se incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con longitud maxima 384) |
| Tipos de cuantizacion | fp16 (exportacion de maestro/inferencia en fp16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`drafter.safetensors`) + `metadata.json` + `draft_config.json` |

## Arquitectura y entrenamiento

La cabeza borrador es un transformer causal de 2 capas con dimension 1024 y 8 cabezas de atencion (33,6M parametros). Se condiciona en el estado oculto final congelado del modelo objetivo en el ultimo token de la cache, junto con los embeddings de tokens congelados del objetivo, y proyecta mediante la LM head congelada del objetivo (vocabulario de 248.320 tokens). El backbone objetivo permanece congelado y no forma parte del repositorio.

El entrenamiento consistio en destilacion con perdida KL + CE contra estados ocultos y logits del profesor (teacher-forced) del objetivo, durante 1200 pasos, con 120 filas de open-perfectblend y longitud maxima de 384, exportando maestro e inferencia en fp16. La integracion se realiza con el `SenseNovaLoopDecoder` del repositorio `dionaditya/snl-loop-lora`, que gestiona 56 slots de ejecucion (`0..3, 4..27 x2, 28..31`), enrutado dual-stream mHC en FP32, 42 estados recurrentes/convolucionales de atencion lineal con snapshot y 14 slots de KV de atencion completa. La decodificacion especulativa es exacta para salidas voraces; el muestreo emplea rechazo especulativo estandar.

## Capacidades

- Decodificacion especulativa sin perdidas sobre SenseNova-Loop-9B en generacion voraz (equivalencia exacta verificada para gamma 2, 4, 6 y 8, 2/2 prompts exactos).
- Paridad de siguiente token en prefill: KLD 0.0 y diferencia maxima de logits 0.0.
- Rechazo especulativo estandar para generacion con muestreo.
- Compatibilidad con el contrato LoopMax v2 (metadatos en `metadata.json`).
- Integracion con el `SenseNovaLoopDecoder` (slots de ejecucion, enrutado mHC FP32, estados de atencion lineal y KV de atencion completa).
- Scripts de entrenamiento y evaluacion incluidos en el repositorio (`train_sensenova_drafter.py`, `eval_sensenova_loopmax.py`, `train_and_eval.sh` para CUDA y `run_mac_loopmax.sh` para Apple M5 MPS).
- No es un modelo de proposito general: no genera texto por si mismo ni soporta tool calling, agentes o capacidades multilingues de forma autonoma.

## Casos de uso

- Aceleracion de inferencia en produccion sobre SenseNova-Loop-9B: desplegar la cabeza borrador junto al objetivo para reducir la latencia por token en generacion voraz, con ganancia medida de 1,14x en V100 a gamma=2 y sin perdidas en la salida.
- Servicios de generacion con requisitos de determinismo: en escenarios donde la salida voraz debe ser identica bit a bit a la del modelo objetivo (por ejemplo, evaluaciones reproducibles o pipelines de regresion), la equivalencia exacta verificada permite acelerar sin alterar resultados.
- Investigacion en decodificacion especulativa: usar el contrato LoopMax v2 y los scripts de evaluacion para medir alpha, tau y speedup con distintos valores de gamma (2, 4, 6, 8) sobre un objetivo de 9B.
- Prototipado en hardware Apple: el script `run_mac_loopmax.sh` permite probar el flujo LoopMax en Apple M5 con MPS, util para desarrollo local antes de pasar a GPU CUDA.
- Evaluacion de cabezas borrador ligeras: servir como referencia reproducible (33,6M parametros, 2 capas) para comparar estrategias de draft head frente a alternativas de atencion-copy o borradores mas profundos.
- Integracion en pipelines de inferencia con vLLM o similar: siempre que el runtime soporte el contrato LoopMax y el decoder especifico, la cabeza puede incorporarse como modulo de especulacion sobre el objetivo congelado.

## Benchmarks y rendimiento

Resultados verificados en V100-SXM3-32GB, fp16, torch 2.10+cu126, transformers 5.18.0:

| Prueba / gamma | Resultado |
|---|---|
| Equivalencia voraz vs objetivo standalone | PASS para gamma 2, 4, 6, 8 (2/2 prompts exactos) |
| Paridad de siguiente token en prefill | KLD 0.0, diferencia maxima de logits 0.0 |
| Baseline solo objetivo | 7,09 tok/s |
| gamma=2 | 8,05 tok/s, speedup 1,14x, alpha 0,51, tau 1,51 |
| gamma=4 | 7,35 tok/s |
| gamma=6 | 7,14 tok/s |
| gamma=8 | 6,96 tok/s |

## Requisitos de hardware

- VRAM: la cabeza borrador ocupa aproximadamente 0,1 GB en fp16 (33,6M parametros); el objetivo SenseNova-Loop-9B debe residir aparte y en fp16 ronda los 18 GB de pesos, por lo que se necesita una GPU con al menos 24-32 GB para el conjunto.
- GPU recomendadas: V100-SXM3-32GB es la plataforma verificada; para alcanzar 150-300 tok/s se requiere una GPU sm80+ con CUDA graphs y cache estatica.
- Consumer GPU: no hay datos verificados en GPU de consumo; el objetivo de 9B en fp16 no cabe en tarjetas de 16 GB sin cuantizacion, y no se han publicado resultados con cuantizacion.
- Despliegue: el flujo verificado usa el paquete `loopmax.inference.LoopMax` del repositorio `dionaditya/snl-loop-lora`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en V100-SXM3-32GB el objetivo fp16 sin perdidas esta limitado por ancho de banda y lanzamiento de kernels (suelo de kernel de ~51 ms/token, ~62 ms por bloque de verificacion de 9 tokens, ~170 ms de reloj por ronda). Con gamma=2 se alcanzan 8,05 tok/s (1,14x sobre 7,09 tok/s).
- Apple: existe script `run_mac_loopmax.sh` para Apple M5 con MPS, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B LoopMax (draft head) | 33,6 M (cabeza) + 9B objetivo | no disponible (entrenado a 384) | 1,14x speedup a gamma=2 en V100; alpha 0,51 | apache-2.0 | Hugging Face (solo cabeza) + GitHub |
| SenseNova-Loop-9B (objetivo) | 9B | no disponible | baseline 7,09 tok/s en V100 | no disponible | Hugging Face (`sensenova/SenseNova-Loop-9B`) |
| Borradores de atencion-copy estilo LoopMax | no disponible | no disponible | alpha > 4 segun la auditoria del autor | no disponible | no disponible |

La comparativa con alternativas concretas de draft head no esta disponible en la informacion proporcionada; el propio autor senala que un borrador de atencion-copy con alpha > 4 seria necesario para superar los 150 tok/s en V100.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el backbone SenseNova-Loop-9B en la revision `ca05fa026b14e19a897afaa0c38d07809e84aabb` no puede ejecutarse.
- La ganancia medida es modesta (1,14x a gamma=2) y decrece con gamma mayor (7,35, 7,14 y 6,96 tok/s para gamma 4, 6 y 8), por debajo del baseline en gamma 8.
- En V100-SXM3-32GB el cuello de botella es el propio objetivo (ancho de banda y lanzamiento de kernels), no la cabeza; el alpha de ~0,51 no basta para alcanzar 150+ tok/s en esa GPU.
- Para 150-300 tok/s se necesita GPU sm80+ con CUDA graphs y cache estatica, y/o un borrador mas capaz (atencion-copy con alpha > 4).
- La equivalencia sin perdidas solo esta garantizada para decodificacion voraz; con muestreo se aplica rechazo especulativo estandar.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de la cabeza; al heredar el comportamiento del objetivo, estos dependen del modelo base.
- La licencia apache-2.0 cubre este repositorio, pero no se especifica la licencia del modelo objetivo, que debe verificarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- No se han publicado resultados en GPU de consumo ni con cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/dionaditya/sensenova-loop-9b-loopmax
- Modelo objetivo: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Repositorio GitHub: https://github.com/dionaditya/snl-loop-lora
- Auditoria citada en la model card: `SENSENOVA_LOOPMAX_AUDIT.md` (en el repositorio GitHub)
