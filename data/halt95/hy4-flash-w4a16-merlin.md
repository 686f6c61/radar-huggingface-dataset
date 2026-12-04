# halt95/Hy4-flash-W4A16-Merlin

## Resumen

Hy4-flash W4A16-Merlin es una cuantización de 4 bits del modelo Hy4-flash de Tencent, un transformer de tipo MoE con 220.000 millones de parámetros totales (de los cuales 63.500 millones corresponden a los parámetros Engram) y una ventana de contexto de 262.144 tokens. La ficha de Hugging Face reporta 89.558.262.182 parámetros en los safetensors, cifra que no coincide con los 220.000 millones que declara la model card del autor de la cuantización; esta discrepancia se explica porque buena parte de los pesos (tablas Engram, embedding de tokens) se mantienen en RAM del host y no se contabilizan en el recuento de safetensors del repositorio. El modelo base es obra de Tencent y la cuantización la firma el usuario halt95.

El problema que resuelve esta versión es el de servir un modelo MoE de gran tamaño con contexto largo en hardware consumer: gracias a la cuantización W4A16 de los expertos enrutados, al mantenimiento de las tablas Engram en FP8 en RAM fijada y a un KV cache en FP8, el checkpoint ocupa 152,6 GB y puede servirse en cuatro GPU de 24 GB (RTX 3090), algo imposible con el modelo en BF16 o FP8.

