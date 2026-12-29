# Chulinz/Qwen4-35B-A3B-DFlash2-Thai

## Resumen
Qwen4-35B-A3B-DFlash2-Thai es un drafter de decodificacion especulativa (speculative decoding) para el modelo objetivo Qwen4-35B-A3B, afinado por Chulinz sobre el drafter base RadixArk/Qwen4-35B-A3B-Dflash2. No es un modelo autonomo: propone tokens candidatos que el Qwen4 objetivo verifica, de modo que necesita siempre un modelo destino compatible para ejecutarse. Su especializacion es el tailandes, con el ingles como idioma secundario.

El modelo mantiene la arquitectura original del drafter (5 capas, 395 millones de parametros, block size 8, BF16) y se entrena con 15.292 conversaciones generadas integramente por Qwen4-35B-A3B, sin participacion de terceros. El resultado es un incremento medible en la tasa de aceptacion de tokens en tailandes (2,379 frente a 2,008 tokens aceptados por ronda en el drafter original) y una mejora de velocidad de servicio del 10-11 % en HyperFlare sobre una DGX Spark (GB10).

Es relevante ahora porque coincide con la maduracion del ecosistema de decodificacion especulativa para Qwen4 en vLLM (PR 72364), SGLang (PR 55681) y HyperFlare, y demuestra que un drafter especializado por idioma puede recuperar velocidad en entornos con recursos limitados donde el modelo objetivo de 35B ya es costoso de servir. El repo ocupa 0,8 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de decodificacion especulativa (5 capas, block size 8, BF16); requiere Qwen4-35B-A3B como modelo objetivo |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | No aplica: el drafter son 5 capas densas; el modelo objetivo Qwen4-35B-A3B es MoE con 3B activos, segun su denominacion |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 16384 para el objetivo) |
| Tipos de cuantizacion | No disponible para el drafter (se distribuye en BF16); el objetivo probado usa NVFP4 y MXFP8 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El drafter conserva la arquitectura del RadixArk/Qwen4-35B-A3B-Dflash2 sin cambios: 5 capas, 395 millones de parametros, block size de 8 tokens y precision BF16. Funciona como cabecera de prediccion especulativa: genera bloques de tokens candidatos que el modelo Qwen4-35B-A3B valida en un unico paso de verificacion, reduciendo el coste por token generado cuando la aceptacion es alta. En configuracion vLLM se anade la clave `"aux_hidden_state": "hc_mix"` en `config.json` para que el drafter lea la entrada de atencion mixta del Qwen4; el drafter original carece de esa linea.

El entrenamiento parte del drafter RadixArk y utiliza 15.292 conversaciones en las que tanto preguntas como respuestas fueron generadas por Qwen4-35B-A3B. La model card indica explicitamente que no hubo terceros implicados en los datos. No se documentan detalles de fases de RLHF, DPO, numero total de tokens de entrenamiento ni composicion del dataset mas alla de esas conversaciones. Las evaluaciones se hicieron con el build editado de Qwen4 que genero los datos de entrenamiento, lo que conviene tener en cuenta al reproducir resultados.

## Capacidades
- Prediccion especulativa de tokens en tailandes e ingles para acelerar la inferencia de Qwen4-35B-A3B.
- Mejora de la tasa de aceptacion en tailandes: 2,379 tokens aceptados por ronda frente a 2,008 del drafter original (evaluacion con 199 preguntas y 70.928 tokens de respuesta).
- Incremento de velocidad en HyperFlare: +10 % en una peticion tailandesa y +11 % con cuatro peticiones concurrentes sobre DGX Spark (GB10).
- Mejora en vLLM: 66,8 tokens/s frente a 55,5 del drafter original y 58,0 sin drafter en tailandes de una peticion; 2,57 tokens aceptados por ronda frente a 2,28.
- Mejora en SGLang: 51,7 tokens/s frente a 43,9 del drafter original en tailandes de una peticion; 123,6 frente a 106,8 con cuatro peticiones.
- No aporta capacidades generativas propias, vision, audio, tool calling ni modo de razonamiento: sus funciones dependen del modelo objetivo.
- Funciona con las opciones de decodificacion especulativa de vLLM (`method: dflash`, 7 tokens especulativos), SGLang (`DFLASH`, block size 8) y HyperFlare (`--speculative-method dflash2 --mtp-draft-tokens 7`).

