# loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M.gguf`). No es un modelo entrenado desde cero, sino un artefacto de portabilidad que traduce los pesos GGUF de un modelo de la familia Qwen de 27.000 millones de parametros a un runtime especifico para GPUs AMD, en concreto el chip Strix Halo (gfx1151).

El interes practico del paquete es que permite servir el checkpoint GGUF original mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp. Es un artefacto experimental: la propia tarjeta advierte de que se genero con un commit concreto de `loom-port` (`40c6eb6cf9`) contra una revision determinada de `ROCm/hrx-system` (`4804a0259e`), y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve`.

La relevancia es limitada pero clara para un nicho: desarrolladores que quieran ejecutar modelos Qwen de ~27B en hardware AMD Strix Halo con un runtime alternativo y comparar su comportamiento frente a llama.cpp. La mayoria de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia publicada de correccion numerica ni de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen; arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0,0 GB (reportado por Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime objetivo | `loom-serve` (hrx-loom) sobre AMD Strix Halo (gfx1151) |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre el entrenamiento del modelo subyacente: la tarjeta solo describe el proceso de generacion del artefacto Loom. El checkpoint de origen es un GGUF cuantizado en Q4_K_M de un modelo de 27B de la familia Qwen, etiquetado por su autor como "Heretic-Abliterated-Uncensored", lo que sugiere un ajuste fino orientado a eliminar o reducir los rechazos de contenido del modelo base. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo original.

La innovacion tecnica del artefacto esta en el propio formato Loom: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF y de un `llm_config.json`, junto con un `tokenizer.json` y un `model.json` con hashes sha256 de los ficheros fuente verificados por `loom-fetch`. El card indica que la generacion se hizo "the generator alone, no LLM in the loop", es decir, sin un modelo generativo intermedio. No se aplica decodificacion especulativa (`speculative decoding: not applicable`) y la entrada de imagen no esta soportada por Loom aunque el modelo original si la tenga.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia publicada de que funcione.
- Razonamiento / thinking: estado "not determined"; el card menciona la posibilidad de "reasoning effort" pero sin confirmar.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene, segun la tarjeta).
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible; no se declaran idiomas soportados.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD Strix Halo: el paquete sirve para comparar el rendimiento y la fidelidad de `loom-serve` frente a llama.cpp sobre el mismo GGUF Q4_K_M, usando las puertas de correccion (`golden`, `compare`, `kl`) como criterio objetivo una vez re-medidas.
- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: con 40.960 tokens de contexto y una API OpenAI, se puede integrar en un cliente de chat local para conversaciones largas sin salir del equipo.
- Procesamiento de documentos extensos en local: el contexto de ~40k tokens permite resumir o extraer informacion de informes, contratos o articulos de decenas de paginas en una sola peticion, siempre que la salida quepa en 4.096 tokens.
- Prototipado de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar un SDK de OpenAI existente al endpoint local y validar flujos de integracion sin cambiar codigo.
- Generacion de texto sin filtros de contenido: la variante "Uncensored" esta pensada para escenarios donde se necesita que el modelo no rechace peticiones por contenido sensible (ficcion, roleplay, analisis de textos crudos), con las advertencias legales y eticas correspondientes.
- Banco de pruebas de portabilidad de modelos: investigadores que desarrollen o auditen el formato Loom pueden usar este paquete como caso de estudio de un modelo de 27B cuantizado en Q4_K_M, revisando `REPORT.md`, `info.json` y `model.json.lock`.
- Despliegue en un solo nodo con memoria unificada: Strix Halo comparte memoria entre CPU y GPU, lo que permite cargar un modelo de 27B en Q4_K_M sin una GPU dedicada de gran VRAM; el paquete esta orientado explicitamente a ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero la cifra exacta no se proporciona en la informacion disponible.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: Strix Halo (gfx1151) es el unico hardware mencionado en la tarjeta. No se indican modelos NVIDIA ni otras AMD.
- Cabe en GPU consumer: no hay datos para GPUs consumer NVIDIA; el artefacto esta pensado para el chip integrado Strix Halo, no para tarjetas dedicadas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `40c6eb6cf9` de `loom-port`), Lemonade (`lemonade pull loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`), y `loom-fetch` para descargar el paquete desde Hugging Face. llama.cpp se menciona solo como referencia de comparacion, no como runtime del paquete.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, usa CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B (Q4_K_M) | 40.960 tokens | Loom (`loom-serve`) | MIT | Borrador, sin mediciones |
| Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B (Q4_K_M) | no disponible | GGUF (llama.cpp y otros) | MIT (heredada) | Checkpoint de origen |
| Modelos Qwen de ~27B en GGUF (familia base) | ~27B | no disponible | GGUF | segun variante | Referencia de la familia |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia. Cualquier comparacion de rendimiento con llama.cpp u otros runtimes queda pendiente de las mediciones que la tarjeta marca como no realizadas.

## Limitaciones y advertencias

- Artefacto en estado de borrador: el runtime que lo sirve (`loom-serve` del commit `40c6eb6cf9`) no esta incluido en las versiones publicadas de `hrx-loom` 0.3.0 ni en Lemonade; hay que compilarlo desde el codigo fuente con Bazel para usarlo.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo. No hay garantia publicada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined"; no se deben asumir en produccion.
- Sin soporte de imagen: Loom no soporta entrada de imagen aunque el modelo upstream si la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en servicios con carga concurrente o respuestas largas.
- Modelo "Uncensored": la variante esta ajustada para reducir rechazos de contenido; esto implica mayor riesgo de generar contenido inapropiado, sesgado o danino, y exige filtros y politicas de uso en cualquier despliegue publico.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual del modelo subyacente en la informacion disponible.
- Idiomas no declarados: no se especifican idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Licencia MIT: permite uso comercial, pero el modelo de origen y el checkpoint base pueden tener condiciones adicionales no reflejadas en la tarjeta; conviene revisar la licencia del repositorio `Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`.
- Tamano del repositorio reportado como 0,0 GB: los pesos no parecen estar subidos al repositorio en el momento de la consulta, por lo que `loom-fetch` podria fallar al resolverlos.
- Fecha de creacion y actualizacion: 2026-12-15, con 0 descargas y 0 likes; sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base: https://huggingface.co/Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
