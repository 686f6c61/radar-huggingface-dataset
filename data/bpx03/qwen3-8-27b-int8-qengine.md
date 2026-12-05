# bpx03/Qwen3.8-27B-INT8-QEngine

## Resumen

Qwen3.8-27B-INT8-QEngine es una cuantizacion INT8 del modelo Qwen/Qwen3.8-27B, publicada por el usuario bpx03 y empaquetada especificamente para QEngine, un motor de inferencia open source (licencia MIT) disenado para funcionar sobre tres NVIDIA RTX 3090. No se trata de un modelo nuevo ni de un fine-tune, sino de una conversion de pesos que busca acercarse mas al modelo original en BF16 que la alternativa INT4 que QEngine usa por defecto.

El modelo base Qwen3.8-27B pertenece a la familia Qwen3.5 (tag `qwen3_5` en el repositorio) y cuenta con 27.356.728.592 parametros segun los tensores safetensors publicados. La cuantizacion se ha realizado con la herramienta `tools/quant_int8.py` del propio repositorio de QEngine, aplicando INT8 simetrico con grupo de 128 y sin datos de calibracion, partiendo de los pesos oficiales en BF16.

Su relevancia es doble: por un lado demuestra que es posible ejecutar un modelo de ~27B en tres GPU de consumo con una perdida de calidad muy reducida frente a BF16 (KL media de 6,66e-4 y 99,7 % de coincidencia top-1); por otro, documenta con detalle el coste de esa mejora, ya que el INT8 es entre un 20 % y un 33 % mas lento que el INT4 en decodificacion y prefill. El autor lo describe explicitamente como una opcion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); incluye cabeza MTP en BF16 |
| Parametros totales | 27.356.728.592 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (referenciado en las mediciones del pool KV a 262K) |
| Tipos de cuantizacion | INT8 simetrico, grupo 128, sin calibracion; escalas KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout especifico para QEngine, `compressed-tensors`); cabeza MTP en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con aproximadamente 27.360 millones de parametros. El repositorio incluye una cabeza MTP (multi-token prediction) en BF16 (`model_mtp.safetensors`), lo que sugiere que el modelo original soporta decodificacion especulativa mediante prediccion multi-token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se aplica INT8 simetrico con tamano de grupo 128 sobre los pesos BF16 oficiales, sin datos de calibracion, usando el script `tools/quant_int8.py` del repositorio de QEngine. Las escalas FP8 del cache KV provienen del checkpoint INT4 del mismo motor, y la cabeza MTP se mantiene intacta en BF16. El campo `quantization_config` de `config.json` solo describe los ficheros; QEngine infiere los formatos directamente de los tensores, de modo que estos pesos estan disenados para ese motor y no para otros runtimes.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, aunque la model card no detalla capacidades especificas.
- Generacion de codigo: las mediciones del autor incluyen un modo de decodificacion especifico para codigo (276,7 tok/s), lo que indica uso previsto en ese dominio.
- Prediccion multi-token: la presencia de la cabeza MTP en BF16 habilita decodificacion especulativa en QEngine.
- Procesamiento por lotes: validado con rafagas de 8 peticiones paralelas con respuestas correctas.
- Reutilizacion de cache KV: verificado en turnos de seguimiento dentro de una conversacion.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de ~27B en hardware de consumo: tres RTX 3090 con 24 GB cada una permiten servir este checkpoint INT8 con 32 slots y contexto de 262K, algo inviable en una sola tarjeta.
- Asistencia de codigo en local: con 276,7 tok/s en decodificacion de codigo sobre tres tarjetas, es adecuado para autocompletado y generacion en entornos donde no se quiere depender de APIs externas.
- Procesamiento por lotes de documentos largos: el prefill de 4.098 tok/s a 90K tokens permite ingerir contextos extensos en tareas de resumen o extraccion.
- Servicio conversacional multi-turno: la reutilizacion de cache KV verificada en turnos de seguimiento reduce el coste de repetir el historial en cada interaccion.
- Evaluacion de calidad frente a INT4: util para equipos que necesitan medir si la mejora de KL (22 veces menor) se traduce en respuestas mejores en tareas reales antes de fijar una configuracion de produccion.
- Despliegue con concurrencia moderada: con 810 tok/s de salida agregada a concurrencia 8, sirve para un pequeno equipo interno o un prototipo de agente.
- Reproducibilidad de la cuantizacion: el repositorio documenta como reconstruir los pesos con `tools/quant_int8.py`, lo que facilita auditorias y variantes propias.