## Casos de uso
- Atencion al cliente en tailandes: desplegando Qwen4-35B-A3B como objetivo con este drafter, se obtiene un 10-11 % mas de tokens por segundo en HyperFlare y hasta un 20 % en SGLang sobre la linea base sin drafter, lo que reduce la latencia percibida en conversaciones en tailandes.
- Asistentes conversacionales multironda para usuarios tailandeses: la tasa de aceptacion de 2,379 tokens por ronda indica que el drafter acierta mas predicciones en texto conversacional real escrito por personas, adecuado para chats de soporte o educacion.
- Servicio con concurrencia moderada en hardware de un solo nodo: con cuatro peticiones tailandesas concurrentes el modelo ofrece 185,2-185,1 tokens/s totales en HyperFlare frente a 164,9-168,5 del drafter original, util para APIs internas con trafico medio.
- Despliegue en DGX Spark (GB10) con memoria unificada: la model card documenta configuraciones especificas de vLLM, SGLang y HyperFlare que caben en la memoria compartida GPU-sistema, por lo que es una opcion realista para prototipos y entornos de desarrollo.
- Pipelines bilingues th/en: el drafter mantiene el rendimiento en ingles dentro de un margen de -4 % a +4 % segun la prueba, de modo que un servicio que mezcla ambos idiomas no pierde velocidad sustancial al optar por el drafter especializado.
- Investigacion sobre decodificacion especulativa por idioma: sirve como referencia reproducible para medir el efecto de especializar drafter por idioma (tailandes frente a base) con datos de aceptacion por ronda y throughput en vLLM, SGLang y HyperFlare.

## Benchmarks y rendimiento
La informacion proporcionada incluye resultados propios del autor comparando el drafter original con este drafter sobre el modelo objetivo Qwen4-35B-A3B. No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks estandar: se trata de pruebas de aceptacion y velocidad propias de decodificacion especulativa.

Tokens aceptados por ronda (199 preguntas en tailandes, 70.928 tokens de respuesta, objetivo Qwen4 editado):

| Preguntas | Drafter original | Este drafter |
|---|---:|---:|
| Todas (199) | 2,008 | 2,379 |
| Aya (99) | 1,971 | 2,271 |
| OASST2 (100) | 2,033 | 2,452 |

Velocidad servida en HyperFlare sobre DGX Spark (GB10), dos ejecuciones alternas por drafter, objetivo Qwen4-35B-A3B-NVFP4-unmixed:

| Prueba | Drafter original | Este drafter | Cambio en la media |
|---|---:|---:|---:|
| Tailandes, 1 peticion | 68,6 / 69,4 | 75,3 / 76,1 | +10 % |
| Tailandes, 4 peticiones | 164,9 / 168,5 | 185,2 / 185,1 | +11 % |
| Ingles, 1 peticion | 129,2 / 126,7 | 120,4 / 124,8 | -4 % |
| Ingles, 4 peticiones | 243,1 / 252,1 | 244,3 / 248,4 | 0 % |

Velocidad servida en vLLM, una ejecucion por columna, mismo objetivo:

| Prueba | Sin drafter | Drafter original | Este drafter |
|---|---:|---:|---:|
| Tailandes, 1 peticion | 58,0 | 55,5 | 66,8 |
| Tailandes, 4 peticiones | 145,4 | 128,0 | 145,2 |
| Ingles, 1 peticion | 58,0 | 106,3 | 106,0 |
| Ingles, 4 peticiones | 137,7 | 208,9 | 219,0 |
| Tokens por ronda, ejecucion completa | No aplica | 2,28 | 2,57 |

Velocidad servida en SGLang, una ejecucion por columna, objetivo: copia no publicada de la primera version de Qwen4 (revision `a62557649e2f`) con tabla n-gram en FP8 y capas densas en BF16:

| Prueba | Sin drafter | Drafter original | Este drafter |
|---|---:|---:|---:|
| Tailandes, 1 peticion | 29,6 | 43,9 | 51,7 |
| Tailandes, 4 peticiones | 94,5 | 106,8 | 123,6 |
| Ingles, 1 peticion | 29,6 | 82,2 | 79,8 |
| Ingles, 4 peticiones | 89,8 | 167,5 | 173,7 |
| Tokens por ronda, ejecucion completa | No aplica | 2,26 | 2,53 |

