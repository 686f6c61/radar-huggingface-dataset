# godspede/Inkling-2-Mini-Hive-GGUF

## Resumen

Inkling-2-Mini-Hive-GGUF es un conjunto de cuantizaciones GGUF del modelo base Inkling-AI/Inkling-2-Mini, publicadas por el desarrollador godspede (Zack Frank) para servir el modelo en una sola GPU mediante su motor propio `construct-llama-hive`. El paquete incluye tres ficheros: una cuantizacion mixta "loop-aware" con rotacion offline RWHT128 (17,74 GiB), una version identica sin rotar compatible con `llama.cpp` estandar, y un drafter especulativo DFlash2 de 352 MiB para decodificacion especulativa.

El modelo base es un transformer con arquitectura de bucles: 24 capas totales organizadas en 6 capas Prelude, 12 capas Core que se ejecutan tres veces por token y 6 capas Coda de una sola pasada. El checkpoint BF16 original ocupa 48,64 GiB y el safetensors declara 494.491.136 parametros totales, si bien el autor etiqueta el modelo como MoE. La innovacion principal del repo es la asignacion de bits consciente del bucle (mas precision Q6_K/Q5_1 en las capas Core repetidas) combinada con una rotacion Rademacher Walsh-Hadamard de 128 anchos aplicada offline a los pesos.

Es relevante porque demuestra una tecnica de cuantizacion que supera a `IQ4_NL` en divergencia KL (−64,9 %) y en GSM-100 (96/100 frente a 94/100) ocupando solo 1,32 GiB mas, y porque documenta el despliegue en una RTX 3090 Ti a 169 tok/s con ventanas KV de 128K a 1M mediante MFlashKV v2. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (6 capas Prelude + 12 capas Core ejecutadas 3x + 6 capas Coda); etiquetado como MoE por el autor |
| Parametros totales | 494.491.136 (safetensors); checkpoint BF16 de 48,64 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | 128K–1M (segun MFlashKV v2 del informe tecnico) |
| Tipos de cuantizacion | LoopQ6K-DownQ51-Core (mixta Q6_K/Q5_1), RWHT128 rotada, DFlash2 Q4_K con selector Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Inkling-2-Mini distribuye 24 capas en tres bloques funcionales: 6 capas Prelude (L0–L5) que se ejecutan una vez, 12 capas Core (L6–L17) que se ejecutan tres veces por token y 6 capas Coda (L18–L23) de una sola pasada. Esta repeticion hace que el error de cuantizacion en el bloque Core se componga a lo largo de las tres pasadas, lo que motiva la estrategia de cuantizacion del repo.

El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica del paquete GGUF es doble: por un lado, la asignacion loop-aware de precision, que concentra Q6_K y Q5_1 en el Core repetido y mantiene las capas externas mas ajustadas, superando a una cuantizacion uniforme All24-Q5K mayor (17,84 GiB, KL 0,00465) con menos VRAM (17,74 GiB, KL 0,00430); por otro, la rotacion offline RWHT128, que aplica una transformada de Rademacher Walsh-Hadamard de 128 anchos a los pesos y se empareja con rotacion viva de activaciones y `imatrix-rwht128`, bajando la KL a 0,00394. Ademas se incluye un drafter especulativo DFlash2-Mix para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repo).
- Razonamiento aritmetico y resolucion de problemas tipo GSM (evaluado con GSM-100 oficial, 96/100 en la variante RWHT128).
- Ejecucion de capas Core en bucle, lo que aporta profundidad efectiva sin aumentar el numero de parametros.
- Decodificacion especulativa mediante el drafter DFlash2-Mix companion.
- Soporte de ventanas de contexto largas (128K–1M) con MFlashKV v2 segun el informe tecnico.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat en una sola GPU consumer: el fichero LoopQ6K-DownQ51-Core (17,74 GiB) cabe en una RTX 3090 Ti de 24 GB y permite servir conversaciones multi-turno con contexto largo gracias a MFlashKV v2, segun el informe tecnico del autor.
- Razonamiento aritmetico en produccion: el modelo obtiene 96/100 en GSM-100 oficial con la variante RWHT128, por lo que es adecuado para tareas de calculo y resolucion de problemas paso a paso en pipelines automatizados.
- Despliegue con `llama.cpp` estandar: la variante sin rotar `Inkling-2-Mini-LoopQ6K-DownQ51-Core.gguf` funciona como drop-in en `llama.cpp` sin motor modificado, lo que simplifica la integracion en infraestructura existente.
- Aceleracion de inferencia con decodificacion especulativa: el drafter DFlash2-Mix (352 MiB) se combina con `--spec-draft-n-ubatch 16` para reducir la latencia por token en servidores con `construct-llama-hive`.
- Investigacion en cuantizacion: el repo sirve como referencia reproducible de asignacion loop-aware de bits y rotacion RWHT128, con metricas de KL y top-1 medidas contra el checkpoint BF16.
- Prototipado de agentes con contexto extendido: la ventana de 128K–1M permite mantener historiales largos de herramientas y observaciones en flujos multi-paso, aunque la informacion sobre tool calling no esta confirmada.
- Evaluacion comparativa de tecnicas de cuantizacion: los ficheros permiten medir el impacto de la rotacion offline frente a la cuantizacion estandar en el mismo checkpoint base.