Es relevante ahora porque demuestra que un MoE de 220.000 millones con 262K de contexto puede ejecutarse en GPUs Ampere sin NVLink, con decodificación especulativa (DFly2) y decodificación de un solo flujo a 111,9 tok/s a 4K. No obstante, requiere el motor Merlin 3.0.2.2 o superior, un fork de vLLM específico para Ampere y Ada; ni vLLM estándar ni versiones anteriores de Merlin pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento latente (latent-moe), tablas Engram y cabezal de decodificacion especulativa DFly2 |
| Parametros totales | 220.000 millones (incluye 63.500 millones de parametros Engram); 89.558.262.182 segun safetensors del repo |
| Parametros activos | 16 expertos enrutados por capa de un total de 512 (numero total de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 (expertos enrutados, RTN simetrico, grupo 128), FP8 block-128 (proyecciones de atencion), FP8 (tablas Engram), INT4 (capas lineales del drafter DFly2), BF16 (resto) |
| Idiomas soportados | Ingles (en) |
| Licencia | Tencent Hy License 1.0 (license: other) |
| Formato de pesos | safetensors con layout compressed-tensors; requiere vLLM con motor Merlin |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer de mezcla de expertos con 512 expertos enrutados por capa, de los que 16 se activan por token, y con un mecanismo adicional denominado Engram que aporta 63.500 millones de parametros en cuatro tablas de 660 millones de filas de 96 valores cada una. La cuantizacion conserva las proyecciones de atencion `q_b_proj`, `o_proj` y `linear_gate` de las capas 1 a 41 en FP8 block-128 tal y como las publica Tencent en `tencent/Hy4-flash-FP8`, mientras que los expertos enrutados pasan a W4A16 con redondeo al mas cercano (RTN), simetrico y sin calibracion, con grupo de tamano 128. El resto de componentes (capa 0, proyecciones de atencion restantes, expertos compartidos, proyecciones latentes, routers, indexers, normas, `lm_head`, embedding de tokens y codificador de vision) se mantienen en BF16.

La innovacion tecnica clave es el esquema de servicio: las cuatro tablas Engram se almacenan en FP8 con una escala por fila y residen en RAM del host fijada (pinned host RAM) en lugar de en la VRAM de las GPU, y el embedding de tokens tambien se mantiene en RAM del host. El drafter DFly2 de 5 capas emplea capas lineales en INT4 y decodificacion especulativa con K=3 por defecto. El KV cache se sirve en FP8 con el formato `fp8_ds_mla`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo thinking activable y esfuerzo de razonamiento configurable (la model card cita "reasoning effort high").
- Procesamiento de contexto largo de hasta 262.144 tokens, con un pool de KV de 609.398 tokens en VRAM.
- Decodificacion especulativa mediante el drafter DFly2 integrado, que acelera la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Vision: el codificador de vision esta presente en los pesos, pero Merlin no lo carga; la entrada de imagenes no esta soportada en esta build.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada y responder preguntas sobre el conjunto sin fragmentacion.
- Asistentes conversacionales de codigo: el contexto largo permite mantener el historial completo de un repositorio en la ventana y generar parches coherentes con el resto del codigo.
- Procesamiento por lotes de resumenes largos: la velocidad de prefill de 1.749 tok/s en un prompt de 100K tokens permite procesar documentos de gran tamano en pipelines de resumen sin cuellos de botella.
- Despliegue en laboratorios con GPUs consumer: cuatro RTX 3090 de 24 GB sin NVLink bastan para servir el modelo completo con contexto nativo, lo que habilita experimentacion con un MoE de 220.000 millones en entornos sin A100/H100.
- Investigacion sobre cuantizacion y decodificacion especulativa: el checkpoint y el motor Merlin permiten medir el impacto de W4A16, FP8 KV y DFly2 en calidad y latencia sobre hardware Ampere.
- Generacion de texto interactiva de baja latencia: con 111,9 tok/s en decodificacion de un solo flujo a 4K, es adecuado para aplicaciones de chat o autocompletado donde la latencia percibida importa.
- Razonamiento de un solo flujo con thinking activado: util para tareas de analisis que requieren cadenas de razonamiento largas sin sacrificar velocidad de decodificacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Si incluye mediciones de velocidad realizadas con Merlin 3.0.2.3 sobre 4x RTX 3090 sin NVLink, a 220 W, con P2P activo y medidas el 2026-11-27:

| Metrica | Valor |
|---|---|
| Decodificacion a 4K (un flujo, K=3) | 111,9 tok/s |
| Decodificacion a 262K (un flujo, K=3) | 108,8 tok/s |
| Prefill en prompt de 100K | 1.749 tok/s |
| Pool de KV en VRAM (FP8) | 609.398 tokens |
| Tamano del checkpoint | 152,6 GB |

La propia model card advierte que la version 3.0.2.2 de la tarjeta anterior reportaba 75,7 / 67,1 / 89,3 tok/s a 4K / 128K / 262K, y que ambas series se midieron con drivers y prompts distintos, por lo que la diferencia no es una mejora comparable. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 88,0 GB de pesos en las GPU (sin Engram) mas el KV cache FP8; el pool de 609.398 tokens cabe en cuatro GPU de 24 GB.
- RAM del host: aproximadamente 60 GiB fijados para las tablas Engram en FP8; se recomienda disponer de unos 140 GiB libres antes del arranque.
- GPU recomendadas: 4x RTX 3090 (24 GB, Ampere, sm86) sin NVLink, segun las mediciones del autor; tambien deberian servir GPUs Ada, aunque no se aportan mediciones.
- Cabe en GPU consumer: si, en cuatro RTX 3090; no cabe en una sola GPU consumer.
- Opciones de despliegue: exclusivamente el motor Merlin 3.0.2.2 o superior (fork de vLLM para Ampere y Ada); vLLM estandar y versiones anteriores de Merlin no pueden servirlo.
- Latencia y throughput: 111,9 tok/s de decodificacion a 4K y 108,8 tok/s a 262K en un solo flujo con K=3; 1.749 tok/s de prefill en un prompt de 100K.
- Existe una build alternativa con Engram en BF16 (rama `engram-bf16`) que ocupa 214,7 GB de descarga y requiere unos 198 GiB de RAM del host; no fue probada en hardware por falta de RAM en el host de cuatro tarjetas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash W4A16-Merlin (esta ficha) | 220.000 M totales (89.558 M en safetensors) | 262.144 | Tencent Hy License 1.0 | Hugging Face, requiere Merlin 3.0.2.2+ |
| tencent/Hy4-flash (BF16) | 220.000 M totales | 262.144 | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4-flash-FP8 | 220.000 M totales | 262.144 | Tencent Hy License 1.0 | Hugging Face |

No se dispone de datos de rendimiento de benchmarks que permitan comparar la calidad de esta cuantizacion con la del modelo base ni con alternativas de otros fabricantes; la model card solo menciona una comparacion de divergencia KL frente a BF16 en la seccion de calidad, sin cifras en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La entrada de imagenes no esta soportada aunque el codificador de vision este en los pesos, porque Merlin no lo carga.
- Dependencia estricta del motor Merlin 3.0.2.2 o superior; no funciona con vLLM estandar, lo que limita la portabilidad y el soporte.
- La cuantizacion W4A16 de los expertos con RTN y sin calibracion puede degradar la calidad frente al modelo en BF16 o FP8; la model card no publica benchmarks de calidad que lo cuantifiquen.
- La discrepancia entre los 220.000 millones de parametros declarados y los 89.558 millones de safetensors exige verificar el inventario de pesos antes de desplegar.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no disponible en la informacion proporcionada, pero aplicable por tratarse de un modelo generativo.
- La licencia Tencent Hy License 1.0 impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- El rendimiento medido corresponde a un hardware concreto (4x RTX 3090, 220 W, sin NVLink) y a una version concreta del motor; no debe extrapolarse a otras configuraciones.
- La build con Engram en BF16 no ha sido probada en hardware y requiere aproximadamente 198 GiB de RAM del host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Hy4-flash-W4A16-Merlin
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Modelo base en FP8: https://huggingface.co/tencent/Hy4-flash-FP8
- Motor Merlin: https://github.com/halt95/merlin-engine
- Registro de cambios de Merlin (mediciones 3.0.2.3): https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.3/docs/CHANGELOG.md#measured-on-merlin-3023
- Licencia: https://huggingface.co/halt95/Hy4-flash-W4A16-Merlin/blob/main/LICENSE
- Discord del autor: https://discord.gg/jVDYAwdGzt
- Ko-fi del autor: https://ko-fi.com/halt95
