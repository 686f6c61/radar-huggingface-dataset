# ikimyaii/Mamba-370M-semi-structured-EHWS-30pct

## Resumen

Mamba-370M-semi-structured-EHWS-30pct es una variante podada del modelo de espacio de estados state-spaces/mamba-370m-hf, publicada por el usuario ikimyaii en Hugging Face. El modelo aplica una poda semi-estructurada del 30 % sobre las capas lineales de los bloques de Mamba, conservando el 70 % de los pesos por fila en cada capa podada. El objetivo es reducir el coste computacional y de memoria del modelo base manteniendo un rendimiento cercano al original, algo relevante para despliegues con restricciones de recursos.

La poda se realiza mediante un procedimiento ADMM de dos fases denominado EHWS: una primera fase local de tipo ALPS que minimiza el error de reconstruccion por capa, y una segunda fase global que optimiza la perdida de entropia cruzada y destilacion de conocimiento sobre el modelo completo. El resultado es un checkpoint compatible con `transformers` que se carga con `AutoModelForCausalLM`.

El modelo cuenta con 423.003.136 parametros reales segun los safetensors del repositorio (algo superior a los 370M nominales del modelo base por la configuracion de pesos), un tamano de repositorio de 1,7 GB y una licencia no especificada en la model card. No se declaran idiomas soportados ni pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados selectivo, SSM) |
| Parametros totales | 423.003.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, evaluado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | state-spaces/mamba-370m-hf |
| Esparsidad objetivo | 30 % semi-estructurada (0,2998 medida) |
| Capas podadas | in_proj, x_proj, out_proj de cada bloque |
| Capas densas | dt_proj, conv1d, A_log, D, embeddings, lm_head |

## Arquitectura y entrenamiento

El modelo base es Mamba-370M, una arquitectura de espacio de estados selectivo (SSM) que sustituye la atencion por una recurrencia selectiva dependiente de la entrada, con coste lineal en la longitud de secuencia. Sobre esta arquitectura, el autor aplica una poda semi-estructurada que elimina el 30 % de los pesos de las capas lineales internas de cada bloque (`in_proj`, `x_proj`, `out_proj`), manteniendo densas las capas `dt_proj`, `conv1d`, `A_log`, `D`, los embeddings y el `lm_head`. La esparsidad es uniforme por fila: cada fila conserva el mismo numero de pesos (el 70 % superior), con una esparsidad medida de 0,2998.

El entrenamiento de poda consta de dos fases. La fase 1 es local, de estilo ALPS, y poda cada capa directamente al 30 % minimizando el error de reconstruccion `||(W - W0) X||^2`, con matrices de Hessian calculadas sobre secuencias de calibracion de C4. La fase 2 es global: ADMM sobre la perdida de entropia cruzada y destilacion de conocimiento del modelo completo, con un paso Z basado en Diag(H), 128 rondas de 32 pasos, learning rate 0,0006, lambda 0,01 constante, Adam con beta2 0,95 y semilla 0. Se usan 32.768 secuencias de entrenamiento de C4 de 2.048 tokens (las mismas que el codigo oficial de ELSA), tokenizadas con el tokenizer del modelo base, cada una vista una vez. La ejecucion completa tardo 2,65 horas en una A100 de 40 GB, incluyendo evaluacion.

## Capacidades

