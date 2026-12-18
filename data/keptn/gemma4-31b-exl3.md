# keptn/gemma4-31b-exl3

## Resumen

`keptn/gemma4-31b-exl3` es una coleccion de contenedores cuantizados en precision mixta (KTQ-v1, con codebook EXL3-V3 `mad`) del modelo multimodal `google/gemma-4-31B-it`, publicada por el usuario keptn. No es un modelo nuevo: es una reempaquetado optimizado del checkpoint oficial de Google para el runtime Radiance (`2.10.0+`) sobre GPUs AMD ROCm/RDNA4, mediante el plugin fuera de arbol `radiance-ktq`. El objetivo es reducir el peso de 31B parametros a ficheros de entre 18,05 GiB y 26,15 GiB manteniendo las torres multimodales (vision y video) y los embeddings en BF16 sin perdida.

La relevancia practica esta en que permite ejecutar un modelo de 31B con contexto de 262k tokens en configuraciones de consumo profesional: dos RX 9070 de 16 GB (TP2) o una R9700 de 32 GB (TP1). El autor publica una escalera completa de ficheros con su degradacion medida frente al BF16 de referencia (KLD medio desde 0,002176 hasta 0,010114 y Top-1 entre 98,79 % y 97,48 %), lo que permite elegir el compromiso tamano/calidad con datos, no a ciegas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con cabeza MTP (multi-token prediction) para decodificacion especulativa; 60 capas en el tronco |
| Parametros totales | 31B (segun el nombre del modelo base `gemma-4-31B-it`; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262k tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | KTQ-v1 / EXL3-V3 `mad`, precision mixta con pasos fraccionarios de 1/8 bpw; activaciones `a8g128` (int8, grupo 128) o BF16; LM head y MTP head en `i8` simetrico; embeddings, normas y torres multimodales en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance) mas `config.json`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un transformer multimodal de 60 capas con torres de vision y video, y una cabeza asistente MTP nativa de Gemma 4 que genera 6 tokens borrador con ventana adaptativa (`draft-window: adaptive`) para decodificacion especulativa. El reempaquetado de keptn no reentrena el modelo: cuantiza los lineales del tronco con asignacion por tensor mediante programacion dinamica exacta de mochila lagrangiana (pesos de proyeccion `measured-share`, `floor = target - 1.5`, `sigma_reg = 0.025` uniforme, `tile_cd = 3`, `scaled_hessian = 1`). El token embedding (2,67 GiB) y las torres multimodales (1,03 GiB) se conservan en BF16 y se ubican en RAM del host.

