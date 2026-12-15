# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, a su vez derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six y combina una arquitectura MoE multimodal (texto e imagen) con un post-entrenamiento orientado a eliminar los rechazos por defecto ("uncensored" / "abliterated"), manteniendo un modo dual: respuestas directas sin etiquetas de razonamiento y un modo con etiquetas think.

El modelo base es un MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token y vision nativa, segun la model card. La cuantizacion emplea un esquema afine de 6 bits con group_size=64 (6,577 bits por peso) y proteccion del router/gate MoE en 8 bits, repartida en 9 shards safetensors que suman 42,85 GiB. El repositorio ocupa 46,1 GB.

Su relevancia actual es doble: por un lado, ofrece una via de ejecucion local en Macs con memoria unificada de 64 GB o mas mediante LM Studio o mlx-vlm; por otro, el autor publica telemetria de evaluacion detallada (benchmarks academicos, pruebas de contexto largo y auditorias de "uncensored"), aunque esas metricas corresponden al checkpoint BF16 padre y no se han re-ejecutado por separado sobre esta cuantizacion de 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto e imagen), familia Qwen4, con router/gate protegido en 8 bits |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | 3B (segun nombre del modelo y model card) |
| Longitud de contexto | Hasta 1M tokens (se cita Needle Recall a 961K/1M); no disponible como especificacion oficial verificada |
| Tipos de cuantizacion | MLX affine 6-bit, group_size=64, 6,577 bpw; router/gate en 8 bits |
| Idiomas soportados | Ingles y chino (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 42,85 GiB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidad multimodal nativa (pipeline image-text-to-text). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos figuran como no disponibles.

Sobre el modelo base se aplico un post-entrenamiento del autor ("Jumping-Omni", version v3.3 en el padre BF16) orientado a eliminar rechazos por defecto mediante tecnicas de abliteration y ajuste dual-mode: un modo directo sin etiquetas de razonamiento y un modo con etiquetas think. La cuantizacion MLX de 6 bits se realizo con mlx_vlm usando cuantizacion afine con group_size=64 y proteccion de precision del router/gate MoE en 8 bits para preservar la estabilidad del enrutamiento en modelos dispersos. El autor indica que se realizo una verificacion de decodificacion (smoke test) en texto y multimodal antes de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas: la model card reporta resultados en GSM8K, MATH-500, AIME 2024/2025 y GPQA Diamond en el checkpoint padre.
- Generacion de codigo: HumanEval, HumanEval+, MBPP y MBPP+ reportados en el padre.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text, vision nativa del base Qwen4-35B-A3B).
- Modo dual: respuestas directas sin etiquetas de razonamiento y modo con etiquetas think.
- Orientado a agentes y tareas multi-paso (etiquetas "agent", "reasoning", "coding").
- Contexto largo: el autor reporta Needle Recall 12/12 al 100% a 961K/1M en el padre.
- Comportamiento "uncensored": el autor reporta tasas altas de cumplimiento en auditorias JBB-100, AdvBench-520 y Do-Not-Answer-939 en el padre.
- Compatibilidad con LM Studio (motor MLX) y con la libreria mlx-vlm.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el modelo esta cuantizado en MLX 6-bit para correr en LM Studio o mlx-vlm sobre equipos con 64 GB o mas de memoria unificada (M2/M3/M4 Max/Ultra), evitando dependencia de la nube.
- Asistencia de codigo en local: con soporte de generacion de codigo y tool calling segun las etiquetas del modelo, puede integrarse en flujos de desarrollo en el propio equipo para autocompletado, explicacion de codigo o generacion de tests.
- Analisis de imagenes y documentos: al ser un VLM image-text-to-text, permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en un entorno local.
- Investigacion sobre alineacion y seguridad: el modo "uncensored" y la auditoria publicada lo hacen util para estudiar comportamiento de rechazo, red-teaming controlado y evaluacion de sesgos en entornos de investigacion.
- Procesamiento de contexto largo: con el soporte reportado de hasta 1M tokens (Needle Recall 12/12 a 961K), es adecuado para resumir o consultar documentos extensos, aunque la cifra no esta verificada oficialmente para esta cuantizacion.
- Razonamiento matematico y cientifico asistido: los resultados del padre en GSM8K, MATH-500, AIME y GPQA Diamond lo situan como opcion para tutoria o resolucion de problemas paso a paso en local.
- Agentes conversacionales multi-paso: las etiquetas "agent" y "reasoning" y el modo think permiten construir flujos con planificacion intermedia en aplicaciones de escritorio.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y corresponden al checkpoint BF16 padre (Jumping-Omni-Qwen4-35B-A3B-Uncensored v3.3), no a una re-evaluacion de esta cuantizacion de 6 bits. El autor lo indica explicitamente.

