# MeganEFlynn/gemma-4-31B-it-speculator.lilicorr

## Resumen

`gemma-4-31B-it-speculator.lilicorr` es un modelo borrador (drafter) de decodificacion especulativa de tipo LiLiCorr, entrenado por el usuario MeganEFlynn sobre el modelo objetivo `google/gemma-4-31B-it`. No es un modelo generativo autonomo, sino un componente auxiliar que propone tokens candidatos en bloques de 8 posiciones (7 tokens especulativos) para que el modelo objetivo los verifique en paralelo y acelere la inferencia en vLLM.

El checkpoint tiene 2.579.942.026 parametros, ocupa 5,2 GB en el repositorio y se distribuye en formato safetensors con codigo personalizado (`custom_code`) bajo la libreria `speculators` (version 0.10.0a69). Su proposito principal declarado es servir como caso reproducible de un bug de correctitud en vLLM: con el metodo de muestreo `probabilistic`, una fraccion pequena de generaciones largas degenera en "token salad", emitiendo tokens basura tras un inicio coherente.

Su relevancia es sobre todo de depuracion e investigacion: permite a terceros reproducir el fallo en vLLM `0.36.0rc1` sin depender del entorno del autor, y aporta metricas de entrenamiento sobre la calidad del borrador (LiLiCorr EAL 4.934, precision completa de bloque 0.629) que sirven de referencia para evaluar borradores LiLiCorr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo LiLiCorr sobre transformer tipo Qwen3 (`model_type: qwen3` en la config nativa), 5 capas de draft |
| Parametros totales | 2.579.942.026 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el borrador; la config de servicio de ejemplo usa `max_model_len` 32768 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 segun el ejemplo de servicio) |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use (derivado de `google/gemma-4-31B-it`) |
| Formato de pesos | safetensors (`model.safetensors`), con `native/config.json` pre-traducido |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa LiLiCorr con `sample_from_anchor=False`, `block_size` 8, `num_speculative_tokens` (k) 7, 7 slots candidatos y `lilicorr_candidate_topk` 8. Consta de 5 capas de draft y consume estados ocultos auxiliares de las capas 1, 17, 29, 47 y 59 del modelo objetivo `google/gemma-4-31B-it`. La configuracion nativa incluida en el repo declara `model_type: "qwen3"`, que corresponde al tipo del transformer subyacente y evita el parser de `speculators` que falla en vLLM main.

El entrenamiento se realizo con `speculators` 0.10.0a69, `transformers` 5.19.0 y `torch` 2.14.0, alcanzando el paso global 26.761 en la epoca 1. En el conjunto de validacion se reportan: LiLiCorr EAL 4.934 (oracle EAL 6.417), DFlash EAL 4.768, precision en posicion 1 de 0.876, precision en posicion 7 de 0.442 y precision de bloque completo de 0.629. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de borradores especulativos de tokens para el modelo objetivo `google/gemma-4-31B-it`, con bloques de 8 posiciones y 7 tokens especulativos por paso.
- Integracion con vLLM mediante `--speculative-config` con `method: "dflash"` y `num_speculative_tokens: 7`, usando el `native/config.json` incluido.
- Soporte de decodificacion especulativa con verificacion sin perdida en el modelo objetivo (accept test).
- Metodos de muestreo del borrador: `greedy` (por defecto) y `probabilistic` (el que expone el bug de token salad).
- No es un modelo de chat ni de instrucciones: no genera respuestas finales por si mismo, solo candidatos que el modelo objetivo acepta o rechaza.
- Capacidades multilingues, tool calling, agentes, vision o audio: no disponibles (no aplican a un drafter).

## Casos de uso

- Reproduccion del bug de token salad en vLLM: cargar el checkpoint con `draft_sample_method: "probabilistic"`, `max_tokens` 32768, temperatura 1.0, top_p 0.95, top_k 64 y concurrencia 16 sobre SPEED-Bench qualitative para observar la degeneracion en generaciones largas.
- Validacion de parches de vLLM: usar el checkpoint como prueba de regresion al implementar `update_lilicorr()` o corregir el parser de `speculators` en `algos.py`, comprobando que el log muestra `Resolved architecture: LiLiCorrDraftModel`.
- Aceleracion de inferencia de `gemma-4-31B-it` en produccion con vLLM: desplegar el drafter con `method: "dflash"` y 7 tokens especulativos para reducir la latencia por token del modelo objetivo en GPUs A100 o superiores.
- Investigacion sobre decodificacion especulativa: comparar metricas de aceptacion (precision en posicion 1 y 7, precision de bloque completo, EAL) de LiLiCorr frente a DFlash, DFlash2 y DSpark sobre el mismo modelo objetivo.
- Auditoria de correctitud de sistemas de inferencia: verificar que el accept test del motor es realmente sin perdida, ya que el fallo documentado corrompe la salida del modelo objetivo y no solo la del borrador.
- Benchmarking de metodos de muestreo del drafter: medir la tasa de degeneracion y el AL agrupado entre `greedy` y `probabilistic` en conjuntos de prompts largos con prefix caching activado.
- Formacion y evaluacion de nuevos borradores: servir como referencia de configuracion (`block_size`, `k`, `lilicorr_candidate_topk`, capas auxiliares) para entrenar drafters LiLiCorr sobre modelos Gemma de 31B.