## Benchmarks y rendimiento

| Metrica | LoopQ6K RWHT128 | LoopQ6K sin rotar | IQ4_NL (referencia) | All24-Q5K (referencia) |
|---|---:|---:|---:|---:|
| Tamano | 17,74 GiB | 17,74 GiB | 16,42 GiB | 17,84 GiB |
| KL vs BF16 | 0,00394 | 0,00430 | 0,01121 | 0,00465 |
| Mejora vs IQ4_NL | −64,9 % | −61,6 % | — | — |
| Top-1 match | 79/80 | 80/80 | 79/80 | 79/80 |
| GSM-100 oficial | 96/100 | no disponible | 94/100 | no disponible |

El informe tecnico del autor reporta 169 tok/s en una RTX 3090 Ti con el motor `construct-llama-hive`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,74 GiB para el fichero LoopQ6K-DownQ51-Core (rotado o sin rotar); 352 MiB adicionales para el drafter DFlash2-Mix.
- GPU recomendadas: RTX 3090 Ti (validada por el autor a 169 tok/s), A100, H100 y RTX 4090 (24 GB, suficiente para el fichero principal).
- Cabe en GPU consumer de 24 GB; en tarjetas de 16 GB no cabe el fichero principal sin offloading.
- Opciones de despliegue: `construct-llama-hive` (obligatorio para la variante RWHT128, con `INKLING_RWHT128_WEIGHTS=1`), `llama.cpp` estandar (solo para la variante sin rotar), `llama-server` con `-ctk q4_0 -ctv q4_0 -ngl 999`.
- Latencia y throughput: 169 tok/s reportados en RTX 3090 Ti con decodificacion especulativa activada.
- La variante RWHT128 cargada en `llama.cpp` sin modificar produce salida invalida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Hive (este repo) | 494M (safetensors) | 128K–1M | Apache-2.0 | GGUF en HF | Requiere motor propio para RWHT128 |
| Inkling-2-Mini (base) | 494M (safetensors) | no disponible | Apache-2.0 | BF16 en HF | Checkpoint de referencia de 48,64 GiB |
| IQ4_NL (cuantizacion shipped) | mismo base | mismo base | Apache-2.0 | GGUF | KL 0,01121, GSM-100 94/100 |
| All24-Q5K (cuantizacion uniforme) | mismo base | mismo base | Apache-2.0 | GGUF | KL 0,00465, 17,84 GiB |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La variante `*-RWHT128.gguf` solo funciona con `construct-llama-hive`; cargarla en `llama.cpp` sin modificar genera salida invalida.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- El autor etiqueta el modelo como MoE pero el safetensors declara 494.491.136 parametros totales; no se especifican parametros activos ni la configuracion de expertos.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni proceso de alineacion (RLHF/DPO).
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta verificado.
- El rendimiento de 169 tok/s esta medido en una RTX 3090 Ti concreta y con el motor del autor; no es extrapolable a otros entornos.
- La licencia Apache-2.0 permite uso comercial, pero el motor `construct-llama-hive` y las dependencias deben verificarse por separado.
- El contexto de 128K–1M depende de MFlashKV v2 y de la configuracion del motor; no se garantiza en `llama.cpp` estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/godspede/Inkling-2-Mini-Hive-GGUF
- Modelo base: https://huggingface.co/Inkling-AI/Inkling-2-Mini
- Motor `construct-llama-hive`: https://github.com/godspede/construct-llama-hive
- Informe tecnico: https://famelos.com/inkling-hive/inkling-hive-frontier.html
- Autor (web): https://famelos.com/
- Autor (GitHub): https://github.com/godspede
- Conceptos de rotacion KV RWHT128 (Eris): https://eriskii.net/research/inkling-ikv
