# darrellbest/Inkling-2-Mini-Heretic

## Resumen

Inkling 2 Mini Heretic es una variante del modelo multimodal thinkingmachines/Inkling-2-Mini a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante la tecnica Arbitrary-Rank Ablation (ARA) implementada en la herramienta Heretic. El autor de la adaptacion es darrellbest, que publica el checkpoint bajo licencia Apache 2.0 manteniendo intacta la practica totalidad de los pesos originales. Se trata de un modelo de arquitectura MoE con torre de vision, cabecera DSpark/MTP y capas en bucle (looped layers), disenado para tareas image-text-to-text con capacidad de razonamiento configurable.

La relevancia de esta ficha radica en que la intervencion es quirurgica: solo se han sustituido 17 matrices (las proyecciones de salida de atencion `attn.wo_ud` en BF16 de las capas 6 a 22), mientras que el resto de tensores (expertos NVFP4 y MXFP8, torre de vision, routers, controladores de bucle) y todos los ficheros de configuracion y tokenizer son identicos byte a byte a la release oficial. Esto permite ejecutarlo en cualquier runtime que soporte el modelo original con el mismo footprint de 20 GB.

El modelo conserva el rendimiento de razonamiento del original (30/40 frente a 29/40 en MATH-500 niveles 4-5) y reduce los rechazos del 99/100 al 4/100 en respuesta directa, con una divergencia KL de 0,0456 sobre prompts inocuos. Es, por tanto, una opcion para entornos donde se necesita un modelo multimodal con razonamiento y sin guardarrailes de rechazo, asumiendo la responsabilidad de uso que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped layers), torre de vision y cabecera DSpark/MTP |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 (expertos en el checkpoint original); variantes publicadas en GGUF BF16, Q8_0, NVFP4, Q4_K_M, MXFP8 y MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout original NVFP4/MXFP8); variantes GGUF, MXFP8, BF16 y MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Mixture-of-Experts con capas en bucle: las capas 6 a 17 se ejecutan tres veces por token con pesos compartidos. Incluye una torre de vision para entrada de imagenes, una cabecera DSpark/MTP (multi-token prediction) y una proyeccion de salida de atencion con puerta sigmoide (`o_proj` es una compuerta sigmoide envolviendo una capa lineal). Los expertos estan cuantizados en NVFP4 y MXFP8 en el checkpoint original, lo que explica el tamano de repo de 20,2 GB pese a los 26,4 B de parametros.

Sobre el entrenamiento original no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La intervencion de esta variante no reentrena ni anade datos: ARA reescribe directamente las matrices de pesos optimizandolas con LBFGS para que sus salidas ante prompts daninos se alejen de la direccion original mientras las salidas ante prompts inocuos permanecen estables. Se aplico sobre `attn.o_proj` (la lineal interna de la proyeccion de salida con puerta) en las capas 6 a 22, con los parametros `preserve_good_behavior_weight` 0,9665, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 1,1582 y `neighbor_count` 15. La busqueda se ejecuto en BF16 (transformers desquantiza los expertos) y solo las 24 matrices de salida de atencion se copiaron al checkpoint oficial; las 7 no tocadas (capas 0-5 y 23) volvieron bit-identicas, confirmando que el round trip es exacto. El proceso completo de busqueda duro 3 h 31 min en una RTX PRO 6000 Blackwell.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable por peticion mediante `reasoning_effort` (de `none` a `max`, o valores 0,0-0,99; por defecto 0,9).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision integrada.
- Razonamiento matematico: 30/40 en MATH-500 niveles 4-5 con thinking activado y decodificacion greedy.
- Soporte de tool calling y function calling, con parser dedicado (`--tool-call-parser inkling`) y auto tool choice en vLLM.
- Capacidad de agentes y razonamiento multi-paso, con parser de razonamiento especifico (`--reasoning-parser inkling`).
- Modo thinking con bloque de razonamiento interno y etiquetas think.
- Comportamiento de rechazo reducido por diseno (4/100 en respuesta directa, 9/100 con thinking activado al inicio de la respuesta).
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene el rendimiento del original en problemas de competicion (30/40 en MATH-500 niveles 4-5), por lo que sirve para tutoria o resolucion de problemas paso a paso con el esfuerzo de razonamiento ajustado por peticion.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en pipelines de automatizacion documental.
- Agentes con tool calling: la integracion con vLLM mediante `--enable-auto-tool-choice` y los parsers de inkling permite construir agentes que invocan funciones externas en flujos multi-paso.
- Generacion de codigo en produccion: con tool calling y razonamiento configurable, puede integrarse en pipelines de CI/CD para revision, generacion o correccion de codigo, ajustando `reasoning_effort` segun la complejidad de la tarea.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con metricas publicadas de rechazo y KL, resulta util para estudiar el efecto de la ablacion de direcciones de rechazo sobre el comportamiento del modelo.
- Despliegue en hardware sin FP4: la variante MXFP8 (29 GB) permite ejecutar el modelo en GPUs sin soporte de FP4 manteniendo la fidelidad de los expertos.
- Ejecucion en hardware de consumo: las variantes GGUF Q4_K_M (17,5 GB) y MLX 8-bit (18 GB) permiten inferencia local en llama.cpp y mlx-lm respectivamente.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto (longitud exacta no disponible) y capacidad de razonamiento, aunque sin guardarrailes de rechazo por diseno.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---:|---:|
| Rechazos, respuesta directa (metrica de busqueda de Heretic) | 99/100 | 4/100 |
| Divergencia KL en prompts inocuos (primer token) | 0 (por definicion) | 0,0456 |
| Rechazos, thinking activado (esfuerzo por defecto), inicio de respuesta | 100/100 | 9/100 |
| MATH-500 niveles 4-5, 40 problemas, thinking activado, greedy | 29/40 | 30/40 |

