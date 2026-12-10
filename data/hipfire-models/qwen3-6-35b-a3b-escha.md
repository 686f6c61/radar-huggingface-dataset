# hipfire-models/qwen3.6-35b-a3b-escha

## Resumen

Qwen3.6-35B-A3B-Escha (build de hipfire) es un empaquetado del modelo Qwen3.6-35B-A3B de Alibaba Qwen, cuantizado en 2 bits mediante trellis por EschaLabs y redistribuido por hipfire-models para su uso con el runtime hipfire sobre GPUs AMD RDNA3/RDNA4 (en concreto, validado en Strix Halo, gfx1151, con ROCm 7.2). El objetivo del proyecto es ofrecer un MoE de 35B parametros totales con solo ~3B activos en un espacio de pesos de unos 11,8 GB, manteniendo los expertos a 2 bits y decodificando los codigos trellis directamente dentro del kernel GEMV, sin paso de desquantizacion en carga.

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3.6, con 35B parametros totales y 3B activos por token. EschaLabs aplica una cuantizacion trellis de 2 bits (`quant_method: eschamoe`, formato 2.0) sobre los expertos; hipfire empaqueta el resultado en su contenedor `.hfq` con extension `.escha` y ofrece tres variantes que solo difieren en el formato de los tensores densos (embeddings, lm_head, atencion y GatedDeltaNet), no en los expertos, que son byte-identicos en las tres.

La relevancia actual es doble: por un lado, permite ejecutar un MoE de 35B en hardware consumer AMD con memoria unificada (128 GB en Strix Halo), con 56 tok/s de decodificacion y 848 tok/s de prefill en la build por defecto; por otro, demuestra un formato de cuantizacion (trellis decodificado en el kernel) que prioriza calidad por byte frente a velocidad bruta. La build por defecto reporta una perplejidad de 7,6940 en un slice fijo de wikitext-2, frente a 7,6864 de la build de referencia `-pro` y 8,0643 de la variante rapida `-xt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); incluye capa GatedDeltaNet segun la model card; cabeza MTP parcial (no utilizada por hipfire) |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | ~3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos: trellis 2 bits (W2, `eschamoe` formato 2.0). Tensores densos: MQ6 (build por defecto), Q8_0 (build `-pro`), receta `-xt` (no especificada). Cabeza MTP en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.hfq` de hipfire con extension `.escha`; repo de 35,6 GB |
| Tamano de la build por defecto | 11,84 GB en disco, 13,19 GB residentes (con KV cache `q8` de 8192 tokens) |
| Tamano de la build `-pro` | 12,34 GB en disco, 13,70 GB residentes |
| Tamano de la build `-xt` | 11,39 GB en disco, 12,78 GB residentes |
| Modelo base | EschaLabs/Qwen3.6-35B-A3B-Escha-W2, a su vez derivado de Qwen/Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Qwen3.6, con 35B parametros totales y aproximadamente 3B activos por token. La model card menciona explicitamente capas de atencion, una capa GatedDeltaNet y una cabeza de prediccion multi-token (MTP). La cuantizacion de EschaLabs actua sobre los expertos con codigos trellis de 2 bits en formato `eschamoe` 2.0; hipfire redistribuye esos codigos sin modificarlos y sin re-cuantizar los expertos, de modo que las tres builds comparten pesos de expertos byte-identicos.

La innovacion tecnica principal es la decodificacion de los codigos trellis dentro del propio kernel GEMV: no hay paso de conversion en carga ni una segunda copia desquantizada en memoria. El precio es aritmetico: cada peso requiere 7 operaciones en decodificacion, frente a una cuantizacion convencional de escala y multiplicacion. Segun la model card, eliminar esa aritmetica supondria un 1,83x en el kernel GEMV (medido en el `gate_proj` del hermano denso), aunque los GEMV de escha son aproximadamente un tercio de un paso de decodificacion, por lo que la mejora a nivel de modelo es bastante menor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

La cabeza MTP incluida es parcial: contiene 17 tensores `mtp.*` (78,7 MB en F16) e incluye el router y el experto compartido, pero no los 256 expertos enrutados, por lo que hipfire no puede construir su FFN MoE y mantiene la decodificacion especulativa desactivada. Esos tensores son peso inerte en esta distribucion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.6-35B-A3B, aunque la model card no detalla capacidades especificas.
- Codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Tool calling y function calling: no documentado en la model card de esta distribucion.
- Razonamiento multi-paso y agentes: no documentado en la model card de esta distribucion.
- Capacidades multilingues: no documentadas; el campo de idiomas no esta disponible.
- Decodificacion especulativa: no disponible en esta build, ya que la cabeza MTP esta incompleta y hipfire la desactiva.
- Capacidad especial del formato: inferencia de un MoE de 35B con expertos a 2 bits decodificados en el kernel, sin copia desquantizada en memoria.

## Casos de uso