La calibracion se realizo con hessianos de rango completo `RADGRAM2` sobre las 60 capas (240/240 matrices, 69,39 GiB) recogidos sobre 1.516.611 tokens diversos de instrucciones y vision-lenguaje, estrictamente separados del conjunto de evaluacion. La cuantizacion de diciembre de 2026 sustituye a una release anterior: `m562` (24,87 GiB) iguala la calidad de la version previa de 6,0 bpw ahorrando 1,28 GiB, y `m600` (26,15 GiB) supera al baseline archivado `i8g` de 8 bits (33,37 GiB, KLD 0,00236) siendo 7,2 GiB mas pequeno.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline `image-text-to-text`, con torres de vision y video en BF16.
- Procesamiento de imagenes y video como entrada junto a texto.
- Decodificacion especulativa nativa mediante la cabeza MTP de Gemma 4 (6 tokens borrador adaptativos).
- Contexto largo de hasta 262k tokens en la configuracion recomendada.
- Modo de razonamiento tipo "thinking" (la evaluacion KLD se hizo con thinking desactivado, lo que implica que el modelo lo soporta).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion multimodal en hardware AMD: el paquete esta disenado para Radiance sobre ROCm/RDNA4, de modo que un laboratorio con RX 9070 o R9700 puede ejecutar un 31B con vision y 262k de contexto sin GPUs NVIDIA. El fichero `m362` (18,05 GiB) cabe en dos RX 9070 de 16 GB en TP2 con la torre de vision en RAM.
- Analisis de documentos largos con imagenes: la ventana de 262k tokens permite procesar informes extensos, tablas escaneadas y figuras en una sola pasada, manteniendo la torre de vision en BF16 para no degradar la lectura de imagen.
- Evaluacion de cuantizaciones: la escalera de seis ficheros con KLD y Top-1 medidos frente al BF16 permite a un equipo de infraestructura elegir el punto de operacion segun su VRAM disponible, con datos reproducibles (`SHA256SUMS` incluido).
- Servicio de inferencia con decodificacion especulativa: la cabeza MTP nativa con 6 tokens borrador reduce la latencia por token en generacion autoregresiva, util en servicios interactivos con requisitos de tiempo de respuesta.
- Prototipado de pipelines de video-lenguaje: al conservar la torre de video en BF16 y el contexto largo, el modelo sirve para resumir o anotar clips con preguntas encadenadas sobre el contenido.
- Despliegue en un unico nodo de 32 GB: el fichero `m412` (19,75 GiB) en TP1 con `vision-tower-placement: ram` deja 11,64 GiB de VRAM libres para cache KV en `i8`, suficiente para contextos muy largos en una R9700.
- Comparacion de calidad de cuantizacion en produccion: `m600` (26,15 GiB, KLD 0,002232) ofrece un punto de maxima fidelidad para tareas sensibles, frente a `m362` para tareas de menor exigencia.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks de tareas (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de cuantizacion frente al BF16 de referencia de `google/gemma-4-31B-it` (PPL 3,0190), medidas con `--kld-ref`, cache KV `i8` y `tp: 1` sobre los 160 turnos de MT-Bench (42.283 posiciones puntuadas, thinking desactivado).

| Modelo | Tamano `.rad` | KLD medio | Top-1 | Delta Top-1 | PPL |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` BF16 (ref FP32) | - | 0,000000 | 100,00 % | +0,00 pp | 3,0190 |
| `m600-noa8.rad` (act. BF16) | 26,15 GiB | 0,002176 | 98,73 % | -1,27 pp | 2,9960 |
| `m600.rad` (`a8g128`) | 26,15 GiB | 0,002232 | 98,79 % | -1,21 pp | 2,9945 |
| `m562.rad` (`a8g128`) | 24,87 GiB | 0,002465 | 98,74 % | -1,26 pp | 2,9971 |
| `m487.rad` (`a8g128`) | 22,31 GiB | 0,003334 | 98,54 % | -1,46 pp | 2,9938 |
| `m412.rad` (`a8g128`) | 19,75 GiB | 0,006226 | 98,08 % | -1,92 pp | 2,9901 |
| `m362.rad` (`a8g128`) | 18,05 GiB | 0,010114 | 97,48 % | -2,52 pp | 2,9816 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 18,05 GiB (`m362`) a 26,15 GiB (`m600`) para los pesos, mas cache KV en `i8`. En `m412` con TP1 y torres en RAM quedan 11,64 GiB de VRAM para cache KV.
- GPU recomendadas por el autor: 2x AMD RX 9070 de 16 GB (TP2, fichero `m362`), 1x AMD R9700 de 32 GB (TP1, fichero `m412`) y 2x R9700 de 32 GB (TP2, ficheros `m562` o `m600`).
- Cabe en GPU de consumo: si, en RX 9070 (16 GB) en pareja y en R9700 (32 GB) en solitario. No hay soporte documentado para NVIDIA en esta release (tags `rocm`, `amd`, `rdna4`).
- Opciones de despliegue: runtime Radiance `2.10.0+` con el plugin `radiance-ktq` (`ktq-2.10.0-r0.6.13+`), guia Docker oficial y YAML de ejemplo TP2. No hay conversion a GGUF, llama.cpp, vLLM ni Ollama documentada.
- Restriccion de paralelismo: no ejecutar `tp: 3`, porque los 32 cabezales de atencion no son divisibles entre 3.
- Latencia y throughput: no disponible (solo se documenta el uso de decodificacion especulativa con 6 tokens borrador adaptativos, sin cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/gemma4-31b-exl3` (`m600`) | 31B | 262k | KLD 0,002232, Top-1 98,79 % vs BF16 | Apache-2.0 | `.rad`, solo Radiance/ROCm |
| `keptn/gemma4-31b-exl3` (`m362`) | 31B | 262k | KLD 0,010114, Top-1 97,48 % vs BF16 | Apache-2.0 | `.rad`, solo Radiance/ROCm |
| Baseline archivado `i8g` del mismo autor | 31B | no disponible | KLD 0,00236, 33,37 GiB | Apache-2.0 | `.rad`, archivado |
| `google/gemma-4-31B-it` BF16 | 31B | no disponible | Referencia (PPL 3,0190) | Apache-2.0 (segun este repo) | Hugging Face, safetensors |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia fuerte de un runtime concreto: los ficheros `.rad` solo se cargan en Radiance `2.10.0+` con el plugin `radiance-ktq`; no hay conversion a GGUF, safetensors ni compatibilidad con vLLM, llama.cpp u Ollama.
- Soporte limitado a GPUs AMD ROCm/RDNA4; no se documenta funcionamiento en NVIDIA.
- Las metricas de calidad son de fidelidad de cuantizacion (KLD, Top-1, PPL sobre MT-Bench), no de tareas; no hay evidencia publicada de rendimiento en MMLU, codigo o matematicas.
- La evaluacion se realizo con thinking desactivado; el comportamiento en modo razonamiento no esta medido.
- El fichero `m362` degrada 2,52 puntos porcentuales de Top-1 y multiplica por casi 5 el KLD medio respecto a `m600`; en tareas sensibles conviene el fichero grande.
- La torre de vision y el embedding en RAM del host exigen memoria de sistema suficiente (2,67 GiB de embedding mas 1,03 GiB de torre) y anaden latencia de transferencia.
- Repositorio con 278 descargas y 0 likes en el momento de la consulta: ecosistema pequeno, menos probado en produccion que los formatos convencionales.
- El modelo base es un finetune de instrucciones de Google; los sesgos, la tasa de alucinacion y las restricciones de uso comercial heredadas deben consultarse en la model card de `google/gemma-4-31B-it`, no en este repositorio.
- Idiomas soportados y capacidades de tool calling no estan documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/gemma4-31b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo base asistente: https://huggingface.co/google/gemma-4-31B-it-assistant
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de Radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplo YAML TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/gemma4-31b-tp2.yaml
