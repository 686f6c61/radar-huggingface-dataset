# jmbell88/Gemma-4-E2B-Coyote

## Resumen

Gemma-4-E2B-Coyote es una cuantización a NVFP4 (4 bits en coma flotante) del modelo instructivo google/gemma-4-E2B-it, publicado por el usuario jmbell88. No se trata de un modelo nuevo ni de un reentrenamiento: el modelo, sus datos de entrenamiento y sus capacidades son de Google DeepMind, y lo único que cambia es el formato de los pesos, recalibrado con GPTQ para que lo consuma Coyote, el motor de inferencia privado de la aplicación de escritorio Mimir.

La relevancia de esta ficha es doble. Por un lado, documenta una práctica cada vez más común: derivados cuantizados con formatos propietarios que no son portables a los motores estándar del ecosistema (llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama, LM Studio). Por otro, sirve de advertencia para quien llegue al repositorio esperando un GGUF o un safetensors convencional: estos pesos solo cargan correctamente en Coyote, sobre GPUs NVIDIA de la serie RTX 50.

El repositorio ocupa 7,83 GB, de los cuales model.safetensors son 7,80 GB, con 4.527.744.579 parámetros totales según los metadatos de safetensors. La arquitectura declarada en config.json es gemma4 (Gemma4ForConditionalGeneration), con 35 capas de decodificador y un tamaño oculto de 1536.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (Gemma4ForConditionalGeneration), transformer decoder con 35 capas y hidden size 1536, embeddings por capa |
| Parametros totales | 4.527.744.579 |
| Parametros activos | no disponible (no se declara como MoE en la informacion disponible) |
| Longitud de contexto | no disponible como maximo oficial; el autor reporta mediciones con --ctx 16384 |
| Tipos de cuantizacion | NVFP4 con GPTQ (FP4 E2M1 empaquetado dos valores por byte, escala FP8 E4M3 por grupo de 16, escala global FP32 por tensor); embeddings, normas, encoders de vision y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la pagina de licencia de Gemma 4) |
| Formato de pesos | safetensors con layout propietario de Coyote (no compatible con llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, un transformer decoder de 35 capas con hidden size 1536 y embeddings de entrada por capa (per-layer input embeddings), que ademas incorpora encoders de vision y audio, segun se deduce de los tensores conservados en BF16 (embed_tokens_per_layer, per_layer_model_projection, per_layer_projection_norm, ademas de los encoders de vision y audio y sus proyecciones de embedding). El modelo es multimodal de entrada: acepta imagenes y audio.

Sobre el entrenamiento original no hay informacion en la model card de esta ficha: no se detallan tokens, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponderian a la model card de Google, no incluida aqui. La unica intervencion propia del autor es la cuantizacion: GPTQ calibrado (no round-to-nearest) con busqueda de escala 4 y sin rotacion, aplicado a las capas lineales del decodificador y tambien a lm_head. Se mantienen en BF16 los embeddings de tokens, las normas, q_norm/k_norm, layer_scalar, los embeddings por capa y los encoders de vision y audio. Los ajustes exactos estan en hf_quant_config.json (producer: coyote 0.1.0). Tokenizer, chat template, generation_config.json y processor_config.json provienen del release original de Gemma 4 y no se modifican.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo instructivo original.
- Entrada de imagenes: el catalogo de Mimir marca la vision como soportada.
- Entrada de audio: el catalogo de Mimir marca el audio como soportado.
- Razonamiento y codigo: capacidades propias de Gemma 4 E2B-it, no documentadas de forma especifica en esta model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el listado de idiomas no se declara.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio integrado en Mimir: el escenario natural del modelo. Mimir lo descarga desde su catalogo y Coyote lo ejecuta con su ruta de pesos NVFP4; el usuario solo selecciona el modelo y no gestiona ficheros ni motores.
- Inferencia local multimodal en estacion de trabajo con RTX 50: al aceptar imagenes y audio, sirve para tareas de descripcion de imagenes o transcripcion y comprension de audio en local, sin enviar datos a la nube, con un consumo medido de unos 10,3 GiB a contexto de 16k.
- Despliegue en equipos con VRAM limitada: el formato de 4 bits reduce el peso del modelo a 7,80 GB en disco y unos 8,3 GiB en GPU con la pool de prefijos desactivada, lo que permite ejecutarlo en una unica tarjeta de 32 GiB con margen amplio.
- Prototipado de asistentes conversacionales con contexto medio: con --ctx 16384 se cubren conversaciones largas y documentos de extension moderada; util para validar flujos de chat antes de invertir en infraestructura mayor.
- Evaluacion comparativa de cuantizacion: sirve para medir la degradacion de NVFP4 frente al BF16 original en tareas propias, tal como recomienda el propio autor, antes de adoptar el formato en produccion.
- Base para experimentos de eficiencia en GPUs Blackwell: al ser una de las pocas builds NVFP4 publicas de Gemma 4, es un punto de partida para estudiar el rendimiento del formato FP4 en hardware de la serie RTX 50.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay cifras de benchmark para esta build y advierte de que NVFP4 es un formato de 4 bits con perdida, por lo que deben medirse las diferencias frente al original en la tarea concreta antes de confiar en el modelo.

Los unicos datos de rendimiento publicados son de memoria: aproximadamente 10,3 GiB de VRAM con Coyote a contexto de 16k y pool de prefijos activa, y unos 8,3 GiB con la pool desactivada, medidos con Coyote 1.6.0 en una RTX 5090 de 32 GiB. No se publican cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: unos 10,3 GiB con contexto de 16k y pool de prefijos activa; unos 8,3 GiB con la pool desactivada (cifras medidas por el autor en una RTX 5090 de 32 GiB). Un contexto mayor consume mas memoria y una tarjeta con menos memoria libre obtiene una pool menor.
- GPU recomendadas: NVIDIA RTX 50 series exclusivamente. Coyote solo funciona en la serie RTX 50; no se soportan otras generaciones ni GPUs de centros de datos en esta build.
- Cabe en GPU de consumo: si, en tarjetas RTX 50 con suficiente memoria libre; el autor cita la RTX 5090 de 32 GiB como referencia de medida.
- Opciones de despliegue: unicamente Coyote, el motor privado de la aplicacion Mimir. No es compatible con llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama ni LM Studio; segun el autor, otros motores fallaran al cargar o produciran salidas incorrectas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motores compatibles |
|---|---|---|---|---|---|
| jmbell88/Gemma-4-E2B-Coyote | 4.527.744.579 | 16k medido (maximo no disponible) | NVFP4 GPTQ, layout Coyote | apache-2.0 | Solo Coyote (RTX 50) |
| google/gemma-4-E2B-it | no disponible en esta ficha | no disponible en esta ficha | BF16 safetensors original | apache-2.0 (Gemma 4) | Ecosistema estandar (Transformers, vLLM, etc.) |
| Otras cuantizaciones de Gemma 4 E2B (GGUF, AWQ, GPTQ estandar) | mismos parametros del base | segun build | GGUF, safetensors convencional | segun derivado | llama.cpp, Ollama, vLLM, LM Studio |

La comparativa relevante no es de calidad sino de portabilidad: frente al modelo original y frente a cuantizaciones estandar, esta build sacrifica compatibilidad con todo el ecosistema a cambio de un formato optimizado para un motor concreto y un hardware concreto. Para cualquier uso fuera de Mimir, la opcion correcta es google/gemma-4-E2B-it o una cuantizacion GGUF/AWQ convencional.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos estan construidos solo para Coyote. Cargarlos en llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama o LM Studio fallara o producira salidas incorrectas, y el autor no da soporte para otros motores.
- Hardware restringido: Coyote funciona unicamente en GPUs NVIDIA RTX 50 series; no hay soporte para otras generaciones ni para aceleradores no NVIDIA.
- Cuantizacion con perdida: NVFP4 es un formato de 4 bits; se esperan diferencias pequenas frente al original, sin cifras publicadas de degradacion. Hay que medir en la tarea propia antes de usar en produccion.
- Sin benchmarks: no hay resultados publicados, por lo que no puede evaluarse el impacto de la cuantizacion sin pruebas propias.
- Riesgo de alucinacion: inherente al modelo base; no se documenta mitigacion adicional en esta build.
- Sesgos: no documentados en la informacion disponible; deben consultarse los terminos y limitaciones de la model card original de Gemma 4, que el autor remite explicitamente.
- Idiomas: el listado de idiomas no se declara en este repositorio.
- Licencia: apache-2.0, pero el autor remite tambien a la pagina de licencia de Gemma 4 y a los terminos de uso de la model card original, que deben leerse y respetarse.
- Dependencia de un producto privado: el uso practico exige la aplicacion Mimir; no hay una via documentada de uso fuera de ella.
- Contexto: el maximo oficial no se declara; 16k es solo la configuracion medida, no un limite garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmbell88/Gemma-4-E2B-Coyote
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Pagina de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