- Inferencia local en hardware AMD con memoria unificada: la build por defecto ocupa 13,19 GB residentes con KV de 8192 tokens, por lo que encaja en equipos Strix Halo (128 GB unificados) y deja margen para otros procesos; es el escenario para el que el autor valida el modelo.
- Prototipado de agentes con contexto moderado: con 56 tok/s de decodificacion y 848 tok/s de prefill, permite iterar sobre prompts de 2k tokens en local sin depender de APIs externas.
- Evaluacion de calidad por byte en cuantizacion: las tres builds (por defecto, `-pro` y `-xt`) permiten medir el compromiso entre tamano, velocidad y perplejidad sobre un mismo modelo base, util para investigadores que comparan formatos de cuantizacion.
- Despliegue en estaciones de trabajo ROCm: al requerir unicamente hipfire con soporte escha y ROCm 7.2, se puede integrar en entornos Linux con GPUs RDNA3/RDNA4 sin pasos de conversion adicionales.
- Servicio de generacion de texto en entornos con VRAM limitada: 11,84 GB en disco y 13,19 GB residentes son compatibles con GPUs consumer de gama alta y con memoria unificada, aunque la velocidad depende del ancho de banda.
- Reproduccion de experimentos de cuantizacion: la model card documenta el procedimiento de medida (wikitext-2, 384 tokens x 6 fragmentos, KV f32, top-k 256), lo que facilita replicar las cifras de PPL y KLD en otros equipos.

## Benchmarks y rendimiento

Datos medidos por el autor en un Strix Halo (gfx1151, Radeon 8060S, 128 GB unificados) bajo ROCm 7.2. La PPL y la KLD se calculan sobre un slice fijo de wikitext-2 (384 tokens x 6 fragmentos, KV f32, top-k 256); la KLD es contra los logits de la build `-pro`, por lo que esta es 0,000000 por construccion.

| Build | Tamano | Residente | Prefill | Decode | PPL | KLD vs `-pro` |
|---|---|---|---|---|---|---|
| `escha-xt` | 11,39 GB | 12,78 GB | 1067 tok/s | 64 tok/s | 8,0643 | 0,058963 |
| `escha` (por defecto) | 11,84 GB | 13,19 GB | 848 tok/s | 56 tok/s | 7,6940 | 0,007907 |
| `escha-pro` | 12,34 GB | 13,70 GB | 830 tok/s | 48 tok/s | 7,6864 | 0,000000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 13,19 GB residentes para la build por defecto con KV `q8` de 8192 tokens; 13,70 GB para `-pro`; 12,78 GB para `-xt`. Con un KV menor, el consumo baja aproximadamente 0,7 GB.
- GPU validadas: AMD Strix Halo (gfx1151, Radeon 8060S) con 128 GB de memoria unificada y ROCm 7.2. El autor indica soporte para RDNA3/RDNA4.
- GPU consumer: si, en GPUs AMD RDNA3/RDNA4 con suficiente memoria; no se documenta compatibilidad con NVIDIA ni con CUDA.
- Opciones de despliegue: runtime hipfire (comando `hipfire run`), con soporte escha en una build reciente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 848 tok/s de prefill y 56 tok/s de decodificacion en la build por defecto, con variacion de +-3% entre ejecuciones. La primera ejecucion tras cargar otro modelo puede ser considerablemente mas lenta por cache de paginas fria.
- Nota de medicion: la memoria GTT no se libera entre procesos, por lo que conviene medir una build a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| hipfire qwen3.6-35b-a3b-escha (por defecto) | 35B totales, ~3B activos | no disponible | `.escha`, 11,84 GB, 13,19 GB residentes | Apache-2.0 | 56 tok/s decode, PPL 7,6940 |
| hipfire qwen3.6-35b-a3b-escha-pro | 35B totales, ~3B activos | no disponible | `.escha`, 12,34 GB, 13,70 GB residentes | Apache-2.0 | 48 tok/s decode, referencia de calidad |
| hipfire qwen3.6-35b-a3b-escha-xt | 35B totales, ~3B activos | no disponible | `.escha`, 11,39 GB, 12,78 GB residentes | Apache-2.0 | 64 tok/s decode, +4,9% PPL |
| hipfire qwen3.8-27b-escha (hermano denso) | 27B densos | no disponible | `.escha` | Apache-2.0 | Cabeza MTP completa y utilizada |

No se dispone de datos de benchmarks estandar para comparar con alternativas de otros formatos (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cabeza MTP esta incompleta: hipfire no puede usarla y la decodificacion especulativa queda desactivada, por lo que se pierde esa via de aceleracion.
- El formato trellis decodificado en el kernel es mas lento por token que una cuantizacion MQ convencional del mismo modelo base; el autor lo advierte explicitamente: si importan los tokens por segundo, una cuantizacion MQ simple decodifica mas rapido con mayor tamano de archivo.
- La build `-xt` tiene un coste de calidad visible: +4,9% de perplejidad y aproximadamente 7 veces la divergencia de la build por defecto.
- Las cifras de PPL son relativas al slice de wikitext-2 usado por el autor; no deben compararse con perplejidades calculadas sobre otro corpus, otra longitud de contexto u otra precision de KV.
- Compatibilidad limitada: requiere hipfire con soporte escha y hardware AMD RDNA3/RDNA4; no se documenta soporte para CUDA ni para otros runtimes.
- Los tags del repositorio indican solo 21 descargas y 0 likes, por lo que el ecosistema y la validacion comunitaria son muy reducidos.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base en la documentacion de esta distribucion.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y de la cuantizacion de EschaLabs; conviene verificar las condiciones de ambos repositorios upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hipfire-models/qwen3.6-35b-a3b-escha
- Modelo base de la cuantizacion: https://huggingface.co/EschaLabs/Qwen3.6-35B-A3B-Escha-W2
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime hipfire: https://github.com/warpfront/hipfire
- Hermano denso: https://huggingface.co/hipfire-models/qwen3.8-27b-escha
