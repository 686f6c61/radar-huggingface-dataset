# 1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom

## Resumen

`qwen3.5-35b-a3b-mtp-loom` es un paquete de despliegue para el motor AMD Loom, publicado por el usuario 1bit-MONSTER, que empaqueta el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` derivado de `unsloth/Qwen3.5-35B-A3B-MTP-GGUF` (cuantizacion de la familia Qwen3.5-35B-A3B-MTP). No es un modelo nuevo entrenado por el autor, sino una receta de servicio: programas `.loom` y un `model.json` generados con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo".

El interes practico es doble: por un lado, ofrece una cuantizacion calibrada (UD-Q4_K_XL, 22,85 GB) elegida mediante un criterio medido de divergencia KL frente al BF16 de referencia (KLD 0,0103; 96,28 ± 0,30 % de coincidencia en token top-1); por otro, documenta una comparativa de rendimiento Loom frente a llama.cpp ROCm en el mismo hardware, con un prefill entre un 85 % y un 127 % mas rapido que compensa una decodificacion entre un 16 % y un 25 % mas lenta.

Su relevancia actual es el soporte de decodificacion especulativa con MTP (depth 3 en las mediciones de un solo flujo) sobre GPUs integradas AMD sin disco de alto ancho de banda dedicado, un escenario de inferencia local poco cubierto por las herramientas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Qwen3.5, segun el identificador del checkpoint `35B-A3B`) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (segun el identificador del modelo base; no se han publicado los parametros activos exactos) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el identificador del modelo base) |
| Longitud de contexto | No disponible como valor oficial; se han medido cargas y prompts de hasta 32k tokens |
| Tipos de cuantizacion | UD-Q4_K_XL (paquete distribuido, 22,85 GB); en la escalera de referencia del autor: BF16 (71,07 GB), Q8_0 (37,80 GB) y Q3_K_M local (17,15 GB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf) mas programas `.loom` y `model.json` para el motor Loom |

## Arquitectura y entrenamiento

El checkpoint subyacente corresponde a Qwen3.5-35B-A3B-MTP, un modelo de tipo Mixture-of-Experts de 35B de parametros totales y aproximadamente 3B activos, con una cabeza de Multi-Token Prediction (MTP) que permite decodificacion especulativa: se borradorizan varios tokens en paralelo y los tokens aceptados se validan contra el modelo objetivo. La model card no detalla la arquitectura interna (numero de capas, atencion lineal o tension de atencion, dimension de cada experto) ni los datos de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Tampoco se indica el contexto nativo maximo.

El trabajo del autor se limita a la cuantizacion y el empaquetado para Loom. La escalera de cuantizaciones mide divergencia KL de cada archivo frente al BF16 de referencia (perplejidad 7,0099 ± 0,27014, scoring con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, CPU con `-ngl 0 -t 4`, sha256 de referencia `d6583422…`). Regla de seleccion declarada: la cuantizacion mas pequena que supera el 95 % de coincidencia en token top-1 con al menos un error estandar de margen. El paquete UD-Q4_K_XL cumple con 96,28 ± 0,30 %, mientras que el Q3_K_M local sin imatrix cae a 87,70 ± 0,51 %.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable a traves de `chat_template_kwargs.enable_thinking` (el autor recomienda desactivarlo en las pruebas de latencia).
- Decodificacion especulativa con MTP, configurada con profundidad 3 en las mediciones de un solo flujo.
- Razonamiento, codigo y matematicas: presumibles por la familia Qwen3.5, pero no documentadas en la ficha proporcionada.
- Capacidades multilingues: no disponibles en la informacion del autor.
- Servicio concurrente: la ficha reporta una medicion con 4 flujos paralelos (157,3 tokens/s agregados).
- Sin datos sobre tool calling, function calling, uso de agentes, vision o audio en la documentacion disponible.

## Casos de uso

- **Asistente local de programacion en estacion de trabajo**: despliegue con `loom-serve` sobre una APU Strix Halo y consumo via endpoint compatible con OpenAI. Adecuado porque el prefill rapido (2319,6 tokens/s en documentos de 1k) reduce el coste de reenviar plantillas de contexto largas en cada peticion.
- **Procesamiento de documentos largos con RAG**: el motor mantiene contexto medido de 32k tokens con prefill de 2135,3 tokens/s y decodificacion de 38,2 tokens/s; util para resumen, extraccion de entidades y Q&A sobre informes extensos generados en memoria agotando 22,85 GB de pesos.
- **Evaluacion y experimentacion con decodificacion especulativa**: paquete autocontenido para reproducir la escalera de cuantizaciones y medir divergencia KL frente a BF16 con `llama-perplexity --kl-divergence`, comparando politicas MTP sin reentrenar.
- **Benchmarking de motores de inferencia en GPUs AMD**: la ficha incluye metodologia y tablas comparando Loom con llama.cpp ROCm sobre el mismo GGUF y hardware, lo que sirve como base reproducible para decidir motor segun la carga (prefill intensivo frente a decodificacion).
- **Servidor de inferencia multiusuario de baja concurrencia**: con `--pool_backing=fixed` y agrupacion de 4 flujos (157,3 tokens/s agregados frente a 137,4 de llama.cpp) para equipos pequenos de desarrollo que no tienen GPU dedicada.
- **Integracion en pipelines internos con API OpenAI-compatible**: el endpoint `/v1/chat/completions` permite sustituir clientes existentes sin cambios de codigo de cliente, con la cautela de que el motor es especifico de Loom y de GPUs AMD.
- **Control de calidad de cuantizaciones en produccion**: el criterio de aceptacion (95 % de coincidencia top-1 por encima de un error estandar) es directamente reutilizable como puerta de validacion al empaquetar modelos propios con `loom-skills`.

## Benchmarks y rendimiento

La ficha del autor no incluye resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K). Proporciona, en cambio, una escalera de fidelidad de cuantizacion y una comparativa de motor.

**Fidelidad de cuantizacion (KLD frente a BF16 en wikitext-2-raw):**

| Archivo | Tamano | KLD media vs BF16 | Mismo token top-1 |
|---|---|---|---|
| `Qwen3.5-35B-A3B-BF16-00001-of-00002.gguf` (referencia) | 71,07 GB (2 shards) | 0,0000 | 100,00 % |
| `Qwen3.5-35B-A3B-Q8_0.gguf` | 37,80 GB | 0,0043 | 97,38 ± 0,25 % |
| `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` (paquete distribuido) | 22,85 GB | 0,0103 | 96,28 ± 0,30 % |
| `Qwen3.5-35B-A3B-local-Q3_K_M.gguf` (sin imatrix) | 17,15 GB | 0,0774 | 87,70 ± 0,51 % |

**Rendimiento de motor (Loom vs llama.cpp ROCm, mismo GGUF y misma maquina, Ryzen AI Max+ 395 / Radeon 8060S):**

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline (Loom) |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 70,3 | 54,0 | -23 % | 81,2 | 67 % |
| Decode tok/s, contexto 2k | 63,3 | 53,1 | -16 % | 80,0 | 66 % |
| Decode tok/s, contexto 32k | 50,8 | 38,2 | -25 % | 65,8 | 58 % |
| Prefill tok/s, documento 1k | 1256,9 | 2319,6 | +85 % | 8611,7 | 27 % |
| Prefill tok/s, documento 2k | 1270,6 | 2550,9 | +101 % | 8475,2 | 30 % |
| Prefill tok/s, documento 8k | 1267,1 | 2715,9 | +114 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1104,1 | 2494,5 | +126 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 940,9 | 2135,3 | +127 % | 5743,8 | 37 % |
| 4 flujos, decode agregado tok/s | 137,4 | 157,3 | +14 % | 322,5 | 49 % |

Notas metodologicas declaradas por el autor: Loom sirve el preset incluido con espera activa (`completion_spin_ns=4294967295`); llama.cpp ROCm usa sus valores por defecto mas argumentos de servidor no registrados; en las filas de un flujo Loom usa MTP con profundidad 3 y llama.cpp ROCm no usa borradorizacion (decision distinta en cada motor); en las filas de 4 flujos ambos van sin borradorizacion; la fila de porcentaje de tokens aceptados en decodificacion especulativa figura como no aplicable; cada valor es la mediana de una unica sesion; la maquina tenia carga media de 3,52 al inicio y 7,85 al final sobre 32 nucleos, por lo que los valores se consideran suelo y no medicion en reposo. La fila de 4 flujos se midio con la misma carga de trabajo y el margen de ruido del mismo runner es de ±3 %.

## Requisitos de hardware

- **VRAM / memoria unificada**: 22,85 GB solo para los pesos en UD-Q4_K_XL, mas pools de estado y KV cache; el despliegue de referencia usa una APU AMD Ryzen AI Max+ 395 con Radeon 8060S y memoria compartida.
- **GPU recomendadas**: el paquete esta pensado para AMD Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S). No hay datos de ejecucion sobre GPU NVIDIA o AMD discretas en la documentacion disponible.
- **Cabe en GPU consumer**: si, en iGPU Strix Halo con suficiente memoria unificada asignada; no se aportan mediciones en tarjetas como RTX 4090, A100 o H100.
- **Opciones de despliegue**: `hrx-loom[hf]==0.3.0` con `loom-fetch` (descarga y materializacion con `--materialize=copy`) y `loom-serve --model=... '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. En hosts con memlock de 8 MiB hay que lanzar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` o ampliar `ulimit -l`. Tambien se puede usar llama.cpp ROCm con el mismo GGUF, segun la comparativa del autor.
- **Latencia y throughput estimados**: decodificacion de 54,0 tokens/s (prompt corto), 53,1 (2k) y 38,2 (32k); prefill de 2319,6 tokens/s (1k) a 2135,3 tokens/s (32k); 157,3 tokens/s agregados con 4 flujos. El autor advierte que la maquina tenia carga concurrente, por lo que estos valores son un suelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tarea ni de una comparativa publicada frente a modelos de 35B MoE alternativos (por ejemplo, otros miembros de la familia Qwen3.5 o Mixtral de tamano comparable). La unica comparativa disponible es de motor de inferencia sobre el mismo checkpoint, recogida en la seccion de benchmarks.

