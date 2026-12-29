# CADBOT/Qwen4-35B-A3B-uncensored-spellbreak-NInfer

## Resumen

Qwen4-35B-A3B-uncensored-spellbreak-NInfer es un artefacto de inferencia en formato propietario NInfer v3, publicado por el usuario CADBOT, que empaqueta en un unico fichero la variante sin censura (abliterated) del modelo Qwen4-35B-A3B elaborada por spellbreak (revision `18fdff75`) junto al modelo borrador DFlash2 de RadixArk (revision `162f0a55`). El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos por token (arquitectura MoE, segun la nomenclatura A3B), multimodal (texto e imagen a texto), con cabeza MTP nativa y cabeza de propuesta de vocabulario completo.

El fichero integra texto, vision, la cabeza MTP, la cabeza de propuesta y el borrador DFlash2 en un unico contenedor de 34.205.634.564 bytes (31,86 GiB) con SHA-256 `3b444c1ea3c0bddbbf76533f458fefda175292f3625d186722ab8cf1774e8eec`. La conversion es puramente de formato: la transformacion para eliminar rechazos es trabajo de spellbreak y este repositorio no ha rehecho ninguna evaluacion de tasas de rechazo ni de calidad en benchmarks.

Su relevancia es operativa: permite servir el modelo con decodificacion especulativa (DFlash2, `K=7`) y cuantizacion NVFP4/FP8 en una sola GPU RTX 5090 de 32 GiB, con la tabla n-gram paged NF4 (10,7 GiB) alojada en RAM del host. Se trata de un artefacto recien publicado (0 descargas, 1 like en el momento de la consulta), orientado a despliegue local en hardware Blackwell con especificaciones explicitas de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen a texto), con cabeza MTP nativa y borrador DFlash2; formato de inferencia NInfer v3 |
| Parametros totales | 35B (nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 196.608 tokens en la configuracion de ejemplo del autor (`--max-context 196608`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; proyecciones, embedding y cabeza de salida en FP8 con escalado por fila; tabla n-gram NF4 paged; borrador DFlash2 en Q8; activaciones A16Only (sin calibracion W4A4) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B, del checkpoint de spellbreak y del borrador DFlash2 de RadixArk) |
| Formato de pesos | NInfer v3 (fichero unico `.ninfer`, 34.205.634.564 bytes / 31,86 GiB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 35.000 millones de parametros totales y 3.000 millones activos, que combina modulos de texto y vision y una cabeza de prediccion multi-token (MTP). La conversion se realizo con la receta `qwen4_35b_a3b_a16` de NInfer (`master` en `06013e643`), en Python 3.11 con PyTorch 2.11 (cu128) sobre una RTX 5090, en unos 90 segundos. La receta fija el reparto de precision: expertos enrutados en NVFP4, proyecciones y embedding/cabeza en FP8 con escalado por fila, tabla n-gram NF4 paginada de 10,7 GiB en RAM del host y borrador DFlash2 en Q8. Las activaciones son `A16Only`, es decir, el artefacto no incluye la calibracion offline W4A4 que si lleva el artefacto oficial `neroued/Qwen4-35B-A3B-NInfer`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni las tecnicas concretas de la variante abliterated: la model card remite a la ficha de spellbreak para esos detalles. Si se documenta el proceso de decodificacion especulativa: el borrador DFlash2 con `K=7` acepta entre el 34 % y el 81 % de los tokens propuestos segun el prompt, y la cabeza MTP nativa se conserva como componente del artefacto.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activado y desactivado (etiquetas think gestionadas en la respuesta de chat).
- Generacion de codigo, verificada en las pruebas del autor con salida bien formada.
- Capacidad multimodal de imagen a texto (`image-text-to-text`), con un prompt de imagen probado con exito.
- Tool calling / function calling, validado con una llamada a herramienta correcta en el conjunto de pruebas.
- Decodificacion especulativa mediante DFlash2 y cabeza MTP nativa, con cabeza de propuesta de vocabulario completo.
- Compatibilidad con la API de chat de OpenAI en `ninfer-serve`.
- Sin datos sobre capacidades multilingues: el campo de idiomas aparece como no disponible.
- Entrada de video: no verificada.
- Variante abliterated orientada a reducir rechazos, si bien la tasa real de rechazo no se ha medido en este artefacto.

## Casos de uso

- Asistente de preguntas y respuestas con contexto largo: con `--max-context 196608` tokens y KV en FP8, permite mantener conversaciones o procesar documentos extensos sin trocear, aunque el comportamiento en contexto largo no se ha verificado para este artefacto.
- Generacion de codigo asistida embebida en IDE: el soporte de tool calling validado y el modo de razonamiento lo hacen apto para completar codigo y ejecutar llamadas a herramientas en un flujo de agente.
- Automatizacion de agentes multi-paso: la combinacion de function calling y decodificacion especulativa reduce la latencia de cada paso, con 380-880 tok/s de decodificacion en peticion unica para prompts cortos.
- Descripcion y analisis de imagenes en flujos de extraccion de informacion: el soporte de vision permite pasar una imagen y obtener texto estructurado, util para catalogacion o revision de capturas.
- Evaluacion y experimentacion con modelos sin censura en investigacion: el artefacto permite estudiar comportamiento de modelos abliterated en local en hardware consumer, eso si, sin evaluacion de seguridad publicada.
- Despliegue local en estaciones de trabajo con RTX 5090: el reparto de pesos (20,0 GiB en dispositivo y 10,7 GiB de tabla n-gram en RAM) encaja en 32 GiB de VRAM y 60 GiB de RAM del host.
- Prototipado de pipelines con API compatible OpenAI: `ninfer-serve` expone chat completions, lo que facilita conectar el modelo a clientes existentes.
- Sirve tambien como referencia de recipiente unico para reproducir recetas NInfer v3 sobre modelos MoE multimoales de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reevaluo la calidad para este artefacto. Los unicos datos de rendimiento medidos son de inferencia en una RTX 5090 (32 GiB), 60 GiB de RAM del host, CUDA 13.1, KV FP8 y DFlash2 `K=7`: carga con 20,0 GiB de pesos en dispositivo, decodificacion de peticion unica de aproximadamente 380 a 880 tok/s en prompts cortos y aceptacion del borrador DFlash2 entre el 34 % y el 81 %. No se midio perplejidad frente al BF16 original, tasa de rechazo, concurrencia ni comportamiento en contexto largo. Un artefacto comunitario A16 similar reporta un prefill entre un 25 % y un 30 % mas lento que el oficial, aunque esa diferencia no se ha medido aqui.

## Requisitos de hardware

- VRAM: 20,0 GiB de pesos en dispositivo segun la medicion del autor, mas la caché KV en FP8; el ejemplo completo con 196.608 tokens de contexto cabe al menos de nombre en una RTX 5090 de 32 GiB, con margen escaso.
- RAM del host: 10,7 GiB para la tabla n-gram NF4 paginada; el entorno probado contaba con 60 GiB.
- GPU objetivo: RTX 5090 (Blackwell, preset `rtx5090-release`), etiqueta `blackwell` en el repositorio; DGX Spark no verificado. No hay datos sobre A100, H100 ni RTX 4090.
- No cabe en GPUs consumer con menos de 32 GiB segun la medicion reportada; no hay variantes GGUF publicadas que pudieran ejecutarse en hardware de menor VRAM.
- Despliegue: NInfer (`ninfer-serve`) compilado con el preset `rtx5090-release`, con opciones `--spec dflash2 --draft-tokens 7 --proposal-head full --vision` y `--kv-dtype fp8`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 380-880 tok/s de decodificacion en peticion unica con prompts cortos; el prefill se espera mas lento que el de la version oficial con calibracion W4A4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| CADBOT/Qwen4-35B-A3B-uncensored-spellbreak-NInfer | 35B totales, 3B activos | 196.608 tokens en opciones de servicio (nativo no disponible) | NInfer v3, NVFP4/FP8, 31,86 GiB | Apache-2.0 | Publicado, sin benchmarks |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B totales, 3B activos | No disponible | BF16 (checkpoint de origen) | Apache-2.0 | Fuente de la variante abliterated; sin datos de evaluacion en esta informacion |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible (borrador de Qwen4-35B-A3B) | No disponible | Repositorio del borrador, convertido a Q8 en este artefacto | Apache-2.0 | Fuente del borrador especulativo |
| neroued/Qwen4-35B-A3B-NInfer | 35B totales, 3B activos (inferido del nombre) | No disponible | NInfer v3 con calibracion W4A4 offline | No disponible | Referencia oficial para calibracion de activaciones |

No hay mas modelos comparables en la informacion proporcionada; no se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay evaluacion de tasa de rechazo ni de seguridad: la variante abliterated modifica el comportamiento de rechazo y no se ha medido su efecto.
- No hay benchmarks de calidad, matemáticas, codigo ni multilingues; no se ha medido la perplejidad frente al BF16 original.
- El prefill es previsiblemente mas lento que el del artefacto oficial con calibracion W4A4, con una brecha estimada del 25 % al 30 % segun otro artefacto comunitario, no medida aqui.
- El comportamiento en contexto largo (hasta 196.608 tokens) no esta verificado y la VRAM disponible con KV FP8 en 32 GiB es ajustada.
- La entrada de video no esta verificada; los idiomas soportados no estan documentados.
- No se ha probado concurrencia ni el rendimiento en DGX Spark; los datos de throughput son de peticion unica.
- Dependencia de la pila propietaria NInfer: el artefacto no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, y requiere compilar el proyecto con el preset `rtx5090-release`.
- Licencia Apache-2.0 heredada de Qwen4-35B-A3B, spellbreak y RadixArk; no se indican restricciones adicionales, pero conviene revisar las condiciones de cada modelo base.
- Repositorio recien creado, sin descargas y sin comunidad: no hay evidencia externa de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CADBOT/Qwen4-35B-A3B-uncensored-spellbreak-NInfer
- Modelo base sin censura: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto NInfer: https://github.com/Neroued/ninfer
- Artefacto oficial de referencia: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
