# latentport/LPCombine-Qwen3.5-9B

## Resumen

LPCombine-Qwen3.5-9B es un adaptador de estado publicado por latentport (Simon P. Villani) sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo de lenguaje entrenado desde cero, sino un artefacto que contiene una readout en FP32 (almacenada en `model.safetensors`) que permite combinar dos contextos capturados de forma independiente en un unico estado reanudable, concatenando el contexto derecho al cache izquierdo en ese orden. La operacion se ejecuta mediante la libreria LatentPort (version 0.4.11 o superior) y no modifica los pesos del modelo base.

El problema que resuelve es la gestion de contexto en inferencia: en lugar de reprocesar prompts largos, permite capturar snapshots de contexto (con `model.live()` y `cache.snapshot()`) y fusionarlos posteriormente con `combine()`. La version 0.4.11 introduce snapshots que almacenan activaciones de embedding de entrada, de modo que el modo cache-only puede recuperar el contexto derecho emparejando esas activaciones contra la tabla de embeddings del modelo activo, sin necesidad de conservar los tokens originales.

Es relevante ahora porque propone un mecanismo de reutilizacion de KV-cache y recuperacion de tokens compatible con tres backends (BF16, NF4 y GGUF), lo que lo hace aplicable tanto en GPUs de datacenter como en inferencia cuantizada en hardware consumer. El modelo base tiene 8.392.704 parametros segun los metadatos del Hub (notese que el nombre indica 9B; el dato de metadatos no coincide con la nomenclatura, por lo que se reporta tal cual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto es un adaptador de estado sobre Qwen/Qwen3.5-9B; la arquitectura del base no se detalla en la informacion proporcionada) |
| Parametros totales | 8.392.704 (segun metadatos del Hub; el nombre del modelo indica 9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NF4, GGUF (compatibilidad declarada en tags y model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (los pesos del modelo base estan sujetos a sus terminos upstream) |
| Formato de pesos | safetensors (`model.safetensors`); compatible con GGUF via runtime nativo de LatentPort |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer nuevo: sobre el checkpoint Qwen/Qwen3.5-9B (revision base fijada en `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) se ajusta una readout en FP32 con 18.432 tokens sinteticos, manteniendo el modelo congelado en NF4. Esa readout es el unico contenido de `model.safetensors` y se usa para la combinacion de estados.

La innovacion tecnica es el mecanismo LPCombine: dos contextos capturados de forma independiente (izquierdo y derecho) se fusionan en un estado reanudable. Con LatentPort 0.4.11, los snapshots nuevos almacenan activaciones de embedding de entrada; el modo cache-only empareja esas activaciones contra la tabla de embeddings del modelo activo y reproduce el contexto derecho. La captura con `model.live()` permite omitir los tokens de replay retenidos. La operacion requiere el mismo modelo, pesos, tokenizador, backend y politica de posiciones en ambos estados de entrada.

## Capacidades

- Combinacion de dos contextos independientes en un unico estado reanudable, con orden determinista (izquierdo seguido de derecho).
- Reutilizacion de KV-cache y recuperacion de tokens en modo cache-only, sin conservar metadatos de tokens del contexto derecho.
- Compatibilidad con tres backends: BF16, NF4 y GGUF (este ultimo con runtime nativo de LatentPort y `model_path` local).
- Persistencia de snapshots: guardado y carga de estados (`snapshot save/load`).
- Ejecucion de sesiones sobre el estado combinado (`model.session(merged)` y `session.ask(...)`).
- API de linea de comandos: `latentport combine LEFT RIGHT OUTPUT --method cache` para estados guardados.
- Instalacion del resultado en la sesion activa mediante `session.combine(right)`.
- Hereda las capacidades del modelo base Qwen/Qwen3.5-9B (generacion de texto, codigo, matematicas, tool calling, multilingue), aunque la informacion proporcionada no detalla cuales estan verificadas para este adaptador.

## Casos de uso

- Atencion al cliente con contexto fragmentado: capturar el historial de una conversacion previa como estado izquierdo y el contexto de la sesion actual como estado derecho, y combinarlos para responder sin reprocesar todo el historial. Es adecuado porque evita el coste de prefill repetido en conversaciones largas.
- RAG con documentos ensamblados dinamicamente: capturar cada documento relevante como snapshot independiente y combinarlos en el orden deseado antes de la consulta, reduciendo el trabajo de prefill cuando el conjunto de documentos cambia entre peticiones.
- Agentes multi-paso con memoria persistente: almacenar snapshots de subobjetivos ya resueltos y recombinarlos cuando una tarea vuelve a un estado anterior, aprovechando la reutilizacion de KV-cache.
- Evaluacion de prompts sobre Qwen3.5-9B en pipelines de investigacion: usar `combine()` para comparar el efecto de concatenar contextos en distinto orden sin reejecutar el prefill completo, con validacion de logits nativos.
- Despliegue en hardware consumer con cuantizacion: el soporte NF4 y GGUF permite ejecutar el flujo de combinacion en GPUs con VRAM limitada, usando el archivo Q4_K_M de LM Studio como referencia de compatibilidad.
- Servicios de inferencia con cache compartida entre usuarios: capturar contextos base (politicas, instrucciones de sistema) una vez y combinarlos con el contexto especifico de cada peticion, reduciendo latencia en el arranque de cada solicitud.
- Recuperacion de contexto tras reinicio de proceso: guardar snapshots en disco y recombinarlos al reanudar una sesion, gracias al soporte de save/load y a la CLI `latentport combine`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta validaciones funcionales del mecanismo de combinacion:

| Prueba | BF16 | NF4 | GGUF |
|---|---|---|---|
| Coincidencia del siguiente token greedy frente a append nativo | 4/4 | 4/4 | 4/4 |
| Guardado y carga de snapshot | Superada | Superada | Superada |
| Coincidencia de completions greedy en split HumanEval/GSM8K | No reportado | 4/4 | 4/4 |
| Task score con `combine()` en ese split | No reportado | 1/4 | 1/4 |
| Task score con prefill nativo (control) en ese split | No reportado | 1/4 | 1/4 |

En los ensayos cache-only se elimino la metadata de tokens del contexto derecho antes de combinar. El archivo `runtime-validation.json` recoge los recuentos de tokens por ensayo y `cache-only-validation.json` la validacion de recuperacion exacta y logits nativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Depende del modelo base Qwen3.5-9B y del backend: BF16 requiere aproximadamente el doble de memoria que NF4 o GGUF Q4_K_M.
- GPU recomendadas: no se especifican en la informacion proporcionada. La prueba de GPU documentada uso el archivo Qwen3.5-9B-Q4_K_M.gguf de LM Studio con el runtime nativo de LatentPort.
- Compatibilidad con GPU consumer: si, al menos en formato GGUF Q4_K_M segun la prueba documentada; no se detallan modelos concretos de GPU.
- Opciones de despliegue: LatentPort 0.4.11 o superior con extras `bf16`, `nf4` o `gguf` (`pip install "latentport[nf4]>=0.4.11"`). Para GGUF se usa el runtime nativo de LatentPort con `model_path` local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de combinacion de contexto o reutilizacion de KV-cache). Como referencia del modelo base, el checkpoint subyacente es Qwen/Qwen3.5-9B, pero no se aportan datos comparativos de parametros, contexto, rendimiento ni licencia frente a alternativas.

## Limitaciones y advertencias

- La operacion reproduce el contexto derecho: cada activacion almacenada debe mapear a un token unico en el checkpoint activo. Los snapshots antiguos deben recapturarse para obtener el cache de embeddings.
- Requiere LatentPort 0.4.11 o superior y que ambos estados de entrada compartan modelo, pesos, tokenizador, backend y politica de posiciones; no es un adaptador portable entre checkpoints distintos.
- Cualquier separador deseado debe insertarse antes de la captura; la combinacion no lo anade.
- Los task scores reportados en el split HumanEval/GSM8K son bajos (1/4 tanto con `combine()` como con prefill nativo), lo que sugiere que el mecanismo no mejora la calidad de tarea frente al control, solo la equivalencia de estado.
- La licencia Apache-2.0 cubre LPCombine, pero los pesos del modelo base Qwen/Qwen3.5-9B estan sujetos a sus terminos upstream; verificar antes de uso comercial.
- No hay datos sobre sesgos, riesgo de alucinacion ni cobertura idiomatica especifica de este adaptador; dependen del modelo base.
- El dato de parametros de los metadatos del Hub (8.392.704) no concuerda con la nomenclatura "9B" del modelo; conviene verificar el checkpoint base antes de planificar requisitos de memoria.
- El tamano del repositorio figura como 0.0 GB en los metadatos, lo que no refleja el contenido real descargable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision base fijada: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Repositorio fuente: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Sitio del autor: https://latentport.com
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Archivo GGUF de referencia (LM Studio): https://huggingface.co/lmstudio-community/Qwen3.5-9B-GGUF/blob/1379f25c6b505a3fc737bd7818cb09389cf807c1/Qwen3.5-9B-Q4_K_M.gguf
