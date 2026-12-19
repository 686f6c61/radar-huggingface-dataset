# bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp

## Resumen

`bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp` es una cuantizacion mixta en formato MLX de un modelo derivado de DeepSeek-V4.1-Flash-1214, orientada a ejecucion en Apple Silicon mediante el runtime oMLX. La cadena de derivacion tiene tres eslabones: el modelo base de DeepSeek, una edicion de "abliteration" realizada por OpenUncensored que elimina el comportamiento de rechazo, y esta cuantizacion de bspar con nivel oQ 2.7 enhanced, que reduce los expertos enrutados a 2 y 3 bits y mantiene las tablas Engram (n-gram) en FP8 original.

El checkpoint ocupa 404,1 GiB en disco y declara 265.013.275.858 parametros en los metadatos del Hub. Su interes practico es que permite cargar un modelo de esta escala en un Mac Studio de 512 GB (o potencialmente de 256 GB con descarga de tablas Engram desde SSD), algo inviable con los pesos en precision original. La contrapartida es una perdida de precision significativa en los expertos y la ausencia total de evaluacion de calidad: el autor solo ha realizado pruebas de humo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram (n-gram) y cabeza MTP; variante `deepseek_v41` |
| Parametros totales | 265.013.275.858 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (medido con prompts de 33.000 tokens en la prueba de prefill) |
| Tipos de cuantizacion | oQ 2.7 enhanced: expertos enrutados en 2 y 3 bits afines (grupo 64); lineales de atencion y expertos compartidos en 8 bits afines (grupo 64); `wo_a` en BF16; Engram `wkv` en MXFP8; tablas Engram en FP8 (e4m3) sin cuantizar; embeddings, cabeza, normas y gates en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 404,1 GiB en disco; repo de 433,9 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados por capa, segun la tabla de componentes de la model card. Ademas de los expertos enrutados, incorpora expertos compartidos, lineales de atencion, una cabeza MTP (multi-token prediction) opcional de 3 bloques, una torre de vision con aligner en BF16 (0,9 GiB) y tablas Engram (n-gram) de 188,8 GiB en FP8. Las tablas Engram pueden descargarse bajo demanda desde SSD activando `deepseek_v41_engram_ssd_offload` antes de la primera carga; en caso contrario ocupan 189 GiB adicionales de RAM.

No hay informacion sobre los datos de entrenamiento originales (tokens, composicion, RLHF/DPO) en la informacion proporcionada. Lo que si se detalla es el proceso de cuantizacion posterior: oQ con `oq_level` 2.7, modo `enhanced`, `preserve_mtp`, matriz de importancia obtenida con 512 muestras de 512 tokens, asignacion de anchos de bit por capa segun sensibilidad medida y refinamiento de codigo oQe. La calibracion cubrio 46.077 de los 46.080 expertos enrutados (los tres restantes, el experto 197 de la capa 18 en sus tres proyecciones, se cuantizaron con importancia uniforme). El refinamiento de codigo reporta una reduccion del 16,2% en error ponderado por Hessian en 120 tensores de expertos enrutados. El resultado es 3,264 bits/peso sin contar las tablas Engram y 4,548 bits/peso para el checkpoint completo.

La edicion de "uncensoring" es de OpenUncensored y elimina el comportamiento de rechazo; los tensores laterales `basis.*` y `strength.*` de esa edicion no se incluyen en este repo.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento controlable mediante `chat_template_kwargs.enable_thinking`.
- Capacidad multimodal: incluye torre de vision y aligner en BF16 (0,9 GiB), aunque no se detallan las tareas de vision soportadas.
- Prediccion multi-token (MTP) opcional mediante `mtp_enabled`, que puede acelerar la decodificacion.
- Tablas Engram (n-gram) de gran tamano, disenadas para recuperar patrones de secuencias largas.
- Comportamiento sin rechazo por diseno (abliteration), lo que amplia el rango de respuestas generadas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Ejecucion local en Apple Silicon de alta gama: el modelo esta pensado para oMLX en Mac Studio de 512 GB, con las tablas Engram en SSD y unas cifras medidas de 29 s de carga, 217 GB de proceso, 66,0 tokens/s de decodificacion y 1.900 tokens/s de prefill. Es el caso de uso principal y el unico validado por el autor.
- Procesamiento de prompts largos en local: con 1.900 tokens/s de prefill sobre un prompt de 33.000 tokens, es adecuado para tareas de resumen o analisis de documentos extensos sin salir de la maquina.
- Investigacion sobre cuantizacion extrema en MoE: el repo documenta con detalle la asignacion de bits por capa, la calibracion y la reduccion de error, por lo que sirve como referencia reproducible para estudiar el impacto de bajar expertos de 4 a 2-3 bits.
- Evaluacion de tecnicas de abliteration: al heredar la edicion de OpenUncensored, permite estudiar el efecto de eliminar rechazos sobre calidad y seguridad en un modelo de gran escala.
- Pruebas de decodificacion especulativa con MTP: la cabeza MTP se conserva a precision de origen (7,5 GiB) y puede activarse para medir ganancias de throughput frente a decodificacion estandar.
- Experimentos de offload a SSD: la opcion `deepseek_v41_engram_ssd_offload` permite medir el equilibrio entre memoria residente y latencia en equipos con RAM limitada.
- Generacion de codigo o matematicas en local: el modelo base es de proposito general y la prueba de humo incluyo aritmetica, pero no hay benchmarks que respalden el rendimiento en estas tareas tras la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad no se ha medido y que solo se han hecho pruebas de humo (aritmetica, una explicacion de 970 tokens, un prompt de pensamiento y una peticion que el modelo original rechaza).