## Benchmarks y rendimiento

Metricas de entrenamiento en validacion (epoca 1, paso global 26.761):

| Metrica | Valor |
|---|---|
| LiLiCorr EAL | 4.934 |
| LiLiCorr oracle EAL | 6.417 |
| DFlash EAL | 4.768 |
| Precision en posicion 1 | 0.876 |
| Precision en posicion 7 | 0.442 |
| Precision de bloque completo | 0.629 |

Resultados del bug de token salad en SPEED-Bench qualitative (11 subconjuntos x 80 prompts, thinking activado, temperatura 1.0, top_p 0.95, top_k 64, `max_tokens` 32768, concurrencia 16, prefix caching activado, vLLM `0.36.0rc1.dev49+g4aad601ea`, 4x A100):

| `draft_sample_method` | Degenerados / 880 | AL agrupado |
|---|---|---|
| `probabilistic` | 2 token salad (+4 bucles de repeticion ordinarios) | 4.064 |
| `greedy` (por defecto) | 0 | 4.157 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un modelo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 5,2 GB en safetensors; en bfloat16 los pesos del borrador ocupan aproximadamente 5,2 GB, a los que se suman las activaciones y el estado KV del modelo objetivo `gemma-4-31B-it` (no cuantificado en el ejemplo de servicio).
- GPU recomendadas: el ejemplo oficial usa 4x A100 con `--tensor-parallel-size 4` y `--dtype bfloat16`. No se documentan configuraciones en GPUs consumer.
- Cabe en GPU consumer: no disponible; el modelo objetivo de 31B en bfloat16 no cabe en una GPU consumer de 24 GB sin cuantizacion, y el ejemplo no contempla ese escenario.
- Opciones de despliegue: vLLM main (a partir de `0.36.0rc1` con el `native/config.json` incluido) mediante `--speculative-config '{"method":"dflash","model":"./native_lilicorr","num_speculative_tokens":7}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de latencia ni throughput; solo se reporta el AL agrupado (4.064 con `probabilistic`, 4.157 con `greedy`) como metrica de longitud aceptada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (EAL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-31B-it-speculator.lilicorr | Drafter LiLiCorr | 2.579.942.026 | no disponible | LiLiCorr EAL 4.934; DFlash EAL 4.768 | Gemma Terms of Use | Hugging Face, requiere `native/config.json` en vLLM main |
| DFlash (drafter para el mismo objetivo) | Drafter DFlash | no disponible | no disponible | DFlash EAL 4.768 | no disponible | referenciado en la model card; no se detalla checkpoint |
| DFlash2 | Drafter DFlash2 | no disponible | no disponible | no disponible | no disponible | referenciado en la model card; limpio en ~3.000 generaciones |
| DSpark | Drafter DSpark | no disponible | no disponible | no disponible | no disponible | referenciado en la model card; limpio en ~3.000 generaciones |

No se dispone de datos de parametros, contexto ni licencia de DFlash, DFlash2 y DSpark mas alla de su mencion como metodos comparados en la model card.

## Limitaciones y advertencias

- Con `draft_sample_method: "probabilistic"` se observa degeneracion en generaciones largas: 2 casos de token salad y 4 bucles de repeticion ordinarios sobre 880 prompts, con colapso a un atractor de tokens cortos (`l`, `la`, `de`, `laL`, `lL`, `aL`). Las tasas son provisionales (una unica pareja de 880 prompts), aunque la existencia del fallo no se cuestiona.
- El fallo afecta a la salida del modelo objetivo, no solo a la del borrador, lo que indica un problema en el accept test del motor y no en la calidad del drafter (forzar aceptacion a 1.047 produce salida limpia).
- El bug solo se manifiesta con `max_tokens` de 32768; con un limite de 4096 queda oculto.
- vLLM main (hasta `0.36.0rc1`) no puede cargar el checkpoint en formato `speculators`: `algos.py` solo registra eagle3, peagle, dflash, dflash2, dspine y dspark, y `speculators_model_type: "lilicorr"` falla con `Expected one of: {...}`. Es necesario usar el `native/config.json` incluido, que declara `model_type: "qwen3"` y no debe cambiarse a `"speculators"`.
- El prefix caching actua como amplificador del fallo (aproximadamente 25x), aunque no es la causa.
- Licencia: Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que impone dicho acuerdo al ser derivado de `google/gemma-4-31B-it`.
- No es un modelo autonomo: no debe desplegarse como modelo de chat ni de instrucciones, solo como drafter acoplado a `google/gemma-4-31B-it`.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion propios del borrador; al no generar texto final, esos riesgos recaen en el modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline ni informacion de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/MeganEFlynn/gemma-4-31B-it-speculator.lilicorr
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
