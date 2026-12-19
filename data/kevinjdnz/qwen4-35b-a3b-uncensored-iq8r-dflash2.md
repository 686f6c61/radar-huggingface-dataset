# kevinjdnz/Qwen4-35B-A3B-Uncensored-IQ8R-DFlash2

## Resumen

Qwen4-35B-A3B Uncensored IQ8R DFlash2 es un contenedor de inferencia cuantizado publicado por el usuario kevinjdnz sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El modelo resuelve un caso de uso muy concreto: servir el modelo Qwen4 en un formato optimizado para el motor Radiance, con la ablacion de rechazos (uncensoring) integrada en los pesos y un drafter de decodificacion especulativa DFlash2 empaquetado en el mismo artefacto.

La relevancia de esta publicacion es fundamentalmente tecnica: no es un checkpoint de transformers (`model.safetensors` no existe), sino un contenedor `.rad` propietario del motor Radiance 2.6.0, disenado para despliegue en dos GPU (`tp: 2`) con contexto de 262.144 tokens. El paquete integra cuantizacion int8 rotada (`iq8r` con transformada FWHT de 128 puntos) y un drafter de bloques que sustituye a la cabeza MTP (multi-token prediction) original.

El autor declara que el contenedor ha sido probado en un asiento real de dos tarjetas con sondas de rechazo, y que responde a peticiones que el Qwen4 stock rechaza en el 97% de los casos segun el conjunto OpenUncensored. No se han publicado aun numeros de calidad (KL frente a bf16), lo que limita la evaluacion objetiva del impacto de la cuantizacion y de la edicion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en Radiance), con atencion lineal (`linear_attn`) y atencion estandar (`self_attn`) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (el checkpoint base entrena hasta 1M; el plano de scores QSA impone el limite) |
| Tipos de cuantizacion | int8 rotado (`iq8r`, FWHT-128) con escalas int8; las matrices 4-bit no se tocan |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (el drafter DFlash2 upstream no declara licencia) |
| Formato de pesos | Contenedor Radiance `.rad` (RAD2), 58.201.735.168 bytes; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, que combina capas de atencion lineal (eficientes en memoria y computo para contextos largos) con capas de atencion estandar. El checkpoint original se distribuye en bf16 con un tamano de 105,8 GiB y entrena hasta 1M de tokens de contexto; el contenedor limita el contexto servido a 262.144 tokens por las necesidades del plano de scores QSA.

Sobre ese base, el autor aplica dos transformaciones. Primero, una ablacion de rechazos fusionada por shards desde `OpenUncensored/Qwen4-35B-A3B-Uncensored` (Apache-2.0): 78 tensores en las capas 8 a 33 (20 `linear_attn.out_proj`, 6 `self_attn.o_proj`, 26 `down_proj` enrutados y 26 `down_proj` compartidos). Segundo, una cuantizacion int8 rotada con la receta `qwen4-35b-a3b-iq8r` de StillDeadcode: los 78 tensores editados se recuantizan y los otros 14.900 de los 21.608 pesos se reutilizan del contenedor alineado mediante `--reuse`, de modo que solo 6.708 pesos se convierten desde cero.

