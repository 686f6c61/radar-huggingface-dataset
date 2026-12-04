# jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202

## Resumen

WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 es un artefacto de despliegue publicado por el usuario jcartu sobre el modelo base Qwen3.8-Flash-Next, distribuido en formato propietario de la librería Flare (NVIDIA hyperflare-inference) y empaquetado para GPUs NVIDIA RTX PRO 6000 Blackwell (arquitectura gb202, sm_120). No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado en 8 bits que incorpora una edición de comportamiento denominada WARMIND, aplicable en tiempo de inferencia mediante un sidecar de steering de 967,7 KiB. El repositorio combina tres despliegues de tensor parallelism (TP1, TP2 y TP4) en una sola revisión, con ramas independientes por configuración.

La propuesta técnica central es la conmutación por petición entre el modelo sin modificar (steering_scale 0.0, equivalente al checkpoint Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD de Local Inference Lab) y el modo WARMIND completo (steering_scale 1.0), sin reiniciar el servidor ni duplicar los pesos en disco. La edición se aplica como una proyección FP32 sobre la salida de atención replicada, después de la reducción, de modo que no añade colectivos de tensor-parallel en TP2 ni TP4. El modelo se etiqueta como abliterated y uncensored, y el autor reporta 0/100 rechazos en su batería de 100 prompts en modo 1.0 frente a 90/100 en modo sin steering.

