# Belluxx/Inkling-2-Mini-pi-adapted-GGUF

## Resumen

Inkling-2-Mini-pi-adapted es un ajuste fino del modelo multimodal Inkling-2-Mini orientado especificamente al agente de programacion pi (desarrollado por earendil-works). El modelo base, publicado por harness-hub, ha sido adaptado mediante LoRA para funcionar como nucleo de razonamiento y generacion de codigo dentro del arnes (harness) de pi, y esta version concreta, publicada por el usuario Belluxx, ofrece los pesos en formato GGUF listos para su uso con llama.cpp.

El modelo conserva la naturaleza image-text-to-text del original: acepta entradas de imagen y texto y genera texto, lo que lo habilita tanto para tareas de codigo como para comprension de capturas de pantalla, diagramas o documentacion visual. Con 26.070.390.272 parametros totales (aproximadamente 26 mil millones), se situa en la gama media-alta de modelos abiertos, con una ventana de contexto que la configuracion de ejemplo de llama-server fija en 131.072 tokens.

La relevancia de esta ficha reside en su enfoque practico: no es un modelo generalista, sino un adaptador de arnes (harness-adapter) afinado para un agente concreto, con un proceso de cuantizacion documentado de forma inusualmente rigurosa (preservacion de pesos de expertos en NVFP4, entradas a 8 bits, LoRA fusionada en 32 bits y almacenada en 16 bits) y con metricas de divergencia KL frente al modelo sin cuantizar. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de la arquitectura interna no disponibles |
| Parametros totales | 26.070.390.272 (aproximadamente 26 mil millones) |
| Parametros activos | no disponible (no se confirma que sea MoE; la model card menciona "expert weights", lo que sugiere componentes tipo mezcla de expertos, pero sin cifra de parametros activos) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de ejecucion con `-c 131072`) |
| Tipos de cuantizacion | NVFP4 (pesos de expertos, copiados sin cambios desde el original), BF16 y Q8_0 para el resto de pesos; entradas a los expertos a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos variantes: NVFP4-BF16 de 19,0 GB y NVFP4-Q8_0 de 18,1 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su caracter multimodal (image-text-to-text) y de la mencion a "expert weights" almacenados en 4 bits (NVFP4), lo que apunta a una estructura con componentes de mezcla de expertos o al menos a matrices de expertos diferenciadas. El ajuste fino se realizo mediante LoRA sobre el modelo Inkling-2-Mini original, con el adaptador entrenado para el agente de codigo pi y fusionado en los pesos publicados. La model card indica que el adaptador se entreno con el esfuerzo de razonamiento por defecto en "high", por lo que se recomienda mantener ese valor en produccion.

