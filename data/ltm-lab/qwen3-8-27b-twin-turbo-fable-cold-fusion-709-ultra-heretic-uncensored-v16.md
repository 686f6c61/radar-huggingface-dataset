# LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16 es un modelo multimodal de tipo image-text-to-text derivado del checkpoint v15 del mismo autor, publicado por LTM-Lab. No se trata de un entrenamiento desde cero, sino de una conversion de arquitectura: los pesos BF16 originales de DavidAU se mantienen congelados y se reconfiguran bajo una nueva clase de modelo (`Qwen3_5V16ForConditionalGeneration`) que anade un sistema de memoria episodica persistente basado en pares clave-valor de las capas de atencion completa.

El modelo parte de una base densa de 64 capas con 27.781 millones de parametros y conserva la torre de vision, las plantillas de chat y la cabeza MTP (multi-token prediction) del checkpoint de origen. La innovacion principal es el llamado V16 episodic memory: durante la inferencia, las capas de atencion completa generan keys y values que se almacenan como eventos direccionables junto con posiciones de token y factores de estado de las capas recurrentes, de modo que una conversacion posterior puede recuperar observaciones previas incluso tras un reinicio del servidor.

El interes actual del modelo reside en su propuesta de memoria externa persistente integrada en el propio servicio de inferencia (via SGLang), algo poco habitual en modelos abiertos de este tamano. La ficha debe leerse con cautela: la model card esta mayoritariamente en chino tradicional e ingles, la documentacion tecnica es escasa y no se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas con atencion completa e hibrida (capas recurrentes), torre de vision y cabeza MTP; clase custom `Qwen3_5V16ForConditionalGeneration` |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuracion de servido documentada) |
| Tipos de cuantizacion | BF16 en el repositorio principal; edicion FP8 disponible en un repositorio separado; `kv-cache-dtype fp8_e4m3` en el ejemplo de despliegue |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 55,6 GB en total, incluido el fichero de pesos MTP) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 64 capas heredado del checkpoint TWIN TURBO de DavidAU, con una mezcla de capas de atencion completa y capas recurrentes. La conversion a V16 no modifica los pesos: el `config.json` registra `qwen_dense_v16_memory_config` y anade dos ficheros de codigo remoto (`configuration_qwen_dense_v16.py` y `modeling_qwen_dense_v16.py`) que implementan el mecanismo de memoria. Dieciseis capas de atencion completa son las que alimentan las claves y valores episodicos; el resto de capas recurrentes aportan factores de estado que tambien pueden reinstaurarse.

El mecanismo de memoria funciona en tres fases. En inferencia, las capas de atencion completa producen keys y values que se almacenan como eventos con posiciones de token y factores de estado. Ante un nuevo prompt, las queries del prompt votan por eventos anteriores y el lector carga los tramos KV seleccionados en la atencion, pudiendo reinstaurar el estado recurrente de los eventos recuperados directamente. Ademas, el llamante puede direccionar un evento por su ID almacenado. Existe una fase de "sueno" que se ejecuta cuando el servicio SGLang esta inactivo: el modelo congelado reproduce observaciones nuevas, contrasta ejemplos antiguos que podrian confundirse y registra los pasajes que sustentan una relacion o correccion, manteniendo la version anterior disponible.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en esta conversion. Los metadatos citan los datasets `DavidAU/Polar-STRICT-Datasets`, `DavidAU/F451-STRICT-Datasets` y `DavidAU/THE-DECKARD-Datasets`, pero sin detallar su contenido ni su uso en esta version. El checkpoint v15 del que deriva si es un finetune, y la model card menciona tecnicas como "Cold Fusion", "GAIN Training" y "Multi-stage tuning", aunque sin especificaciones tecnicas.

## Capacidades

- Generacion de texto conversacional multi-turno con memoria episodica persistente entre sesiones y reinicios del servidor.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision conservada del checkpoint original.
- Recuperacion de observaciones previas por similitud de queries o por ID de evento almacenado.
- Distincion entre ocurrencias identicas en texto pero con eventos de origen distintos, preservando rol y enlace a la entrada.
- Correccion versionada: una correccion afecta al campo afectado y la version anterior permanece accesible.
- Decodificacion especulativa EAGLE con cabeza MTP (3 pasos especulativos, top-k 1, 4 tokens borrador).
- Tool calling mediante el parser `qwen3_coder` en SGLang.
- Razonamiento con parser `qwen3-thinking` (etiquetas think).
- Soporte multilingue en 16 idiomas segun metadatos.
- Capacidad de "sueno" o consolidacion en reposo para revisar y versionar relaciones entre observaciones.

## Casos de uso

