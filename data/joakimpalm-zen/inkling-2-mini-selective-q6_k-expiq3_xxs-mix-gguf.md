# Joakimpalm-Zen/Inkling-2-Mini-selective-Q6_K-expIQ3_XXS-mix-GGUF

## Resumen

Inkling-2-Mini-selective-Q6_K-expIQ3_XXS-mix es una cuantizacion GGUF de precision selectiva del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por el desarrollador independiente Joakimpalm-Zen bajo licencia Apache 2.0. No es un modelo nuevo, sino un artefacto de inferencia optimizado: parte de los pesos del modelo base (26.070.387.712 parametros, arquitectura MoE con bucles) y los recomprime para que quepan y funcionen en una GPU de consumo de 16 GB con una ventana de contexto de 102.400 tokens.

La innovacion principal es el esquema de cuantizacion mixta: mantiene intactos los 128 expertos de cada capa y los stacks `down` en NVFP4 del editor original en las capas 0 a 19, mientras que los 24 stacks `gate_up` se comprimen a 3 bits IQ3_XXS con escalas elegidas segun la salida real de cada experto, no con la regla de redondeo estandar. El resultado es un fichero de 12,22 GB que, segun el autor, alcanza un KLD medio de 0,01763 y un top-1 cualificado por margen del 99,42% frente a la referencia float32 en su puerta de validacion de 8 documentos.

Es relevante ahora porque demuestra que un MoE de 26B con contexto largo puede servirse en hardware de gama alta de consumo con perdida de fidelidad medida y acotada, algo que hasta hace poco requeria GPUs de centro de datos. El fichero esta pensado para el runner propio del autor (Xyntetik Runner 1.24.0 o superior) y tambien carga en llama.cpp, lo que facilita su evaluacion sin infraestructura especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE): 24 capas, 48 aplicaciones, capas 6 a 17 repetidas 3 veces, 128 expertos por capa, 8 activos |
| Parametros totales | 26.070.387.712 (26,07B) |
| Parametros activos | 8 de 128 expertos por capa (no se especifica el total activo en la informacion disponible) |
| Longitud de contexto | 102.400 tokens (ruta CUDA con Runner 1.24.0) |
| Tipos de cuantizacion | Mixta selectiva: IQ3_XXS en los 24 stacks `gate_up`; NVFP4 original byte a byte en stacks `down` de capas 0-19; resto segun plan de mezcla Q6_K/expIQ3_XXS (detalle completo no disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12.224.115.776 bytes, 12,22 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE con bucles: 24 capas fisicas que se aplican 48 veces, con las capas 6 a 17 repetidas tres veces cada una, y 128 expertos por capa de los que se activan 8. Esta estructura reduce el coste de memoria frente a un transformer denso equivalente manteniendo capacidad expresiva. El fichero aqui descrito no reentrena el modelo: es una recompresion de los pesos del editor, obtenida a traves de la version GGUF de unsloth (`Inkling-2-Mini-UD-Q8_K_XL.gguf`), que a su vez reproduce los pesos del editor bit a bit.

El proceso de cuantizacion tiene tres etapas segun la model card. La etapa 1 es un comando de Xyntetik Runner que usa un `plan.json` y una matriz de importancia (no publicada, solo su sha256). Las etapas 2 y 3, que incluyen la seleccion de codigos y escalas de bloque de los expertos `gate_up` contra sus salidas reales, estan descritas pero su codigo no es publico todavia. Por tanto, el fichero no es reconstruible byte a byte con material publico. La validacion reportada incluye comprobaciones de tokenizador (0/721 y 0/1 diferencias), conformidad de plantilla (37/37) y protocolo de herramientas (6/6 en CPU y CUDA).

## Capacidades

- Generacion de texto conversacional y continuacion de texto sin formato.
- Razonamiento multi-paso y soporte de agentes, segun la validacion del protocolo de herramientas (6/6 PASS).
- Tool calling / function calling: la model card reporta conformidad de plantilla y protocolo de herramientas verificada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Modo texto unicamente: el fichero no incluye la torre de vision del modelo base.
- Contexto largo de hasta 102.400 tokens en la ruta CUDA del runner.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia, aunque no se detalla.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a su ventana de 102.400 tokens, adecuado para analisis de contratos o expedientes completos en una sola sesion.
- Agentes con herramientas en produccion: la validacion 6/6 del protocolo de herramientas permite integrarlo en pipelines de agentes que invocan APIs, consultan bases de datos o ejecutan comandos, con la salvedad de usar el runner compatible.
- Generacion y revision de codigo en local: al caber en una GPU de 16 GB, un equipo de desarrollo puede desplegarlo en una estacion de trabajo para autocompletado, revision de parches y explicacion de codigo sin enviar datos a la nube.
- Procesamiento de documentacion tecnica: resumen y extraccion de informacion de manuales o repositorios largos, aprovechando el contexto extendido y el caracter MoE para mantener throughput razonable.
- Prototipado de aplicaciones de IA en hardware de consumo: investigadores sin acceso a A100/H100 pueden evaluar el comportamiento de un MoE de 26B con cuantizacion agresiva y medir el impacto en calidad con las tablas de fidelidad publicadas.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutarse en local, encaja en organizaciones que no pueden usar APIs externas por compliance.
- Evaluacion comparativa de tecnicas de cuantizacion: el fichero sirve como referencia reproducible (con las limitaciones de reconstruccion) para estudiar precision selectiva por experto frente a cuantizacion uniforme.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), sino metricas de fidelidad frente a la referencia float32 y comparaciones de velocidad. Se reproducen tal cual:

