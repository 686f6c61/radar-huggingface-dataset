# kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF es una cuantizacion GGUF derivada de Qwen/Qwen3.8-27B, publicada por el usuario kingjones777. El modelo base lo desarrolla el equipo Qwen (Alibaba), tiene 26.895.998.464 parametros en los pesos y una ventana de contexto de 131.072 tokens, segun la configuracion usada en las pruebas del autor. Esta version aplica "abliteration" (eliminacion de mecanismos de rechazo de contenido) sobre el modelo alineado y lo empaqueta en formatos ROCmFP4 (ftypes 103/106/114/116) optimizados para AMD Strix Halo (gfx1151), junto con un cabezal MTP para decodificacion especulativa.

El interes practico reside en que es uno de los pocos artefactos publicados que combina cuantizacion FP4 especifica para ROCm, decodificacion especulativa con MTP y un modelo de ~27B en un formato que cabe en una iGPU con memoria unificada (13,33-23,15 GiB segun variante). El autor reporta 610,8 tok/s de procesamiento de prompt y 14,73 tok/s de generacion en un Ryzen AI Max+ 395 con 128 GB, y hasta 42,80 tok/s en generacion de codigo con MTP activo a profundidad 4.

Es un artefacto de investigacion, no un modelo listo para produccion: el propio autor advierte de que la abliteracion elimina rechazos pero no anade capacidad, y recomienda mantener el repositorio alineado como opcion por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); inferencia con llama.cpp/ggml y cabezal MTP para decodificacion especulativa |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 131.072 tokens (cargados en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4 ftype 103 (FAST), 106 (STRIX_LEAN), 114 (Q6 AGENT), 116 (Q6 LEAN); cabezal MTP en Q4_0 |
| Idiomas soportados | no disponible (la model card no los lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj Q8_0 y drafter MTP Q4_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B parametros de la familia Qwen3.8, del que no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Sobre ese base, el autor aplica abliteration sobre el BF16 y genera cuantizaciones con la pipeline ROCmFPX, que produce formatos FP4 especificos para ROCm (denominados ROCm-FP4) compatibles con llama.cpp y ggml.

La innovacion tecnica principal es el uso de decodificacion especulativa mediante un cabezal MTP (multi-token prediction) separado, `mtp-Qwen3.8-27B-Q4_0.gguf`, con vocabulario de 248k. El autor documenta que la profundidad de borrador (`--spec-draft-n-max`) es el parametro critico: el valor por defecto de 16 en llama.cpp queda al otro lado de la curva de rendimiento y el punto optimo esta en n=4. Tambien advierte de que el cabezal debe residir en GPU (`--spec-draft-ngl 99`), porque si cae en CPU la ganancia desaparece. Las variantes se diferencian por ftype: FAST (103) es la mas pequena pero queda dominada en calidad-perdida frente a 106; STRIX_LEAN (106) es la recomendada; Q6 AGENT (114) incorpora "protected heads"; Q6 LEAN (116) no equivale al LEAN de la model card alineada.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento con modo "thinking" configurable: activado por defecto en nivel `xhigh` y desactivable por peticion mediante `chat_template_kwargs.enable_thinking`; tambien admite `reasoning_effort` con valores como `low`.
- Generacion de codigo, con rendimiento medido de 42,80 tok/s en prompts de codigo con MTP a profundidad 4.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en automaticas.
- Cache de prompt entre turnos: 6.962 de 6.986 tokens reutilizados en el segundo turno.
- Decodificacion especulativa con cabezal MTP integrado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada por esta build, pese a incluir un archivo mmproj en el repositorio.
- Sin mecanismos de rechazo de contenido (abliterated): el modelo no declina peticiones por politica de contenido.

## Casos de uso

- Asistente de codigo local en estacion de trabajo AMD: el modelo rinde 42,80 tok/s en generacion de codigo con MTP n=4 sobre un Ryzen AI Max+ 395, lo que permite integrarlo en un flujo de autocompletado o chat de codigo sin depender de la nube y sin GPU dedicada.
- Servidor de inferencia personal con contexto largo: con 131.072 tokens cargados y cache de prompt de 6.962/6.986 tokens entre turnos, es adecuado para analizar repositorios completos o documentos extensos en una sola sesion conversacional.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated del mismo base que el repositorio alineado, sirve como control experimental para medir cuanto de la capacidad del modelo depende de los mecanismos de rechazo, comparando directamente contra la variante alineada con los mismos ftypes.
- Evaluacion de cuantizacion FP4 en ROCm: las cuatro variantes (103, 106, 114, 116) permiten comparar perplejidad y velocidad en el mismo hardware; el autor publica PPL 5,8871 para la variante alineada STRIX_LEAN 106 como referencia.
- Agentes con tool calling en local: con 7/8 llamadas correctas en modo requerido y automatico, puede orquestar herramientas en pipelines de automatizacion domestica o de desarrollo, siempre que se acepte la ausencia de filtros de contenido.
- Prototipado de decodificacion especulativa: el repositorio documenta configuracion completa de llama-server con `--spec-type draft-mtp`, lo que lo convierte en una referencia practica para reproducir y ajustar la profundidad de borrador en otros modelos.
- Generacion de texto creativo sin restricciones editoriales: para casos donde el filtrado de contenido del modelo alineado resulta un obstaculo, con la advertencia de que el autor no lo recomienda como opcion por defecto en producto.

## Benchmarks y rendimiento

Datos medidos por el autor en Ryzen AI Max+ 395 / Radeon 8060S / gfx1151 / 128 GB / ROCm 7.2.4, MTP `--spec-draft-n-max 4`, `-fa on`, contexto 8192, batch 1, temperatura 0, thinking desactivado, medianas en caliente de 3 ejecuciones:

| Build | ftype | Tamano | prose tok/s | code tok/s |
|---|---|---|---|---|
| Unc FAST | 103 | 13,33 GiB | 23,08 | 42,80 |
| Unc STRIX_LEAN | 106 | 13,59 GiB | 24,73 | 42,70 |
| Unc Q6 AGENT | 114 | 23,15 GiB | no disponible | ~23 (smoke sin especulacion) |
| Unc Q6 LEAN | 116 | 20,37 GiB | no disponible | ~10 sin espec. / ~28 con MTP n=4 |
| Aligned STRIX (publicado) | 105 | 13,75 GiB | no disponible | 30,30 con MTP n=4 |
| Aligned STRIX_LEAN (publicado) | 106 | 13,59 GiB | no disponible | 13,46 sin especulacion |

Metricas de despliegue con Super Roc 0.20.0 (Ryzen AI Max+ 395, 128 GB, una peticion a la vez, medido el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 610,8 |
| Prompt tok/s (p8k) | 626,0 |
| Generacion tok/s (p1k) | 14,73 |
| Generacion tok/s (p8k) | 14,06 |
| Generacion de codigo tok/s | 14,8 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por esta build |
| Drafter | desactivado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: las variantes FP4 ocupan entre 13,33 GiB (FAST 103) y 13,59 GiB (STRIX_LEAN 106); las Q6, entre 20,37 GiB (LEAN 116) y 23,15 GiB (AGENT 114). El repositorio completo ocupa 77,9 GB.
- Hardware objetivo: AMD Strix Halo, concretamente Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, con ROCm 7.2.4. No hay datos de rendimiento para GPU NVIDIA o Apple Silicon.
- Cabe en consumer GPU: no hay datos publicados para GPU de consumo discretas; el diseno apunta a iGPU con memoria unificada, donde la memoria no se reparte entre VRAM y RAM del sistema.
- Opciones de despliegue: llama-server de llama.cpp (comando completo en la model card), Super Roc (motor del autor para Strix Halo) y Lemonade mediante `lemonade pull Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP`. Requiere `--jinja` para que `chat_template_kwargs` no se ignore, `-fit off` para evitar que el autofit reduzca el contexto tras una descarga, y `--spec-draft-ngl 99` si se usa MTP.
- Latencia y throughput: 610,8-626,0 tok/s de procesamiento de prompt y 14,06-14,73 tok/s de generacion en Super Roc; 23,08-24,73 tok/s en prosa y 42,70-42,80 tok/s en codigo con MTP n=4 en llama.cpp. El autor advierte de que el camino `draft-mtp` con modelo separado tiene bugs conocidos en algunas builds.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFP4-STRIX (este) | 26,9B | 131.072 | 23,08-24,73 tok/s prosa, 42,70-42,80 tok/s codigo (MTP n=4) | Apache 2.0 | GGUF ROCmFP4, Strix Halo |
| Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF (alineado, mismo autor) | 26,9B | 131.072 | 30,30 tok/s codigo (MTP n=4, ftype 105); 13,46 tok/s STRIX_LEAN sin especulacion | Apache 2.0 | GGUF ROCmFP4, Strix Halo |
| Qwen/Qwen3.8-27B (base BF16) | 26,9B | no disponible | no disponible | Apache 2.0 | Pesos BF16 |

La diferencia clave entre las dos primeras es la abliteration: el alineado publica 30,30 tok/s en codigo con ftype 105 frente a los 42,80 tok/s del no censurado con ftype 103, aunque las condiciones de medida no son identicas (el alineado no reporta prosa ni el mismo conjunto de prompts). No se dispone de datos de perplejidad para las variantes no censuradas; solo para la alineada STRIX_LEAN 106 (PPL 5,8871).

## Limitaciones y advertencias

- El autor califica explicitamente el modelo como artefacto de investigacion: la abliteration elimina el rechazo de contenido pero no anade capacidad, y recomienda no usarlo como opcion por defecto en producto.
- Sin filtros de contenido: el modelo puede generar material que el base alineado rechazaria. La responsabilidad de moderacion recae integramente en quien lo despliega.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual en la informacion disponible.
- Idiomas soportados no documentados: la model card no lista idiomas, por lo que el comportamiento multilingue no esta verificado.
- Vision no funcional en esta build, pese a la presencia de un archivo mmproj en el repositorio.
- Modo thinking activado por defecto en nivel `xhigh`: con `max_tokens` pequenos el campo `content` puede volver vacio; el valor `none` lanza una excepcion. Hay que usar `enable_thinking: false` o `reasoning_effort: low`.
- El camino de decodificacion especulativa `draft-mtp` con modelo separado tiene bugs conocidos en algunas builds de llama.cpp; la model card se trunca en ese aviso.
- Dependencia fuerte de hardware concreto: los rendimientos publicados corresponden exclusivamente a gfx1151 con ROCm 7.2.4; no hay datos para otras GPU.
- La variante FAST (103) esta dominada por la 106 en el modelo alineado (misma velocidad, peor perplejidad); el autor desaconseja usarla como opcion por defecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de contenido puede incumplir politicas de plataforma o requisitos regulatorios en despliegues publicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio alineado del mismo autor: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
