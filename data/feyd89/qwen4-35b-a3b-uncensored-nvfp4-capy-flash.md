# Feyd89/Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash es un artefacto listo para servir del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin rechazos del Qwen4-35B-A3B original de Qwen. Lo publica el usuario Feyd89 y consiste en una conversion a formato NVFP4 (cuantizacion de 4 bits en punto flotante) para el motor de inferencia capy-flash, pensada para ejecutarse en dos GPU de 16 GB. El modelo base es un Mixture of Experts (MoE) de 35 000 millones de parametros totales con 3 000 millones activos por token, lo que permite un rendimiento alto con un coste de computo reducido.

La relevancia de esta ficha radica en que combina tres cosas poco frecuentes: un modelo MoE de gran tamano, una cuantizacion NVFP4 agresiva que lo hace caber en hardware de consumo (dos RTX 5070 Ti de 16 GB) y una eliminacion de rechazos mediante ablacion direccional en las capas 8 a 33. El artefacto incluye vision (pipeline image-text-to-text), decodificacion especulativa mediante una capa MTP y un formato propietario `.ninfer` que solo funciona con capy-flash v0.17.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y Gated DeltaNet, mas capa MTP para decodificacion especulativa |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante, receta `qwen3_8_flash_next_nvfp4_a16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de capy-flash, dividido en dos ficheros: `.ninfer` y `.ninfer.part-0001`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 256 expertos enrutados mas un experto compartido, combinando capas de atencion con capas Gated DeltaNet (un mecanismo de atencion lineal). Incluye una torre de vision para entrada de imagenes y una capa MTP (Multi-Token Prediction) que actua como cabeza de borrador para decodificacion especulativa. La variante Uncensored de OpenUncensored aplica ablacion direccional sobre las capas 8 a 33 (proyecciones de salida de atencion y Gated DeltaNet, proyecciones down de los 256 expertos enrutados y del experto compartido) para eliminar los rechazos del modelo original. El resto de componentes (capas 0-7 y 34-39, routers, embeddings, tabla n-gram, cabeza de salida, torre de vision, tokenizer y plantilla de chat) son identicos byte a byte a los del modelo release.

La cuantizacion a NVFP4 se realiza en un solo paso desde los pesos BF16 mediante el conversor de capy-flash v0.17.8 con la receta `qwen3_8_flash_next_nvfp4_a16`. La capa MTP incluida es la original de Qwen (anterior al reentrenamiento del 7 de diciembre), entrenada sobre el modelo sin modificar, lo que reduce la tasa de aceptacion de borradores y ralentiza la decodificacion (unos 300 tok/s frente a 357 tok/s del artefacto release en dos RTX 5070 Ti). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text, torre de vision incluida).
- Generacion de codigo y tareas de programacion agentica (medido con el bench privado de capy-flash: 0.35 [0.14-0.58] en 27 ejecuciones).
- Modo thinking (se menciona "thinking off" en las mediciones, lo que implica que existe un modo thinking activable).
- Decodificacion especulativa mediante capa MTP (con menor tasa de aceptacion que el release).
- Soporte de mascaras de script CJK (`--mask-scripts cjk`).
- Cache KV en RAM y multiples peticiones concurrentes.
- Comportamiento sin rechazos (uncensored) en la mayoria de peticiones que el original rechaza.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades de audio: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tareas de programacion agentica (0.35 en el bench de 9 tareas con OpenCode) y puede integrarse en pipelines de CI/CD o asistentes de codigo que requieran ejecucion en hardware de consumo (dos GPU de 16 GB).
- Atencion al cliente automatizada: al ser un MoE con 3B parametros activos, ofrece baja latencia (unos 300 tok/s en dos RTX 5070 Ti) y permite conversaciones multi-turno con multiples peticiones concurrentes y cache KV en RAM.
- Analisis de imagenes y documentos: la torre de vision integrada permite procesar capturas, diagramas o documentos escaneados en flujos de extraccion de informacion, con la ventaja de ejecutarse en local.
- Investigacion sobre seguridad y alineacion: al ser una variante uncensored con ablacion direccional documentada, sirve para estudiar el comportamiento de modelos sin rechazos, medir sesgos y comparar con el modelo original.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con capy-flash y pesos NVFP4, permite procesar datos sensibles sin enviarlos a APIs externas.
- Prototipado de agentes multi-paso: la capa MTP y el modo thinking permiten construir agentes que razonan antes de actuar, aunque la decodificacion especulativa sea mas lenta que en el release.
- Evaluacion de cuantizacion NVFP4: el artefacto incluye un informe de conversion (`conversion.json`) y permite comparar calidad y velocidad frente al modelo BF16 o al artefacto release.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Agentic coding (bench privado de capy-flash, 9 tareas, OpenCode, 27 ejecuciones, puntuado a ciegas por Claude Opus 5) | 0.35 [0.14-0.58] | 0.32 [0.14-0.51] para el artefacto release (81 ejecuciones) |
| Throughput (dos RTX 5070 Ti, capy-flash v0.17.8, thinking off, 1.500 tokens, dos ejecuciones) | ~300 tok/s | 357 tok/s para el artefacto release |
| KL divergence frente al modelo BF16 | No medido | no disponible |
| GSM8K | No medido | no disponible |
| MMLU-Pro | No medido | no disponible |

## Requisitos de hardware

- VRAM estimada: dos GPU de 16 GB (el artefacto esta disenado para dos RTX 5070 Ti con `sm_120`).
- GPU recomendadas: dos RTX 5070 Ti (16 GB cada una) con arquitectura `sm_120`; no se indica compatibilidad con otras GPU.
- Cabe en GPU de consumo: si, en dos RTX 5070 Ti de 16 GB.
- Sistema operativo y software: Linux x86_64, driver CUDA 13.1, capy-flash v0.17.0 o superior (medido con v0.17.8).
- RAM libre al arrancar: aproximadamente 28 GB.
- Disco: 47 GB.
- Opciones de despliegue: exclusivamente capy-flash (formato `.ninfer` propietario); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~300 tok/s en dos RTX 5070 Ti con thinking off y 1.500 tokens generados.
- Otros requisitos: mantener ambos ficheros del artefacto (`.ninfer` y `.ninfer.part-0001`) con sus nombres originales; verificar con `sha256sum -c SHA256SUMS`; el fichero `draft_shortlist.txt` debe mantenerse en una carpeta separada del artefacto release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash (este) | 35B totales / 3B activos | no disponible | 0.35 en bench agentico; ~300 tok/s | Apache 2.0 | Hugging Face, formato `.ninfer` |
| Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash (release) | 35B totales / 3B activos | no disponible | 0.32 en bench agentico; 357 tok/s | Apache 2.0 | Hugging Face, formato `.ninfer` |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos BF16 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es uncensored: no rechaza la mayoria de peticiones que el original rechaza, lo que implica riesgo de generar contenido inapropiado o ilegal; el autor pide uso responsable y dentro de la ley.
- La ablacion direccional puede degradar capacidades del modelo; no se ha medido la divergencia KL frente al BF16 ni benchmarks como GSM8K o MMLU-Pro.
- La capa MTP es la original de Qwen (anterior al reentrenamiento del 7 de diciembre), por lo que la decodificacion especulativa acepta menos borradores y el rendimiento baja de 357 a ~300 tok/s.
- El formato `.ninfer` es propietario de capy-flash: no es portable a otros motores de inferencia.
- Requiere hardware muy especifico (dos GPU `sm_120` de 16 GB, CUDA 13.1, Linux x86_64) y ~28 GB de RAM libre y 47 GB de disco.
- Los idiomas soportados no estan documentados; existe una opcion de mascara para scripts CJK, pero no se detalla la cobertura linguistica.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado mediciones especificas para esta variante.
- Sesgos conocidos: no disponibles; al ser una variante uncensored, es previsible que reproduzca sesgos del modelo base sin los filtros de rechazo.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante uncensored puede conllevar responsabilidades legales segun la jurisdiccion.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/Feyd89/Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto release de Feyd89: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Bench agentico de capy-flash: https://github.com/ValerioDolci/capy-flash/blob/main/docs/reports/agentic-bench.md