## Requisitos de hardware
- VRAM del drafter en BF16: aproximadamente 0,8 GB segun el tamano del repo (395M parametros). El modelo objetivo Qwen4-35B-A3B es el que domina los requisitos y no se detalla en la informacion disponible.
- Pruebas realizadas en una DGX Spark (GB10), con GPU de memoria compartida con el sistema; en vLLM se uso `--gpu-memory-utilization 0.45 --max-num-seqs 8` y `VLLM_ENGINE_READY_TIMEOUT_S=1800` para evitar timeouts de carga.
- En SGLang sobre DGX Spark se requirieron `--mem-fraction-static 0.78 --max-total-tokens 163840 --max-mamba-cache-size 40`.
- En HyperFlare sobre DGX Spark se usaron `--kv-cache-limit memory --memory-limit -20G --embedding-table-storage ram --prefix-cache-memory 8G` y `--mtp-draft-tokens 7`.
- Opciones de despliegue documentadas: vLLM (requiere PR 72364, probado con imagen nightly del 2026-12-26), SGLang v1.0.1 (requiere PR 55681), HyperFlare (receta `qwen38/draft_config.py` parcheada). No se documenta llama.cpp ni Ollama; al depender de Qwen4-35B-A3B y de decodificacion especulativa, estas opciones no parecen viables.
- Throughput observado en DGX Spark: hasta 185,1 tokens/s agregados en tailandes con cuatro peticiones concurrentes en HyperFlare, y 219,0 tokens/s agregados en ingles con cuatro peticiones en vLLM.
- La model card no detalla requisitos para GPU de datacenter (A100, H100, etc.); no disponible.

## Comparativa con modelos similares
| Modelo | Rol | Parametros | Contexto | Rendimiento en tailandes | Licencia |
|---|---|---:|---|---|---|
| Chulinz/Qwen4-35B-A3B-DFlash2-Thai | Drafter especulativo afinado para th/en | 395M | No disponible | 2,379 tokens aceptados/ronda; 75,3-76,1 tok/s (1 peticion, HyperFlare) | Apache 2.0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter original base | 395M | No disponible | 2,008 tokens aceptados/ronda; 68,6-69,4 tok/s (1 peticion, HyperFlare) | No disponible en la informacion |
| Sin drafter (Qwen4-35B-A3B directo) | Generacion directa | 35B (3B activos) | 16.384 en la configuracion vLLM de ejemplo | 58,0 tok/s en vLLM (1 peticion); 29,6 tok/s en SGLang (objetivo de prueba) | Apache 2.0 (según el repo de ejemplo) |

## Limitaciones y advertencias
- No es un modelo autonomo: requiere siempre un modelo objetivo Qwen4-35B-A3B compatible; no produce texto por si mismo.
- En ingles el beneficio es nulo o ligeramente negativo: -4 % en HyperFlare con una peticion y practicamente paridad con cuatro; en SGLang, 79,8 tok/s frente a 82,2 del drafter original.
- En vLLM con cuatro peticiones tailandesas concurrentes el drafter apenas empata con la ejecucion sin drafter (145,2 frente a 145,4 tok/s), lo que indica que la ganancia dependende la carga.
- La evaluacion de aceptacion se hizo con el build editado de Qwen4 que genero los datos de entrenamiento; con otros build u otros modelos objetivo los resultados pueden variar.
- Compatibilidad dependiente de versiones concretas: vLLM requiere PR 72364 (fusionado el 2026-12-18) y SGLang requiere PR 55681 (fusionado el 2026-12-09); SGLang v1.0.1 no carga el objetivo Qwen4-35B-A3B-NVFP4-unmixed sin esa correccion y no se ha probado con RadixArk/Qwen4-35B-A3B-NVFP4.
- Los datos de entrenamiento son integramente sinteticos (preguntas y respuestas generadas por Qwen4-35B-A3B), sin terceros; el drafter puede heredar sesgos del modelo que genero esos datos y no se han publicado evaluaciones de sesgo ni de calidad de salida.
- No se han publicado datos de benchmarks estandar (MMLU, HumanEval, GSM8K): no es comparable en calidad generativa porque delega la generacion en el objetivo.
- El repo tiene 2 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por terceros.
- El despliegue en entornos de memoria compartida (DGX Spark) exige ajustes especificos; sin ellos se agota la memoria o se supera el tiempo de carga.
- Licencia Apache 2.0 permite uso comercial, pero la licencia y condiciones del modelo objetivo y de las herramientas (vLLM, SGLang, HyperFlare) deben verificarse por separado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Chulinz/Qwen4-35B-A3B-DFlash2-Thai
- Drafter base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo usado en las pruebas: https://huggingface.co/Chulinz/Qwen4-35B-A3B-NVFP4-unmixed
- Objetivo alternativo compatible en formato soportado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- PR de vLLM 72364: https://github.com/vllm-project/vllm/pull/72364
- PR de SGLang 55681: https://github.com/sgl-project/sglang/pull/55681
- Articulo referenciado en los tags (arXiv:2603.18567): https://arxiv.org/abs/2603.18567
