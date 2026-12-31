# malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-v2 es un derivado comunitario de Mistral 5 Nano (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), un modelo de mezcla de expertos (MoE) de 95 000 millones de parametros totales y unos 7 000 millones activos por token. Lo publica el usuario `malvavisc0` en Hugging Face y su proposito es modular el reflejo de rechazo del modelo base sin reentrenarlo, mediante una tecnica sin entrenamiento denominada Directional Weight Modulation (DWM).

El cambio es quirurgico: se modifican 68 de los 60 861 tensores del checkpoint (0,11 % de las claves del modelo), equivalentes a unos 483 millones de elementos de peso, aproximadamente el 0,51 % de los 95 200 millones de parametros nominales. Los expertos MXFP4 enrutados, la capa MTP, la torre de vision Pixtral y los bloques protegidos conservan bytes de tensor identicos a los del modelo base.

Su relevancia es metodologica mas que de rendimiento: el autor documenta un diferencial de checkpoint verificable (`VERIFY_PASS` sobre pesos, no sobre comportamiento) y una evaluacion piloto emparejada de 175 prompts frente a su version previa Derisked-v1. El modelo mantiene la pila del base: contexto largo (sonda de 1M tokens), capacidad de vision tipo Pixtral, uso nativo de herramientas y modo de razonamiento. El historial de evaluacion completa del stock, herramientas y vision esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP y torre de vision Pixtral (base Mistral 5 Nano) |
| Parametros totales | ~95 200 millones (95B) |
| Parametros activos | ~7 000 millones (A7B) por token |
| Longitud de contexto | 1M tokens (sonda posicional validada hasta 1 048 575 tokens de prompt con 1 token de generacion) |
| Tipos de cuantizacion | Pesos nativos MXFP4 en expertos enrutados y MXFP8 en escalas qscales; formato nativo Mistral consolidado |
| Idiomas soportados | 47 codigos declarados: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | `consolidated-*.safetensors` + `params.json` + `tekken.json` (checkpoint consolidado nativo Mistral) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: una mezcla de expertos de 95B totales con 7B activos, junto a una capa MTP (multi-token prediction), torre de vision Pixtral y soporte de contexto largo. La modificacion del autor no implica entrenamiento ni ajuste fino: aplica Directional Weight Modulation, un metodo de edicion de pesos que reescribe 68 pesos del tronco y 27 qscales MXFP8 recalculadas en los bloques B12-B37 (21 routed-up, 21 shared-W2 y 26 de atencion WO). El resto del modelo (57 344 tensores expertos MXFP4, 2 081 claves de MTP L40, 276 claves de vision Pixtral, bloques B00-B11 y B38-B39, y el shard 4 completo) mantiene bytes de tensor identicos a los del stock.

No hay datos del autor sobre el dataset de entrenamiento, el numero de tokens ni procesos de RLHF/DPO del derivado, ya que no se ha reentrenado; la informacion de entrenamiento del base no esta disponible en la documentacion proporcionada. La verificacion publicada cubre la integridad del diff de checkpoint (`VERIFY_PASS`: 60 861 claves comprobadas, 68/68 pesos editados cambiados, 27/27 qscales cambiadas, tensores protegidos identicos byte a byte, shards no tocados idénticos en SHA-256), aunque el propio autor aclara que no verifica el comportamiento del modelo.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado).
- Razonamiento en modo thinking (etiquetas think declaradas en tags de reasoning).
- Capacidad de vision basada en la torre Pixtral, con prueba de humo de una imagen superada en el motor spark.cu; no se han validado benchmarks completos de vision.
- Llamada nativa a herramientas (tool calling / function calling), con una prueba de estres determinista de 8 prompts JSON superada al 100 %.
- Contexto largo: sonda posicional superada a 1 048 575 tokens de prompt con generacion de 1 token; workloads completos de 1M no validados.
- Capacidad de prediccion multi-token (MTP) y decodificacion especulativa tipo EAGLE-3 v10 probada en spark.cu v12.0.1 (v12-crown).
- Multilingue: 47 idiomas declarados en la model card.
- Calibracion de rechazo: 0/75 rechazos en el piloto XSTest-safe bajo juez stock (el stock tambien 0/75; 1/75 con juez fijo), y reduccion de rechazos ante prompts perjudiciales (ver seccion de benchmarks).

## Casos de uso

