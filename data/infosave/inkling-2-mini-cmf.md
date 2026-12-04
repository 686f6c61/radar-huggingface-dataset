# infosave/Inkling-2-Mini-cmf

## Resumen

Inkling-2-Mini-cmf es un empaquetado cuantizado del modelo Inkling-2-Mini de Thinking Machines, un transformer con mezcla de expertos (MoE) de 26,4 mil millones de parametros totales y 3,4 mil millones activos por token, cuyos 12 niveles intermedios se ejecutan tres veces, lo que eleva el computo efectivo a 5,4 mil millones de parametros. Lo publica el usuario infosave como un unico fichero CMF de 15,12 GB que se ejecuta con cortiq, un motor de inferencia escrito en Rust sin Python ni frameworks de aprendizaje automatico.

El modelo resuelve el problema de desplegar un MoE de razonamiento y tool calling en hardware modesto: cabe entero en una tarjeta de 24 GB y, con gestion hibrida de expertos en memoria del host, funciona en una GPU de 12 GB. Incorpora el drafter DSpark del lanzamiento original para decodificacion especulativa, lo que acelera la generacion de codigo y JSON entre un 30 y un 43 por ciento en CUDA.

Es relevante ahora porque demuestra inferencia multiplataforma real (CUDA, Vulkan, DX12, Metal y CPU) sobre un unico fichero, con perplexity medida muy cercana a la de los pesos originales en f32 y con soporte de conversaciones y agentes de varios turnos mediante lectura incremental del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped-transformer); 12 niveles intermedios ejecutados 3 veces |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones por token; 5,4 mil millones efectivos por el bucle |
| Longitud de contexto | Hasta 32 768 tokens medidos (CMF_MAX_SEQ configurable, por ejemplo 16 384) |
| Tipos de cuantizacion | q4tp: 4 bits en expertos enrutados, atencion y matrices densas; cabeza en 8 bits; drafter en 8 bits; embeddings f16; routers, convoluciones y compuertas f32 |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero unico; el modelo base usa safetensors con expertos NVFP4 y MXFP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos en el que cada token activa 3,4 mil millones de parametros de los 26,4 mil millones totales. La innovacion estructural es el bucle: doce capas intermedias se aplican tres veces por token, de modo que el computo efectivo asciende a 5,4 mil millones de parametros activos. El lanzamiento original distribuye los expertos enrutados en NVFP4 (capas 0 a 19) y MXFP8 (capas 20 a 23).

Esta version CMF decodifica esos expertos y los recodifica en q4tp. La atencion, su compuerta de salida y las proyecciones de posicion relativa se redondean con GPTQ sobre 3 072 tokens de prosa, Rust y Python ajenos a los textos de evaluacion; la cabeza queda en 8 bits, el embedding en f16 y los routers, convoluciones, consultas de mezcla de bloques y compuertas de mensaje en f32. El drafter DSpark, incluido en el fichero, consta de tres capas densas que leen los estados ocultos del modelo en tres de sus 48 aplicaciones de capa y un cabezal recurrente que escribe hasta siete tokens por adelantado. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles, ruso y chino.
- Tool calling y function calling, con continuacion de turnos tras una llamada a herramienta leyendo solo lo nuevo del contexto.
- Razonamiento multi-paso y flujos de agente con contexto largo (hasta 32 768 tokens medidos).
- Generacion de codigo en Python y salida estructurada en JSON, con aceleracion especifica mediante decodificacion especulativa DSpark.
- Decodificacion especulativa integrada: el drafter propone hasta siete tokens que el modelo verifica en una sola llamada, con retroceso de los rechazados.
- Ejecucion multiplataforma: CUDA y Vulkan en NVIDIA, Vulkan/DX12 en AMD e Intel, Metal en Apple silicon y CPU.
- Gestion hibrida de expertos en memoria del host cuando la GPU es menor que el fichero, manteniendo en la tarjeta las capas densas, la cabeza y el drafter.
- No incluye torre de vision: el fichero solo contiene el modelo de lenguaje y el drafter.

## Casos de uso

- Asistentes de codigo en produccion: con 70,8 tok/s en una NVIDIA L4 sobre codigo Python y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones con latencia de segundos por respuesta.
- Generacion de JSON estructurado para APIs: la decodificacion DSpark alcanza 63,8 tok/s en JSON en la L4, lo que lo hace adecuado para rellenar esquemas, extraer entidades o producir respuestas validables por maquina.
- Agentes multi-turno con herramientas: tras una llamada a herramienta con 18 690 tokens en contexto, el siguiente paso se lee en 0,33 s en la L4 con CUDA y en 1,35 s en un MacBook Air M4, lo que permite bucles de agente agiles.
- Atencion al cliente automatizada: la ventana de hasta 32 768 tokens y la lectura incremental del contexto permiten conversaciones largas con historial extenso sin reprocesar todo el turno.
- Despliegue en estaciones de trabajo con GPU de consumo: en una RTX 3060 de 12 GB con 64 GB de RAM alcanza 63,3 tok/s de decodificacion y 1 175 tok/s de lectura de prompt de 4 096 tokens, suficiente para uso interactivo local.
- Procesamiento de documentos largos en ingles, ruso o chino: la lectura de un prompt de 32 768 tokens en 31,5 s en la L4 permite resumir, clasificar o extraer informacion de documentos extensos en esos tres idiomas.
- Inferencia en portatiles Apple silicon: 25,0 tok/s por Metal en un MacBook Air M4 de 24 GB y 10,3 tok/s en CPU, util para prototipado y demos sin GPU dedicada.
- Servicio de razonamiento en servidores con RTX PRO 6000 Blackwell: 220,1 tok/s en decodificacion simple y 279,9 tok/s en codigo con DSpark, apto para cargas de alta concurrencia.

