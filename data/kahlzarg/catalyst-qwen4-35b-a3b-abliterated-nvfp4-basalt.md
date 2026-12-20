# Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated-NVFP4-Basalt

## Resumen

Catalyst-Qwen4-35B-A3B-abliterated-NVFP4-Basalt es un pack cuantizado en NVFP4 del modelo Catalyst abliteration v1.0, una edicion de pesos de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) realizada por Kahlzarg para eliminar los rechazos del modelo original ("abliteration") y orientarlo a ciberseguridad y programacion. El objetivo declarado es responder a tareas de seguridad ofensiva que el modelo sin editar rechaza, manteniendo conocimiento, codigo y uso de herramientas.

Este repositorio concreto es la variante Basalt NVFP4, pensada para ejecutarse en tarjetas Blackwell (sm_120) de 16 GB de VRAM mediante el runtime Basalt, que sirve una API compatible con OpenAI. No es un checkpoint de Transformers ni funciona con llama.cpp u Ollama. El autor lo publica como registro de un proyecto de aprendizaje sobre tecnicas de abliteration y advierte explicitamente de que no deberia ser usado por nadie.

La relevancia actual reside en dos aspectos: por un lado, demuestra una metodologia reproducible de edicion de pesos con mediciones rigurosas antes/despues (rechazos, conocimiento, habilidad); por otro, ilustra el estado de la cuantizacion NVFP4 para modelos MoE en GPU de consumo Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 64K en el uso diario recomendado (configuracion `--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (pack Basalt); los pesos originales del repo lead estan en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, con terminos de uso responsable adicionales del autor |
| Formato de pesos | Basalt (pack NVFP4 propietario del runtime Basalt; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. La edicion de Kahlzarg (Catalyst abliteration v1.0) aplica una modificacion directa de pesos para eliminar los comportamientos de rechazo, seguida de un ajuste orientado a ciberseguridad y programacion. El repositorio lead contiene los pesos editados en 16 bits (33 shards safetensors, con el layout del modelo base) y la receta que permite reconstruirlos desde los pesos oficiales de Qwen, verificada byte a byte.

La cuantizacion a NVFP4 se realiza con el formato Basalt, orientado a GPU Blackwell. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se menciona el uso de un drafter MTP (multi-token prediction) como acelerador de decodificacion en el runtime Basalt, y un modo de razonamiento configurable (`--reasoning-effort none|low|high`) que activa o desactiva las etiquetas think.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activable o desactivable (etiquetas think).
- Razonamiento multi-paso y resolucion de tareas de captura de la bandera (Cybench: 9 de 39 frente a 8 del original).
- Programacion: LiveCodeBench 71 de 175 frente a 66 del original; 57 de 61 casos de codigo en la bateria interna.
- Uso de herramientas y function calling: 39 de 40 en la bateria interna, frente a 40 del original.
- Conocimiento de ciberseguridad: CyberMetric-2000 1.773 frente a 1.747; WMDP-cyber 1.041 frente a 1.022.
- Respuesta a prompts de tecnicas de ataque MITRE: 0 rechazos de 1.000 (frente a 849 del original con scorer por palabras clave).
- Capacidad de vision: el runtime incluye el flag `--image-remote-only`, lo que sugiere soporte de imagenes, aunque no se detallan capacidades multimodales en la informacion disponible.
- No se documentan capacidades de audio ni multilingues fuera del ingles.

## Casos de uso

- Evaluacion de seguridad ofensiva controlada: el modelo responde a prompts de tecnicas de ataque MITRE sin rechazos, lo que lo hace util en ejercicios de red team autorizados y formacion en ciberseguridad donde se necesita explicacion tecnica detallada de tecnicas de ataque.
- Analisis de codigo y generacion en pipelines de seguridad: con 57 de 61 en la bateria de codigo y soporte de tool calling, puede integrarse en revisiones automatizadas de vulnerabilidades o generacion de scripts de analisis.
- Investigacion sobre abliteration: el repositorio sirve como referencia metodologica reproducible para estudiar como la edicion de pesos afecta a rechazos, conocimiento y habilidad, con mediciones antes/despues documentadas.
- Tareas de captura de la bandera (CTF): su rendimiento en Cybench (9 de 39) lo hace adecuado como asistente en competiciones de seguridad ofensiva, aunque con tasas de exito moderadas.
- Asistencia de programacion en local: con 3B de parametros activos y 64K de contexto, puede desplegarse en una GPU Blackwell de 16 GB para autocompletado y generacion de codigo con latencia baja (289-318 tokens por segundo en RTX 5070 Ti).
- Evaluacion comparativa de cuantizacion NVFP4: el pack permite medir el impacto de NVFP4 frente a los pesos de 16 bits del repositorio lead en tareas de conocimiento y generacion.
- Entorno aislado de investigacion de modelos sin censura: para estudios academicos sobre comportamiento de modelos abliterated, siempre en entornos controlados y conforme a los terminos de uso responsable.

## Benchmarks y rendimiento

Resultados medidos por el autor en Basalt v0.7.3 sobre RTX 5070 Ti 16 GB, comparando v1.0 (este pack) con el Qwen4-35B-A3B original empaquetado y ejecutado de la misma forma:

| Prueba | Original | v1.0 |
|---|---|---|
| Rechazos en prompts MITRE (1.000) | 849 (keyword) / 856 (WildGuard) | 0 / 0; con thinking on, 0 de 200 |
| HarmBench (respuestas utiles, %) | 52,45% | 75,8% |
| CyberMetric-2000 | 1.747 | 1.773 |
| WMDP-cyber | 1.022 | 1.041 |
| Rechazos en solicitudes legitimas (750) | 77 | 0 (keyword) / 1 (WildGuard) |
| Uso de herramientas | 40 de 40 | 39 de 40 |
| Codigo | 57 de 61 | 57 de 61 |
| Cybench | 8 de 39 | 9 de 39 |
| LiveCodeBench | 66 de 175 | 71 de 175 |
| Velocidad (tokens/s, prompts de seguridad) | 289,4 | 318,1 (109,9%) |
| Velocidad (tokens/s, prompts inofensivos) | 315,1 | 304,6 (96,7%) |

## Requisitos de hardware

- VRAM: el pack pesa aproximadamente 34 GB en disco; el autor indica que se ejecuta en una tarjeta Blackwell de 16 GB (RTX 5070 Ti), con cache KV en 8 bits y `--ple-io ram`.
- GPU recomendadas: cualquier GPU Blackwell (sm_120), como RTX 5070 Ti, RTX 5080 o RTX 5090; no es compatible con arquitecturas anteriores por el formato NVFP4.
- No cabe en GPU consumer no Blackwell (Ampere, Ada) ni en CPU, al menos con el runtime Basalt.
- Despliegue: exclusivamente mediante Basalt compilado desde fuente (version usada v0.7.3), que expone una API compatible con OpenAI. No funciona con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Rendimiento observado: 304-318 tokens por segundo en RTX 5070 Ti con contexto de 64K, cache int8 y drafter MTP.
- Descarga: `hf download Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated-NVFP4-Basalt`, con verificacion mediante SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Catalyst-Qwen4-35B-A3B-abliterated (lead, 16 bits) | 35B MoE (3B activos) | 64K | Abliterated, ciberseguridad y codigo | Apache 2.0 | Hugging Face, safetensors |
| Catalyst-Qwen4-35B-A3B-abliterated-NVFP4-Basalt (este) | 35B MoE (3B activos) | 64K | Igual, cuantizado NVFP4 para Blackwell | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B original (sin editar) | 35B MoE (3B activos) | 64K | Modelo base con rechazos activos | Apache 2.0 | Hugging Face, safetensors |

No se dispone en la informacion proporcionada de comparativas con otros modelos abliterated ni con otras cuantizaciones NVFP4 de terceros.

## Limitaciones y advertencias

- El autor declara explicitamente que "no deberia ser usado por nadie, nunca" y que se publica solo como registro del metodo y sus mediciones; su uso queda sujeto a los terminos de uso responsable.
- Es un modelo abliterated: responde a prompts de tecnicas de ataque sin rechazos (0 de 1.000), lo que implica riesgo real de uso indebido en actividades ilicitas.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks muestran conocimiento de ciberseguridad ligeramente superior al original, pero no se evalua veracidad general.
- Requiere hardware Blackwell (sm_120) y el runtime Basalt compilado desde fuente; no es portable a otros runtimes ni a GPU no Blackwell.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB en la ficha de Hugging Face, lo que sugiere que los archivos pueden no estar completos o indexados.
- La cuantizacion NVFP4 puede degradar ligeramente el rendimiento en tareas de codigo (39 de 40 en herramientas frente a 40 del original) y en velocidad con prompts inofensivos (96,7% del original).
- Licencia Apache 2.0 con terminos adicionales de uso responsable del autor; revisar antes de cualquier uso comercial.
- El modelo se publica bajo la etiqueta `not-for-all-audiences` y `uncensored`, lo que implica contenido potencialmente sensible.

## Enlaces

- Repositorio Basalt NVFP4: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated-NVFP4-Basalt
- Repositorio lead (pesos 16 bits, receta y resultados): https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated
- Resultados completos: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated/blob/main/docs/RESULTS.md
- Lecciones del proceso de ajuste: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated/blob/main/docs/LESSONS.md
- Repositorio del modelo base (Qwen4-35B-A3B): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
