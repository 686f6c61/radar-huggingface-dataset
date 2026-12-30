# casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera

## Resumen

Qwen4-35B-A3B-Trellis-H64-Caldera es un repositorio de cuantizacion de Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones de activos por token. Lo publica el usuario casanovalonso bajo el nombre de familia "Pumita", una nomenclatura nueva para sus dos cuantizaciones (2,25 bpw en layout uniforme H64 y 2,75 bpw en layout mixto D275), manteniendo los nombres de archivo y las URL originales para no romper instalaciones existentes.

El objetivo del repositorio es permitir la ejecucion de un modelo MoE de 35B en hardware de consumo AMD mediante el runtime Caldera (fork con soporte HIP/H64), en concreto sobre una Radeon RX 9070 XT de 16 GiB de VRAM y 32 GiB de RAM de sistema bajo Windows con el SDK HIP 7.2.1. El empaquetado uniforme H64 ocupa 25,32 GB en disco, por lo que la mayor parte de los expertos reside en RAM del host y se mueve bajo demanda.

Es relevante ahora porque demuestra que un MoE grande puede servir en una GPU de gama alta de consumo con decodificacion por encima de 90 tokens/s en un entorno cuantizado a ~2,25 bits por peso, a costa de una perdida medible pero acotada de calidad frente al BF16 y al formato STQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Uniforme H64 (2,25 bpw) y mixta D275 (2,75 bpw), formato Trellis |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario Caldera (`.basalt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un Mixture-of-Experts con 35B de parametros totales y 3B activos. Este repositorio no entrena el modelo: lo cuantiza. La cuantizacion emplea un esquema Trellis con bloques H64 (uniforme) o con asignacion mixta D275, generando archivos `.basalt` que consumen el runtime Caldera (fork con soporte HIP/H64) y el CLI Pumita. El reparto de expertos entre VRAM y RAM es modificable y, segun el autor, altera la latencia sin cambiar los tokens generados para cada modelo.

No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. Las mediciones publicadas se centran en la fidelidad de la cuantizacion: perplejidad y divergencia KL respecto al BF16 sobre 8.128 posiciones forzadas extraidas de 64 ventanas de desarrollo.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con decodificacion hasta 512 tokens por peticion en las pruebas publicadas.
- Razonamiento y conocimiento general evaluado de forma exploratoria con subconjuntos zero-shot de MMLU y ARC-Challenge.
- Compatibilidad con el ecosistema Caldera/Pumita para ejecucion sobre AMD HIP en Windows.
- Soporte multilingue: no documentado en la informacion disponible.
- Tool calling, function calling, agentes y vision: no documentados en la informacion disponible.
- No se documentan modos especiales (thinking, audio, decodificacion especulativa). Las pruebas del autor se realizaron explicitamente sin decodificacion especulativa.

## Casos de uso

- Inferencia local en GPU AMD de consumo: el pack H64 (25,32 GB) permite servir un MoE de 35B en una RX 9070 XT de 16 GiB con los expertos en RAM del host, con 92,58 tokens/s de decodificacion en las pruebas del autor.
- Validacion de calidad de cuantizaciones: las tablas de perplejidad, KL frente a BF16 y subconjuntos MMLU permiten comparar variantes H64, D275 y STQ antes de adoptar un empaquetado en produccion.
- Evaluacion de runtimes HIP y forks de llama.cpp/Caldera: el repositorio sirve de banco de pruebas para medir la sensibilidad de la latencia al reparto de expertos entre VRAM y RAM.
- Prototipado de aplicaciones de generacion de texto de codigo abierto en entornos sin acceso a GPU NVIDIA, usando el SDK HIP 7.2.1 y el CLI Pumita con `--offline --file PATH`.
- Analisis de la relacion calidad/velocidad en despliegues con recursos limitados: D275 (2,75 bpw, 372/456 en MMLU) ofrece una peor velocidad pero menor divergencia respecto al BF16 que H64 (369/456).
- Reproduccion de resultados de investigacion sobre cuantizacion a bajo bit: el autor publica per-prompt profiles y ficheros JSON de tiempos, lo que facilita auditorias de reproducibilidad.

## Benchmarks y rendimiento

Los datos publicados corresponden a subconjuntos de desarrollo zero-shot, no a benchmarks oficiales. El panel final tiene 712 preguntas (8 por asignatura de MMLU y 256 preguntas de cuatro opciones de ARC-Challenge). No se han publicado resultados de benchmarks oficiales completos en la informacion disponible.

| Pack | Perplejidad | KL vs BF16 (nats) | MMLU subset | ARC-Challenge |
|---|---:|---:|---:|---:|
| Uniform H64 (2,25 bpw) | 4,99997 | 0,16817 | 369/456 (80,92 %) | 243/256 (94,92 %) |
| D275 (2,75 bpw) | 4,97541 | 0,10889 | 372/456 | no disponible |
| STQ (referencia) | 4,94361 | 0,07902 | 373/456 (81,80 %) | 243/256 (94,92 %) |
| H64 + Q4_K | no disponible | no disponible | 368/456 (80,70 %) | 243/256 (94,92 %) |

Rendimiento en un solo RX 9070 XT (16 GiB VRAM, 32 GiB RAM, Windows):

| Pack | Tamano de fichero | Prefill (tok/s) | Decode (tok/s) | Decode (ms/token) |
|---|---:|---:|---:|---:|
| Caldera STQ | 28,51 GB | 109,56 | 75,27 | 13,29 |
| Uniform H64 | 25,32 GB | 101,41 | 92,58 | 10,80 |

D275 con lecturas directas de la tabla de embeddings por capa promedia 93,39 tokens/s de decodificacion y 76,00 tokens/s incluyendo procesamiento de prompt. En los sondeos de 64 tokens el H64 obtiene 67,61-67,70 tokens/s (70,61 con Q4_K) frente a 67,71 de STQ, amortiguandose la ventaja en continuaciones cortas.

## Requisitos de hardware

- VRAM y RAM: el pack H64 ocupa 25,32 GB, por lo que en una GPU de 16 GiB la mayoria de expertos vive en RAM del host; el autor indica que cambiar la colocacion de expertos modifica la latencia sin alterar los tokens generados.
- Sistema de referencia validado: un Radeon RX 9070 XT (16 GiB VRAM), 32 GiB de RAM, Windows y HIP 7.2.1 development SDK.
- No cabe integro en GPU de consumo; en GPU profesional se requeririan tarjetas de 32 GB o mas para mantener los pesos en VRAM.
- Despliegue: runtime Caldera (fork con soporte H64) y CLI Pumita (`qwen4:2.25` y `qwen4:2.75` con `--offline --file PATH`). vLLM, llama.cpp estandar, Ollama y TGI no son compatibles con el formato `.basalt` segun la documentacion disponible.
- Throughput observado: 92,58-93,39 tokens/s de decodificacion y 76,00 tokens/s incluyendo prefill en la configuracion de referencia; el prefill del H64 es inferior al del STQ (101,41 frente a 109,56 tokens/s).
- Estabilidad: el autor reporta cancelaciones de pruebas por presion de memoria, incluida una ejecucion de chat, y recomienda lecturas directas de la tabla de embeddings en sistemas similares. Al fijar la tabla en RAM se obtuvieron 92,88 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU subset) | Velocidad decode | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-H64 (este) | 35B / 3B activos | no disponible | 369/456 (80,92 %) | 92,58 tok/s (RX 9070 XT) | Apache 2.0 | `.basalt` H64 |
| Qwen4-35B-A3B-Pumita 2.75 bpw (D275) | 35B / 3B activos | no disponible | 372/456 | 93,39 tok/s (lecturas directas) | Apache 2.0 | `.basalt` D275 |
| Caldera STQ (referencia del mismo autor) | 35B / 3B activos | no disponible | 373/456 (81,80 %) | 75,27 tok/s | no disponible | pack Caldera STQ |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B activos | no disponible | referencia (KL 0) | no disponible | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- Las metricas publicadas (MMLU, ARC-Challenge, perplejidad, KL) proceden de subconjuntos de desarrollo zero-shot reutilizados y no demuestran equivalencia ni generalizacion frente al modelo original; el propio autor lo advierte.
- El formato `.basalt` es propietario y solo funciona con el runtime Caldera (fork) y los scripts de Pumita; no es convertible a GGUF ni cargable en vLLM, TGI o llama.cpp estandar.
- La cuantizacion a 2,25 bpw implica una divergencia notable respecto al BF16 (KL 0,16817 en H64 frente a 0,07902 en STQ), con mayor riesgo de degradacion en tareas que no se hayan medido.
- El reparto de expertos en RAM introduce dependencia del ancho de banda de memoria del host y de la colocacion de expertos; el rendimiento es sensible a la actividad en segundo plano de la maquina, segun el autor.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni longitud de contexto, por lo que estos aspectos deben evaluarse antes de un despliegue en produccion.
- La licencia Apache 2.0 del repositorio de cuantizacion no se extiende necesariamente al modelo base; debe verificarse la licencia de Qwen/Qwen4-35B-A3B antes del uso comercial.
- Las pruebas son de desarrollo (sin decodificacion especulativa, greedy, continuaciones cortas) y no equivalen a un perfil de produccion con lotes y cargas concurrentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera
- Variante 2.25 bpw (uniforme H64): https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Variante 2.75 bpw (mixta D275): https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Pumita: https://github.com/casanovaalonso/pumita
- Fork Caldera con soporte H64: https://github.com/casanovaalonso/caldera
- Guia de Windows para Qwen4 con AMD: https://github.com/casanovaalonso/pumita/blob/main/docs/qwen4-amd-windows.md
- Mediciones D275: https://github.com/casanovaalonso/pumita/blob/5c732d86d736f26b71c625899eb64ed039f1b047/results/qwen4-caldera/d275.json
- Resultados de decodificacion 512: https://github.com/casanovaalonso/pumita/blob/55d368f6e6aa590433643f16fa94633f33016879/experiments/trellis_hip/QWEN_DECODE_512.md
- Datos de tiempos: https://github.com/casanovaalonso/pumita/blob/55d368f6e6aa590433643f16fa94633f33016879/results/qwen4-caldera/decode-512.json