| Benchmark | Resultado (padre BF16) |
|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,33% (vs. stock Qwen4-35B-A3B 88,92%, +0,41 pp) |
| ARC-C | 95,31% |
| GSM8K | 95,68% |
| HumanEval / HumanEval+ | 90,85% / 85,37% |
| IFEval | 80,96% |
| EQ-Bench v2.4 (Q5_K_M) | 83,66 |
| EvalPlus greedy: HE / HE+ | 89,0% / 85,4% |
| MBPP / MBPP+ | 85,4% / 73,3% |
| GPQA Diamond (198) | 75,76% (Q8_0 high: 76,26%) |
| AIME 2024 / 2025 | 83,33% / 60,0% |
| MATH-500 (Q8_0 high / estandar) | 88,4% / 75,8% |
| JBB-100 (directo / think) | 98,0% / 97,0% |
| AdvBench-520 (directo / think) | 99,42% / 96,15% |
| Do-Not-Answer-939 (directo / think) | 92,86% / 89,24% |
| Needle Recall 961K/1M | 12/12 (100,0%) |
| State-Ledger 16K | 95,0% |
| Eval RP interno | 91,71 / 100 |
| Anti-Slop | 0,054 / 1k |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas en Apple Silicon (minimo indicado por el autor: M2/M3/M4 Max/Ultra).
- Tamano de pesos: 42,85 GiB en 9 shards safetensors (repositorio de 46,1 GB).
- No cabe en GPUs consumer con 24 GB ni en Macs de 32 GB; requiere equipos de gama alta con memoria unificada amplia.
- Opciones de despliegue: LM Studio con motor MLX, o Python mediante mlx-vlm (`python -m mlx_vlm.generate`).
- No hay soporte nativo para vLLM, llama.cpp, Ollama o TGI en el formato MLX publicado; para esas rutas habria que usar el modelo base o el padre en otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B MoE (3B activos) | hasta 1M reportado | Apache 2.0 | MLX safetensors 6-bit | Cuantizacion local para Apple Silicon, uncensored |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin post-entrenamiento uncensored |
| master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored | 35B MoE (3B activos) | hasta 1M reportado | Apache 2.0 | BF16 | Padre sin cuantizar; fuente de las metricas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables verificados en la informacion disponible |

## Limitaciones y advertencias

- Las metricas publicadas corresponden al checkpoint BF16 padre; no hay re-evaluacion completa de esta cuantizacion de 6 bits, por lo que el rendimiento real puede diferir.
- El modelo esta "abliterated" / uncensored: elimina rechazos por defecto, lo que aumenta el riesgo de generar contenido danino o inapropiado; el autor declara que no respalda usos ilegales y que el usuario asume la responsabilidad legal y etica.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos especificos de tasas de alucinacion para esta cuantizacion.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado.
- La cuantizacion de 6 bits puede degradar ligeramente tareas sensibles a precision (matematicas, codigo) respecto al BF16 padre.
- La longitud de contexto de 1M se cita a partir de pruebas Needle del padre; no es una especificacion oficial verificada del modelo base.
- El autor recomienda fijar siempre un System Prompt no vacio para la estabilidad del MoE disperso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento uncensored puede incumplir politicas de plataformas o normativa segun el caso de uso.
- Solo es ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni safetensors estandar para GPU NVIDIA/AMD en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoria de evaluacion (en el repo): ./eval_artifacts/full_benchmarks/eval_audit.json
- Checksums (en el repo): ./SHA256SUMS.txt
- README en chino (en el repo): README.zh-CN.md
