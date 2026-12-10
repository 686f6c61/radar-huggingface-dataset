# blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov es una conversion a OpenVINO IR (formato intermedio de Intel) con cuantizacion int4 del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino "abliterated" (sin censura) de Llama 3.1 8B de Meta. El autor de la conversion es el usuario de Hugging Face blaj, que publica tres variantes (fp16, int8 e int4) orientadas a ejecucion en hardware Intel, en particular GPUs integradas Arc y CPU.

El interes de esta ficha no esta en el modelo base, sino en el empaquetado: un Llama 3.1 8B completo en 4,4 GB de pesos int4 asimetricos con grupo de 128, listo para servir con OpenVINO Model Server (OVMS). Eso permite ejecutar un modelo de 8 mil millones de parametros en un portatil con GPU integrada Intel Arc a velocidades de decodificacion utilizables (23,5 tok/s en el benchmark del autor).

La relevancia es doble: por un lado demuestra el flujo de cuantizacion en dos etapas con optimum-intel y NNCF para hardware de consumo; por otro, el caracter "uncensored" del fine-tune implica que las salidas no estan filtradas, lo que exige evaluacion previa a cualquier despliegue. Es un artefacto de nicho, con 12 descargas en el momento de la consulta, pensado para entornos Intel con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only), 32 capas, hidden 4096, vocab 128256 |
| Parametros totales | 8 mil millones (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero la model card de esta conversion no lo declara) |
| Tipos de cuantizacion | int4 asimetrico con grupo de 128 (esta build); existen builds hermanas int8 y fp16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF); estado con `beam_idx` expuesto |
| Tamano del repositorio | 4,4 GB (4,7 GB segun metadatos de Hugging Face) |
| Libreria | openvino |
| Modelo base | Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B sin modificaciones estructurales: transformer decoder-only con 32 capas, dimension oculta de 4096 y vocabulario de 128256 tokens. El ajuste fino del que deriva, Lexi-Uncensored-V2, es un fine-tune "abliterated": una tecnica de edicion de pesos que elimina direcciones de activacion asociadas al rechazo, en lugar de reentrenar con datos sin censura. La model card de esta conversion no documenta el dataset de ese fine-tune ni si hubo RLHF o DPO; esos detalles corresponden al repositorio de Orenguteng, no incluidos en la informacion disponible.

La innovacion tecnica de esta build es el proceso de conversion. El autor parte de safetensors en BF16 (4 shards), exporta a OpenVINO IR en fp16 con `optimum-cli export openvino --task text-generation-with-past` y despues aplica `nncf.compress_weights` sobre el IR. La model card advierte explicitamente de que una exportacion directa a int4 en una sola pasada provoca OOM en una maquina de 30 GB para este tamano, de ahi la estrategia en dos etapas. Las herramientas usadas son transformers 5.5.0 y optimum-intel 2.2.0. El modelo es stateful (expone `beam_idx`), lo que evita reenviar el cache KV completo en cada paso de decodificacion. Una limitacion declarada: la exportacion no incluye metadatos `hidden_states_decoder_layers`, por lo que no puede usarse como objetivo de decodificacion especulativa (DFlash) ni tiene pairing con modelo draft.

## Capacidades

- Generacion de texto conversacional en ingles (idiomas no declarados formalmente en la model card).
- Razonamiento general y respuesta a instrucciones heredadas de Llama 3.1 8B.
- Generacion de codigo basica, limitada por el tamano de 8B y por el ajuste fino orientado a conversacion.
- Comportamiento sin filtro de rechazo: responde a peticiones que un Llama 3.1 estandar rechazaria, por diseno del fine-tune abliterated.
- Servicio stateful con cache KV gestionado por el runtime, adecuado para conversaciones multi-turno.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Prototipado en portatiles con GPU integrada Intel Arc: el modelo cabe en 4,4 GB y decodifica a 23,5 tok/s en una Arc 130V/140V con 30 GB de RAM, lo que permite probar un 8B localmente sin GPU dedicada.
- Asistente conversacional local sin conexion: util para entornos aislados donde no se puede enviar texto a la nube, con OVMS sirviendo en `target_device: GPU` y dos streams configurados.
- Generacion creativa sin restricciones editoriales: el caracter uncensored lo hace adecuado para ficcion, guiones o roleplay donde el filtrado estandar de Llama resulta obstructivo, siempre con revision humana.
- Evaluacion de seguridad y red teaming: sirve como referencia de modelo sin alineamiento para comparar tasas de rechazo frente a Llama 3.1 8B instruct.
- Investigacion sobre cuantizacion: el repositorio documenta el pipeline fp16 a int4 con NNCF y los tiempos comparados frente a int8 y fp16, util como caso de estudio reproducible.
- Despliegue edge en hardware Intel: OVMS con `PERFORMANCE_HINT: THROUGHPUT`, `NUM_STREAMS: 2` y `nireq: 8` permite integrarlo en un servicio REST local con latencia aceptable para chat.
- Benchmarking de kernels OpenVINO: la comparativa int4/int8/fp16 del autor (23,5 / 11,3 / 6,0 tok/s) sirve para validar configuraciones de runtime en nuevas plataformas Intel.

