# aidevgen/Yuzu-Qwen4-35B-A3B-GGUF

## Resumen

Yuzu es una cuantizacion GGUF en dos shards del modelo Qwen4-35B-A3B, publicada por aidevgen dentro de su ronda de cuantizaciones "de investigacion". El modelo base es un Mixture-of-Experts de Qwen con 56.376.690.560 parametros totales segun los metadatos del Hub y arquitectura `qwen4exp`. Yuzu cuantiza de forma uniforme los seis grupos de tensores densos que se leen siempre (`dn_in`, `ssm_out`, `hc`, `attn`, `shexp` y `head`) a Q4_K, mientras que los expertos enrutados se dejan tal como venian en la publicacion original de Unsloth.

La relevancia de esta ficha no esta en el rendimiento, sino en que se trata de un resultado negativo documentado: Yuzu fallo el control de calidad pre-registrado del propio autor y no se recomienda para produccion. Frente al baseline realmente vigente (Mango, 19,51-19,97 tok/s y KL 0,099), la mejora de velocidad en CPU se queda en un +6,9% (20,85 tok/s) y el limite inferior del intervalo de confianza al 95% de la delta de precision es -2,67, por debajo del umbral de -2 exigido. Ademas, su divergencia KL media (0,1060) supera el presupuesto de ~0,10.

Se mantiene publico por transparencia de investigacion, incluyendo la correccion del propio autor sobre una lectura inicial demasiado optimista de sus resultados. El repo ocupa 34,1 GB y acumula 2.412 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE con grupos densos: DeltaNet/`dn_in`, `ssm_out`, `hc`, `attn`, `shexp`, `head`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible en la model card; los scripts de ejemplo arrancan con `-c 8192` |
| Tipos de cuantizacion | Q4_K en los seis grupos densos; expertos enrutados sin recuantizar respecto a la release de Unsloth; `imatrix` en tags |
| Idiomas soportados | ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (campo `other` en el Hub) |
| Formato de pesos | GGUF en 2 shards (22,53 GB + 11,52 GB), repo de 34,1 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Qwen (familia Qwen4, variante 35B-A3B) con arquitectura registrada como `qwen4exp`. La model card describe explicitamente seis grupos de tensores densos que se leen en cada paso: la proyeccion de entrada de DeltaNet (`dn_in`), la salida del bloque SSM (`ssm_out`), los mezcladores de hyper-connection (`hc`), la atencion (`attn`), el experto compartido (`shexp`) y la cabeza de salida (`head`). El resto de parametros corresponde a expertos enrutados.

No hay informacion sobre el entrenamiento del modelo base en la documentacion disponible: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Respecto a la cuantizacion, Yuzu aplica Q4_K de forma uniforme a los seis grupos densos, mas agresiva que Mango, que mantiene el grupo `hc` en Q5_K. Los expertos enrutados no se tocan respecto a la publicacion original de Unsloth. El autor usa una matriz de importancia (`imatrix`) para la cuantizacion.