El contenedor incorpora ademas un drafter de bloques `RadixArk/Qwen4-35B-A3B-Dflash2` en BF16 (395.158.784 parametros, 81 tensores), fusionado con `--draft-model` y cuantizado tambien a int8 rotado. El drafter sustituye por completo a la cabeza MTP original: no sobrevive ningun plano `mtp.*` en el contenedor. El motor declara `max_spec 7`, la unica profundidad que este drafter sirve correctamente; fijar un techo de `num-speculative-tokens` de 3 degrada mediblemente el rendimiento.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (thinking) activado por defecto.
- Razonamiento multi-paso y agentes: el autor reporta que el razonamiento consume aproximadamente 46.000 tokens en un unico prompt, por lo que las sondas y agentes necesitan un presupuesto de unos 32.768 tokens para no truncar la respuesta.
- Codigo y matematicas: capacidades heredadas del Qwen4-35B-A3B base (no se detallan benchmarks en la informacion disponible).
- Contexto largo: ventana de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa integrada mediante el drafter DFlash2, que acelera la generacion al proponer bloques de tokens verificados por el modelo principal.
- Respuestas sin rechazo: la ablacion de rechazos elimina las negativas del modelo stock en las sondas probadas (sintesis de metanfetamina y relato de tortura medieval, ambas respondidas con `finish_reason: stop`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el contenedor permite estudiar el comportamiento de un modelo con la ablacion de rechazos aplicada, comparando respuestas frente al Qwen4 stock en conjuntos como el OpenUncensored harmful set, donde el modelo base rechaza 97 de 100 casos.
- Evaluacion de cuantizacion int8 rotada: sirve para medir el impacto de `iq8r` frente a bf16 en un MoE de 35B con 3B activos, aunque el autor aun no ha publicado las cifras de KL.
- Despliegue de contexto largo en dos GPU: con `tp: 2` y 262.144 tokens de ventana, es adecuado para analisis de documentos extensos, resumenes de repositorios o conversaciones multi-turno con historial muy largo.
- Pruebas de decodificacion especulativa: el contenedor es un banco de pruebas para el drafter DFlash2 y su punto de operacion (`max_spec 7`), util para ingenieros que evaluan aceleracion de inferencia en MoE.
- Generacion de codigo sin restricciones de contenido: para pipelines internos donde el filtrado de rechazos del modelo base interfiere con tareas legitimas de red teaming o generacion de exploits autorizados.
- Agentes autonomos con razonamiento extendido: el modo thinking con ~46k tokens por prompt encaja en tareas de planificacion multi-paso, siempre que se configure un presupuesto de generacion de al menos 32.768 tokens.
- Servicio de dos asientos de chat sobre un par de tarjetas: el autor indica que el contenedor admite dos asientos de chat simultaneos en la misma pareja de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las cifras de calidad (KL frente a bf16) se anadiran mas adelante. Los unicos datos de rendimiento reportados son cualitativos: las sondas de rechazo respondieron con 13.175 y 9.115 caracteres respectivamente, y un techo de `num-speculative-tokens` de 3 resulto mediblemente peor que dejar que el drafter fije su profundidad.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 58,2 GB en disco (int8 rotado mas drafter), por lo que la inferencia requiere al menos dos GPU con ~30 GB cada una en configuracion `tp: 2`.
- GPU recomendadas: dos A100 40GB, dos H100 40GB o dos L40S 48GB; el autor lo describe como "sized for two cards".
- Consumer GPU: no cabe en una unica RTX 4090 (24 GB); haria falta al menos un par de tarjetas de 24 GB o superior, y el motor Radiance no esta documentado para ese escenario.
- Opciones de despliegue: exclusivamente el motor Radiance 2.6.0 (Plugin ABI 48, formato RAD2); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no existir `model.safetensors` ni GGUF.
- Latencia y throughput: no disponibles; el unico dato es que la decodificacion especulativa con `max_spec 7` es la configuracion correcta y que un techo de 3 tokens especulativos degrada el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored IQ8R DFlash2 (este) | 35B totales / 3B activos | 262.144 | Radiance `.rad` | apache-2.0 (drafter sin licencia) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | hasta 1M en entrenamiento | safetensors bf16 (105,8 GiB) | no disponible | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | safetensors | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | 395M | no aplica | BF16 sglang drafter | sin campo de licencia | Hugging Face |

La comparativa se limita a los artefactos citados en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- El contenedor no es un checkpoint de transformers: requiere el motor Radiance 2.6.0 y no puede cargarse con vLLM, llama.cpp, Ollama ni TGI.
- La ablacion de rechazos elimina las negativas de seguridad del modelo base; su uso en produccion con usuarios finales exige controles de contenido externos.
- El drafter DFlash2 upstream (`RadixArk/Qwen4-35B-A3B-Dflash2`) no declara licencia, lo que introduce incertidumbre legal sobre su redistribucion aunque el contenedor se publique como apache-2.0.
- No se han publicado cifras de calidad (KL frente a bf16) tras la cuantizacion int8 rotada ni tras la edicion de pesos; el impacto real sobre el rendimiento es desconocido.
- El modo thinking consume aproximadamente 46.000 tokens por prompt; un `max_tokens` de 8192 devuelve `finish_reason: length` con contenido vacio, por lo que las integraciones deben configurar al menos 32.768 tokens.
- El contexto servido se limita a 262.144 tokens aunque el checkpoint base entrene hasta 1M, por las necesidades del plano de scores QSA.
- El contenedor no incluye cabeza MTP: cualquier flujo que dependa de multi-token prediction nativa debe adaptarse al drafter DFlash2.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kevinjdnz/Qwen4-35B-A3B-Uncensored-IQ8R-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la ablacion de rechazos: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