## Benchmarks y rendimiento

Mediciones del autor sobre 3x RTX 3090 con QEngine. Las columnas de KL y top-1 son de QEngine 1.3.5.2; las de velocidad y pool KV son del 1 de noviembre de 2026 sobre codigo anterior y no se han vuelto a ejecutar.

| Metrica | INT8 | INT4 | Ratio INT8/INT4 |
|---|---:|---:|---:|
| KL vs BF16, media (320 posiciones) | 6,66e-4 | 1,47e-2 | 22x mas cercano |
| Coincidencia top-1 con BF16 | 99,7 % | 95,3 % | no disponible |
| Decodificacion narrativa (tok/s) | 184,6 | 266,6 | 0,69 |
| Decodificacion de codigo (tok/s) | 276,7 | 387,7 | 0,71 |
| Prefill 10K (tok/s) | 4.816 | 6.077 | 0,79 |
| Prefill 90K (tok/s) | 4.098 | 4.866 | 0,84 |
| Agente c=8, salida (tok/s) | 810 | 1.215 | 0,67 |
| Pool KV, 32 slots, contexto 262K (tokens) | 566.272 | 932.864 | 0,61 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que la suite de calidad de 8 pruebas nunca se ha ejecutado sobre estos pesos, por lo que no se sabe si el menor KL se traduce en mejores respuestas en tareas reales.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,6 GB en safetensors, pero el autor indica que una sola tarjeta no puede alojar los pesos; se necesitan al menos dos.
- GPU recomendadas: 3x NVIDIA RTX 3090 es la configuracion de referencia. Con 2 tarjetas funciono con 16 slots o menos en las mediciones del autor.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y presumiblemente en otras tarjetas de 24 GB, siempre en configuracion multi-GPU.
- Motor de despliegue: exclusivamente QEngine 1.3.5.2 o posterior, con Docker (`-e QE_MODEL=/app/models/Qwen3.8-27B-INT8`) o arranque directo (`server/run.sh 8080 --model ...`). No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 184,6 tok/s en decodificacion narrativa, 276,7 tok/s en codigo, 4.816 tok/s de prefill a 10K y 4.098 tok/s a 90K, todo sobre 3x RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-INT8-QEngine | 27,36B | 262K | KL 6,66e-4, top-1 99,7 % | Apache 2.0 | Hugging Face, motor QEngine |
| Qwen3.8-27B INT4 (QEngine) | 27,36B | 262K | KL 1,47e-2, top-1 95,3 % | Apache 2.0 | Hugging Face, motor QEngine |
| Qwen/Qwen3.8-27B (BF16) | 27,36B | no disponible | referencia | Apache 2.0 | Hugging Face |

La comparacion con otros modelos de ~27B de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Opcion experimental: el propio autor la califica como tal y mantiene INT4 como predeterminado para este modelo en QEngine.
- Penalizacion de velocidad: entre un 16 % y un 33 % mas lento que INT4 segun la metrica, porque cada paso de decodificacion lee el doble de bytes de pesos.
- Menor pool KV: 566.272 tokens frente a 932.864 del INT4 con 32 slots y contexto de 262K, es decir, un 39 % menos de capacidad de cache.
- Calidad no validada en tareas reales: la suite de calidad de 8 pruebas nunca se ha ejecutado sobre estos pesos; solo se han hecho comprobaciones rapidas de batching, reutilizacion de KV y rafagas de 8 peticiones.
- Dependencia de un motor concreto: los ficheros estan dispuestos para QEngine y el `quantization_config` no describe la cuantizacion de forma estandar, por lo que no se pueden cargar en otros runtimes sin conversion.
- Requiere multiples GPU: una sola tarjeta no puede alojar los pesos.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica: la model card no aporta informacion al respecto.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bpx03/Qwen3.8-27B-INT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor QEngine: https://github.com/bpx03/QEngine
