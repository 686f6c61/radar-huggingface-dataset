# CADBOT/Qwen4-35B-A3B-uncensored-spellbreak-NInfer

## Resumen

Qwen4-35B-A3B-uncensored-spellbreak-NInfer es un artefacto de inferencia en formato NInfer v3 publicado por CADBOT, que empaqueta en un unico fichero las versiones sin censura (uncensored/abliterated) del modelo Qwen4-35B-A3B de spellbreak, junto con la cabeza MTP nativa, la cabeza de propuesta Q4 de vocabulario completo y el modelo borrador DFlash2 de RadixArk. El modelo base es un transformer multimodal (image-text-to-text) con arquitectura Mixture-of-Experts: 35B parametros totales y 3B activos por token, mas un componente GDN en las proyecciones.

El problema que resuelve es el despliegue eficiente de este MoE multimodal con decodificacion especulativa en una unica GPU Blackwell de consumo (RTX 5090, 32 GiB): los pesos de los expertos enrutados van en NVFP4, las proyecciones y el embedding/output head en FP8 con escalado por fila, y una tabla n-gram NF4 paginada de 10,7 GiB que se mantiene en RAM del host. Se ofrecen dos builds de los mismos pesos: A16 (activaciones de 16 bits en expertos, referencia) y W4A4 (activaciones de 4 bits con la calibracion del artefacto oficial, un 35% mas rapida en prefill).

