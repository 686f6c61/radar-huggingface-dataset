# Beling86/Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8

## Resumen

Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8 es un modelo borrador (draft model) para decodificacion especulativa de tipo DFlash2, destilado y cuantizado con QAT en precision mixta W4/W8 por el usuario Beling86. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que luego verifica un modelo objetivo cuantizado concreto, `Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW`, alineandose con sus logits y sus taps de estados ocultos.

El modelo parte de la familia Qwen3-Next / Qwen3.8-Flash-Next y se ha destilado en BF16 durante 600 pasos y cuantizado despues con AutoRound durante 150 pasos adicionales, con un esquema mixto (MLP en W4, `o_proj` y `fc` en W8, y las proyecciones `q`, `k`, `v` de atencion mantenidas en BF16 por compatibilidad con el kernel `qwen3_dflash` de vLLM). El resultado ocupa 0,639 GiB frente a 1,200 GiB de la variante BF16, es decir, un 47 % menos, manteniendo una longitud media de aceptacion codiciosa (`al_greedy`) de 2,337 frente a 2,246 del borrador stock en BF16.

Su relevancia es practica: permite acelerar la inferencia del modelo objetivo cuantizado a 3,55 BPW con un borrador mas pequeno que el stock y con mejor aceptacion, lo que se traduce en menos pasos de verificacion por token generado. El repositorio tiene 51 descargas y ningun like en el momento de la consulta, y los metadatos del Hub indican 284.544.000 parametros de pesos completos y un tamano de repo de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3-Next con modulo de decodificacion especulativa DFlash2 |
| Parametros totales | 284.544.000 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la captura de destilacion uso `max_len=1024`) |
| Tipos de cuantizacion | W4/W8 mixto con AutoRound (`sym=True`, `group_size=128`); MLP en W4, `o_proj` y `fc` en W8, `self_attn.{q,k,v}_proj` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 construido sobre la arquitectura Qwen3-Next (etiquetas `qwen3-next`, `qwen3`, `speculative-decoding`, `dflash2`). Se destilo a partir de capturas del modelo objetivo cuantizado `Swift1.5-Qwen3.8-Flash-Next-3.55BPW` con PLE activo: 64 secuencias con `max_len=1024`, registrando las 16 probabilidades logaritmicas mas altas (top-16 log-probs) y taps de estados ocultos de 5 capas. El entrenamiento se hizo en dos fases: destilacion en BF16 durante 600 pasos y cuantizacion consciente del entrenamiento (QAT) en W4/W8 durante 150 pasos.

La cuantizacion se aplico con AutoRound en formato `auto_gptq` con simetria activada y `group_size=128`. Las capas MLP se cuantizaron a W4, `o_proj` y `fc` a W8, y las proyecciones `self_attn.{q,k,v}_proj` se dejaron en BF16 de forma deliberada para mantener la compatibilidad con el kernel `qwen3_dflash` de vLLM, en concreto con la funcion `_build_context_kv_buffers`. La innovacion principal es doble: por un lado, la alineacion del borrador a los logits y estados ocultos del objetivo ya cuantizado (en lugar de al modelo original en BF16), y por otro, la combinacion de destilacion y QAT para reducir el tamano del borrador a 0,639 GiB sin perder aceptacion respecto al borrador stock en BF16.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de generacion.
- Aceptacion multi-posicion: el modelo reporta tasas de aceptacion por posicion de `[62,3, 43,3, 39,0, 30,6]` por ciento para las posiciones +1, +2, +3 y +4.
- Longitud media de aceptacion codiciosa de 2,337 tokens (`al_greedy`) sobre 480 bloques y 24 secuencias retenidas.
- Compatibilidad con vLLM mediante el kernel `qwen3_dflash` y el formato `auto_gptq`.
- No es un modelo de proposito general: no genera texto de forma autonoma ni se le asocian capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia del modelo objetivo `Swift1.5-Qwen3.8-Flash-Next-3.55BPW` en vLLM: el borrador se carga junto al modelo objetivo y se usa para proponer tokens candidatos, reduciendo la latencia por token generado gracias a una aceptacion media de 2,337 tokens por paso.
- Despliegue en entornos con VRAM limitada: al ocupar 0,639 GiB frente a 1,200 GiB del borrador BF16 stock, libera aproximadamente 0,56 GiB de memoria que puede destinarse a mayor longitud de contexto o a un lote mayor del modelo objetivo.
- Servicios de generacion de texto en produccion con presupuesto de memoria ajustado: el borrador cuantizado permite mantener decodificacion especulativa activa en GPUs donde el borrador BF16 no cabria junto al modelo objetivo.
- Evaluacion comparativa de estrategias de cuantizacion para borradores especulativos: sirve como referencia reproducible para medir el impacto de destilacion mas QAT frente a un borrador stock en BF16 (2,337 frente a 2,246 de `al_greedy`).
- Investigacion en decodificacion especulativa alineada al objetivo cuantizado: el metodo de captura de top-16 log-probs y taps de 5 capas sobre el modelo objetivo cuantizado es replicable para otros pares objetivo-borrador.
- Integracion en pipelines de inferencia con `auto_gptq` y kernels `qwen3_dflash`: el formato de pesos y la preservacion de `q`, `k`, `v` en BF16 estan pensados para cargarse directamente en vLLM sin conversiones adicionales.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una validacion de decodificacion especulativa (480 bloques, 24 secuencias retenidas) frente al modelo objetivo cuantizado `Swift1.5-3.55BPW`:

