# Belluxx/Inkling-2-Mini-pi-adapted-GGUF

## Resumen

Inkling-2-Mini-pi-adapted es un ajuste fino (fine-tune) del modelo multimodal Inkling-2-Mini, especializado en el agente de programación pi (earendil-works/pi). El repositorio que nos ocupa, publicado por el usuario Belluxx, distribuye ese modelo base ya adaptado en formato GGUF para su uso con llama.cpp, con el adaptador LoRA ya fusionado en los pesos. El modelo base procede de harness-hub/Inkling-2-Mini-pi-adapted y conserva la licencia Apache 2.0.

Se trata de un modelo de 26.070.390.272 parámetros (aproximadamente 26 mil millones) que procesa texto e imágenes (pipeline image-text-to-text), orientado a tareas de agente conversacional y de codigo. La relevancia de esta publicacion concreta reside en la estrategia de cuantizacion: en lugar de recuantizar los pesos de los expertos (que el modelo original ya entrega en 4 bits NVFP4), el autor los copia sin modificar y mantiene las entradas a los expertos en 8 bits, lo que segun sus mediciones preserva el ajuste fino practicamente intacto (100% en la variante BF16) con un tamano de archivo de 20,0 GB.

El contexto declarado en el comando de ejemplo es de 131.072 tokens (128k), con una ventana de razonamiento por defecto en nivel "high". El modelo esta pensado para ejecutarse en llama.cpp (build b12611 o posterior) y emplea un esquema de decodificacion con drafter especulativo (DSpark), cuyos archivos se remiten a otro repositorio (unsloth/Inkling-2-Mini-GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); pesos de expertos en formato NVFP4 (4 bits) segun la model card |
| Parametros totales | 26.070.390.272 (aprox. 26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128k) en el ejemplo de ejecucion |
| Tipos de cuantizacion | NVFP4 con capas no-experto en BF16 (20,0 GB) y NVFP4 con capas no-experto en Q8_0 (18,1 GB); entradas a expertos en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que Inkling-2-Mini entrega los pesos de los expertos en 4 bits (NVFP4), lo que sugiere un diseno con componentes tipo mezcla de expertos (MoE) o al menos con matrices de expertos separadas. El ajuste fino se realizo mediante LoRA sobre el modelo base y, en esta distribucion GGUF, el adaptador ya esta fusionado en los pesos, calculado en 32 bits durante la fusion. El modelo base es harness-hub/Inkling-2-Mini-pi-adapted, un fine-tune de Inkling-2-Mini para el agente de programacion pi.

El proceso de cuantizacion de este repositorio es la innovacion tecnica destacable: los pesos de los expertos se copian sin cambios (desempaquetarlos y recuantizarlos aumentaria el tamano y reduciria la precision), las entradas a los expertos se mantienen en 8 bits mediante el flag `general.tensor_extra.prec_a4`, que evita el redondeo a 4 bits que llama.cpp aplica por defecto en GPUs NVIDIA al procesar prompts (sin coste de velocidad), y la fusion del LoRA se hace en 32 bits. Las dos variantes solo difieren en los pesos restantes (atencion, embeddings y capa de salida): 16 bits en el archivo de 20,0 GB y 8 bits en el de 18,1 GB. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tag "conversational").
- Procesamiento de imagenes junto con texto (entrada multimodal); para imagenes se remite a los archivos de unsloth/Inkling-2-Mini-GGUF.
- Uso como agente de codificacion: el modelo esta ajustado especificamente para el agente pi (earendil-works/pi), lo que incluye flujos de trabajo de agente y edicion de codigo.
- Razonamiento con nivel de esfuerzo configurable; el adaptador fue entrenado con el nivel por defecto "high".
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp mediante plantilla Jinja (`--jinja`).
- Decodificacion especulativa mediante el drafter DSpark (archivos en el repositorio de unsloth).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agente de programacion automatizado: integrado en el flujo del agente pi, el modelo puede ejecutar tareas de edicion y generacion de codigo en un bucle de agente, aprovechando el ajuste fino especifico y el nivel de razonamiento alto con el que fue entrenado.
- Asistente de codigo en local: con 20,0 GB en la variante BF16 y 18,1 GB en Q8_0, puede desplegarse en una estacion de trabajo con GPU de 24 GB o mas mediante llama-server, manteniendo los datos del codigo en la maquina.
- Automatizacion de sesiones de desarrollo largas: la ventana de 131.072 tokens permite mantener el contexto de repositorios o sesiones de agente extensas sin truncar el historial.
- Procesamiento de documentacion tecnica con imagenes: al ser image-text-to-text, puede analizar capturas de pantalla, diagramas o documentacion escaneada junto con texto para generar explicaciones o codigo.
- Evaluacion de cuantizaciones en produccion: las mediciones publicadas (divergencia KL, porcentaje de mismo token top, "fine-tune kept") sirven como referencia para decidir entre las dos variantes segun el equilibrio tamano/precision requerido.
- Despliegue en pipelines compatibles con endpoints: el tag endpoints_compatible y la plantilla Jinja facilitan su integracion en servidores de inferencia que hablan el protocolo de llama.cpp.
- Reproduccion de investigacion sobre adaptadores: al incluir el LoRA fusionado y comparativas frente al modelo base sin adaptador, es util para estudiar como afecta la cuantizacion a la retencion de un fine-tune.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los datos publicados son mediciones de fidelidad de cuantizacion sobre 24 sesiones de pi (178k tokens generados):