Las unicas cifras de rendimiento disponibles son de inferencia en un Mac Studio de 512 GB con offload de Engram a SSD:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 29 s |
| Memoria del proceso oMLX | ~217 GB |
| Decodificacion (968 tokens, thinking off) | 66,0 tokens/s |
| Prefill (prompt de 33.000 tokens) | 1.900 tokens/s |
| Cache KV | ~1,9 kB/token; 61 MB a 32.768 tokens |

## Requisitos de hardware

- VRAM/RAM estimada: 404,1 GiB en disco; con las tablas Engram en SSD el proceso oMLX retiene unos 217 GB de memoria. Sin offload, las tablas Engram anaden 189 GiB de RAM.
- Equipo de referencia: Mac Studio de 512 GB. El autor indica que deberia caber en un Mac de 256 GB con offload, pero no lo ha probado.
- GPU consumer: no cabe en ninguna GPU de consumo; el checkpoint completo supera los 400 GB y las tablas Engram por si solas ocupan 188,8 GiB.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior en Apple Silicon. No hay versiones GGUF, vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: 66,0 tokens/s de decodificacion y 1.900 tokens/s de prefill en el equipo de referencia, con thinking desactivado.
- Configuracion obligatoria: activar `deepseek_v41_engram_ssd_offload` antes de la primera carga para evitar que las tablas Engram se fijen en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (oQ2.7e-ngram-mtp) | 265.013.275.858 | no disponible | 2-3 bits en expertos, FP8 en Engram | MIT | MLX, 404,1 GiB |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp | 265.013.275.858 | no disponible | Pesos a precision original | MIT | MLX; el autor lo recomienda frente a este |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp | 265.013.275.858 | no disponible | 2-3 bits en expertos, Engram en 4 bits | MIT | MLX; misma computacion salvo las dos shards Engram |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp | 265.013.275.858 | no disponible | oQ 2.7e | no disponible | MLX; version sin abliteration de la misma cuantizacion |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MXFP4/FP8 originales | no disponible | Modelo base de DeepSeek |

## Limitaciones y advertencias

- La calidad no esta medida: no se ha ejecutado ningun benchmark, solo pruebas de humo. Bajar los expertos de 4 bits a 2 y 3 bits implica una perdida real de precision.
- El propio autor recomienda usar `bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp`, que conserva la precision original, si hay hardware para ello.
- El proceso de ensamblaje fue manual: se sustituyeron las dos shards Engram de 4 bits del build oQ2.7e-mtp por las dos shards FP8 del build oQ4e y se editaron indice y config. El resto de tensores es identico al repo oQ2.7e-mtp.
- La edicion de abliteration elimina el comportamiento de rechazo y las salidas no estan filtradas; la responsabilidad de uso recae en quien despliega el modelo.
- Dependencia estricta de oMLX 0.8.6rc2 o superior; no hay soporte documentado para otros runtimes.
- Sin offload de Engram, el consumo de RAM crece en 189 GiB, lo que puede impedir la carga en equipos de 256 GB.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni limites de contexto declarados.
- Licencia MIT heredada del release original, sin restricciones adicionales conocidas para uso comercial.
- El repo no incluye cuantizacion del cache KV; el consumo estimado es de ~1,9 kB por token segun el almacenamiento de oMLX.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp
- Modelo base (edicion sin censura): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build oQ4e recomendado por el autor: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp
- Build oQ2.7e-mtp del que deriva este repo: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp
- Cuantizacion equivalente sin abliteration: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