| Variante del borrador | Tamano (GiB) | `al_greedy` | Aceptacion por posicion (%) `[+1, +2, +3, +4]` |
|---|---:|---:|---|
| DFlash2 stock (BF16) sobre `Swift1.5-3.55BPW` | 1,200 | 2,246 | `[58,5, 37,3, 32,7, 24,6]` |
| Intermedio destilado en BF16 | 1,200 | 2,362 | `[62,7, 44,0, 39,4, 31,2]` |
| Destilado + QAT W4/W8 (este repo) | 0,639 | 2,337 (+0,091 frente al stock BF16) | `[62,3, 43,3, 39,0, 30,6]` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza del modelo como borrador especulativo y no como modelo generativo autonomo.

## Requisitos de hardware

- VRAM para inferencia: 0,639 GiB para los pesos del borrador en W4/W8, a los que hay que sumar la memoria del modelo objetivo y las estructuras KV del contexto; el total depende del modelo objetivo y de la longitud de contexto.
- GPU recomendadas: no disponible; al ser un borrador de 0,64 GiB, en principio cabe en cualquier GPU consumer con suficiente VRAM libre junto al modelo objetivo.
- Cabe en GPU consumer: si, siempre que quede al menos 0,64 GiB libre tras cargar el modelo objetivo.
- Opciones de despliegue: vLLM con el kernel `qwen3_dflash` (compatibilidad explicita en la model card); llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponible; la metrica publicada es la longitud de aceptacion (`al_greedy` de 2,337), no tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `al_greedy` | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8 (este repo) | 284.544.000 | no disponible | 2,337 | 0,639 GiB | no disponible | Hugging Face, 51 descargas |
| DFlash2 stock BF16 sobre `Swift1.5-3.55BPW` | no disponible | no disponible | 2,246 | 1,200 GiB | no disponible | no disponible |
| Intermedio destilado BF16 | no disponible | no disponible | 2,362 | 1,200 GiB | no disponible | no disponible |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador especulativo, no un modelo generativo: no debe usarse para tareas de generacion, razonamiento o codigo por si solo.
- Esta alineado especificamente a los logits y estados ocultos de `Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW`; usarlo con otro modelo objetivo puede degradar la tasa de aceptacion.
- La licencia no esta indicada en los metadatos, por lo que no se puede confirmar si el uso comercial esta permitido.
- Los idiomas soportados no estan disponibles; el modelo no tiene capacidades linguisticas propias que evaluar.
- La validacion se limita a 480 bloques y 24 secuencias retenidas con `max_len=1024`; no hay datos sobre comportamiento con contextos mas largos.
- La compatibilidad con vLLM depende de que el kernel `qwen3_dflash` y la funcion `_build_context_kv_buffers` soporten las proyecciones `q`, `k`, `v` en BF16 y el formato `auto_gptq` generado.
- El repositorio tiene muy poca traccion (51 descargas, 0 likes) y no se han publicado evaluaciones independientes.
- No se han publicado datos de sesgo ni de riesgo de alucinacion; al no generar texto de forma autonoma, estos riesgos recaen en el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-DFlash2-W4W8
- Modelo base: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW
