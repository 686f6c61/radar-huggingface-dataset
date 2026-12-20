# hyukudan/DeepSeek-V4.1-Flash-1214-strix-k2k1-74g

## Resumen

DeepSeek-V4.1-Flash-1214-strix-k2k1-74g es un tier de cuantizacion ultracompacta de los pesos de expertos enrutados (routed experts) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario hyukudan. No es un modelo independiente: contiene unicamente las matrices de los expertos enrutados en formato EXL3 Trellis calibrado, mezclando codebooks de 2 bits (K2) y 1 bit (K1), con una tasa media de 1,1694 bits por peso (bpw) y un tamano total de 74,00 GiB (79,47 GB). Requiere archivos GGUF complementarios del repositorio hermano rot-lut S2 para funcionar.

El objetivo es permitir que el modelo completo quepa en un unico nodo o GPU: una maquina AMD Strix Halo con 128 GB de memoria unificada (UMA) o una NVIDIA RTX PRO 6000 Blackwell de 96 GB. La arquitectura subyacente es un transformer MoE (mixture of experts) con 40 capas, 384 expertos, dimension oculta de 5120 y dimension intermedia de 2304, segun el plan de asignacion de bits incluido en el repositorio.

Es relevante porque demuestra una tecnica de cuantizacion extrema (por debajo de 1,2 bpw) para modelos MoE de gran escala sobre hardware de consumo profesional, aunque el propio autor advierte de que es un tier de capacidad y no de fidelidad, y de que la version actual (v1) tiene un bug de planificacion que incrementa la tendencia a bucles de repeticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash-1214); cuantizacion EXL3 Trellis mixta K2+K1 |
| Parametros totales | no disponible (40 capas, 384 expertos, hidden 5120, intermediate 2304) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (mediciones realizadas con 32K ctx x 4 slots) |
| Tipos de cuantizacion | EXL3 Trellis calibrado, mezcla K2 (2 bits) y K1 (1 bit); tasa media 1,1694 bpw en matrices de expertos |
| Idiomas soportados | no disponible |
| Licencia | other (la licencia del modelo original DeepSeek-V4.1-Flash aplica) |
| Formato de pesos | safetensors (42 archivos: k21.L0 ... k21.L39.safetensors, k2k1.plan.json, source_revision.txt) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente los pesos de los expertos enrutados de DeepSeek-V4.1-Flash-1214, cuantizados con EXL3 Trellis calibrado. El plan de asignacion (`k2k1.plan.json`) documenta un presupuesto de 74,0 GiB repartidos en 40 capas, 384 expertos, hidden 5120 e intermediate 2304. En total hay 46.080 matrices: 7.340 en K2 y 38.740 en K1. Por rol, las matrices K2 se reparten en w1 (2.547), w3 (2.547) y w2 (2.246). Las capas 0 y 39 se mantienen completas en K2 como capas protegidas.

La calibracion emplea histogramas de rutas (route histogram) y momentos, con `w2-priority=2`. Todas las 40 capas fueron verificadas tambien en CUDA con 0 errores. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. El autor advierte de un bug de planificacion en la version v1: el escalado de activacion por capa sin normalizar dejo las capas tempranas de KV/index (L1-L14) entre un 94% y un 99% en K1 de 1 bit, lo que incrementa la propension a bucles de repeticion en tareas largas de razonamiento y codigo. La version v2 se esta recuantizando con asignacion equilibrada por capa y calibracion Hessian/LDLQ.

## Capacidades

- Generacion de texto y codigo coherente en prompts reales de chat y programacion, segun el autor.
- Razonamiento de largo horizonte (long-horizon generation), aunque con mayor riesgo de bucles de repeticion en la version v1.
- Decodificacion especulativa mediante el archivo DSpark-MXFP4 (129/129 especulaciones exactas frente a decodificacion plana en las mediciones con RTX PRO 6000).
- Inferencia en memoria unificada (UMA) en AMD Strix Halo y en VRAM en NVIDIA RTX PRO 6000 Blackwell.
- No se dispone de informacion sobre tool calling, soporte de agentes, capacidades multilingues, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Despliegue local de un MoE de gran escala en una unica maquina Strix Halo de 128 GB: el tier completo reside al 100% en UMA con 15-23 GiB de RAM libre mientras sirve, lo que permite ejecutar el modelo sin infraestructura de servidor.
- Servicio de chat multi-sesion en una GPU de 96 GB: con 32K de contexto y 4 slots simultaneos en Strix Halo se alcanzan 60,78 tok/s agregados (15,19 tok/s por peticion) en prosa y 46,77 tok/s en codigo con 1024 tokens.
- Generacion de codigo asistida en estaciones de trabajo con RTX PRO 6000: la decodificacion con DSpark-MXFP4 alcanza 186,10 tok/s en modo FAST, adecuada para autocompletado interactivo.
- Prototipado e investigacion de tecnicas de cuantizacion extrema (sub-1,2 bpw) sobre arquitecturas MoE, usando el plan de asignacion y la verificacion como referencia reproducible.
- Evaluacion de decodificacion especulativa (DSpark-MXFP4) en entornos de produccion con requisitos de latencia estrictos, comparando modos EXACT y FAST.
- Prefill de prompts largos en GPU: 1.605 tok/s con 3.072 tokens y `--fast-dense` en RTX PRO 6000, util para procesar documentos extensos antes de la generacion.
- Despliegue en entornos con restricciones de memoria donde no cabe el tier de mayor fidelidad (3,02 bpw), aceptando menor calidad a cambio de viabilidad en 74 GiB.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad; solo mediciones de throughput y memoria en hardware real. Se reproducen a continuacion.

