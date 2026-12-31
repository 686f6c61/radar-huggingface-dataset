# JC1DA/Ling-3.3-Flash-DSpark-FITQ2-fq4

## Resumen

Ling-3.3-Flash-DSpark-FITQ2-fq4 es un checkpoint cuantizado del modelo borrador (drafter) `inclusionAI/Ling-3.3-flash-dspark`, publicado por el usuario JC1DA. No es un modelo autonomo: es un componente de decodificacion especulativa disenado para acelerar la inferencia del modelo objetivo Ling 3.3 Flash en la integracion local de vLLM para Ling. El checkpoint contiene unicamente los pesos del drafter en formato FITQ2/FQ4 (aproximadamente 3,23 GB en un solo shard safetensors) y carece de `config.json` independiente; la configuracion DSpark se lee del manifiesto `fitq_manifest.json` embebido en el repositorio.

El drafter emplea una arquitectura ligera de 3 capas con atencion de ventana deslizante de 2.048 tokens, 64 cabezas de atencion y 128 expertos enrutados con 4 activos por token, con taps sobre las capas 55, 63 y 71 del modelo objetivo. Propone bloques de 5 tokens por paso de decodificacion especulativa. Su relevancia radica en que permite reducir la latencia de generacion del modelo objetivo Ling 3.3 Flash en despliegues locales con vLLM, a cambio de una huella de memoria muy reducida frente al modelo completo.

La licencia heredada del proyecto upstream (Ling 3.3 Flash y DSpark drafter) es MIT, segun indica la model card. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ligero de 3 capas como drafter de decodificacion especulativa (DSpark), con atencion de ventana deslizante y MoE enrutado |
| Parametros totales | 808.804.071 (segun metadatos del Hub) |
| Parametros activos | 4 expertos activos de 128 enrutados por token (no se indica el numero de parametros activos) |
| Longitud de contexto | Ventana deslizante de 2.048 tokens en el drafter; el contexto efectivo depende del modelo objetivo |
| Tipos de cuantizacion | FITQ2/FQ4 (formato FITQ version 2, codificacion lineal FQ4, bloque de 128, rotacion Hadamard RHT con semilla 0) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del upstream `inclusionAI/Ling-3.3-flash-dspark`) |
| Formato de pesos | safetensors (un unico shard, ~3,23 GB) mas `fitq_manifest.json` e indice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El checkpoint es un drafter DSpark de 3 capas que se acopla a las capas 55, 63 y 71 del modelo objetivo Ling 3.3 Flash. Utiliza atencion de ventana deslizante de 2.048 tokens y 64 cabezas de atencion. La configuracion Q/K/V emplea LoRA de rango 1.536 en Q, LoRA de rango 512 en KV y dimension de cabeza V de 128; la cabeza Markov tiene rango 256. El bloque DSpark propone 5 tokens por paso. Dispone de 128 expertos enrutados con 4 activos por token.

Los pesos originales estaban en BF16 y se cuantizaron al formato FITQ version 2 con codificacion FQ4, bloque de 128, orden de tiles `input_major`, bloque Hadamard de entrada de 128 y rotacion RHT habilitada con semilla 0. El manifiesto contiene 2.383 registros de tensores, incluidos tensores FQ4 empaquetados, signos de rotacion por entrada y tensores exactos para el resto de parametros del drafter. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa junto al modelo objetivo Ling 3.3 Flash.
- Propuesta de bloques de 5 tokens por paso de decodificacion.
- Acoplamiento a tres capas objetivo (55, 63 y 71) del modelo principal.
- Soporte de inferencia en texto mediante la integracion local de vLLM para Ling.
- Compatibilidad con peticiones OpenAI-compatibles a traves del servidor vLLM (con `stream_options.include_usage` para informacion de uso en streaming).
- No es un modelo autonomo: no genera respuestas por si mismo sin el modelo objetivo.
- Las entradas de vision requieren que el modelo objetivo y la ruta de servicio proporcionen el manejo de vision correspondiente.
- No se dispone de informacion sobre capacidades multilingues, tool calling ni agentes en la documentacion del drafter.

