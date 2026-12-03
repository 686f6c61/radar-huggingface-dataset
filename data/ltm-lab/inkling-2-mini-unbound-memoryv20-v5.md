# LTM-Lab/Inkling-2-Mini-Unbound-MemoryV20-v5

## Resumen

Inkling-2-Mini-Unbound-MemoryV20-v5 es un modelo multimodal de tipo image-text-to-text desarrollado por LTM-Lab que incorpora un mecanismo de memoria a largo plazo de tipo parametrico y dual (directa y de archivo) sobre el modelo base nokeepai/Inkling-2-Mini-Unbound. El modelo parte de una arquitectura MoE con 27.026 millones de parametros totales y un bucle nativo de tres pasadas (native Loop-3), y anade un estado asociativo de 16 MiB en FP16 (32 MiB en FP32) que actua como memoria latente persistente entre turnos y documentos largos. La propuesta central es demostrar que una memoria parametrica de rango completo y bajo coste puede escalar de contextos de 10K a 262K tokens sin recurrir a la ventana de atencion completa.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors con cuantizacion de 8 bits (modelopt), y esta etiquetado como "uncensored" por el autor. Soporta ingles, chino, japones y coreano, y esta pensado para servir con SGLang, con soporte declarado para decodificacion especulativa DSPARK, atencion FlashAttention 4 y KV en FP8. El repositorio ocupa 22,7 GB y el checkpoint incluye codigo personalizado (custom_code), por lo que requiere confiar en la implementacion del autor para cargarlo.

La relevancia actual del modelo reside en su enfoque de memoria: en lugar de ampliar la ventana de contexto, incorpora un estado asociativo entrenado que se actualiza y consulta durante la inferencia, con un coste de VRAM practicamente constante (O(1)) a lo largo de secuencias de millones de tokens. El autor reporta ganancias medibles en benchmarks de memoria de largo horizonte (MemBench, PersonaMem, LoCoMo, BEAM) frente a sus versiones anteriores, lo que lo situa como una alternativa experimental a las arquitecturas de contexto largo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle nativo Loop-3 y memoria parametrica dual (directa + archivo) |
| Parametros totales | 27.026.152.431 |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens de entrada / 128K de salida (presupuesto de servicio declarado) |
| Tipos de cuantizacion | 8 bits (modelopt); pesos en FP16 y FP32 para el estado de memoria |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre nokeepai/Inkling-2-Mini-Unbound, un MoE de 27.000 millones de parametros con un bucle nativo de tres pasadas (num_passes=3). Sobre esa base, LTM-Lab anade un estado asociativo de memoria de rango completo con 64 cabezas, dimension de clave D_k=512 y dimension de valor D_v=256, lo que supone 16 MiB en FP16 o 32 MiB en FP32. Este estado se lee y escribe en cuatro sitios de lectura (readout sites) en las capas [2, 5, 8, 11], sin cuellos de botella de bajo rango (se eliminan las proyecciones MLA de las versiones previas). El estado se complementa con un codificador contextual de 4 capas y 16 cabezas con dimension 1024, que suma 637,5 millones de parametros en FP32.

El entrenamiento se realizo en tres fases: 4.000 pasos de Stage-1, 1.500 pasos de Stage-1.5 de preentrenamiento y 3.000 pasos de Stage-2 de SFT, con retropropagacion exacta a traves del tiempo con ventana de 48 pasos y checkpointing completo del horizonte. El autor elimina la "Surprise Gate" de versiones anteriores por amplificar distractores. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el estado de memoria de rango completo con capacidad ortogonal cuatro veces mayor que la version V20-v3, que reduce la varianza de diafonia y el borrado accidental en secuencias de 32K a 262K tokens.

## Capacidades

- Generacion de texto conversacional multi-turno con memoria persistente entre sesiones mediante el estado latente de 16 MiB.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), incluyendo tareas de recorte visual 2D segun los benchmarks del autor.
- Razonamiento sobre secuencias largas de eventos (hasta 262K tokens de entrada) con recuperacion de agujas (needle retrieval) en flujos de eventos.
- Capacidades multilingues en ingles, chino, japones y coreano.
- Aprendizaje continuo y memoria a largo plazo mediante estado safetensors separado y persistente.
- Soporte declarado de tool calling y function calling a traves del ecosistema transformers y SGLang (no se detalla la interfaz en la informacion disponible).
- Modo "uncensored" segun etiquetado del autor, sin filtros de contenido declarados.
- Servicio de alto rendimiento con decodificacion especulativa DSPARK, FlashAttention 4 y KV en FP8 E4M3.

## Casos de uso

- Asistentes conversacionales con memoria persistente: el estado de 16 MiB permite recordar hechos de interacciones previas sin reenviar el historial completo, reduciendo el coste de prompt en conversaciones de larga duracion.
- Analisis de flujos de eventos extensos: el modelo puede ingerir secuencias de hasta 262K tokens (por ejemplo, registros de auditoria o eventos de sistema) y responder consultas factuales sobre ellos con un consumo de prompt reducido (el autor reporta 16.222 tokens de prompt frente a 248K de prefill bruto).
- Procesamiento de documentos multimodales: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Agentes con memoria entre pasos: el estado latente permite mantener contexto de multiples pasos de razonamiento sin saturar la ventana de atencion, adecuado para pipelines de agentes de larga ejecucion.
- Atencion al cliente multilingue: cubre conversaciones en ingles, chino, japones y coreano con contexto largo y memoria de cliente entre sesiones.
- Investigacion en memoria parametrica: sirve como banco de pruebas para estudiar escalado de memoria latente frente a ventanas de contexto extendidas, con benchmarks publicados por el autor.
- Despliegue en produccion con SGLang: el modelo esta preparado para servirse con el stack SGLang del autor, con latencias declaradas de 612,7 tok/s y VRAM plana de 64,8 a 97,9 GB en evaluaciones de millones de tokens.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y comparan V20-v5 con las versiones V20-v3 y V20-v4-MLA del mismo laboratorio. No se han verificado de forma independiente.