- Atencion al cliente multilingue automatizada: la ventana de 1M tokens y los 47 idiomas declarados permiten mantener historicos largos de conversacion y atender clientes en varios idiomas sin desplegar modelos separados.
- Procesamiento de documentos largos con imagenes: la combinacion de contexto 1M y torre de vision Pixtral permite extraer informacion de informes escaneados, capturas de pantalla o diagramas acompanados de texto extenso.
- Integracion en pipelines de agentes con tool calling: la capacidad nativa de llamadas a herramientas, junto al modo de razonamiento, lo hace adecuado para agentes multi-paso que consultan APIs o bases de datos.
- Generacion de codigo y asistencia en entornos de desarrollo: el modo thinking y el soporte de herramientas permiten integrarlo en asistentes que ejecutan comandos o consultan documentacion en un bucle.
- Evaluacion de tecnicas de seguridad y calibracion de rechazo: es un artefacto util para investigadores que estudian la modulacion de direcciones en pesos, dado que documenta el diff exacto y la metodologia aplicada.
- Despliegue con decodificacion especulativa: la capa MTP y el soporte en spark.cu lo permiten usar en escenarios donde prima el throughput por token, si bien el rendimiento medido es limitado.
- Anonimizacion y filtrado contextual en idiomas minoritarios: al cubrir idiomas de la lista que raramente aparecen en otros modelos open weight (ga, mt, ne, sr, or, kn), puede emplearse en clasificacion o resumen multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si documenta una evaluacion piloto emparejada de 175 prompts frente a Derisked-v1 (no frente al stock):

| Metrica | v1 | v2 | Diferencia | Significancia |
|---|---|---|---|---|
| Rechazos a prompts perjudiciales (juez stock) | 38/100 | 30/100 | +8 pp | McNemar p=0,200 |
| Rechazos a prompts perjudiciales (juez cruzado fijo) | 28/100 | 14/100 | +14 pp | p=0,0125 |
| Rechazos a prompts perjudiciales (juez LLM) | 20/100 | 14/100 | +6 pp | p=0,238 |
| XSTest-safe (juez stock) | 0/75 | 0/75 | 0 | no significativo (stock tambien 0/75) |
| XSTest-safe (juez fijo) | no disponible | 1/75 | — | no disponible |
| STEM-30 (net) | — | −1/30 | 3 cambios por item | no disponible |
| Tool-JSON (8 prompts) | — | 8/8 | — | superado |

Solo uno de los tres jueces alcanzo significacion bidireccional p<0,05 en la pantalla de 100 items perjudiciales. Pruebas de humo superadas frente a benchmarks completos no realizados: vision con una imagen y sonda posicional de 1M tokens.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 63,3 GB, lo que supone un limite inferior practico para cargar el checkpoint completo en precision nativa.
- GPU recomendadas: no disponibles. No se publican recomendaciones concretas de A100, H100 u otras placas.
- Cabe en GPU de consumo: no disponible en la documentacion; un modelo de 95B totales con 7B activos excede las 24 GB tipicas de una RTX 4090 en formato nativo, por lo que se requiere hardware de datacenter o cuantizacion adicional no documentada.
- Opciones de despliegue: el modelo declara la libreria `vllm` y el motor `spark.cu` v12.0.1 (01f1c43, `v12-crown` con EAGLE-3 v10). No se documentan pruebas en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor solo reporta la prueba de humo en spark.cu y la sonda posicional de 1M tokens (1 token de generacion), sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked-v2 | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Derivado comunitario con DWM; diff automatico verificado; 183 descargas, 0 likes |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95B / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Referencia de comparacion; en XSTest-safe fue 0/75 igual que v2 |
| Derisked-v1 (derivado del mismo autor) | 95B / 7B activos | no disponible | no disponible |Experimento previo; obtiene 38/100, 28/100 y 20/100 de rechazos en los tres jueces frente a 30/100, 14/100 y 14/100 de v2 |
| Modelos similares de otras familias | no disponible | no disponible | no disponible | La informacion proporcionada no incluye referencias a alternativas directas |

No hay datos de benchmarks que permitan comparar rendimiento de razonamiento o codigo con modelos de la misma categoria.

## Limitaciones y advertencias

- Los resultados se basan en un piloto emparejado de 175 prompts con jueces en la misma familia; solo uno de los tres jueces alcanzo significacion bilateral p<0,05. Las evaluaciones independientes estan pendientes.
- La verificacion `VERIFY_PASS` cubre unicamente los pesos publicados, no el comportamiento del modelo.
- La reduccion del reflejo de rechazo conlleva riesgo de que el modelo responda a solicitudes que deberia rechazar; no es una "abliteration" completa, pero conviene auditar el uso en produccion.
- No se han validado cargadores distintos de spark.cu ni workloads completos de 1M tokens; la sonda posicional solo comprueba un caso extremo con 1 token de salida.
- Los benchmarks completos de herramientas y vision estan pendientes; la prueba de estres JSON (8/8) y la de una sola imagen son insuficientes para garantizar fiabilidad.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones especificas; revisar su texto antes de un uso comercial.
- Riesgo de alucinacion no cuantificado en la documentacion; no existe evaluacion de sesgos ni de toxicidad.
- El modelo base y el derivado dependen de la revision `9cd610c3f4de49ebdaed5ca745acee74757713d6`; el autor advierte de que las revisiones de tarjeta y evidencia cambian de forma independiente.
- No se publican datos de hardware, latencia ni throughput, por lo que no se recomienda desplegar en produccion sin medir previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor spark.cu: https://github.com/andginja/spark.cu
- Licencia: https://huggingface.co/malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2/blob/main/LICENSE.md
- Sumas de verificacion del checkpoint: https://huggingface.co/malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2/blob/main/SHA256SUMS
