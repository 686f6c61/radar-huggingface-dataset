# casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw

## Resumen

Qwen4-35B-A3B Pumita 2.75 bpw es una cuantizacion extrema del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario casanovalonso bajo el ecosistema de herramientas Pumita y Caldera, orientadas a inferencia sobre GPU AMD Radeon con HIP. El pack aplica una asignacion mixta de precision por experto segun su frecuencia de seleccion durante la calibracion, logrando una media de 2,75 bits por peso (bpw) en la seccion de expertos, que ocupa 10,31 GiB.

El modelo resuelve un problema concreto: ejecutar un MoE de 35B parametros totales y 3B activos en una GPU de consumo AMD de 16 GiB (RX 9070 XT) con 32 GiB de RAM de sistema, algo inviable con pesos BF16 o con cuantizaciones GGUF convencionales. Para ello emplea un formato propietario (`.basalt`) y un lector propio, el lector mixto v8 de Caldera, que ni los cargadores estandar de GGUF ni los de Transformers pueden leer.

Es relevante ahora porque demuestra una via practica de cuantizacion selectiva por experto en MoE sobre hardware AMD, con decodificacion especulativa (MTP calibrado y DFlash2) que alcanza 241,31 tokens/s en una RX 9070 XT, frente a 116,16 tokens/s en generacion plana, manteniendo la calidad cerca de una cuantizacion de 3,038 bpw (KL de 0,10889 nats frente a 0,07902).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | No disponible en la model card; se documenta una prueba con 65.547 tokens de entrada y un perfil opcional de 64K |
| Tipos de cuantizacion | Mixta por experto: Q4 escalar en las tres proyecciones para los 32 expertos mas seleccionados por capa; Q4 solo en la proyeccion down para los siguientes 96; H64 para los 128 restantes. Media de 2,75 bpw en la seccion de expertos |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario Pumita/Caldera); no compatible con GGUF ni Transformers |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos por token. La cuantizacion de Pumita D275 no modifica la arquitectura, sino la precision de los pesos de los expertos: en cada capa, los 32 expertos mas frecuentemente enrutados durante la calibracion conservan Q4 escalar en las tres proyecciones (gate, up y down); los 96 siguientes usan Q4 solo en la proyeccion down; y los 128 restantes se almacenan en H64. La seccion de expertos resultante ocupa 10,31 GiB, y el repositorio completo suma 54,9 GB, lo que incluye el modelo MTP y bancos auxiliares.

La inferencia requiere el lector mixto v8 de Caldera, que puede exigir los 10.240 slots logicos de expertos y detiene una carga estricta si el presupuesto o el mapa de slots estan incompletos. El pack incluye un modelo MTP (`Pumita-2.75-official-MTP.basalt`) con tokenizer, pesos objetivo y una capa draft reconstruida desde el BF16 de Qwen, mas un banco de 216 MiB (`cal.bin`) con expertos draft en H64 calibrados sobre el pack 2.25. Se documentan dos modos de decodificacion acelerada: MTP calibrado y DFlash2, ambos reproducen la salida greedy de la generacion plana en las pruebas realizadas. Los datos de entrenamiento, composicion del dataset y proceso de alineacion (RLHF/DPO) del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en modo chat, servida mediante interfaz web local en el puerto 8080.
- Razonamiento y resolucion de problemas de codigo: se evalua con 164 tareas de HumanEval con completions Python greedy, obteniendo 141/164 (85,98%) de pass@1.
- Conocimiento general medido en un subconjunto zero-shot de MMLU de ocho preguntas por asignatura: 372/456 (81,58%).
- Decodificacion especulativa con MTP calibrado y DFlash2, con reproduccion exacta de los 12.936 IDs de token greedy y motivos de parada en la comparativa de prefill.
- Procesamiento de prompts largos: se documenta una sesion con 65.547 tokens formateados de entrada (146,146 s hasta el primer token) y un perfil opcional de 64K; la calidad en contexto largo esta sin medir.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Idiomas soportados no disponibles.

## Casos de uso

- Programacion asistida en local sobre GPU AMD de gama de consumo: el pack cabe en una RX 9070 XT de 16 GiB con 32 GiB de RAM y alcanza 141/164 en HumanEval, adecuado para autocompletado de Python sin depender de servicios en la nube.
- Evaluacion de cuantizaciones extremas en MoE: el pack D275 sirve como referencia reproducible para comparar precision selectiva por experto frente a H64 (2,25 bpw) y Caldera STQ (3,038 bpw) en KL, perplejidad y MMLU.
- Chat interactivo de baja latencia: con DFlash2 sobre prompts cortos, el tiempo mediano al primer token baja a 283,5 ms en la comparativa de 164 tareas, lo que permite sesiones conversacionales con streaming a mas de 250 tokens/s.
- Generacion con contexto largo experimental: el perfil de 64K permite procesar documentos extensos en memoria mapeada, aunque la calidad en longitudes largas no esta medida y el margen de memoria llego a 257 MiB del limite.
- Servidor de inferencia en estacion de trabajo con un solo acelerador: con MTP calibrado se obtienen 241,31 tokens/s de streaming, suficiente para servir a varios usuarios secuenciales en un entorno local.
- Banco de pruebas para decodificacion especulativa: el par MTP y DFlash2, con manifiestos y resultados publicados, permite validar tecnicas de draft y verificacion frente a salida greedy exacta.
- Investigacion en herramientas HIP/Caldera: el codigo del lector y las guias de construccion en Windows permiten reproducir el stack completo con HIP 7.2.1.

