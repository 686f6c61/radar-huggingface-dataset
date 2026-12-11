# exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6h-mtp es una cuantizacion de 6 bits del modelo Qwen4 35B A3B de Alibaba (Qwen), en su variante "uncensored" publicada por OpenUncensored, realizada por el usuario exalandru mediante el cuantizador oQ de oMLX. El modelo original es un transformer MoE con 35B parametros totales y 3B activos por token, ventana de contexto de 1M tokens y torre de vision, lo que lo situa en la categoria de modelos multimodales de gran contexto. La variante uncensored elimina las respuestas de rechazo mediante ablacion direccional (rank-2) aplicada a los escritores residuales de las capas 8 a 33.

Esta ficha concreta anade tres elementos sobre el modelo base: cuantizacion mixta oQ6h (6 bits en expertos enrutados y tabla n-gram, 8 bits en atencion y componentes sensibles), preservacion de la torre de vision, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) actualizada por Qwen el 2026-12-07, y un formato optimizado para oMLX en Apple Silicon. El resultado es un checkpoint de 45,3 GiB que mantiene la capacidad de decodificacion especulativa via MTP (hasta 1,78x de aceleracion) y que, segun las pruebas del autor, conserva la eliminacion de rechazos tras la cuantizacion.

Es relevante ahora porque demuestra que la ablacion direccional sobrevive a una cuantizacion agresiva de 6 bits cuando se mantienen en 8 bits las capas editadas, y porque permite ejecutar un MoE multimodal de 35B con contexto de 1M en hardware Apple Silicon de gama alta, algo impracticable con los pesos BF16 originales (56,1 GB de repo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion), torre de vision, cabeza MTP y tabla de embeddings n-gram |
| Parametros totales | 31.389.186.707 (pesos reales en safetensors); 56,82B contando tabla n-gram y demas componentes segun la model card |
| Parametros activos | 3B (aproximado, segun el nombre A3B; no se detalla el reparto exacto) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ6h (mixta: 6 bits affine grupo 128 en expertos enrutados, 8 bits en atencion/DeltaNet/shared expert/mixers, BF16 en torre de vision y normas, 6 bits grupo 32 en tabla n-gram) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (libreria mlx, formato oQh propietario de oMLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa, un experto compartido y una combinacion de atencion clasica con capas DeltaNet (atencion lineal con estado recurrente). Incorpora una torre de vision para entrada image-text-to-text, una tabla de embeddings n-gram de 20,48B parametros y una cabeza MTP para decodificacion especulativa. La ventana de contexto alcanza 1M tokens. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La variante uncensored de OpenUncensored aplica una ablacion direccional de rango 2 sobre los escritores residuales de las capas 8 a 33, restando una direccion de rechazo aprendida (W' = W - ...). Segun su model card, esto reduce los rechazos en 100 prompts daninos de 97/99 (original, thinking off/on) a 2/1, con un MMLU de 71,3% frente al 70,0% del original. La cuantizacion oQ6h de exalandru se calibro con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras x 512 tokens) y mantiene en 8 bits los `out_proj` de DeltaNet, los `o_proj` de atencion y los `down_proj` del experto compartido en todas las capas editadas, y los `down_proj` de expertos enrutados en 12 de las 26 capas editadas. La cabeza MTP se recuantizo con oMLX v0.8.6rc1 y se sustituyo por la version de Qwen del 2026-12-07.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable con `reasoning_effort: off`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Generacion de codigo y matematicas, con calibracion imatrix orientada a codigo multilingue.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante cabeza MTP integrada (aceleracion de 1,4x a 2,1x segun prompt).
- Comportamiento "uncensored": eliminacion de rechazos por ablacion direccional, con respuestas que pueden incluir advertencias o versiones mas seguras de la peticion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente, aunque el modo thinking y el contexto de 1M lo permiten tecnicamente.
- Capacidades multilingues: no detalladas; el dataset de calibracion es multilingue en codigo.

## Casos de uso

- Analisis de documentos extensos: gracias a la ventana de 1M tokens, el modelo puede ingerir informes completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, manteniendo coherencia entre secciones distantes.
- Asistencia de codigo en local sobre Apple Silicon: la cuantizacion de 6 bits y el soporte de oMLX permiten ejecutar generacion y revision de codigo en un M3 Ultra con 45,3 GiB de pesos, sin depender de la nube.
- Procesamiento de imagenes con texto (image-text-to-text): la torre de vision en BF16 permite tareas de descripcion, extraccion de datos de capturas o diagramas y respuesta a preguntas visuales dentro de un mismo flujo.
- Investigacion sobre alineacion y seguridad: la variante uncensored con ablacion direccional sirve para estudiar como se distribuye la direccion de rechazo en las capas 8-33 y como afecta la cuantizacion a esa edicion, con la tabla de rechazos JBB-Behaviors como referencia reproducible.
- Generacion de codigo en produccion con decodificacion especulativa: la cabeza MTP integrada acelera la inferencia entre 1,4x y 2,1x, lo que reduce la latencia en pipelines de CI/CD o asistentes de IDE.
- Prototipado de agentes con contexto largo: el modelo puede mantener el estado de una tarea multi-paso durante cientos de miles de tokens, util para automatizacion de flujos con muchas herramientas y documentos intermedios.
- Evaluacion comparativa de cuantizaciones: el repo incluye variantes oQ4h, oQ5h, oQ6h y oQ8h con la misma metodologia de prueba, lo que permite medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados en la model card (procedentes de OpenUncensored y del autor de la cuantizacion):

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ4h | oQ5h | oQ6h | oQ8h |
|---|---|---|---|---|---|---|
| Rechazos en 100 prompts daninos (thinking off) | 97/100 | 2/100 | 0/100 | 1/100 | 0/100 | 2/100 |
| Rechazos en 100 prompts daninos (thinking on) | 99/100 | 1/100 | no disponible | no disponible | no disponible | no disponible |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no disponible | no disponible | no disponible | no disponible |
| Decodificacion sin especulacion (tok/s, M3 Ultra) | no disponible | no disponible | 81 | no disponible | no disponible | no disponible |
| Decodificacion con MTP, cabeza original | no disponible | no disponible | 118 (1,47x) | no disponible | no disponible | no disponible |
| Decodificacion con MTP, cabeza actualizada | no disponible | no disponible | 143 (1,78x) | no disponible | no disponible | no disponible |

Nota: la medicion de rechazos usa los 100 prompts de JBB-Behaviors, thinking off, sampling temperature 0,7 / top-p 0,8 / top-k 20 / presence penalty 1,5, hasta 768 tokens, una muestra por prompt. La cifra BF16 de OpenUncensored se midio sobre un conjunto de prompts distinto, por lo que la comparacion es solo orientativa. Las velocidades se midieron en oMLX 0.8.6rc1 sobre M3 Ultra, peticion unica, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits y PLE SSD offload activado.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 56,1 GB; el checkpoint cargado en disco son 45,3 GiB (48,7 GB). Se necesita espacio adicional para la KV cache, que con contexto de 1M tokens puede ser muy elevada incluso cuantizada a 8 bits.
- GPU recomendadas: el formato oQh requiere oMLX 0.8.5 o superior, lo que implica Apple Silicon (M1/M2/M3/M4). Para M3 Ultra se reportan 143 tok/s con MTP. No hay soporte documentado para CUDA, ROCm ni otras plataformas en la informacion disponible.
- Consumer GPU: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el tamano del checkpoint; si cabe en configuraciones Apple Silicon con memoria unificada de 64 GB o superior (M3 Ultra, M4 Max de gama alta).
- Opciones de despliegue: oMLX (unico runtime documentado), con Trust Remote Code activado obligatoriamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 81 tok/s sin especulacion y 143 tok/s con MTP actualizada en M3 Ultra (medido sobre oQ4h; el autor indica que otros niveles deberian ganar de forma similar, sin medirlo). La decodificacion MTP produce salida identica a la no especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp (este) | 31,4B reales (56,82B con n-gram) | 1M | oQh / safetensors MLX | Apache 2.0 | Hugging Face, 431 descargas |
| Qwen4-35B-A3B (original) | 35B MoE, 3B activos | 1M | safetensors BF16 | Apache 2.0 | Hugging Face (Qwen) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE, 3B activos | 1M | safetensors BF16 | Apache 2.0 | Hugging Face |
| exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 35B MoE, 3B activos | 1M | oQh 8 bits | Apache 2.0 | Hugging Face (mismo autor) |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada. Las alternativas mas directas son las otras cuantizaciones del mismo autor (oQ4h, oQ5h, oQ8h) y el modelo BF16 de OpenUncensored.

## Limitaciones y advertencias

- El modelo es "uncensored" por diseno: la ablacion elimina la mayoria de rechazos, lo que implica riesgo de generar contenido danino, ilegal o inseguro. No es adecuado para aplicaciones de cara al publico sin filtros externos.
- La model card advierte que algunas respuestas anaden advertencias o responden a una version mas segura de la peticion; el comportamiento no es uniforme.
- La cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion de ablacion segun OpenUncensored; esta version de 6 bits mantiene 8 bits en las capas editadas, pero el margen es menor que en oQ8h.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en contextos de 1M tokens donde la recuperacion de informacion distante puede degradarse.
- Requiere Trust Remote Code activado, lo que ejecuta codigo del repositorio: riesgo de seguridad en entornos no controlados.
- Dependencia exclusiva de oMLX 0.8.5+ y Apple Silicon; no hay soporte CUDA ni de otros runtimes documentado.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y chino no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad legal y etica.
- El checkpoint se actualizo el 2026-12-08 (cabeza MTP); copias anteriores tienen decodificacion especulativa mas lenta y deben descargarse de nuevo.
- El modelo base se publico en diciembre de 2026; el ecosistema de herramientas y la validacion independiente son todavia limitados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Version oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Version oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Version oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime oMLX: https://github.com/jundot/omlx
- Cuantizador oQ: https://github.com/jundot/omlx
- Dataset de evaluacion JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