| Entorno | Metrica | Resultado |
|---|---|---|
| 1x AMD Strix Halo 128 GB UMA (gfx1151, 32K ctx x 4 slots + DSpark-MXFP4) | Residencia | 100% UMA, ~15-23 GiB libres |
| 1x AMD Strix Halo 128 GB UMA | Prefill 7K tokens (64-row WMMA) | 1.026,5 tok/s (3K: 831,8 tok/s) |
| 1x AMD Strix Halo 128 GB UMA | C1 Code, 1024 tokens (Q8_0 EXACT + DSpark) | 46,77 tok/s |
| 1x AMD Strix Halo 128 GB UMA | C4 Prose, 4 x 256 agg (Q8_0 EXACT + DSpark 1-pass) | 60,78 tok/s (15,19 tok/s/req) |
| 1x NVIDIA RTX PRO 6000 Blackwell 96 GB (sm_120a, 100% VRAM) | Plain decode warm, Q8_0 EXACT | 97,39 tok/s (10,26 ms) |
| 1x NVIDIA RTX PRO 6000 Blackwell 96 GB | Plain decode warm, FAST (--dense-nvfp4-onfly) | 124,36 tok/s (8,03 ms, -3,24 GB VRAM) |
| 1x NVIDIA RTX PRO 6000 Blackwell 96 GB | DSpark-MXFP4 warm, Q8_0 EXACT | 160,59 tok/s |
| 1x NVIDIA RTX PRO 6000 Blackwell 96 GB | DSpark-MXFP4 warm, FAST | 186,10 tok/s (129/129 spec=plain exact) |
| 1x NVIDIA RTX PRO 6000 Blackwell 96 GB | Prefill 3.072 tokens | 1.510 tok/s (EXACT) / 1.605 tok/s (FAST) |

El autor indica que son mediciones unicas en las configuraciones indicadas, no medias de una suite de benchmarks, y que las velocidades dependen del prompt, los ajustes y los drivers.

## Requisitos de hardware

- VRAM/RAM: 74,00 GiB (79,47 GB) solo para los pesos de expertos, mas los GGUF complementarios (`slim-base` y `DSpark-MXFP4`).
- GPU recomendadas: AMD Strix Halo con 128 GB UMA (gfx1151) o NVIDIA RTX PRO 6000 Blackwell con 96 GB VRAM (sm_120a).
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.); requiere hardware de 96-128 GB de memoria.
- Opciones de despliegue: motor de inferencia propio del autor en https://github.com/hyukudan/strix-halo-engine-lab; el repositorio usa la libreria `trellis` y requiere los GGUF del repositorio rot-lut S2. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun las mediciones del autor, entre 46,77 tok/s (codigo, Strix Halo) y 186,10 tok/s (FAST + DSpark en RTX PRO 6000); prefill de 831,8 a 1.605 tok/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-strix-k2k1-74g (este) | no disponible (MoE, 40 capas, 384 expertos) | no disponible (medido a 32K) | 1,1694 bpw; 46,77-186,10 tok/s segun hardware | other (upstream DeepSeek) | Hugging Face, 894 descargas |
| hyukudan/DeepSeek-V4.1-Flash-1214-strix-rotlut-S2 | no disponible (mismo modelo base) | no disponible | 3,0242 bpw; mayor fidelidad segun el autor | other (upstream DeepSeek) | Hugging Face (repositorio hermano) |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | licencia original DeepSeek | no disponible en la informacion |

El tier rot-lut S2 (3,0242 bpw) es la alternativa directa de mayor calidad dentro del mismo ecosistema; el autor recomienda usarlo si el hardware puede alojarlo y reservar el tier k2k1 de 74 GiB para entornos con restriccion de memoria de 96-128 GB.

## Limitaciones y advertencias

- El autor marca el repositorio como pendiente de actualizacion (v1 obsoleto, v2 en recuantizacion) y recomienda no descargarlo hasta que se reemplacen los pesos.
- Bug de planificacion en v1: las capas L1-L14 quedaron entre un 94% y un 99% en K1 de 1 bit, lo que provoca bucles de repeticion en tareas largas de razonamiento y codigo.
- A 1,17 bpw es un tier de capacidad, no de fidelidad: las salidas son mas verbosas y de menor fidelidad que el tier S2 de 3,02 bpw.
- No es un modelo autonomo: requiere los GGUF complementarios del repositorio rot-lut S2 y el motor de inferencia del autor.
- Riesgo de alucinacion y sesgos: no se dispone de evaluaciones de calidad, sesgo ni seguridad en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia "other": aplican los terminos del modelo original DeepSeek-V4.1-Flash; es necesario revisar la licencia upstream antes de cualquier uso, especialmente comercial.
- Las mediciones de rendimiento son puntuales y dependen de prompt, ajustes y drivers; no son medias de benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/hyukudan/DeepSeek-V4.1-Flash-1214-strix-k2k1-74g
- Repositorio hermano rot-lut S2: https://huggingface.co/hyukudan/DeepSeek-V4.1-Flash-1214-strix-rotlut-S2
- Motor de inferencia: https://github.com/hyukudan/strix-halo-engine-lab
