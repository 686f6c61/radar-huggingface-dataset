# Beling86/Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8

## Resumen

Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8 es un modelo borrador (draft model) de decodificacion especulativa publicado por Beling86 en Hugging Face. No es un modelo generativo completo, sino un drafter DFlash2 de 284,5 millones de parametros disenado para acelerar la inferencia de un modelo objetivo cuantizado concreto: Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW. El repositorio ocupa 0,7 GB y los pesos se distribuyen en formato safetensors.

El modelo se ha obtenido mediante destilacion en BF16 (600 pasos) seguida de entrenamiento con cuantizacion consciente (QAT) en W4/W8 durante 150 pasos, usando AutoRound con precision mixta. La relevancia practica reside en que reduce el tamano del drafter un 47 % respecto a BF16 (0,639 GiB frente a 1,200 GiB) manteniendo, segun el autor, una longitud media de aceptacion de 2,337 en modo greedy, ligeramente superior a la del drafter BF16 de referencia (2,246) cuando ambos se emparejan con el objetivo cuantizado.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card; no hay informacion publicada sobre licencia, idiomas soportados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (draft) para decodificacion especulativa DFlash2, derivado de Qwen3-Next / Qwen3.8-Flash-Next |
| Parametros totales | 284.544.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en la validacion se usaron secuencias de hasta 1024 tokens) |
| Tipos de cuantizacion | W4/W8 con AutoRound `auto_gptq` (`sym=True`, `group_size=128`); MLP en W4, `o_proj`/`fc` en W8, `self_attn.{q,k,v}_proj` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,7 GB (0,639 GiB segun la model card) |
| Modelo base | Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DFlash2, una variante de decodificacion especulativa que predice varios tokens por paso para que el modelo objetivo los verifique en paralelo. Pertenece a la familia Qwen3-Next (etiquetada como `qwen3-next` y `qwen3`), y la model card indica que el modelo objetivo usa PLE (parameter-level embedding/expansion) activo. Los pesos se cuantizaron con AutoRound en precision mixta: las capas MLP en W4, `o_proj` y `fc` en W8, y las proyecciones `self_attn.{q,k,v}_proj` se mantienen en BF16 para compatibilidad con el kernel `qwen3_dflash` de vLLM (`_build_context_kv_buffers`).

El entrenamiento consta de dos fases. Primero se capturaron 64 secuencias (`max_len=1024`, top-16 log-probs y 5 capas de hidden-state taps) del modelo objetivo cuantizado congelado, y se destilo el drafter en BF16 durante 600 pasos. Despues se aplico QAT en W4/W8 durante 150 pasos con `blocks_per_step=24`, alineando el drafter con los logits y las activaciones internas del objetivo cuantizado. No se dispone de informacion sobre el dataset de preentrenamiento del modelo original ni sobre tecnicas de alineacion adicionales (RLHF/DPO).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: el modelo no genera respuestas por si mismo, sino que propone secuencias que el modelo objetivo verifica.
- Aceleracion de inferencia en modo greedy y con muestreo, con aceptacion por posicion medida en `[+1, +2, +3, +4]`.
- Compatibilidad con vLLM mediante el kernel `qwen3_dflash`, gracias a mantener las proyecciones de atencion en BF16.
- Alineacion especifica con el modelo objetivo cuantizado Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW.
- No dispone de capacidades de tool calling, agentes, vision, audio ni modo de razonamiento; al ser un drafter, estas capacidades dependen del modelo objetivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el drafter junto al objetivo cuantizado en vLLM para reducir la latencia por token generado; la longitud media de aceptacion de 2,337 implica que, de media, se verifican mas de dos tokens por paso del objetivo, lo que reduce el numero de pasos de decodificacion.
- Servicio de chat de baja latencia: en escenarios interactivos con respuestas cortas o medianas, la decodificacion especulativa reduce el tiempo hasta el primer token y el tiempo total por respuesta, siempre que el objetivo sea el modelo emparejado.
- Inferencia en GPU con VRAM limitada: el drafter ocupa 0,639 GiB, un 47 % menos que la version BF16 (1,200 GiB), lo que permite anadir decodificacion especulativa en entornos donde el margen de memoria es estrecho.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como caso de estudio de QAT con AutoRound en precision mixta aplicada a un drafter, con metricas de aceptacion por posicion publicadas para reproducir el experimento.
- Pipelines de generacion por lotes: en cargas con muchas peticiones concurrentes, el drafter reduce el coste computacional por token emitido del modelo objetivo, siempre que el cuello de botella sea la decodificacion autoregresiva.
- Investigacion en decodificacion especulativa: el repositorio documenta el proceso de captura de logits y hidden states (64 secuencias, top-16 log-probs, 5 capas) y los hiperparametros de destilacion y QAT, util para replicar o extender el metodo.
- Integracion en entornos de desarrollo con vLLM: al preservar `self_attn.{q,k,v}_proj` en BF16, el drafter es compatible con el kernel `qwen3_dflash` sin modificaciones del motor de inferencia.