| Alternativa | Relacion con este paquete | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `unsloth/Qwen3.5-35B-A3B-MTP-GGUF` | Modelo base del que se deriva el GGUF incluido | No disponible | Apache-2.0 (segun la ficha) | Publico en Hugging Face |
| `Qwen3.5-35B-A3B-Q8_0.gguf` | Variante de mayor calidad y tamano de la misma escalera (37,80 GB, 97,38 % top-1) | No disponible | Apache-2.0 | Referenciado por el autor |
| `Qwen3.5-35B-A3B-local-Q3_K_M.gguf` | Variante inferior de la misma escalera (17,15 GB, 87,70 % top-1, por debajo del umbral) | No disponible | Apache-2.0 | Generado localmente por el autor |
| Modelos MoE de ~30-40B alternativos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia apache-2.0 cubre el paquete publicado, pero no se documenta la licencia del modelo base mas alla de la declaracion de la ficha; conviene verificar terminos del modelo Qwen3.5 upstream antes de uso comercial.
- Es un empacado de un solo cuantizacion y un solo preset de motor; no se publican mejoras de calidad derivadas de reentrenamiento.
- Las mediciones de rendimiento presentan sesgos de infraestructura: una unica sesion por metrica, sin repetibilidad, con carga de CPU concurrente elevada (load average 7,85 al final) y con configuracion de borradorizacion asimetrica entre Loom y llama.cpp en las filas de un flujo.
- La decodificacion en Loom es entre un 16 % y un 25 % mas lenta que en llama.cpp ROCm, por lo que no es la mejor opcion para cargas dominadas por generacion de tokens.
- El factor de cuantizacion reduce la fidelidad: 96,28 % de coincidencia top-1 frente a BF16 implica divergencias que pueden afectar tareas sensibles a la precision, como razonamiento matematico extenso o generacion de codigo con APIs poco frecuentes.
- La ventana maxima de contexto no esta documentada oficialmente; las mediciones de 32k demuestran capacidad de servicio, no necesariamente soporte nativo efectivo de contexto.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni funciones de tool calling o agentes; no deben asumirse en produccion sin evaluacion propia.
- Dependencia de un ecosistema joven (`hrx-loom 0.3.0`, IREE, restricciones de memlock e io_uring) y de una GPU concreta AMD; la portabilidad a otros aceleradores no esta verificada.
- La infraestructura de pruebas refleja un servidor de desarrollo con otros procesos activos, de modo que las cifras de esta ficha deben tratarse como referencia, no como garantia de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom
- Modelo base (`unsloth/Qwen3.5-35B-A3B-MTP-GGUF`): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Repositorio Loom en ROCm: https://github.com/ROCm/hrx-system
- Flujo `loom-skills`: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