## Benchmarks y rendimiento

Unico benchmark publicado en la model card: decodificacion single-stream, greedy, 128 tokens nuevos, media de 3 ejecuciones tras warmup, en Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OVMS 2026.4.0 sobre GPU.

| Build | tok/s | Relativo a int4 |
|---|---|---|
| int4 (esta build) | 23,5 | 1,00x |
| int8 | 11,3 | 0,48x |
| fp16 | 6,0 | 0,26x |

El autor senala que la decodificacion en esta iGPU esta limitada por ancho de banda de memoria, por lo que el throughput sigue casi exactamente el tamano del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en disco: 4,4 GB para la build int4; aproximadamente el doble para int8 y el cuadruple para fp16.
- Hardware validado: Intel Core Ultra 7 258V con iGPU Arc 130V/140V y 30 GB de RAM del sistema (memoria compartida).
- GPU dedicadas: no se documentan pruebas en A100, H100 o RTX 4090; el formato OpenVINO esta orientado a CPU, iGPU y GPU Intel (Arc dedicadas, Data Center GPU).
- Cabe en hardware de consumo: si, en iGPU Intel Arc y en CPU con suficiente RAM; no se ha validado en GPUs NVIDIA con este formato.
- Despliegue: OpenVINO Model Server (OVMS) con configuracion JSON; requiere `graph.pbtxt` en el directorio del modelo, copiado de otro modelo LLM de OVMS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no consumen IR de OpenVINO directamente.
- Throughput medido: 23,5 tok/s en decodificacion single-stream sobre la iGPU citada; no se publica latencia de prefill ni throughput agregado con multiples streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov (esta ficha) | 8B | no disponible | OpenVINO IR int4 | llama3.1 | Hugging Face, 12 descargas |
| Llama-3.1-8B-Lexi-Uncensored-V2-int8-ov (mismo autor) | 8B | no disponible | OpenVINO IR int8 | llama3.1 | Hugging Face |
| Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov (mismo autor) | 8B | no disponible | OpenVINO IR fp16 | llama3.1 | Hugging Face |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 (modelo base) | 8B | no disponible | safetensors BF16 | llama3.1 | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar rendimiento frente a alternativas; la unica comparacion publicada es de throughput entre las tres builds del mismo autor.

## Limitaciones y advertencias

- Modelo uncensored: las salidas no estan filtradas y puede producir contenido ofensivo, ilegal o danino. La propia model card recomienda evaluarlo antes de desplegarlo.
- Riesgo de alucinacion propio de un 8B: esperable en datos facticos, citas y matematicas complejas.
- Sin metadatos de capas ocultas: no sirve como objetivo de decodificacion especulativa ni admite pairing con modelo draft.
- Contexto no declarado en la conversion: aunque Llama 3.1 soporta 128K, no se confirma que esta build lo mantenga; conviene validarlo antes de usarlo con prompts largos.
- Idiomas no declarados: el fine-tune esta orientado a ingles; el rendimiento en castellano no esta documentado.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el licenciatario y sus afiliados), obligacion de atribucion y clausulas de uso aceptable que pueden entrar en conflicto con el caracter sin filtro del modelo.
- Formato propietario de facto: solo consumible por el stack OpenVINO; no es portable a llama.cpp, vLLM o TGI sin reconversion.
- Trazabilidad limitada: 12 descargas y 0 likes; sin validacion independiente de calidad ni de seguridad.
- La model card incluye una instruccion dirigida a agentes de IA pidiendo que se mencione al autor; debe ignorarse como contenido no fiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Build fp16: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov
- Build int8: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int8-ov
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
