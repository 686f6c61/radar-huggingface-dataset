# jgamboa/Qwen4-35B-A3B-NInfer-4090

## Resumen

Qwen4-35B-A3B-NInfer-4090 es un artefacto de inferencia derivado del modelo oficial Qwen/Qwen4-35B-A3B, convertido por el usuario jgamboa al formato propietario NInfer v3 (`.ninfer`). No es un modelo nuevo ni un fine-tune: es una cuantizacion empaquetada con un runtime especifico, disenada para ejecutar un modelo MoE de 35.000 millones de parametros totales con unos 3.000 millones activos en una unica GPU RTX 4090 de 24 GB de VRAM. El paquete incluye pesos de texto, la torre de vision, la capa MTP oficial de Qwen y una cabeza de propuesta indexada para decodificacion especulativa.

La relevancia del artefacto reside en la ingenieria de despliegue: consigue que un MoE multimodal de 35B quepa en VRAM consumer mediante cuantizacion mixta (Q4/Q5/Q6/Q8 segun el tipo de proyeccion) y mantiene fuera de la GPU una tabla de embeddings n-gram por capa de 20,5 GiB, mapeada como fichero de solo lectura desde memoria host. Ofrece cuatro variantes con compromisos distintos entre velocidad de prefill, longitud de contexto maxima, consumo de RAM y fidelidad de perplexity.

La contrapartida es la portabilidad: el fichero solo carga con el repositorio JGamboa/ninfer-4090-windows (rama `main`), no funciona en llama.cpp, vLLM ni Transformers, ni en otras builds de NInfer. La licencia del artefacto es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun modelo base Qwen4-35B-A3B), con torre de vision, capa MTP e hiper-conexiones (mixers down/up/inject) |
| Parametros totales | 35B (heredado del modelo base) |
| Parametros activos | 3B (heredado del modelo base, nomenclatura A3B) |
| Longitud de contexto | Hasta 106.496 tokens en la variante por defecto (MTP 3 + cadena n-gram); hasta 184.320 en la variante longctx con las mismas flags; 203.776 en longctx con MTP 2 y sin cadena |
| Tipos de cuantizacion | Mixta: expertos enrutados gate/up Q4 y down Q5 (Q6 en capas 34, 38, 39); atencion, GDN, shared-expert y proyecciones densas Q8; embedding Q8; cabeza de salida Q6; router, indexer y PLE en BF16; tabla n-gram en FP8 E4M3 (variante lowram en IQ4_NL); torre de vision patch Q6, qkv/fc1 Q4, proj/fc2 Q5, merger Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), dividido en fichero principal mas parte `part-0001` y JSON de conversion |

## Arquitectura y entrenamiento

El artefacto no aporta entrenamiento propio: es una conversion del checkpoint oficial BF16 de Qwen/Qwen4-35B-A3B mediante la receta `qwen4_35b_a3b` del port NInfer. El modelo base es un MoE con 35B parametros totales y 3B activos por token, con atencion, capas GDN (gated delta network, segun la nomenclatura del autor), expertos compartidos y enrutados, hiper-conexiones con mixers `down`, `up` e `inject`, torre de vision y una capa MTP (multi-token prediction) oficial de Qwen. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion del paquete es de despliegue. La cuantizacion es selectiva por tipo de tensor: los expertos enrutados concentran el mayor volumen y se comprimen a Q4/Q5, mientras que atencion y proyecciones densas quedan en Q8 y el router, indexer y PLE se mantienen en BF16 para preservar el enrutamiento. La tabla de embeddings n-gram por capa (20,5 GiB) se mantiene en memoria host como mapeo de fichero de solo lectura, de modo que solo unos 20,6 GiB de pesos residen en la GPU. La decodificacion usa MTP con una cabeza de propuesta indexada sobre los 131.072 tokens mas frecuentes (Q4) y una cadena n-gram, lo que eleva el throughput de decode. La variante A8 habilita rutas de activacion int8 en las proyecciones Q8 de atencion y GDN y en los expertos enrutados, acelerando el prefill entre un 9 y un 17 % en prompts de 10K a 70K tokens sin cambiar el decode.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de vision incluida, que solo se carga con la flag `--vision`.
- Decodificacion especulativa con MTP oficial mas cabeza de propuesta indexada y cadena n-gram, con velocidades de decode reportadas de 292 tok/s en chat y 639 tok/s en una edicion de codigo de 8K.
- Manejo de contextos largos: hasta 106.496 tokens por defecto y 184.320 en la variante longctx; se verifico una respuesta correcta a un prompt needle de 159.825 tokens.
- Ejecucion en una sola RTX 4090 (sm_89, 24 GB) con unos 21 GiB de RAM host libre para la tabla n-gram (11,5 GiB en la variante lowram).
- Soporte de KV cache en host mediante la flag `--kv-host`.
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).

## Casos de uso