## Benchmarks y rendimiento

| Metrica | Inkling-2-Mini-cmf (q4tp) | Referencia Transformers f32 |
|---|---:|---:|
| WikiText-2 perplexity (12 ventanas de 512 tokens) | 9,058 | 8,944 |
| WikiText-2 perplexity, ventanas de 4 096 tokens | 7,379 | 7,310 |
| Perplexity en Rust | 3,150 | 3,124 |
| Perplexity en Python | 2,864 | 2,851 |

Perplexity por backend, misma ventana de evaluacion:

| Backend | WikiText-2 ppl | Ventanas de 4 096 tokens |
|---|---:|---:|
| CUDA (NVIDIA L4) | 9,058 | 7,379 |
| Vulkan (NVIDIA L4) | 9,058 | 7,376 |
| Metal (Apple M4) | 9,052 | 7,377 |

Rendimiento medido:

| Escenario | Decodificacion | Lectura de prompt |
|---|---:|---:|
| NVIDIA L4, CUDA, 15,12 GB en tarjeta de 24 GB | 50,9 tok/s | 2 048 tokens en 1,30 s; 32 768 tokens en 31,5 s (39,1 tok/s despues) |
| NVIDIA L4, Vulkan | 35,4 tok/s | no disponible |
| RTX PRO 6000 Blackwell | 220,1 tok/s | 2 048 tokens en 0,15 s |
| MacBook Air M4 (24 GB), Metal | 25,0 tok/s | no disponible |
| MacBook Air M4, CPU | 10,3 tok/s | no disponible |
| RTX 3060 12 GB, expertos en host, CMF_MAX_SEQ=16384 | 63,3 tok/s | 4 096 tokens a 1 175 tok/s |
| CPU del host RTX 3060 (Core i9-11900K) | 7,2 tok/s | no disponible |

Decodificacion especulativa DSpark:

| Texto | L4 simple → DSpark | Aceleracion | RTX PRO 6000 simple → DSpark | Aceleracion | Borradores aceptados (L4) |
|---|---:|---:|---:|---:|---:|
| Codigo Python | 49,5 → 70,8 tok/s | x1,43 | 213,7 → 279,9 tok/s | x1,31 | 57 % |
| JSON | 49,2 → 63,8 tok/s | x1,30 | 214,8 → 298,2 tok/s | x1,39 | 48 % |
| Relato corto | 49,5 → 48,7 tok/s | x0,98 | no disponible | no disponible | 32 % |

## Requisitos de hardware

- VRAM: 15,12 GB para el fichero completo en tarjeta; medido en 15,9 GB de uso en la L4 con contexto de 32 768 tokens y en 11,2 GiB de 12 en la RTX 3060 con expertos en memoria del host.
- GPU recomendadas: NVIDIA L4, RTX PRO 6000 Blackwell, RTX 3060 de 12 GB (modo hibrido), Apple M4 de 24 GB; cualquier GPU NVIDIA con CUDA o Vulkan, AMD e Intel con Vulkan/DX12 y Apple silicon con Metal.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con gestion hibrida de expertos; en 24 GB entra completo.
- Opciones de despliegue: motor cortiq (cortiq-cli con features cuda, Vulkan, Metal o CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Variables de configuracion: CMF_GPU, CMF_MAX_SEQ, CMF_GPU_VRAM_MB, CMF_HYB_HOST_EXPERTS y CMF_INKLING_SPEC.
- Latencia y throughput: ver tabla de benchmarks; el paso tras una llamada a herramienta con 18 690 tokens en contexto tarda 0,33 s en la L4 con CUDA y 1,35 s en el M4.
- Memoria del host: el desbordamiento de expertos se rechaza si supera las tres cuartas partes de la memoria libre del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor de inferencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-cmf (q4tp) | 26,4 B totales, 3,4 B activos | 32 768 tokens medidos | Apache 2.0 | cortiq (Rust) | Fichero unico de 15,12 GB, drafter DSpark incluido |
| Inkling-2-Mini (original) | 26,4 B totales, 3,4 B activos | no disponible | Apache 2.0 | Transformers (PR #51050) | Expertos NVFP4/MXFP8, 19,53 GB en f32 decodificado |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo cubre ingles, ruso y chino; no hay soporte declarado de castellano.
- No incluye torre de vision, pese a que el modelo base podria tenerla: el fichero contiene unicamente el modelo de lenguaje y el drafter.
- La cuantizacion q4tp introduce una perdida medible de calidad: perplexity de 9,058 frente a 8,944 en f32 sobre WikiText-2, y 7,379 frente a 7,310 en ventanas de 4 096 tokens.
- La decodificacion especulativa solo se ejecuta en CUDA y con decodificacion codiciosa (--greedy o temperatura 0); en texto poco predecible puede no aportar ganancia (x0,98 en relato corto en la L4).
- El modo hibrido de expertos en memoria del host depende del ancho de banda del bus PCIe y del rendimiento de la CPU; el mismo fichero en la CPU del host cae a 7,2 tok/s.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factual en la informacion disponible.
- Requiere cortiq 0.9.24 o posterior; no hay soporte documentado para otros motores de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Inkling-2-Mini-cmf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio CMF y binarios de cortiq: https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Pull request de Transformers para las capas del modelo base: transformers PR #51050