El proceso de cuantizacion de esta publicacion es el elemento tecnico mas destacado. Los pesos de los expertos se copian sin modificar desde el original en NVFP4, evitando la perdida de precision que introduciria descomprimirlos y recuantizarlos. Las entradas a los expertos se mantienen a 8 bits mediante el parametro `general.tensor_extra.prec_a4`, que desactiva el redondeo a 4 bits que llama.cpp aplica por defecto en GPUs NVIDIA al procesar prompts, sin coste de velocidad. La LoRA se fusiona en 32 bits y se almacena en 16 bits. Las dos variantes se diferencian en los pesos restantes (atencion, embeddings y capa de salida): 16 bits en el archivo de 19,0 GB y 8 bits en el de 18,1 GB. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (por defecto en esfuerzo "high", tal como se entreno el adaptador).
- Generacion y edicion de codigo en el contexto de un agente de programacion (pi), incluyendo tareas de refactorizacion, correccion de errores y escritura de pruebas.
- Comprension de imagenes: al ser un modelo image-text-to-text, puede procesar capturas de pantalla, diagramas, documentacion visual y figuras.
- Soporte de tool calling y function calling, implicito en su diseno como adaptador de arnes para agentes.
- Razonamiento agentico multi-paso dentro de un bucle de agente (planificacion, ejecucion de herramientas, observacion y correccion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Integracion con decodificacion especulativa mediante el drafter DSpark, referenciado en la model card a traves de los archivos de unsloth/Inkling-2-Mini-GGUF.

## Casos de uso

- Agente de programacion autonomo: el modelo se integra en el arnes pi para resolver tareas de codigo de varios pasos, leyendo el repositorio, planificando cambios, editando archivos y ejecutando pruebas. Su contexto de 131.072 tokens permite mantener en memoria varios archivos y el historial completo de la sesion.
- Revision de codigo asistida por imagen: al aceptar entradas de imagen, puede analizar capturas de pantalla de interfaces, diagramas de arquitectura o resultados de CI representados graficamente, y generar comentarios o parches a partir de ellos.
- Automatizacion de tareas de desarrollo en pipelines de CI/CD: mediante tool calling, el modelo puede invocar comandos, consultar APIs y encadenar acciones dentro de un flujo de integracion continua, con la ventaja de que los pesos GGUF se despliegan en infraestructura propia.
- Asistente de documentacion tecnica: generacion de guias, comentarios de codigo y explicaciones a partir de fragmentos de codigo y diagramas, aprovechando la ventana de contexto larga para procesar documentacion extensa de una sola pasada.
- Analisis de errores en produccion: dado un volcado de logs, una traza de pila y una captura del panel de monitorizacion, el modelo puede correlacionar la informacion y proponer una causa raiz y una correccion.
- Despliegue local en estaciones de trabajo de desarrollo: las variantes de 18,1 y 19,0 GB permiten ejecutar el modelo en una GPU de consumo con suficiente VRAM, ofreciendo un asistente de codigo privado sin enviar codigo a servicios externos.
- Prototipado de agentes con llama.cpp: al estar empaquetado en GGUF y requerir llama.cpp b12611 o posterior, sirve como banco de pruebas para evaluar comportamiento agentico y tool calling en entornos embebidos o sin dependencias de frameworks pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye, en cambio, mediciones de fidelidad de la cuantizacion sobre 24 sesiones de pi con 178.000 tokens generados:

| Archivo | Tamano | Mismo token superior | Divergencia KL | Ajuste fino conservado |
|---|---|---|---|---|
| NVFP4-BF16 (esta publicacion) | 19,0 GB | 99,95% | 0,00001 | 100% (99-100) |
| NVFP4-Q8_0 (esta publicacion) | 18,1 GB | 98,60% | 0,0027 | 97% (89-100) |
| metazero NVFP4 | 17,6 GB | 98,50% | 0,0031 | 96% (87-100) |
| harness-hub Q8_0 | 27,8 GB | 98,48% | 0,0032 | 95% (86-100) |
| metazero UD-Q8_K_XL | 22,4 GB | 98,48% | 0,0031 | 94% (85-100) |
| netprojects Q6_K | 23,5 GB | 98,21% | 0,0040 | 72% (63-82) |
| netprojects Q5_K_M | 19,9 GB | 97,79% | 0,0056 | 35% (21-46) |
| Modelo base sin adaptador | no aplica | 97,59% | 0,0070 | 0% |

La metrica "ajuste fino conservado" cuantifica cuanto mejor predice la cuantizacion los tokens que escribio el modelo afinado frente al modelo base; 100% corresponde al modelo afinado sin cuantizar y 0% al modelo base. Los intervalos del 95% se indican entre parentesis.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19-20 GB para la variante NVFP4-BF16 y 18-19 GB para la variante NVFP4-Q8_0, incluyendo overhead de contexto. Con contexto completo de 131.072 tokens la cache KV incrementa sustancialmente el consumo, por lo que conviene reservar margen adicional.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para produccion con contexto largo. La model card menciona explicitamente GPUs NVIDIA como plataforma de destino de la cuantizacion NVFP4.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar cualquiera de las dos variantes, aunque con contexto reducido respecto al maximo; una RTX 3090 (24 GB) es igualmente viable. GPUs de 16 GB no son suficientes para estos archivos.
- Opciones de despliegue: llama.cpp (llama-server) en version b12611 o posterior, con `--jinja -ngl 99`. Para imagenes y decodificacion especulativa con el drafter DSpark se remite a los archivos de unsloth/Inkling-2-Mini-GGUF. Compatibilidad con vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.0`, manteniendo el esfuerzo de razonamiento en "high".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (esta publicacion) | 26,07 mil millones | 131.072 tokens | GGUF NVFP4 | Apache 2.0 | Ajuste fino para el agente pi, multimodal, fidelidad de cuantizacion medida |
| Inkling-2-Mini-pi-adapted (harness-hub, Q8_0) | 26,07 mil millones | no disponible | GGUF Q8_0 (27,8 GB) | Apache 2.0 | Misma adaptacion sin el esquema NVFP4; mayor tamano y menor fidelidad medida (95%) |
| metazero NVFP4 (mismo modelo base) | 26,07 mil millones | no disponible | GGUF NVFP4 (17,6 GB) | Apache 2.0 | Cuantizacion alternativa mas pequena; fidelidad del 96% |
| netprojects Q5_K_M (mismo modelo base) | 26,07 mil millones | no disponible | GGUF Q5_K_M (19,9 GB) | Apache 2.0 | Fidelidad muy degradada (35%), no recomendada para uso agentico |

No se dispone de informacion sobre modelos de otros desarrolladores con los que comparar directamente en terminos de rendimiento en benchmarks.

## Limitaciones y advertencias

- No se han publicado resultados en benchmarks estandar, por lo que el rendimiento en tareas como HumanEval o MMLU no puede verificarse de forma independiente.
- El modelo esta especializado para el agente pi; su comportamiento fuera de ese arnes puede degradarse respecto al modelo base, y el ajuste fino puede haber estrechado su distribucion de respuestas.
- La model card advierte de mantener el esfuerzo de razonamiento en "high"; cambiarlo puede alejar el comportamiento del regimen de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cabe esperar los sesgos heredados del corpus de entrenamiento del modelo base, no documentados.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de codigo, puede producir APIs o funciones inexistentes, por lo que requiere verificacion en produccion.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador de harness-hub deben cumplir sus propias condiciones, no verificadas en esta ficha.
- Requiere llama.cpp b12611 o posterior; versiones anteriores pueden no interpretar correctamente el parametro `general.tensor_extra.prec_a4`.
- La cuantizacion NVFP4 esta orientada a GPUs NVIDIA; en otras plataformas el comportamiento y el rendimiento pueden diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Belluxx/Inkling-2-Mini-pi-adapted-GGUF
- Modelo base del ajuste: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Repositorio del agente pi: https://github.com/earendil-works/pi
- GGUF alternativos con soporte de imagenes y drafter DSpark: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