- Generacion de texto autoregresiva como modelo de lenguaje causal.
- Razonamiento basico y respuesta a preguntas de sentido comun (evaluado en arc, hellaswag, openbookqa, boolq, rte, winogrande).
- Capacidad de modelado de lenguaje medida por perplejidad en WikiText-2 y C4.
- Inferencia con coste lineal en la longitud de secuencia gracias a la arquitectura SSM subyacente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre poda y esparsidad en arquitecturas SSM: el checkpoint sirve como referencia reproducible de un pipeline ADMM de dos fases sobre Mamba, con `results.json` que documenta la configuracion completa.
- Comparacion de tecnicas de compresion: permite contrastar el impacto de la poda semi-estructurada al 30 % frente al modelo denso en perplejidad y tareas zero-shot, con una degradacion media de 0,0061 en exactitud promedio.
- Despliegue con restricciones de memoria: al reducir el numero de pesos en las capas lineales, puede alojarse en GPUs con menos VRAM que el modelo denso equivalente, aunque el ahorro real depende del soporte de kernels para esparsidad.
- Prototipado de modelado de lenguaje en entornos academicos: su tamano (423M parametros, 1,7 GB en safetensors) permite cargarlo en una unica GPU consumer para experimentos de generacion y evaluacion.
- Base para estudios de destilacion de conocimiento: el proceso de entrenamiento emplea KD sobre el modelo denso, por lo que el checkpoint es util para analizar la transferencia de capacidades tras la poda.
- Evaluacion de robustez de SSM podados: las tareas de lm-evaluation-harness incluidas permiten medir la sensibilidad de Mamba a la esparsidad en tareas de inferencia logica y comprension.

## Benchmarks y rendimiento

Perplejidad (protocolo de evaluacion de ELSA, en bf16; ejecucion unica):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (mamba-370m-hf) | 14,33 | 19,40 |
| Este modelo | 16,13 | 20,70 |

Exactitud zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2509 |
| arc_easy | 0,5484 | 0,5282 |
| boolq | 0,6150 | 0,6159 |
| hellaswag | 0,3722 | 0,3681 |
| openbookqa | 0,1960 | 0,1920 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,5485 |
| Promedio | 0,4390 | 0,4329 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,85 GB solo para pesos (423M parametros x 2 bytes), mas memoria para activaciones y cache de estado.
- El autor ejecuto el entrenamiento completo (poda y evaluacion) en una unica A100 de 40 GB; la inferencia requiere mucha menos memoria.
- Cabe en GPUs consumer: una RTX 3060 de 12 GB, RTX 4070 o RTX 4090 son suficientes para cargar el modelo en bf16.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(...)`, tal como indica el autor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo base Mamba tiene coste lineal en secuencia, pero no se aportan mediciones para esta variante podada.
- Nota: Mamba desborda en fp16, por lo que se recomienda bf16 para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M podado 30 %) | 423M | no disponible | 16,13 | no disponible | Hugging Face |
| state-spaces/mamba-370m-hf (denso) | ~370M | no disponible | 14,33 | no disponible | Hugging Face |
| Modelos transformer de ~400M (p. ej. GPT-2 medium) | ~355M | 1.024 | no comparable directamente | variable | Hugging Face |

La comparacion con transformers de tamano similar no es directa porque la perplejidad depende del tokenizer y del protocolo de evaluacion. No se dispone de datos de otras variantes podadas de Mamba para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta especificada en la model card, lo que impide confirmar si el uso comercial esta permitido. Conviene consultar la licencia del modelo base state-spaces/mamba-370m-hf antes de usarlo en produccion.
- Los resultados provienen de una unica ejecucion (semilla 0), sin intervalos de confianza ni repeticiones, por lo que la robustez estadistica de las cifras no esta garantizada.
- La poda degrada la perplejidad de forma apreciable: +1,80 en WikiText-2 y +1,30 en C4 respecto al denso.
- La esparsidad semi-estructurada no garantiza aceleracion real en hardware convencional salvo que se usen kernels especificos para esparsidad; el ahorro de memoria es cierto, el de computo depende del backend.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 370M parametros, agravado por la poda.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- El modelo no declara pipeline ni tareas soportadas oficialmente; su uso previsto parece ser la investigacion en compresion de modelos.
- El repositorio no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-semi-structured-EHWS-30pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Repositorio de Mamba (state-spaces): https://github.com/state-spaces/mamba
- Paper de Mamba: https://arxiv.org/abs/2312.00752
- Codigo oficial de ELSA (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
