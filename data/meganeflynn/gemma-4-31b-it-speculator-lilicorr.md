# MeganEFlynn/gemma-4-31B-it-speculator.lilicorr

## Resumen

`gemma-4-31B-it-speculator.lilicorr` es un modelo borrador (drafter) para decodificacion especulativa construido sobre `google/gemma-4-31B-it` y entrenado con la familia de algoritmos LiLiCorr dentro de la libreria `speculators`. Su proposito no es generar texto de forma autonoma, sino proponer bloques de tokens candidatos que el modelo objetivo (Gemma 4 31B instruct) verifica en paralelo, reduciendo la latencia de decodificacion en despliegues con vLLM. El checkpoint ocupa 5,2 GB en safetensors y contiene 2.579.942.026 parametros.

El modelo tiene una relevancia particular porque su autora lo publica principalmente como artefacto de reproduccion de un bug de correctitud en vLLM: en generaciones largas (hasta 32.768 tokens) una fraccion de las respuestas colapsa en un atractor de tokens basura ("token salad"), con tasas observadas de hasta 19 de 1.759 peticiones. El repositorio incluye una configuracion nativa pre-traducida (`native/config.json`) para poder servir el checkpoint en versiones de vLLM main que aun no registran el tipo `lilicorr`.

La ficha se redacta con la informacion disponible en la model card y los metadatos del Hub; no hay datos publicados de licencia, idiomas ni benchmarks estandar para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador LiLiCorr con 5 capas de draft y cabeza de especulacion; estados ocultos auxiliares de 1, 17, 29, 47 y 59 |
| Parametros totales | 2.579.942.026 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; las pruebas se realizaron con `max_model_len` 32768 sobre el modelo objetivo |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 segun el ejemplo de servicio) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con `native/config.json` incluido para vLLM |
| Tamano del repositorio | 5,2 GB |
| Modelo base | google/gemma-4-31B-it |
| Libreria | speculators (0.10.0a69 en entrenamiento) |
| `sample_from_anchor` | False |
| `block_size` | 8 |
| `num_speculative_tokens` (k) | 7 |
| Slots candidatos | 7 |
| `lilicorr_candidate_topk` | 8 |
| Descargas / likes | 42 / 0 |

## Arquitectura y entrenamiento

El checkpoint es un drafter LiLiCorr acoplado a Gemma 4 31B instruct. La geometria declarada incluye `block_size` 8, 7 tokens especulativos por paso, 7 slots candidatos y `lilicorr_candidate_topk` 8, con 5 capas de draft que consumen estados ocultos auxiliares extraidos de las capas 1, 17, 29, 47 y 59 del modelo objetivo. El entrenamiento se realizo con `sample_from_anchor=False`, `speculators` 0.10.0a69, transformers 5.19.0 y torch 2.14.0.

Las metricas de validacion en el epoch 1 (global_step 26.761) son: LiLiCorr EAL 4.934, LiLiCorr oracle EAL 6.417, DFlash EAL 4.768, precision en posicion 1 de 0.876, precision en posicion 7 de 0.442 y precision de bloque completo de 0.629. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un drafter de este tipo no seria el mecanismo habitual).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre `google/gemma-4-31B-it`: hasta 7 tokens por paso con `block_size` 8.
- Verificacion en paralelo por parte del modelo objetivo, con precision de bloque completo de 0.629 en validacion.
- Integracion con vLLM mediante `--speculative-config` con `method: "dflash"` y la configuracion nativa incluida en `native/config.json`.
- No es un modelo de chat autonomo: no genera respuestas finales por si mismo, no tiene tool calling propio ni modo thinking propio; hereda las capacidades del modelo objetivo al que acompana.
- No dispone de capacidades multimodales, de audio ni de vision propias.
- No hay informacion sobre soporte multilingue especifico del drafter.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: el drafter se carga junto a `google/gemma-4-31B-it` mediante `--speculative-config` para reducir la latencia por token en cargas de generacion larga, aprovechando los 7 tokens especulativos por paso.
- Reproduccion del bug de "token salad" en vLLM: el checkpoint se publica precisamente para que terceros puedan reproducir de forma independiente el fallo de correctitud observado en generaciones de hasta 32.768 tokens con ajustes de muestreo por defecto.
- Validacion de pipelines de decodificacion especulativa: util para equipos que desarrollan o mantienen integraciones de speculative decoding y necesitan un caso real con metricas de aceptacion conocidas (EAL 4.934, precision de bloque 0.629).
- Investigacion sobre clustering de fallos en servidores de inferencia: las ejecuciones documentadas (0, 0, 2, 3, 16, 17 y 19 fallos degenerados sobre ~1.760 peticiones) sirven como material para estudiar estados persistentes en el servidor.
- Benchmarking de cabezas de especulacion: permite comparar LiLiCorr frente a DFlash (EAL 4.768) y frente al oraculo LiLiCorr (EAL 6.417) en el mismo modelo objetivo.
- Pruebas de regresion en builds de vLLM: el par de builds comparados (main HEAD en `8b82db49e2bd` frente al nightly `dev49`) ofrece una referencia concreta para validar cambios en `algos.py` o en la traduccion de configuraciones.
- Evaluacion de estrategias de deteccion de degeneracion: el repositorio documenta un detector basado en masa de tokens basura en los ultimos ~4.000 caracteres, aplicable a sistemas de monitorizacion de calidad en produccion.

