# bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp es una cuantizacion MLX de precision mixta (nivel oQ 2.7 enhanced) del modelo abliterado OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, a su vez derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214. Lo publica el usuario bspar y esta pensado para ejecutarse con oMLX (a partir de la version 0.8.6rc2) sobre Apple silicon, en concreto en equipos con memoria unificada muy alta (Mac Studio de 512 GB, con expectativa de encajar en 256 GB si las tablas Engram se leen desde SSD).

El modelo base es un transformer MoE con 105.264.523.058 parametros totales segun los metadatos del Hub, e incorpora dos componentes singulares: tablas Engram (n-gram) de gran tamano y una cabeza MTP (multi-token prediction) opcional. La cuantizacion reduce los expertos enrutados de MXFP4 a 2 y 3 bits afines (grupo 64), las lineales de atencion y expertos compartidos de FP8 a 8 bits afines, y las tablas Engram de FP8 a 4 bits afines, dejando embeddings, cabeza de salida, normas y gates en BF16/F32.

Su relevancia es acotada pero clara: permite ejecutar en local un modelo MoE de mas de 100.000 millones de parametros en hardware Apple con 329,7 GiB en disco, a costa de una perdida de precision no medida. El propio autor advierte de que la calidad no esta evaluada y recomienda la variante oQ4e cuando sea posible ejecutarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con tablas Engram (n-gram) y cabeza MTP opcional; torre de vision incluida |
| Parametros totales | 105.264.523.058 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una prueba de prefill con prompt de 33.000 tokens) |
| Tipos de cuantizacion | oQ 2.7 enhanced (MLX): expertos enrutados 2/3 bits afines grupo 64; atencion y expertos compartidos 8 bits afines grupo 64; `wo_a` en BF16; Engram `wkv` en MXFP8; tablas Engram 4 bits afines grupo 32; MTP a precision original; embeddings/head/norms/gates en BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); 329,7 GiB en disco; repo de 354,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek V4.1 en variante Flash, un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa (46.080 expertos en total), segun los detalles de cuantizacion del README. Ademas de los expertos enrutados, incluye lineales de atencion, expertos compartidos, tablas Engram (n-gram) de 188,8 GiB en el release original en FP8, una cabeza MTP de tres bloques para decodificacion multi-token y una torre de vision con aligner de 0,9 GiB en BF16.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. La modificacion de "uncensoring" es una abliteracion realizada por OpenUncensored que elimina el comportamiento de rechazo; este repositorio solo cuantiza ese release y hereda la edicion sin cambios propios. La cuantizacion se hizo con oQ (oMLX 0.8.6rc2) usando una matriz de importancia de 512 muestras de 512 tokens, asignacion de anchos de bit por capa segun sensibilidad medida y refinamiento de codigo oQe, que reporta una reduccion del 16,2 % en el error ponderado por Hessian en los 120 tensores de expertos enrutados. La calibracion cubrio 46.077 de los 46.080 expertos; los tres restantes (experto 197 de la capa 18 en sus tres proyecciones) se cuantizaron con importancia uniforme.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento ("thinking") activable o desactivable mediante `chat_template_kwargs.enable_thinking`.
- Razonamiento multi-paso y resolucion de problemas, segun las pruebas de humo mencionadas (aritmetica, explicacion de 970 tokens, prompt de thinking).
- Capacidades de vision por la torre de vision y aligner incluidos en BF16.
- Decodificacion especulativa mediante la cabeza MTP (multi-token prediction), activable con `mtp_enabled`.
- Memoria n-gram mediante tablas Engram, con opcion de lectura bajo demanda desde SSD (`deepseek_v41_engram_ssd_offload`).
- Comportamiento sin rechazos por la abliteracion heredada del modelo base.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Studio de 512 GB: el modelo cabe con las tablas Engram en SSD (unos 217 GB residentes en el proceso oMLX) y ofrece 65,8 tokens/s de decode y 1.790 tokens/s de prefill, adecuado para asistentes locales sin dependencia de la nube.
- Experimentacion con modelos MoE de gran escala en Apple silicon: permite estudiar el comportamiento de un MoE de 105.000 millones de parametros y de las tablas Engram sin cluster GPU.
- Evaluacion de tecnicas de cuantizacion extrema: el repo documenta el reparto de bits por capa y el error ponderado por Hessian, por lo que sirve como caso de estudio de oQ 2.7 frente a oQ4e.
- Generacion de texto sin filtros de rechazo en entornos de investigacion controlados: util para estudiar el efecto de la abliteracion en la distribucion de respuestas.
- Pruebas de decodificacion especulativa con MTP: la cabeza MTP se conserva a precision original, lo que permite medir su impacto en latencia frente a la decodificacion estandar.
- Procesamiento de prompts largos: con 1.790 tokens/s de prefill en un prompt de 33.000 tokens, es viable para tareas de resumen o analisis de documentos extensos en local.
- Vision en local: la torre de vision en BF16 (0,9 GiB) permite tareas de comprension de imagen junto al modelo de texto, aunque no se detallan resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad no esta medida y que solo se hicieron pruebas de humo (aritmetica, una explicacion de 970 tokens, un prompt de thinking y una peticion que el modelo original rechaza). Los unicos datos de rendimiento son de inferencia en un Mac Studio de 512 GB con offload de Engram a SSD: carga en 29 s, unos 217 GB retenidos por el proceso oMLX, 65,8 tokens/s de decode con thinking desactivado y 1.790 tokens/s de prefill sobre un prompt de 33.000 tokens.