## Benchmarks y rendimiento

La model card publica resultados de validacion sobre 480 bloques y 24 secuencias reservadas:

| Variante del drafter | Tamano (GiB) | Longitud de aceptacion greedy (`al_greedy`) | Aceptacion por posicion (%) `[+1, +2, +3, +4]` |
|---|---:|---:|---|
| Qwen3.8-Flash-Next-DFlash2 original (BF16) sobre Swift1.5-3.55BPW cuantizado | 1,200 | 2,246 | [58,5, 37,3, 32,7, 24,6] |
| Intermedio destilado en BF16 | 1,200 | 2,362 | [62,7, 44,0, 39,4, 31,2] |
| Destilado + QAT W4/W8 (este repositorio) | 0,639 | 2,337 (+0,091 frente al BF16 original) | [62,3, 43,3, 39,0, 30,6] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es coherente con la naturaleza de drafter del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,639 GiB para los pesos del drafter; hay que sumar la memoria del modelo objetivo cuantizado (Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW) y las cachés KV.
- GPU recomendadas: no hay datos especificos del autor; por el tamano del drafter, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) junto con el objetivo si este tambien cabe en la misma GPU.
- Cabe en GPU consumer: si, el drafter por si solo ocupa menos de 1 GiB; la viabilidad conjunta depende del modelo objetivo.
- Opciones de despliegue: vLLM con el kernel `qwen3_dflash` (compatibilidad indicada por el autor); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la unica metrica publicada es la longitud de aceptacion (2,337 en greedy), que reduce el numero de pasos del objetivo pero no equivale directamente a una ganancia de throughput sin mediciones adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (al_greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8 (este) | 284,5 M | no disponible | 2,337 | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2 (BF16 original) | no disponible | no disponible | 2,246 | no disponible | Referenciado en la model card |
| Intermedio destilado BF16 | no disponible | no disponible | 2,362 | no disponible | Referenciado en la model card |

No hay informacion suficiente para comparar con otros drafters de terceros (por ejemplo, borradores EAGLE o Medusa de otras familias); los unicos datos disponibles son las tres variantes de la propia model card.

## Limitaciones y advertencias

- El modelo es un drafter: no puede usarse de forma autonoma para generar respuestas; requiere el modelo objetivo Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW y un motor compatible (vLLM con `qwen3_dflash`).
- La alineacion es especifica al objetivo cuantizado indicado; emparejarlo con otro modelo o con el objetivo en BF16 puede degradar la tasa de aceptacion.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas no disponibles: la model card no documenta cobertura linguistica.
- Riesgo de alucinacion: no aplica de forma directa, pero un drafter mal alineado puede aumentar el coste de verificacion si la tasa de aceptacion cae.
- La validacion se realizo sobre 24 secuencias reservadas y 480 bloques; no hay evaluacion en dominios fuera de esa muestra ni en contextos superiores a 1024 tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- Los metadatos del Hub no indican pipeline ni configuracion de inferencia; el despliegue depende de la documentacion del motor vLLM y del modelo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8
- Modelo objetivo: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