| Metrica | Texto bruto | Chat |
|---|---|---|
| Top-1 simple (1.991 posiciones) | 92,92% | 95,73% |
| KLD medio | 0,0326 | 0,0199 |
| Top-1 cualificado por margen (>0,5 nats) | 98,94% | 99,15% |

| Metrica | Puerta sellada de 8 documentos (20.792 posiciones) |
|---|---|
| Top-1 simple | 93,56% (19.453) |
| KLD medio | 0,01763 |
| Top-1 cualificado por margen | 99,42% (14.827 de 14.914) |

| Comparacion | Resultado |
|---|---|
| Frente a `unsloth/Inkling-2-Mini-UD-IQ3_XXS.gguf` (tamano mas cercano) | R = 0,7607 [0,7436; 0,7787], gana en 8 de 8 documentos |
| Frente a 15 ficheros comparados | No gana a 8 de ellos, todos de mayor tamano |
| Frente al fichero propio de 14,30 GB | R = 2,1288 [2,0660; 2,1919] |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,22 GB de pesos mas cache K/V; el autor indica que esta disenado para ejecutarse entero en una tarjeta CUDA de 16 GB con contexto de 102.400 tokens (la cache K/V en float32 a esa longitud puede consumir varios GB adicionales, por lo que el margen es ajustado).
- GPU recomendadas: tarjetas CUDA de 16 GB o mas (por ejemplo, RTX 4080/4090, A4000, L4). Para contexto completo de 102.400 tokens se recomienda 24 GB o mas para evitar offloading.
- Cabe en GPU de consumo: si, en modelos de 16 GB como RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080 y RTX 4090, siempre que se acepte el limite de contexto o se reduzca la cache K/V.
- Opciones de despliegue: Xyntetik Runner 1.24.0 o superior (ruta CUDA opt-in con `RUNNER_INKLING2_CUDA=1`); llama.cpp verificado en `b12921` (commit `08dc1cea9`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: la model card menciona una tabla de velocidad comparada con llama.cpp, pero no se incluyen cifras concretas en la informacion proporcionada; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-selective-Q6_K-expIQ3_XXS-mix (este) | 26,07B (MoE, 8 activos) | 102.400 | Mixta selectiva, 12,22 GB | Apache 2.0 | Hugging Face, 458 descargas |
| unsloth/Inkling-2-Mini-UD-IQ3_XXS | 26,07B (MoE) | no disponible | IQ3_XXS uniforme | Apache 2.0 (heredada) | Hugging Face |
| Fichero propio del autor de 14,30 GB | 26,07B (MoE) | no disponible | Mayor precision | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base, thinkingmachines) | 26,07B (MoE) | no disponible | Float32 / NVFP4 | Apache 2.0 | Hugging Face |

La comparacion cuantitativa disponible es la ratio R de fidelidad frente al fichero de unsloth (R = 0,7607, favorable a este fichero en 8 de 8 documentos) y frente al fichero propio de 14,30 GB (R = 2,1288, desfavorable, esperable por la mayor precision de este ultimo). No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es el modelo del editor: es una cuantizacion de terceros; los resultados pueden diferir de los del modelo base original.
- Solo texto: no incluye la torre de vision del modelo base.
- Perdida de fidelidad medible: top-1 simple del 93,56% y KLD medio de 0,01763 en la puerta sellada; en tareas sensibles a la precision (matematicas exactas, codigo con sintaxis estricta) la degradacion puede ser mayor que la media.
- Reconstruccion no reproducible: las etapas 2 y 3 del proceso no tienen codigo publico y la matriz de importancia solo se publica como sha256; no se puede regenerar el fichero byte a byte desde material publico.
- Dependencia de runner: el rendimiento y la fidelidad declarados se miden con Xyntetik Runner 1.24.0; en llama.cpp u otros motores el comportamiento puede variar.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; no se debe asumir un rendimiento uniforme fuera del ingles.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion agresiva de los expertos `gate_up` puede incrementarlo en dominios poco representados en la matriz de importancia.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las herramientas del runner deben verificarse por separado; el aviso de la model card sobre el contenido citado no constituye una garantia juridica.
- Contexto de 102.400 tokens solo garantizado en la ruta CUDA del runner; en otras configuraciones el limite efectivo puede ser menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Inkling-2-Mini-selective-Q6_K-expIQ3_XXS-mix-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio del runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Registro de admision: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/compat-reports/inkling2-mini-selective-q6_k-expiq3_xxs-mix-2026-12-08/README.md
- Fila en el roster de soporte: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md#inkling-2-mini-selective-q6_k-expiq3_xxs-mix
- Coleccion Runner Releases: https://huggingface.co/collections/Joakimpalm-Zen/runner-releases-6aa98baaed03bba0e8a561ae
- Coleccion Pruning and Quantization Frontiers: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-pruning-and-quantization-frontiers-6aa98badc3307048c060ebe2
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Solicitud de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Reporte de resultados: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