## Benchmarks y rendimiento

Metricas de validacion del drafter (held-out, epoch 1, global_step 26.761):

| Metrica | Valor |
|---|---|
| LiLiCorr EAL | 4.934 |
| LiLiCorr oracle EAL | 6.417 |
| DFlash EAL | 4.768 |
| Precision posicion 1 | 0.876 |
| Precision posicion 7 | 0.442 |
| Precision bloque completo | 0.629 |

Resultados de reproduccion del bug (SPEED-Bench qualitative, 11 subsets x 80 prompts, thinking activado, temperature 1.0, top_p 0.95, top_k 64, `max_tokens` 32768, concurrencia 16, prefix caching activado, 4xA100):

| Build de vLLM | Run A | Run B | Total degenerado |
|---|---|---|---|
| main HEAD, build desde fuente (`8b82db49e2bd`) | 0 | 17 | 17 / 1.760 |
| nightly dev49 (control) | 3 | 16 | 19 / 1.759 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El drafter pesa 5,2 GB en safetensors (2,58B parametros en bfloat16), por lo que cabe holgadamente en una GPU consumer de 8-12 GB, aunque debe convivir con el modelo objetivo de 31B.
- El ejemplo de servicio de la model card usa `--tensor-parallel-size 4` con `--dtype bfloat16` sobre 4xA100 para el conjunto objetivo + drafter.
- El modelo objetivo Gemma 4 31B en bfloat16 requiere aproximadamente 62 GB de VRAM solo para pesos, mas cache KV; en consumer (RTX 4090 de 24 GB) solo seria viable con cuantizacion agresiva del objetivo, no documentada aqui.
- Despliegue recomendado: vLLM main con la configuracion nativa (`native/config.json`) y `--speculative-config '{"method":"dflash","model":"./native_lilicorr","num_speculative_tokens":7}'`.
- La configuracion de compilacion usada en el ejemplo es `{"cudagraph_mode": "PIECEWISE"}` con `--max-model-len 32768`.
- No se documentan latencias ni throughput medidos en la informacion disponible; solo tasas de aceptacion (EAL) y tasas de fallo degenerado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EAL / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-speculator.lilicorr | 2,58B (drafter) | no disponible (pruebas a 32768) | LiLiCorr EAL 4.934; precision bloque 0.629 | no disponible | Hugging Face, 42 descargas |
| DFlash (drafter de referencia en la model card) | no disponible | no disponible | DFlash EAL 4.768 | no disponible | no disponible |
| LiLiCorr oracle | no disponible | no disponible | EAL 6.417 | no disponible | no disponible |
| google/gemma-4-31B-it (modelo objetivo) | 31B | no disponible | no disponible en esta informacion | no disponible | Hugging Face |

La comparativa se limita a las referencias internas de la model card; no hay datos publicados de otros drafters comparables en la informacion disponible.

## Limitaciones y advertencias

- Bug de correctitud en vLLM: una fraccion de generaciones largas (hasta 32.768 tokens) colapsa en tokens basura; ocurre con ajustes de muestreo por defecto y se oculta si `max_tokens` se limita a 4096.
- Los fallos se agrupan por rafagas: en una ejecucion de 880 prompts se observaron diez fallos consecutivos en `math #69-78`; los conteos por sesion son bimodales (0, 0, 2, 3, 16, 17, 19), no de Poisson, por lo que una unica ejecucion limpia no demuestra nada y las pruebas de significancia por peticion (chi-cuadrado, Fisher) no son validas.
- La unidad de analisis correcta es la ejecucion completa, no la peticion individual.
- El clustering apunta a estado persistente en el servidor que queda envenenado tras la corrupcion, no a una condicion de carrera por peticion.
- vLLM main (0.36.0rc1) no carga el checkpoint en formato speculators: `algos.py` solo registra eagle3, peagle, dflash, dflash2, dspine y dspark, y `speculators_model_type: "lilicorr"` falla; es necesario usar la configuracion nativa incluida, que declara `model_type: "qwen3"`.
- El detector de "token salad" debe usar un umbral de masa de basura superior a 0,08 (los falsos positivos observados, como puzzles ARC o anagramas, se situaron en <= 0,088; los casos genuinos en >= 0,175) y no debe incluir `"1"` en el conjunto de tokens basura.
- No hay informacion sobre licencia, sesgos, idiomas ni restricciones de uso comercial; debe consultarse la licencia del modelo base `google/gemma-4-31B-it` antes de cualquier despliegue en produccion.
- Es un drafter, no un modelo autonomo: no debe usarse sin el modelo objetivo y no tiene garantias de calidad propias mas alla de las metricas de aceptacion.
- Riesgo de alucinacion del conjunto objetivo no mitigado por el drafter; el drafter solo propone candidatos que el objetivo verifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MeganEFlynn/gemma-4-31B-it-speculator.lilicorr
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de vLLM (referenciado en la model card): no disponible como URL explicita en la informacion proporcionada
- Paper o blog de LiLiCorr: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