## Benchmarks y rendimiento

| Qwen4-35B-A3B | bpw enrutados | KL desde BF16 | Perplejidad | HumanEval pass@1 | MMLU (subconjunto) |
|---|---:|---:|---:|---:|---:|
| BF16 de referencia | 16 | 0 | 4,88856 | — | — |
| Pumita H64 | 2,25 | 0,16817 | 4,99997 | 139/164 (84,76%) | 369/456 (80,92%) |
| Pumita D275 | 2,75 | 0,10889 | 4,97541 | 141/164 (85,98%) | 372/456 (81,58%) |
| Caldera STQ | 3,038 | 0,07902 | 4,94361 | — | 373/456 (81,80%) |

KL en nats desde BF16; KL y perplejidad sobre 8.128 posiciones forzadas por el profesor. MMLU es un subconjunto zero-shot reutilizado de ocho preguntas por asignatura. HumanEval usa completions Python greedy y archivos reconstruidos.

Rendimiento en RX 9070 XT (16 GiB), tokens/s de streaming en una prueba separada de cinco tareas, media de dos procesos por modo, excluyendo prefill, primer token y tokens de parada:

| Plana | MTP calibrado | DFlash2 |
|---:|---:|---:|
| 116,16 | 241,31 | 227,55 |

Procesamiento de prompt en comparativa con expertos mapeados sobre 164 tareas de HumanEval:

| Metrica | Lector previo | DFlash2 |
|---|---:|---:|
| Mediana de tiempo al primer token | 1.985,8 ms | 283,5 ms |
| Tiempo total de la peticion | 401,93 s | 100,62 s |
| Streaming | 252,66 tokens/s | 252,89 tokens/s |

## Requisitos de hardware

- GPU verificada: una AMD Radeon RX 9070 XT de 16 GiB, con 32 GiB de RAM de sistema, SSD y HIP 7.2.1.
- La seccion de expertos ocupa 10,31 GiB; el repositorio completo suma 54,9 GB y requiere un SSD, con memoria mapeada para expertos (`--mmap-experts`) y E/S directa (`--ple-io direct`).
- El lanzador supervisado comprueba la RX 9070 XT seleccionada y el margen de memoria; admite `--check-files` para verificacion offline y `--check-only` para arranque sin cargar pesos.
- Opciones de despliegue: solo Caldera (lector mixto v8) con las guias de Pumita. GGUF y Transformers no pueden leer el formato `.basalt`.
- Latencia: 283,5 ms medianos al primer token con DFlash2 en prompts cortos; 146,146 s al primer token en una sesion de 65.547 tokens de entrada.
- Throughput: 116,16 tokens/s en generacion plana, 241,31 tokens/s con MTP calibrado y 227,55 tokens/s con DFlash2; 252,89 tokens/s de streaming en la comparativa de prefill.
- Uso en Windows: el candidato `pumita-2026.12-rc1` puede paginar memoria; la aceptacion de hardware esta pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pumita D275 (este) | 35B totales / 3B activos, 2,75 bpw | No disponible | KL 0,10889; perplejidad 4,97541; HumanEval 85,98%; MMLU 81,58% | Apache 2.0 | Hugging Face, lector Caldera |
| Pumita H64 | 35B totales / 3B activos, 2,25 bpw | No disponible | KL 0,16817; perplejidad 4,99997; HumanEval 84,76%; MMLU 80,92% | Apache 2.0 | Hugging Face, lector Caldera |
| Caldera STQ | 35B totales / 3B activos, 3,038 bpw | No disponible | KL 0,07902; perplejidad 4,94361; MMLU 81,80% | No disponible | Documentado en repositorio Pumita |

Modelos comparables de otras familias o cuantizaciones GGUF: no disponibles.

## Limitaciones y advertencias

- El formato `.basalt` no es compatible con GGUF ni con Transformers; el despliegue exige el lector mixto v8 de Caldera y el stack HIP.
- El lector puede requerir los 10.240 slots logicos de expertos y detiene una carga estricta si el presupuesto o el mapa de slots esta incompleto.
- La calidad en contexto largo esta sin medir; el margen de memoria en el perfil de 65.547 tokens llego a 257 MiB del limite.
- Los resultados de rendimiento se registraron en compilaciones anteriores; los archivos del modelo no han cambiado, pero la aceptacion de hardware del candidato RC esta pendiente.
- Los benchmarks de MMLU, KL y perplejidad proceden de un desarrollo de evaluacion compartido y un subconjunto MMLU reutilizado de ocho preguntas por asignatura, no de una evaluacion independiente.
- Riesgo de alucinacion y sesgos conocidos: no disponibles; el pack cuantizado no documenta analisis especificos.
- El modelo base Qwen4-35B-A3B es Apache 2.0; no se documentan restricciones adicionales de uso comercial para esta cuantizacion.
- Solo se ha probado en RX 9070 XT con HIP 7.2.1; otras GPU AMD o NVIDIA no estan documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Pack comparable Pumita 2.25: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Resultados de calidad y rendimiento: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-results.md
- Codigo del lector Caldera: https://github.com/casanovaalonso/caldera/tree/8bfb544a6e839de7e000ea7e7fa8b2d4e48ed3a9
- Guia de release para Windows: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-release.md
- Guia de compilacion en AMD/Windows: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-amd-windows.md
- Guia de MTP: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-mtp.md
- Guia D275: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-d275.md
- Manifiesto de la comparativa de prefill: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/results/qwen4-caldera/prefill-d275-mapped.json