La innovacion tecnica destacable en el plano de inferencia es el uso de decodificacion especulativa MTP (multi-token prediction) con un token por delante (`--spec-type draft-mtp`, `--spec-draft-n-max 1`) y un vocabulario de borrador de 65.536 entradas, junto con un stack de variables de entorno `AIDEV_*` orientadas a CPU. En el plano metodologico, la ficha documenta un gate estadistico pre-registrado (limite inferior del IC95% de la delta de precision >= -2) y un presupuesto de divergencia KL de ~0,10.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational` en los tags).
- Razonamiento y generacion de codigo: no hay evaluacion publicada en la informacion disponible; las capacidades heredadas del modelo base no estan detalladas.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Multilingue: limitado a ingles segun el campo `language`.
- Decodificacion especulativa MTP integrada en los scripts de ejecucion recomendados.
- Compatible con endpoints (`endpoints_compatible` en los tags) y servidor HTTP via `llama-server`.

## Casos de uso

- Investigacion sobre cuantizacion de MoE: Yuzu sirve como punto de comparacion controlado frente a Mango para medir el coste en calidad de bajar el grupo `hc` de Q5_K a Q4_K, con metricas ya publicadas (KLD 0,1060, same-top-token 87,45%, ratio de PPL 1,0065).
- Reproduccion de resultados negativos: util para validar metodologias de gate estadistico en pipelines de cuantizacion, ya que el autor documenta tanto el fallo como la correccion de su primera lectura.
- Inferencia local en CPU sin GPU: los scripts incluidos arrancan con `-dev none` y `-ngl 0`, con un throughput medido de 20,85 tok/s en un Ryzen 9 5900X usando ik_llama.cpp y MTP con 1 token de borrador.
- Pruebas de decodificacion especulativa MTP: el repo incluye `draft_vocab_65536.txt` y los flags `--spec-type draft-mtp`, lo que permite evaluar el impacto de MTP en latencia sobre un MoE cuantizado.
- Evaluacion de backends alternativos: al ser GGUF estandar de arquitectura `qwen4exp`, permite comparar llama.cpp (b12969 o superior), ik_llama.cpp y el motor de aidevgen sobre los mismos pesos.
- Entorno de laboratorio con RAM limitada: con menos de ~40 GB de RAM el autor indica anadir `--cache-ram 0` para evitar que la cache de prompt de 8 GB compita con el modelo, un escenario reproducible para estudiar el compromiso memoria/velocidad.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines automatizados: el propio autor lo excluye de integracion por fallar el gate de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son las metricas de calidad de cuantizacion y velocidad medidas por el autor:

| Metrica | Yuzu | Mango (baseline vigente) | Referencia obsoleta |
|---|---|---|---|
| Velocidad CPU (ik_llama.cpp + MTP 1, Ryzen 9 5900X) | 20,85 tok/s | 19,51-19,97 tok/s | 15,25 tok/s |
| Mejora frente al baseline correcto | +6,9% | — | — |
| KLD medio vs. fichero original | 0,1060 | 0,099 | — |
| Same-top-token | 87,45% | no disponible | — |
| Ratio de PPL | 1,0065 | no disponible | — |
| Limite inferior IC95% de la delta de precision | -2,67 (falla el umbral >= -2) | — | — |

## Requisitos de hardware

- VRAM/RAM: el repo pesa 34,1 GB en dos shards (22,53 GB + 11,52 GB). En CPU se recomienda al menos ~40 GB de RAM; por debajo, el autor indica usar `--cache-ram 0` para liberar la cache de prompt de 8 GB.
- GPU: los scripts incluidos permiten `-dev CUDA0` o `-dev Vulkan0` ademas de `-dev none`. No se especifican modelos de GPU concretos ni VRAM minima para ejecucion completa en GPU.
- Consumer GPU: no hay datos en la informacion disponible sobre si cabe en tarjetas de consumo; el tamano del fichero (34,1 GB) excede la VRAM de la mayoria de GPU consumer, por lo que el caso documentado es CPU.
- Despliegue: llama.cpp b12969 o superior, ik_llama.cpp, y el motor de aidevgen (`aidevgen-engine`, con lanzador para Windows y Linux). El servidor se expone con `llama-server` en `127.0.0.1:8080`.
- Latencia y throughput: 20,85 tok/s en CPU con Ryzen 9 5900X, 8 hilos (`-t 8`), contexto de 8192 y MTP con 1 token de borrador. No hay datos de throughput en GPU.
- Stack de velocidad opcional: variables `AIDEV_RANGEKERN`, `AIDEV_HC_FAST`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, `AIDEV_SKIP_EMPTY`, `AIDEV_SMALLFOLDS`, `AIDEV_QSAHOIST`, `AIDEV_MASK_SKIP`, `AIDEV_AUTO_TOPOLOGY` y `AIDEV_SPEC_GATE`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Velocidad CPU | Licencia | Uso recomendado |
|---|---|---|---|---|---|---|
| Yuzu (esta ficha) | 56,38B totales (metadatos) | no disponible | 0,1060 | 20,85 tok/s | aidevgen-community-license-1.0 | Investigacion; falla el gate |
| Mango | mismo base | no disponible | 0,099 | 19,51-19,97 tok/s | aidevgen-community-license-1.0 | CPU, recomendado por el autor |
| Cherry | mismo base | no disponible | no disponible | no disponible | aidevgen-community-license-1.0 | GPU, recomendado por el autor |
| Durian | mismo base | no disponible | no disponible | no disponible | aidevgen-community-license-1.0 | Uncensored |

Los cuatro modelos comparten el mismo modelo base (Qwen4-35B-A3B) y difieren en la estrategia de cuantizacion o en el ajuste. Mango protege el grupo `hc` en Q5_K; Yuzu lo baja a Q4_K. No hay datos publicados para comparar con alternativas fuera de la familia aidevgen.

## Limitaciones y advertencias

- No recomendado para produccion: falla el gate de integracion pre-registrado (IC95% inferior de -2,67 frente al umbral de -2) y supera el presupuesto de KLD (~0,10 frente a 0,1060).
- La mejora de velocidad frente a Mango es marginal (+6,9%) y no compensa la perdida de calidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el ratio de PPL de 1,0065 y el same-top-token del 87,45% indican degradacion medible respecto al fichero original.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Contexto: no se documenta la longitud maxima; los ejemplos usan 8192 tokens.
- Licencia: aidevgen-community-license-1.0, no es una licencia open source estandar; hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- El lanzador oficial de aidevgen no selecciona Yuzu automaticamente; requiere ejecucion manual con el comando avanzado.
- Requiere llama.cpp b12969 o superior; versiones anteriores no cargaran la arquitectura `qwen4exp`.
- En equipos con menos de ~40 GB de RAM es obligatorio anadir `--cache-ram 0` para evitar fallos por falta de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (variante CPU recomendada): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (variante GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (variante uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guia de uso: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#2-the-fastest-way-to-run-llama-server-yourself
- Web del autor: https://aidevgen.org