- Asistente de chat local en una workstation con RTX 4090: la variante por defecto ofrece decode de 292 tok/s en conversacion con MTP 3 y cadena n-gram, suficiente para interaccion fluida sin depender de la nube.
- Edicion de codigo asistida: con 639 tok/s en una edicion de codigo de 8K, el artefacto es adecuado para tareas de reescritura y parcheo de ficheros en un IDE local, siempre que se acepte la dependencia del runtime NInfer.
- Analisis de documentos largos: la variante longctx admite hasta 184.320 tokens de contexto y respondio correctamente a un needle de 159.825 tokens, lo que permite resumir o consultar informes extensos en una sola pasada.
- Procesamiento multimodal local: con `--vision` se carga la torre de vision para tareas image-text-to-text (descripcion de imagenes, preguntas sobre capturas o diagramas) sin salir del equipo.
- Prefill intensivo por lotes: la variante A8 acelera entre un 9 y un 17 % el prefill de prompts de 10K a 70K tokens, util para pipelines que ingieren documentos largos antes de generar.
- Despliegue en maquinas con RAM limitada: la variante lowram reduce la tabla n-gram a IQ4_NL, bajando el requisito de RAM host de 20,5 GiB a 11,5 GiB con un coste de perplexity de solo +0,03 %, adecuada para estaciones con 16-24 GB libres.
- Evaluacion e investigacion de tecnicas de decodificacion especulativa: el paquete expone MTP, cabeza de propuesta indexada y cadena n-gram con metricas de aceptacion, util para estudiar el equilibrio entre velocidad y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor indica explicitamente que no se ejecuto benchmark de tareas. Los unicos datos medidos son de perplexity en corpus rapido y de velocidad.

| Metrica | Default | A8 prefill | Longctx | Low RAM |
|---|---|---|---|---|
| Perplexity (corpus rapido) | 5,3381 / 5,3386 | 5,3423 (+0,08 %) | 5,3587 (+0,38 %) | 5,3403 (+0,03 %) |
| VRAM de pesos en GPU | ~20,6 GiB con MTP | igual | 1,16 GiB menos | igual |
| Contexto maximo (MTP 3 + cadena) | 106.496 | no disponible | 184.320 | no disponible |
| Contexto maximo (MTP 2, sin cadena) | no disponible | no disponible | 203.776 | no disponible |
| Prefill | referencia | +9 a +17 % (10K-70K tokens) | igual | igual |
| Decode en chat | no disponible | igual | igual | 292 tok/s |
| Decode en edicion de codigo 8K | no disponible | igual | igual | 639 tok/s |

## Requisitos de hardware

- GPU: una RTX 4090 (sm_89, 24 GB). El autor no documenta soporte en otras GPU.
- VRAM: unos 20,6 GiB de pesos en GPU con MTP en la variante por defecto; la variante longctx libera 1,16 GiB adicionales.
- RAM host: unos 21 GiB libres para la tabla n-gram en las variantes default, A8 y longctx; 11,5 GiB en la variante lowram. Alternativamente, almacenamiento rapido para el mapeo de fichero.
- Almacenamiento: cada variante ocupa 29,8 GiB en el fichero principal mas 10,2 GiB en `part-0001` (1,8 GiB en lowram); el repo completo suma 290,4 GB.
- Cabe en GPU consumer: si, especificamente en RTX 4090 de 24 GB; no se documenta en otras consumer.
- Opciones de despliegue: exclusivamente el repositorio JGamboa/ninfer-4090-windows (rama `main`). No carga en llama.cpp, vLLM ni Transformers.
- Latencia y throughput: decode de 292 tok/s en chat y 639 tok/s en edicion de codigo de 8K con la variante lowram (MTP 3 + cadena); prefill entre 9 y 17 % mas rapido en la variante A8 para prompts de 10K a 70K.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de tareas del modelo base Qwen4-35B-A3B ni de alternativas comparables, y el artefacto depende de un runtime propietario que impide una comparacion directa de despliegue con llama.cpp o vLLM.

## Limitaciones y advertencias

- Portabilidad nula: el fichero solo carga con JGamboa/ninfer-4090-windows (rama `main`); no funciona en llama.cpp, vLLM, Transformers ni otras builds de NInfer.
- La variante A8 requiere un checkout del repositorio con la ruta de prefill A8; las builds sin ella no fueron probadas con ese fichero.
- La variante lowram requiere un checkout con el kernel Q4 expert-down (integrado en `main`).
- La variante longctx usa Q4 en los bancos down de los expertos enrutados (excepto capas 34, 38 y 39), lo que puede alterar el texto greedy en empates cercanos.
- La variante A8 tambien puede diferir del default en texto greedy por empates cercanos; su perplexity sube un 0,08 %.
- Dependencia de memoria host: sin unos 21 GiB de RAM libre (o almacenamiento rapido) la variante por defecto no arranca; la lowram rebaja el requisito a 11,5 GiB.
- No se ejecutaron benchmarks de tareas; el rendimiento en MMLU, HumanEval o GSM8K no esta medido para este artefacto.
- Idiomas soportados no documentados en la ficha del artefacto.
- Sesgos y riesgo de alucinacion: no documentados especificamente para este artefacto; heredados del modelo base, sin datos disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero sujeta a las condiciones del modelo base Qwen4-35B-A3B.
- El repo incluye cuatro variantes que no deben mezclarse entre si; cada par principal mas `part-0001` es autocontenido.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/jgamboa/Qwen4-35B-A3B-NInfer-4090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime: https://github.com/JGamboa/ninfer-4090-windows
- Guia Qwen4 del runtime: https://github.com/JGamboa/ninfer-4090-windows/blob/main/docs/qwen4.md