- Asistentes con memoria de usuario a largo plazo: el modelo almacena observaciones como "el codigo del taquilla es QV-823" en un store persistente y las recupera en conversaciones posteriores o tras reiniciar el servicio, usando un volumen Docker por usuario.
- Atencion al cliente con historial entre sesiones: cada cliente dispone de un store separado, de modo que las interacciones previas se recuperan por votacion de queries sin necesidad de reenviar todo el contexto en el prompt.
- Sistemas de agentes con estado: el mecanismo de eventos permite direccionar observaciones por ID, lo que facilita que un orquestador de agentes consulte hechos concretos registrados en pasos anteriores de un flujo multi-paso.
- Analisis de documentos e imagenes con trazabilidad: al conservar la torre de vision y registrar cada observacion con su rol y enlace a la entrada, es adecuado para tareas donde hay que auditar de que imagen o pasaje proviene una conclusion.
- Bases de conocimiento personal con correcciones versionadas: cuando un dato cambia, la correccion se aplica al campo afectado y la version anterior queda disponible, lo que sirve para registros que evolucionan (direcciones, preferencias, configuraciones).
- Despliegue de un servicio de inferencia con memoria integrada: el ejemplo de SGLang con contexto de 262.144 tokens y `--max-running-requests 8` permite servir varias conversaciones concurrentes con cache KV en FP8 y presupuesto estatico de memoria del 78 por ciento.
- Consolidacion nocturna de relaciones: la fase de sueno puede ejecutarse en intervalos de inactividad configurables (`SGLANG_V16_SLEEP_AFTER`) para revisar observaciones nuevas frente a antiguas y registrar los pasajes de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y tampoco se aportan mediciones de latencia o throughput mas alla de los parametros de servido (contexto de 262.144 tokens, `max-prefill-tokens` 32.768, 8 peticiones concurrentes, fraccion estatica de memoria 0,78).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 55,6 GB en disco, por lo que en BF16 se necesita una GPU con al menos 60-80 GB de memoria para pesos mas cache; la edicion FP8 reduce aproximadamente a la mitad el espacio de pesos.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares para el perfil BF16 single-GPU documentado; la edicion FP8 podria ajustarse en GPUs de 40-48 GB, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: no con los datos disponibles; un modelo de 27,78 mil millones de parametros en BF16 no cabe en GPUs consumer de 24 GB sin cuantizacion adicional, y no se documentan variantes GGUF ni de 4 bits.
- Opciones de despliegue: SGLang mediante la imagen Docker `lovewin10/sglang-v16` (perfil BF16 single-GPU con backend flashinfer, backend de atencion lineal triton, decodificacion especulativa EAGLE y cache KV en FP8); el repositorio incluye un parche `sglang-v16-patch` y hooks de modelo. Tambien se menciona NInfer, aunque la descripcion queda truncada en la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los unicos parametros conocidos son los de configuracion del servidor (`--max-prefill-tokens 32768`, `--max-running-requests 8`, `--mem-fraction-static 0.78`, `--max-mamba-cache-size 16`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16 | 27,78 mil millones (denso) | 262.144 tokens | Si, memoria episodica V16 con store externo | Apache 2.0 | Hugging Face, 71 descargas, 0 likes |
| Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15 | 27,78 mil millones (denso) | No disponible | No | Apache 2.0 | Hugging Face (checkpoint base) |
| Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16-FP8 | 27,78 mil millones (denso) | No disponible | Si, misma arquitectura V16 | Apache 2.0 | Hugging Face (edicion FP8) |

No se dispone de datos de rendimiento comparado con otras familias de modelos de tamano similar (Qwen, Llama, Mistral), por lo que la comparativa se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- La model card esta mayoritariamente en chino tradicional e ingles; la documentacion tecnica en castellano es inexistente.
- No se publican benchmarks, evaluaciones de sesgo ni resultados de alineacion; el calificativo "uncensored" sugiere ausencia de filtros de seguridad, lo que implica riesgo de generar contenido inapropiado en produccion.
- Riesgo de alucinacion no cuantificado; el mecanismo de memoria puede recuperar eventos irrelevantes si la votacion de queries falla, y no se documentan tasas de error de recuperacion.
- El store de memoria es local al servicio SGLang y persiste en un volumen Docker; cada usuario que necesite historial separado requiere un store distinto, lo que complica el despliegue multi-tenant.
- La fase de sueno consume recursos cuando el servicio esta inactivo y su comportamiento exacto (coste, duracion, criterios de consolidacion) no esta especificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un finetune con etiquetas "heretic" y "uncensored" cuyas implicaciones legales y de cumplimiento no se detallan.
- El codigo de modelado es remoto (`trust-remote-code`), lo que anade superficie de riesgo en el despliegue y exige revision del codigo antes de usarlo en produccion.
- El numero de descargas (71) y likes (0) es muy bajo, lo que indica escasa validacion por parte de la comunidad.
- No hay variantes GGUF ni cuantizaciones de 4 bits documentadas, lo que limita el despliegue en hardware de consumo.
- La fecha de creacion del repositorio (2026-11-20) y las referencias a versiones de CUDA 13 y fechas futuras en la imagen Docker deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16
- Checkpoint base v15: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15
- Checkpoint base fijado (commit): https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15/tree/fd56e2c41e6c5afa7c7b0b3e4962fb93c19ebb2a
- Edicion FP8: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16-FP8
- Modelo original de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Imagen Docker SGLang V16: https://hub.docker.com/r/lovewin10/sglang-v16
- Parche SGLang V16: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16/tree/main/sglang-v16-patch
