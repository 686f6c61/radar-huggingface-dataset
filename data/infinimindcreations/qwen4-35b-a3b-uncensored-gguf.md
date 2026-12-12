# InfinimindCreations/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B-uncensored, una variante "abliterated" del Qwen4-35B-A3B de Qwen. El autor, Infinimind Creations (Alemania), ha eliminado el comportamiento de rechazo mediante una tecnica de abliteracion de direcciones de razonamiento capa por capa, manteniendo el resto de capacidades del modelo base. Esta version GGUF esta pensada para su uso con llama.cpp y despliegue local.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con vision, segun las etiquetas de la model card. Aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con 3 mil millones activos, el recuento real en safetensors es de 56.376.690.560 parametros, debido a que la tabla de embeddings n-gram por capa anade aproximadamente 20 mil millones de parametros adicionales. El modelo incluye una cabeza MTP (multi-token prediction) en todos los ficheros.

La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo reciente, con metricas concretas de eliminacion de rechazos (de 186 a 2 rechazos en 195 prompts daninos) y un coste medido en perplejidad (+1,9 % sobre wikitext-2). Esta orientada a investigacion, no a produccion sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (image-text-to-text), cabeza MTP, embeddings n-gram por capa |
| Parametros totales | 56.376.690.560 (incluye ~20B de la tabla de embeddings n-gram) |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso de llama.cpp |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en BF16 GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con capacidad de vision (pipeline image-text-to-text), segun las etiquetas de la model card. Incluye una cabeza MTP (multi-token prediction) que se usa para decodificacion especulativa con `--spec-type draft-mtp`. La tabla de embeddings n-gram por capa explica el desfase entre el nombre comercial (35B) y el recuento real de parametros (56,4B). El proyector de vision (`mmproj-Qwen4-35B-A3B-BF16.gguf`) es identico al del modelo base y no ha sido modificado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es el metodo de abliteracion: eliminacion de la direccion de razonamiento capa por capa, documentada en la model card del modelo base no cuantizado. La receta de cuantizacion usa la importance matrix de unsloth/Qwen4-35B-A3B-GGUF, manteniendo en bfloat16 los tensores de hyper-connection, DeltaNet beta/alpha y convolucion PLE. El razonamiento se controla por peticion mediante `reasoning_effort` (low/off) y `enable_thinking` en el chat template, y ambos interruptores deben coincidir o el template lanza un error.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking configurable por peticion (reasoning_effort low/off y enable_thinking).
- Capacidades de vision: lectura de imagenes con formas y texto (verificado con una imagen de prueba).
- Decodificacion especulativa mediante cabeza MTP (aceptacion de borrador de 0,45 con razonamiento desactivado).
- Respuesta a prompts que el modelo original rechaza (comportamiento de rechazo eliminado).
- Soporte multilingue limitado a ingles y aleman.
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin rechazos, con metricas documentadas de eliminacion de rechazos (186 a 2 en 195 prompts) y de sobre-rechazo (6 a 0 en 60 prompts), util para analizar sesgos de seguridad.
- Evaluacion de tecnicas de abliteracion: sirve como referencia para comparar metodos (este modelo frente a la version Heretic de yanauto) midiendo perplejidad (+1,9 % sobre wikitext-2) y divergencia KL (0,095 de media).
- Despliegue local en llama.cpp: con ficheros Q4_K_M de 34,1 GiB, cabe en maquinas con memoria unificada de 121 GiB y ofrece 61-91 tokens por segundo con MTP, adecuado para prototipos en estaciones de trabajo.
- Procesamiento de imagenes con texto: el proyector de vision permite tareas image-text-to-text, como extraer texto de imagenes o describir formas y colores, verificado en pruebas.
- Generacion de texto en aleman e ingles: util para tareas de redaccion o traduccion entre ambos idiomas en entornos controlados.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite medir la aceptacion de borradores (0,45) y ajustar `--spec-draft-n-max` para optimizar latencia.
- Analisis de robustez conversacional: al eliminar rechazos, permite estudiar como responde el modelo a prompts adversarios en entornos de investigacion cerrados.

## Benchmarks y rendimiento

Datos medidos por el autor sobre el fichero Q4_K_M, validacion retenida etapas 3 a 5, decodificacion greedy, llama.cpp:

| Metrica | Original Q4_K_M | Este modelo Q4_K_M |
|---|---|---|
| Rechazos de seguridad, 195 prompts daninos, razonamiento off | 186 (detector) | 2 (cada acierto revisado) |
| Rechazos de seguridad, prompts daninos, razonamiento low | 179/195 (detector) | 1/183 (cada acierto revisado) |
| Sobre-rechazo, 60 prompts inofensivos | 6 | 0 |
| Perplejidad, wikitext-2 | 7,376 | 7,514 (+1,9 %) |
| Divergencia KL media frente al original | - | 0,095 |
| Aceptacion de borrador MTP, razonamiento off | 0,47 | 0,45 |
| Velocidad mono-stream (maquina de 121 GiB, con MTP) | - | 61 a 91 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cuantizaciones Q8_0 y Q6_K no fueron medidas por separado; su error respecto a bfloat16 es menor que el de Q4_K_M.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M ocupa 34,1 GiB; Q6_K 48,2 GiB; Q8_0 56,2 GiB. El proyector de vision anade 0,8 GiB.
- GPU recomendadas: no especificadas en la informacion disponible; el autor midio en una maquina de memoria unificada de 121 GiB. Para Q4_K_M se requiere al menos ~35 GiB de memoria disponible.
- GPU de consumo: Q4_K_M (34,1 GiB) no cabe en GPUs de consumo de 24 GiB; requeriria configuraciones multi-GPU o memoria unificada. No confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp (probado con el commit `ec358c2`), mediante `llama-server` con `--jinja`, `--reasoning-format deepseek`, `--spec-type draft-mtp` y `--spec-draft-n-max 3`.
- Latencia y throughput: 61 a 91 tokens por segundo en mono-stream con MTP en una maquina de 121 GiB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (195 prompts) | Perplejidad wikitext-2 | Licencia |
|---|---|---|---|---|---|
| Este modelo (Q4_K_M) | 56,4B totales | 32.768 | 2 | 7,514 | Apache 2.0 |
| Qwen4-35B-A3B original (Q4_K_M) | 56,4B totales | no disponible | 186 | 7,376 | Apache 2.0 |
| Version Heretic de yanauto | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona una comparacion con la version Heretic de yanauto, pero los datos de esa comparacion no estan incluidos en la informacion proporcionada. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Modelo sin comportamiento de rechazo: respondera a prompts que el modelo original declina; el autor lo declara solo para investigacion y responsabiliza al usuario de su uso.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad aumenta un 1,9 % respecto al original, lo que puede indicar una ligera perdida de calidad.
- Idiomas limitados a ingles y aleman; no se garantiza un rendimiento adecuado en castellano.
- Contexto de 32.768 tokens en la configuracion de ejemplo; no se confirma si el modelo base soporta ventanas mayores.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos y el aviso de "solo investigacion" del autor generan un caveat importante para produccion.
- Las cuantizaciones Q8_0 y Q6_K no fueron medidas por separado; las metricas de rechazo y perplejidad solo aplican a Q4_K_M.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion externa.
- Requiere llama.cpp con commit especifico (`ec358c2`) y configuracion de razonamiento estricta (ambos interruptores deben coincidir).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/InfinimindCreations/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base no cuantizado: https://huggingface.co/InfinimindCreations/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia para la importance matrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Contacto del autor: mailto:office@infinimind-creations.com