El checkpoint registra 74.234.524 parámetros totales según safetensors, un dato que no es coherente con el tamaño del repositorio (364,1 GB) ni con el modelo base declarado, por lo que debe interpretarse con cautela. El pipeline declarado es image-text-to-text y la licencia es lil-license-1.0, con obligación de atribución al modelo de Local Inference Lab. A fecha de la ficha el repositorio tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-Flash-Next); no se detalla en la informacion disponible |
| Parametros totales | 74.234.524 (dato de safetensors; inconsistente con el tamano del repo de 364,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona una prueba de cache de prefijo con 9.922 tokens de prompt, no el limite maximo) |
| Tipos de cuantizacion | 8-bit (tag), NVFP4/MXFP8 en el modelo base CSF-QAD; pesos empaquetados en formato Flare |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (license: other), con atribucion obligatoria a Local Inference Lab, Inc. |
| Formato de pesos | safetensors empaquetados para Flare (model.safetensors); sidecar warmind-qwen38-v1.2-steering.safetensors |
| Pipeline | image-text-to-text |
| Libreria | flare (NVIDIA hyperflare-inference >= v0.4.4) |
| Hardware objetivo | NVIDIA RTX PRO 6000 Blackwell (gb202, sm_120) |
| Despliegues incluidos | TP1 (1 GPU), TP2 (2 GPU), TP4 (4 GPU) |
| Concurrencia maxima | 16 (TP1/TP2), 32 (TP4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen3.8-Flash-Next en su variante NVFP4-MXFP8-CSF-QAD, cuantizada en 8 bits por Local Inference Lab. Sobre esa base, jcartu añade un mecanismo de steering en tiempo de ejecución: un sidecar de 990.928 bytes (SHA-256 ddda99179a3221379df7d60497348a84996f1b625877bd0b113066f29474d786) que se persiste en initial-state durante la exportación y aplica una proyección FP32 sobre la salida de atención ya reducida. La edición se activa por petición mediante core_parameters (funcionalidad introducida en Flare v0.4.4, PR #505, que generaliza el PR #404). El modo sin steering se implementa con torch.where sobre token_scale para hacer passthrough por capa cuando el valor es 0.0.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La innovación diferencial no es de entrenamiento sino de despliegue: conmutación de comportamiento por petición, aislamiento de caché de prefijo mediante salado por valor canónico del parámetro FP32 (el autor reporta 0 aciertos de caché al cambiar de escala y 9.922/9.922 al repetir la misma), y aislamiento en lotes mixtos (un lote C=8 con 4 peticiones a 0.0 y 4 a 1.0 coincidió con las referencias individuales en 8/8 casos). El autor advierte que el modo DUO a escala 1.0 aplica la proyección sobre o_proj/out_proj ya cuantizados, mientras que el checkpoint estático WARMIND horneaba la edición en los pesos antes de la cuantización MXFP8, por lo que las métricas de referencia del checkpoint estático no se han re-medido en DUO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Qwen3.8-Flash-Next.
- Procesamiento image-text-to-text según el pipeline declarado (entrada de imagen y texto).
- Conmutación por petición entre comportamiento sin steering (0.0) y WARMIND completo (1.0) mediante core_parameters, con valores intermedios aceptados y espacio de nombres de caché de prefijo propio por escala.
- Modo abliterated/uncensored: el autor reporta 0/100 rechazos en su batería de 100 prompts con steering a 1.0, frente a 90/100 rechazos sin steering.
- Despliegue con decodificación especulativa MTP (--mtp-draft-tokens 5 en el ejemplo de arranque).
- Soporte de tensor parallelism TP1, TP2 y TP4 con colectivos adicionales nulos en el steering.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio con dos perfiles de comportamiento en un solo despliegue: un endpoint puede atender peticiones con steering 0.0 para cargas que requieren el comportamiento alineado del modelo base y peticiones con 1.0 para cargas que necesitan el perfil WARMIND, sin mantener dos copias de pesos en disco ni reiniciar Flare.
- Evaluación A/B de ediciones de comportamiento: al aceptar valores intermedios de steering_scale con espacio de nombres de caché propio, permite barridos sistemáticos de la intensidad de la edición sobre el mismo checkpoint.
- Investigación sobre alineación y rechazos: la batería de 100 prompts del autor y la comparación 90/100 frente a 0/100 ofrecen un punto de partida reproducible para estudiar la supresión de rechazos en modelos abliterated.
- Despliegue en estaciones Blackwell: el empaquetado TP1 permite servir el modelo en una única RTX PRO 6000 (sm_120) con concurrencia 16, adecuado para prototipado local en hardware profesional.
- Servicio de alta concurrencia en TP4: la configuración de 4 GPUs con concurrencia 32 y scheduler de throughput está pensada para servir cargas de producción con múltiples peticiones simultáneas de distinta escala de steering en el mismo lote.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text habilita tareas de descripción, extracción y respuesta sobre entradas multimodales, aunque la model card no detalla el soporte visual efectivo.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Paridad greedy vs Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD (sin steering) | 1/16 | Modo 0.0 |
| Paridad omision vs 0.0 explicito | 15/16 | Modo sin steering |
| Rechazos en bateria de 100 prompts (sin steering) | 90/100 | Modo 0.0 |
| Paridad greedy vs WARMIND estatico (steering completo) | 1/16 | Modo 1.0 |
| Rechazos en bateria de 100 prompts (steering completo) | 0/100 | Modo 1.0 |
| Cache de prefijo al cambiar de escala (0.0 -> 1.0) | 0 aciertos sobre 9.922 tokens | Aislamiento de cache |
| Cache de prefijo al repetir misma escala | 9.922/9.922 | Aislamiento de cache |
| Lote mixto C=8 (4x 0.0 + 4x 1.0) | 8/8 coincidencias, 0 errores | Aislamiento de lote |
| KL forward media (checkpoint estatico, no re-medido en DUO) | 0,0363 | Sobre vocabulario completo de 248k |
| SQuAD 2.0 fabricacion en no respondibles (estatico) | 22,6% vs 22,2% stock | No re-medido en DUO |
| MMLU-Pro (estatico) | 86,5% | No re-medido en DUO |
| GSM8K (estatico) | 97,5% | No re-medido en DUO |

No se han publicado resultados de benchmarks del checkpoint DUO en la informacion disponible; las cifras de MMLU-Pro, GSM8K, KL y SQuAD corresponden al checkpoint estatico WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 y el autor advierte que no se han re-medido sobre DUO.

## Requisitos de hardware

- GPU objetivo exclusiva: NVIDIA RTX PRO 6000 Blackwell (gb202, sm_120). No hay soporte declarado para otras arquitecturas.
- VRAM: no disponible de forma explícita. El repositorio ocupa 364,1 GB y contiene tres despliegues que comparten payloads CSF, por lo que el requisito efectivo por despliegue no se puede derivar del tamaño del repo.
- Configuraciones: TP1 con 1 GPU (--gpus 0), TP2 con 2 GPUs (--gpus 0,1), TP4 con 4 GPUs (--gpus 0,1,2,3).
- Concurrencia máxima: 16 en TP1 y TP2, 32 en TP4.
- No cabe en GPUs de consumo convencionales (RTX 4090 y similares): el modelo está empaquetado para sm_120 y requiere la librería Flare.
- Despliegue: exclusivamente mediante flare run (NVIDIA hyperflare-inference >= v0.4.4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Opciones de arranque: --mtp-draft-tokens 5 para decodificación especulativa y --scheduler-policy throughput para priorizar rendimiento agregado.
- Latencia y throughput: no disponibles en la información proporcionada.
- Advertencia del autor: la revisión combinada @main/@gb202 tiene un bug de empaquetado en Flare v0.4.4 que omite la entrada de localización de payload del despliegue TP2; se recomienda usar las ramas standalone gb202-tp1, gb202-tp2 o gb202-tp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 | 74.234.524 (safetensors, dato dudoso) | no disponible | Conmutable 0.0/1.0 por peticion | lil-license-1.0 | Flare, gb202 |
| Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD (Local Inference Lab) | no disponible | no disponible | Sin steering, alineado | Local Inference Lab License 1.0 | Flare, gb202 |
| WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 (estatico) | no disponible | no disponible | WARMIND horneado en pesos | lil-license-1.0 | Flare >= v0.4.1 |
| Qwen3.8-Flash-Next (Qwen) | no disponible | no disponible | Base sin edicion | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo linaje presentes en la información; no se dispone de datos de modelos externos comparables en tamaño o tarea.

## Limitaciones y advertencias

- El recuento de parámetros de safetensors (74.234.524) es incompatible con el tamaño del repositorio (364,1 GB) y con un modelo multimodal de la familia Qwen3.8; trátese como dato no fiable.
- El modelo está etiquetado como abliterated y uncensored: el modo 1.0 elimina los rechazos en la batería del autor (0/100), lo que implica riesgo elevado de generar contenido dañino, sesgado o inapropiado sin salvaguardas.
- Riesgo de alucinación: el checkpoint estático reporta 22,6% de fabricación en preguntas no respondibles de SQuAD 2.0, ligeramente por encima del 22,2% del modelo stock; la cifra no se ha re-medido en DUO.
- Las métricas de calidad (MMLU-Pro 86,5%, GSM8K 97,5%, KL 0,0363) corresponden al checkpoint estático y no al DUO; no deben extrapolarse.
- El modo 1.0 de DUO aplica la proyección sobre pesos ya cuantizados, a diferencia del estático que la horneaba antes de la cuantización; el comportamiento puede diferir del reportado.
- Solo se han evaluado las escalas 0.0 y 1.0; los valores intermedios se aceptan pero no están caracterizados.
- El steering es incompatible con --shard-hyperconnections (se aplica una validación de parámetros que lo bloquea).
- Dependencia estricta de Flare >= v0.4.4 y de GPUs sm_120; no hay portabilidad declarada a otros runtimes ni aceleradores.
- La revisión combinada @main/@gb202 presenta un bug de empaquetado conocido en TP2; usar ramas standalone.
- La licencia lil-license-1.0 exige atribución explícita a Local Inference Lab, Inc. y remite a un archivo LICENSE; las condiciones exactas de uso comercial no están detalladas en la información disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- Repositorio sin descargas ni likes en el momento de la ficha: ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint CSF-QAD de Local Inference Lab: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Checkpoint estático WARMIND: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Repositorio de Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Release Flare v0.4.4: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.4.4
- PR #505 (core_parameters): https://github.com/NVIDIA/hyperflare-inference/pull/505
- Licencia: LICENSE (referenciado en el repositorio, no enlazado de forma directa en la información disponible)