## Casos de uso

- Aceleracion de inferencia local de Ling 3.3 Flash: el drafter se carga como modelo especulativo en vLLM y propone bloques de 5 tokens que el modelo objetivo verifica, reduciendo la latencia por token en despliegues con GPU NVIDIA.
- Servicio de chat de baja latencia: al combinarse con el modelo objetivo en la imagen vLLM de Ling, permite servir peticiones OpenAI-compatibles con menor tiempo hasta el primer token y mayor throughput en entornos con tensor parallelism sobre cuatro GPU.
- Despliegue en servidores con memoria limitada: el drafter ocupa unos 3,23 GB en FQ4, por lo que anadir decodificacion especulativa no multiplica el uso de VRAM frente al modelo objetivo.
- Integracion en pipelines de evaluacion y benchmarking: permite medir contadores de decodificacion especulativa desde los logs o el endpoint de metricas de vLLM para comparar tasas de aceptacion y ganancias de rendimiento.
- Entornos de investigacion sobre decodificacion especulativa: el manifiesto FITQ y los hashes SHA-256 permiten reproducir la reconstruccion de tensores y validar la integridad del checkpoint.
- Servicio de generacion de texto en produccion con requisitos de trazabilidad: el manifiesto registra el commit del paquete de conversion, hashes de configuracion y una descripcion de cuantizacion firmada, util para auditoria de procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 3,23 GB de pesos en FQ4, mas overhead de runtime y cache KV de la ventana deslizante de 2.048 tokens.
- El lanzador actual esta configurado para cuatro GPU NVIDIA con tensor parallelism junto al modelo objetivo Ling 3.3 Flash.
- El drafter se carga como modelo especulativo dentro de vLLM; no se indica soporte para llama.cpp, Ollama ni TGI en la documentacion disponible.
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada.
- La compatibilidad con GPU de consumo (por ejemplo, RTX 4090) no esta documentada; el requisito de cuatro GPU NVIDIA del lanzador sugiere despliegues de tipo servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-Flash-DSpark-FITQ2-fq4 (este) | 808.804.071 | Ventana deslizante de 2.048 tokens en el drafter | Drafter de decodificacion especulativa cuantizado en FITQ2/FQ4 | MIT (heredada) | Hugging Face, 0 descargas |
| inclusionAI/Ling-3.3-flash-dspark | no disponible | no disponible | Drafter original en BF16 | MIT | Hugging Face (upstream) |
| BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw | no disponible | no disponible | Modelo objetivo Ling 3.3 Flash cuantizado a FITQ2 2.5 bpw | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es un drafter, no un modelo autonomo: sin un modelo objetivo Ling 3.3 Flash compatible no produce respuestas utiles.
- No incluye `config.json` independiente; la configuracion DSpark se lee de `fitq_manifest.json`, que debe mantenerse junto a `model.safetensors`.
- No se debe renombrar `model.safetensors` salvo que se actualicen conjuntamente el loader y el lanzador.
- Las rotaciones y signos del drafter son propios y no deben sustituirse por los del checkpoint objetivo.
- El lanzador actual esta configurado para cuatro GPU NVIDIA con tensor parallelism; el despliegue en configuraciones distintas no esta documentado.
- Las entradas de vision requieren que el modelo objetivo y la ruta de servicio las soporten; el drafter por si solo es para servicio de texto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto mas alla de la ventana deslizante de 2.048 tokens del drafter.
- La licencia MIT heredada exige mantener la atribucion y los terminos del proyecto upstream.
- El repositorio tiene 0 descargas y 0 likes, y no se ha verificado su uso en produccion.
- Los hashes SHA-256 esperados deben comprobarse antes de usar el checkpoint; cualquier discrepancia invalida la procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JC1DA/Ling-3.3-Flash-DSpark-FITQ2-fq4
- Modelo upstream del drafter: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Modelo objetivo compatible: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