| Benchmark (horizonte / n) | Base Unbound (sin memoria) | V20-v3 (4 MiB, Loop-5) hibrido | V20-v4-MLA (32 MiB, Loop-5) hibrido | V20-v5 (16 MiB, Loop-3) hibrido | V20-v5 (16 MiB) latente puro |
|---|---:|---:|---:|---:|---:|
| MemBench-40 (0-10K, n=40) | 15,00% | 85,00% | 85,00% | 85,00% | 40,00% |
| PersonaMem-32K (32K, n=54) | 35,19% | 75,93% | 57,41% | 66,67% | 46,30% |
| MemBench-32K+ (>=36K, n=200) | no disponible | 73,00% | 64,00% | 72,00% | 40,00% |
| LoCoMo-32K+ (>=38K, n=385) | no disponible | 72,73% | 62,34% | 68,05% | 10,13% |
| BEAM-100K (~120K, n=100) | no disponible | 42,00% | 40,00% | 38,00% | 17,00% |
| BEAM-262K (~250K, n=88) | no disponible | 30,68% | 26,14% | 29,55% | 14,77% |
| Media 4 benchmarks 36K-262K | no disponible | 54,60% | 48,12% | 51,90% | 20,48% |
| Stage 1.5 PT dev_pt_gain | no disponible | +3,0155 | +3,4590 | +3,7685 | no disponible |
| Held-Out Test EM / Contains | no disponible | 78,1% / 84,4% | 78,1% / 78,1% | 87,5% / 90,6% | no disponible |
| DSPARK (presupuesto 128K) | no disponible | ~460 tok/s | 462,4 tok/s | 612,7 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: el autor reporta consumo plano de 64,8 a 97,9 GB en evaluaciones de aproximadamente 3 millones de tokens con el stack SGLang y KV en FP8, lo que implica GPUs de 80 GB o superiores.
- El checkpoint completo en safetensors ocupa 22,7 GB, por lo que la carga en FP16 requiere al menos esa cantidad mas overhead de activaciones y KV.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para el modo de servicio completo con 262K de contexto; no se confirma que quepa en GPUs de consumo como RTX 4090 (24 GB) en configuracion completa, aunque una cuantizacion a 8 bits podria acercarse al limite sin garantias.
- Opciones de despliegue: SGLang (stack especifico del autor, imagen lovewin10/sglang-v17 con DSPARK, FA4 y FP8 KV), transformers con custom_code. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 612,7 tok/s con DSPARK y presupuesto de 128K en el stack del autor; ingesta y drenaje de un flujo de 250K tokens en 12,34 segundos segun la model card.
- El estado de memoria es un fichero safetensors de 16.777.992 bytes (16 MiB FP16) que puede persistirse y reutilizarse entre sesiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-MemoryV20-v5 | 27,0B (MoE) | 262K entrada / 128K salida | Si, estado de 16 MiB | Apache 2.0 | Hugging Face (5 descargas) |
| Inkling-2-Mini-Unbound-MemoryV20-v4-MLA | no disponible | 262K | Si, estado de 32 MiB | Apache 2.0 | Hugging Face (version previa) |
| Inkling-2-Mini-Unbound-MemoryV20-v3 | no disponible | 262K | Si, estado de 4 MiB | Apache 2.0 | Hugging Face (version previa) |
| nokeepai/Inkling-2-Mini-Unbound (base) | 27,0B (MoE) | no disponible | No | no disponible | Hugging Face |

No se dispone de comparacion con modelos de otros laboratorios en la informacion proporcionada; las unicas alternativas documentadas son las versiones anteriores del mismo autor.

## Limitaciones y advertencias

- Modelo experimental con muy baja adopcion (5 descargas, 1 like) y sin validacion independiente de los benchmarks reportados.
- El autor lo etiqueta como "uncensored", lo que implica ausencia de filtros de contenido y riesgo de generar material inapropiado; no es apto para produccion orientada al publico sin moderacion adicional.
- Requiere codigo personalizado (custom_code) para cargarse, lo que anade superficie de confianza y posibles problemas de reproducibilidad.
- El estado de memoria es un artefacto binario persistente; su integridad y privacidad deben gestionarse con cuidado si almacena datos de usuarios.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por el modo sin censura y por la memoria parametrica, que puede recuperar hechos incorrectos del estado latente.
- Cobertura linguistica limitada a ingles, chino, japones y coreano; no se declara soporte de espanol.
- Los benchmarks del autor usan un juez automatico (gpt-6.1-sol OmniMemEval) y un stack de servicio especifico, lo que limita la comparabilidad con evaluaciones estandar.
- El consumo de VRAM reportado (64,8-97,9 GB) excluye el despliegue en GPUs de consumo y exige hardware de centro de datos.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base nokeepai/Inkling-2-Mini-Unbound no se detallan en la informacion disponible y deben verificarse antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Unbound-MemoryV20-v5
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio de SGLang del autor (referenciado en la model card): lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v5-dspark-fp8kv (no se dispone de URL directa en la informacion proporcionada)
- Paper, blog o demo: no disponible en la informacion proporcionada.