## Requisitos de hardware

- Memoria: 329,7 GiB en disco; con las tablas Engram (114,4 GiB) en SSD, el proceso oMLX retiene unos 217 GB de memoria. El autor espera que quepa en un Mac de 256 GB, aunque no lo ha probado.
- GPU recomendadas: Apple silicon con memoria unificada muy grande (Mac Studio de 512 GB medido). No es ejecutable en GPUs consumer NVIDIA ni en Apple silicon de 64/128 GB.
- Cabe en consumer GPU: no.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (libreria mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Configuracion critica: activar `deepseek_v41_engram_ssd_offload` antes de la primera carga para evitar 114 GiB adicionales en RAM.
- Cache KV: no se almacena en el repo; oMLX usa unos 1,9 kB por token (61 MB a 32.768 tokens) sin cuantizacion de KV.
- Latencia y throughput: 65,8 tokens/s de decode y 1.790 tokens/s de prefill en el Mac Studio de 512 GB citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp (este) | 105,26 mil millones | no disponible | oQ 2.7 enhanced, 3,264 bits/peso sin Engram | MIT | MLX, 329,7 GiB |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp | 105,26 mil millones | no disponible | oQ 4e, pesos a precision original | MIT | MLX; recomendado por el autor |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp | 105,26 mil millones | no disponible | oQ 2.7 con tablas Engram en FP8 | MIT | MLX; 74 GiB mas de disco |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp | 105,26 mil millones | no disponible | oQ 2.7 enhanced | no disponible | MLX; version sin abliterar |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | 105,26 mil millones | no disponible | MXFP4/FP8 originales | MIT | safetensors; modelo base de este repo |

## Limitaciones y advertencias

- La calidad no esta medida: solo hay pruebas de humo y el paso de expertos de 4 bits a 2 y 3 bits implica una perdida real de precision. El autor recomienda oQ4e si el hardware lo permite.
- El efecto de cuantizar las tablas Engram a 4 bits no se ha medido.
- La abliteracion elimina el comportamiento de rechazo y las salidas no estan filtradas; la responsabilidad de uso recae en el usuario.
- No se dispone de datos de sesgos, alucinacion, idiomas soportados ni evaluaciones de seguridad.
- Requiere oMLX 0.8.6rc2 o superior y hardware Apple silicon con memoria unificada muy alta; no hay soporte documentado para otros runtimes.
- El repositorio ocupa 354,0 GB y el checkpoint 329,7 GiB, lo que exige almacenamiento considerable.
- Los tensores laterales `basis.*` y `strength.*` de la abliteracion original no se incluyen en este repo.
- No hay informacion sobre tool calling, agentes ni capacidades multilingues; no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp
- Modelo base (abliterado): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante oQ4e recomendada por el autor: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp
- Variante con tablas Engram en FP8: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp
- Version sin abliterar en oQ2.7e: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp
- Herramienta de cuantizacion oMLX/oQ: https://github.com/jundot/omlx