Es relevante ahora porque demuestra que un MoE de 35B con vision y contexto de hasta 196.608 tokens puede servirse en una GPU de consumo con throughput de 525-655 tok/s en decodificacion y 26-37k tok/s en prefill, algo impensable con pesos BF16. Se trata exclusivamente de una conversion de formato: el trabajo de eliminacion de censura es de spellbreak y no se han reevaluado rechazos ni calidad de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con componentes GDN; multimodal image-text-to-text |
| Parametros totales | 35B (35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 196.608 tokens (configurado con `--max-context 196608`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 con escalado por fila (proyecciones, embedding y output head), NF4 paginada (tabla n-gram, 10,7 GiB), Q8 (DFlash2); activaciones A16 o W4A4 segun build |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`, fichero unico de ~31,86 GiB cada build) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un Mixture-of-Experts con 35B parametros totales y 3B activos por token, que incluye proyecciones de atencion y un componente GDN (segun la model card, el checkpoint uncensored difiere del stock unicamente en 80 objetos FP8 de 40 capas correspondientes a esas proyecciones). El artefacto NInfer anade capacidades de decodificacion especulativa mediante dos cabezas: la cabeza MTP nativa del modelo y la cabeza de propuesta Q4 de vocabulario completo, mas el borrador DFlash2 (cuantizado a Q8) importado de RadixArk/Qwen4-35B-A3B-Dflash2 para hacer decodificacion especulativa con K=7 tokens borrador.

No hay datos de entrenamiento proporcionados en la informacion disponible (ni numero de tokens, ni composicion del dataset, ni si se uso RLHF/DPO). El pipeline documentado es de conversion: se parte del checkpoint BF16 `spellbreak/Qwen4-35B-A3B-uncensored` (v2, revision `18fdff75`) y se aplica la receta `qwen4_35b_a3b_a16` de NInfer `master` (`06013e643`), Python 3.11 y PyTorch 2.11 (cu128) sobre una RTX 5090, en unos 90 segundos. El build W4A4 reutiliza la calibracion de activaciones del artefacto oficial `neroued/Qwen4-35B-A3B-NInfer` mediante un `--override`: se extraen los divisores `activation_input_divisor` (82 valores distintos, `2688 / amax`) de las 123 Uses de expertos del oficial y se adjuntan bit a bit, porque los 82 bancos de pesos de expertos son identicos byte a byte entre el stock y el uncensored. No es una recalibracion: los maximos por banco no se remidieron.

## Capacidades

- Generacion de texto y razonamiento con arquitectura MoE de 3B activos sobre 35B totales.
- Capacidades multimodales image-text-to-text: el fichero incluye los pesos de vision y se sirve con la bandera `--vision`.
- Decodificacion especulativa integrada: cabeza MTP nativa, cabeza de propuesta Q4 de vocabulario completo y borrador DFlash2 (`--spec dflash2 --draft-tokens 7`).
- Soporte de contexto largo: hasta 196.608 tokens con KV en FP8.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Variante uncensored/abliterated (media), que reduce los rechazos respecto al checkpoint stock.

## Casos de uso

- Servicio de chat multimodal en una GPU de consumo: desplegando el `.ninfer` para una aplicacion de conversacion con imagenes usando `--vision` y contexto de hasta 196.608 tokens, con 525-655 tok/s de decodificacion en una RTX 5090, adecuado para prototipado y produccion de baja concurrencia sin infraestructura de datacenter.
- Analisis de documentos largos con imagenes: procesos de extraccion y resumen sobre prompts de 100k tokens (prefill de 26,4-35,3k tok/s medido con 102k) donde el modelo lee capturas, figuras o paginas escaneadas junto al texto.
- Investigacion y evaluacion de modelos abliterated: el artefacto permite comparar el comportamiento del checkpoint uncensored frente al stock (el oficial W4A4 se midio en el mismo protocolo con perplejidad 5,0927 frente a 5,0141 A16 y 5,0457 W4A4) en tareas de rechazo, seguridad y calidad.
- Generacion de codigo asistida: la fila de decodificacion se midio sobre 900 tokens de codigo a 525 tok/s (A16) y 655 tok/s (W4A4), util para autocompletado interactivo o generacion de codigo en un IDE local.
- Inferencia local de alto rendimiento con decodificacion especulativa: el borrador DFlash2 Q8 con K=7 encaja en el mismo fichero, de modo que un equipo puede servir el modelo sin orquestar un proceso separado para el borrador.
- Despliegue de un unico fichero en entornos controlados: al ser un `.ninfer` unico con texto, vision, MTP y DFlash2, se simplifica la distribucion de pesos en entornos sin acceso a registros y con un solo bloque de 31,86 GiB que verificar mediante SHA-256.
- Entrenamiento y ajuste fino no aplicable: el artefacto es solo de inferencia (`inference: false` en la model card, libreria `ninfer`); no es un punto de partida para fine-tuning en formato estandar.

## Benchmarks y rendimiento

Mediciones de `ninfer-perplexity` sobre el corpus `eval/corpora/perplexity-1m` de NInfer: contexto 4096, stride 2048, KV FP8, tabla n-gram en RAM del host, 1.044.551 tokens puntuados, una RTX 5090.

| Artefacto | Mean NLL | Perplejidad | Velocidad de puntuacion |
|---|---:|---:|---:|
| Este repo, A16 | 1,612259 | 5,0141 | 13,2k tok/s |
| Este repo, W4A4 | 1,618534 | 5,0457 | 18,4k tok/s |
| Qwen4-35B-A3B stock oficial, W4A4 (misma ejecucion) | 1,627803 | 5,0927 | 18,1k tok/s |

La fila oficial corresponde a otro modelo (pesos stock) y se incluye como referencia del protocolo, no como ranking de calidad. No hay puntuacion BF16 de referencia porque la herramienta solo puntua artefactos NInfer.

Servicio a 196.608 de contexto, DFlash2 K=7, vision cargada, prompts sin cache, una ejecucion de cada:

| | A16 | W4A4 |
|---|---:|---:|
| Prefill, prompt de 20k tokens | 27,6k tok/s | 37,4k tok/s |
| Prefill, prompt de 102k tokens | 26,4k tok/s | 35,3k tok/s |
| Decode, 900 tokens de codigo | 525 tok/s | 655 tok/s |

La fila de decodificacion depende de la aceptacion de DFlash2 y varia entre ejecuciones; es indicativa. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Prueba de sensibilidad de la calibracion prestada: multiplicar todos los divisores por 0,5, 0,8 y 1,25 movio la NLL media menos de 0,002 (1,6198; 1,6180; 1,6189 frente a 1,6185 sin escalar).

## Requisitos de hardware

- Un solo fichero `.ninfer` de 31,86 GiB (34.205.634.564 bytes A16; 34.205.687.812 bytes W4A4); se necesita uno de los dos.
- 32 GiB de VRAM comprobados en una RTX 5090; la tabla n-gram NF4 paginada (10,7 GiB) se mantiene en RAM del host, por lo que se requiere RAM del sistema (la prueba se hizo con 60 GiB de RAM de host).
- Perfil de referencia: una RTX 5090, 60 GiB de RAM de host, CUDA 13.1, KV FP8, DFlash2 K=7. Otros entornos (A100, H100, RTX 4090/5090) no se han documentado; los tags `blackwell` y `rtx-5090` sugieren dependencia de la generacion Blackwell por NVFP4.
- Despliegue: exclusivamente NInfer, compilado con el preajuste `rtx5090-release`, usando `apps/ninfer-serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Comando de servicio: `./build/rtx5090-release/apps/ninfer-serve qwen4_35b_a3b_uncensored_spellbreak.ninfer --max-context 196608 --kv-dtype fp8 --spec dflash2 --draft-tokens 7 --proposal-head full --vision`.
- Latencia y throughput: prefill 27,6k tok/s (20k) y 26,4k tok/s (102k) en A16; 37,4k y 35,3k en W4A4. Decode 525 tok/s (A16) y 655 tok/s (W4A4) con 900 tokens de codigo, indicativo y dependiente de la aceptacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (protocolo NInfer) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (A16) | 35B totales / 3B activos | 196.608 | 5,0141 | apache-2.0 | Formato NInfer, RTX 5090 |
| Este repo (W4A4) | 35B totales / 3B activos | 196.608 | 5,0457 | apache-2.0 | Formato NInfer, RTX 5090 |
| neroued/Qwen4-35B-A3B-NInfer (stock, W4A4) | 35B totales / 3B activos | no disponible | 5,0927 | apache-2.0 | Formato NInfer |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | no disponible | no disponible (checkpoint BF16) | apache-2.0 (segun model card de origen) | Pesos BF16 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (modelo borrador) | no disponible | no disponible | no disponible | Formato propio de borrador |

## Limitaciones y advertencias

- Es una conversion de formato: el autor no ha reevaluado rechazos ni calidad de benchmarks del checkpoint uncensored; cualquier afirmacion al respecto debe verificarse.
- El build W4A4 no es una recalibracion: reutiliza los divisores del artefacto oficial stock. Aunque los 82 bancos de pesos de expertos son identicos byte a byte, las entradas que ven esos bancos cambian con las proyecciones uncensored; la sensibilidad medida (menos de 0,002 de NLL) no sustituye una calibracion real.
- El fichero supera los 31 GiB y la tabla n-gram (10,7 GiB) requiere RAM de host; en una GPU de 32 GiB el margen es minimo y depende de la version de CUDA (13.1 probada) y del preset `rtx5090-release`.
- Dependencia fuerte de hardware Blackwell (NVFP4, tag `blackwell`): no hay evidencia de funcionamiento en GPU anteriores.
- La cuantizacion a NVFP4/FP8/W4A4 introduce deriva frente a BF16; no hay puntuacion BF16 de referencia.
- Modelo abliterated/uncensored: eliminara rechazos por diseno, con riesgo elevado de contenido dañino, sesgos no mitigados y cumplimiento legal dudoso segun jurisdiccion; no se han documentado sesgos concretos.
- Riesgo de alucinacion y comportamiento en idiomas distintos del ingles: no disponible; la model card no lista idiomas soportados.
- Licencia apache-2.0 en esta conversion, pero el uso comercial debe revisarse tambien frente a las condiciones del modelo base de Qwen4 y de los componentes DFlash2 importados.
- Descargado 75 veces y con 2 likes en la fecha de actualizacion (2026-12-29): adopcion temprana y validacion comunitaria escasa.
- El borrador DFlash2 y la cabeza de propuesta son piezas acopladas a un formato y a una build concretos de NInfer (`06013e643`); cambios de version pueden romper la compatibilidad del fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CADBOT/Qwen4-35B-A3B-uncensored-spellbreak-NInfer
- Modelo base uncensored: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Artefacto oficial de calibracion (stock): https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Repositorio de NInfer: https://github.com/Neroued/ninfer