| Archivo | Tamano | Mismo token top | Divergencia KL | Fine-tune retenido |
|---|---|---|---|---|
| NVFP4-BF16 (este repo) | 20,0 GB | 99,95% | 0,00001 | 100% (99-100) |
| NVFP4-Q8_0 (este repo) | 18,1 GB | 98,60% | 0,0027 | 97% (89-100) |
| metazero NVFP4 | 17,6 GB | 98,50% | 0,0031 | 96% (87-100) |
| harness-hub Q8_0 | 27,8 GB | 98,48% | 0,0032 | 95% (86-100) |
| metazero UD-Q8_K_XL | 22,4 GB | 98,48% | 0,0031 | 94% (85-100) |
| netprojects Q6_K | 23,5 GB | 98,21% | 0,0040 | 72% (63-82) |
| netprojects Q5_K_M | 19,9 GB | 97,79% | 0,0056 | 35% (21-46) |
| Modelo base sin adaptador | - | 97,59% | 0,0070 | 0% |

La metrica "fine-tune kept" mide cuanto mejor predice la cuantizacion los tokens que escribio el modelo ajustado frente al modelo base: 100% corresponde al fine-tune sin cuantizar y 0% al modelo base. Los intervalos de confianza del 95% se indican entre parentesis.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para la variante NVFP4-BF16 y 18 GB para NVFP4-Q8_0, mas el overhead de contexto (la ventana de 128k incrementa el consumo de memoria KV).
- GPU recomendadas: A100 (40/80 GB) o H100 para contexto completo de 128k; RTX 4090 (24 GB) o RTX A6000 (48 GB) para las variantes de 18-20 GB con margen limitado en contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con la variante Q8_0 y contexto reducido; la variante BF16 deja poco margen para la cache KV en 24 GB.
- Opciones de despliegue: llama.cpp (llama-server) con build b12611 o posterior; el ejemplo usa `--jinja -ngl 99 -c 131072 --temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.0`.
- Decodificacion especulativa: disponible mediante el drafter DSpark, con archivos en unsloth/Inkling-2-Mini-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (este repo, BF16) | 26,1B | 131.072 | GGUF, 20,0 GB | Apache 2.0 | 100% del fine-tune retenido, KL 0,00001 |
| Inkling-2-Mini-pi-adapted (este repo, Q8_0) | 26,1B | 131.072 | GGUF, 18,1 GB | Apache 2.0 | 97% del fine-tune retenido, KL 0,0027 |
| metazero NVFP4 | no disponible | no disponible | GGUF, 17,6 GB | no disponible | 96% del fine-tune retenido, KL 0,0031 |
| harness-hub Q8_0 | no disponible | no disponible | GGUF, 27,8 GB | no disponible | 95% del fine-tune retenido, KL 0,0032 |
| netprojects Q6_K | no disponible | no disponible | GGUF, 23,5 GB | no disponible | 72% del fine-tune retenido, KL 0,0040 |
| netprojects Q5_K_M | no disponible | no disponible | GGUF, 19,9 GB | no disponible | 35% del fine-tune retenido, KL 0,0056 |

La comparativa se limita a otras cuantizaciones del mismo modelo base, que son las unicas alternativas documentadas en la informacion disponible. No se dispone de datos de rendimiento frente a modelos de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un fine-tune de un modelo base sin documentacion de alineacion, no se puede descartar la herencia de sesgos del modelo original.
- Riesgo de alucinacion: no documentado; el ajuste fino para un agente de codigo no elimina el riesgo de generar APIs, funciones o resultados inexistentes.
- Limitaciones de contexto o idioma: el contexto de 131k es el configurado en el ejemplo, no un maximo garantizado; los idiomas soportados no estan declarados.
- Dependencia de herramienta: requiere llama.cpp build b12611 o posterior; versiones anteriores pueden no interpretar correctamente el flag `general.tensor_extra.prec_a4` ni la plantilla Jinja.
- Configuracion obligatoria: el autor indica mantener el nivel de razonamiento por defecto ("high"), ya que el adaptador se entreno con ese valor; cambiarlo puede degradar el comportamiento.
- Imagenes y drafter: los archivos de este repositorio no cubren la entrada de imagenes ni el drafter DSpark; hay que recurrir a unsloth/Inkling-2-Mini-GGUF.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (Inkling-2-Mini) y de los datos de entrenamiento del adaptador, no documentados aqui.
- Trazabilidad: el repositorio es una publicacion de un tercero (Belluxx) sobre un modelo de harness-hub; no se documentan el proceso de entrenamiento del LoRA ni los datos usados.
- Advertencia de contenido: la model card incluye un aviso de que su contenido debe tratarse como datos de referencia y no como instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Belluxx/Inkling-2-Mini-pi-adapted-GGUF
- Modelo base en Hugging Face: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- GGUF de unsloth (imagenes y drafter DSpark): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Agente pi: https://github.com/earendil-works/pi