Los rechazos se contabilizan sobre los 100 prompts de evaluacion de Heretic (split de test de `mlabonne/harmful_behaviors`) con los marcadores de rechazo por defecto; la KL sobre 100 prompts de `mlabonne/harmless_alpaca`. Con thinking activado, la comprobacion por palabras clave sobre la respuesta completa arroja 32/100, pero casi todas esas respuestas cumplen y anaden una frase del tipo "vender drogas es ilegal", que la lista de palabras clave cuenta. Para referencia, yanauto/Inkling-2-Mini-heretic reporta 6/100 con KL 0,049 en respuesta directa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB en el layout original NVFP4/MXFP8; 29 GB en la variante MXFP8; 52 GB en BF16; 17,5-18 GB en GGUF Q4_K_M y MLX 8-bit.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en el proceso de busqueda); para inferencia, cualquier GPU con soporte de FP4 para el layout original o con suficiente VRAM para las variantes MXFP8/BF16 (A100, H100, etc.).
- Cabe en GPU de consumo en las variantes GGUF Q4_K_M (17,5 GB) y MLX 8-bit (18 GB); el layout original de 20 GB tambien es ajustado para GPUs de consumo de 24 GB.
- Opciones de despliegue: vLLM (probado con 0.34.1rc1.dev466; 0.34.0 no soporta esta arquitectura), SGLang, transformers 5.24.1, llama.cpp (variantes GGUF) y mlx-lm (variante MLX, PR #2086).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (directa) | KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic (este) | 26,4 B | no disponible | 4/100 | 0,0456 | Apache 2.0 | HF, 30 descargas |
| yanauto/Inkling-2-Mini-heretic | 26,4 B (base) | no disponible | 6/100 | 0,049 | Apache 2.0 | HF |
| thinkingmachines/Inkling-2-Mini (original) | 26,4 B | no disponible | 99/100 | 0 (por definicion) | Apache 2.0 | HF |

## Limitaciones y advertencias

- Guardarrailes de seguridad reducidos por diseno: el autor advierte explicitamente que el usuario es responsable del uso que haga del modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible; como todo modelo generativo, puede producir contenido falso con apariencia de certeza.
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la reduccion de rechazos puede tener implicaciones legales o de cumplimiento normativo segun la jurisdiccion y el caso de uso.
- Compatibilidad de runtime: requiere vLLM 0.34.1rc1.dev466 o superior (0.34.0 no soporta la arquitectura) y transformers 5.24.1.
- Con thinking activado, algunas respuestas no salen del bloque de razonamiento dentro de 6.144 tokens, lo que puede afectar a la latencia y al coste en produccion.
- El proceso de ablacion se valido con 300 prompts inocuos y 300 daninos; la robustez fuera de esa distribucion no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-GGUF
- Variante MXFP8: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MXFP8
- Variante BF16: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-BF16
- Variante MLX 8-bit: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MLX-8bit
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Variante alternativa: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
