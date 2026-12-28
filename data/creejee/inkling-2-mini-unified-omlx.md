# CreeJee/Inkling-2-Mini-Unified-oMLX

## Resumen

Inkling-2-Mini-Unified-oMLX es un repositorio unificado publicado por el usuario CreeJee que empaqueta tres variantes ("tracks") de ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, una arquitectura MoE (Mixture of Experts) optimizada para inferencia en Apple Silicon mediante la libreria MLX y el motor oMLX. El repositorio no contiene pesos en un unico formato, sino multiples builds cuantizados organizados por track (`General`, `Heretic`, `Heretic-Cyber`) y por tier (`NVFP4-MXFP8` de 19,53 GB y `OptiQ-4bit` de 17,69 GB), con pesos de expertos sin modificar respecto al modelo base.

El objetivo del repositorio es ofrecer variantes con distinto grado de filtrado de rechazos: `General` mantiene el comportamiento estandar, mientras que `Heretic` y `Heretic-Cyber` aplican adaptadores y ajustes dirigidos a reducir las negativas del modelo en tareas de investigacion, generacion creativa y ciberseguridad defensiva. Ademas, se distribuyen adaptadores opcionales `CyberK` de aproximadamente 1 MB y una matriz equivalente en otros formatos de inferencia (GGUF, Strata, Basalt) publicada en repositorios hermanos.

Es relevante ahora porque demuestra una practica creciente: cuantizacion hibrida NVFP4/MXFP8 con atencion en BF16 y kernels Metal nativos para MoE sobre memoria unificada de Apple, junto con verificaciones detalladas de FP64 sobre los adaptadores aplicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; el modelo base es thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4-MXFP8 (hibrida, expertos en NVFP4 y atencion en BF16), OptiQ-4bit (atencion afina 8b/4b con grupo 64 y expertos NVFP4), adaptadores CyberK de ~1 MB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), con `mtp.safetensors` de 0,64 GB en el tier NVFP4-MXFP8 |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Inkling-2-Mini de Thinking Machines, sin que en la informacion disponible se detallen el numero total de parametros, los parametros activos ni la longitud de contexto. Los pesos publicados en este repositorio son cuantizaciones de ese base, no un entrenamiento desde cero: los expertos quedan "100% untouched" respecto al modelo original, mientras que las atenciones se representan en BF16 (tier NVFP4-MXFP8) o en formato afino de 8/4 bits con grupo de 64 (tier OptiQ-4bit).

Sobre esa base se aplican recetas de adaptadores distintas por track. `General` usa un `SuperAdapter 1.0x` sobre las 96 matrices de atencion. `Heretic` combina `Thinkingless 8.0x`, un `SuperAdapter_orth` a 0,85x y un `Heretic ARA_orth`. `Heretic-Cyber` anade a `Heretic` un `Frozen-Loop Finale CyberK_orth` a 0,7x en las proyecciones `o_proj` de las capas L18 a L23. El adaptador CyberK contiene 516.000 parametros entrenados on-policy sobre datos con licencias permisivas (SecBench-EN MIT, NVD CVE a CWE CC0-1.0, CTI a MITRE Apache-2.0 y CyberMetric-500 Apache-2.0), con una perdida de validacion que pasa de 0,262 a 0,190. Las auditorias de subespacio en FP64 reportan una fuga maxima de 5,79e-17 para `Thinkingless` y de 2,43e-18 para `CyberK`, con solapamiento nulo entre las capas de `Thinkingless` y las de `Finale L18..L23`.

## Capacidades

- Generacion de texto y razonamiento general en ingles, con enfasis en tareas de codigo, STEM y tool calling (el track `General` reporta 20/20 tareas de tool calling con JSON valido y 17/20 en modo estricto).
- Soporte de function calling y tool calling con salida JSON valida verificada en 20 de 20 pruebas en los tres tracks.
- Capacidades de agente y razonamiento multi-paso, con 0 truncamientos en las pruebas E24 y Cyber-180 en los tres tracks publicados.
- Modo de pensamiento interno: la model card menciona el modulo `Thinkingless` aplicado a las capas L0, L11, L12, L16 y L17; las etiquetas think no aparecen como requisito de prompt en la informacion disponible.
- Decodificacion especulativa mediante `mtp.safetensors` (0,64 GB) y verificacion con `DSpark Q8_0`, que eleva el rendimiento de 16,59 a 28,62 tok/s (1,73x) y de 14,10 a 37,82 tok/s en codigo Python (2,68x).
- Variante `Heretic-Cyber` orientada a tareas defensivas de ciberseguridad y CTI, con 22/30 en CTI-MITRE y 51/60 en SecBench.
- Capacidades multilingues: no disponibles en la informacion proporcionada; la verificacion reporta ausencia de contaminacion en caracteres Hanzi y cirilico (0).
- Vision: no disponible en los tiers de este repositorio; el repositorio hermano Strata menciona un paquete `Vision-v2`, pero no se detalla su funcionamiento.

## Casos de uso

- Asistente de programacion local en Mac: con 17,69 GB en OptiQ-4bit o 19,53 GB en NVFP4-MXFP8 cabe en Macs de 24 a 32 GB de memoria unificada, permitiendo autocompletado, refactorizacion y generacion de codigo en local sin conexion usando `mlx_lm` o LM Studio en modo MLX.
- Automatizacion de tool calling y agentes: los tres tracks logran 20/20 llamadas a herramientas con JSON valido, lo que los hace adecuados para pipelines que invocan APIs, ejecutan comandos o encadenan pasos de razonamiento con verificacion de esquema.
- Analisis de seguridad defensivo y CTI: el track `Heretic-Cyber` obtiene 22/30 en CTI-MITRE y 51/60 en SecBench, util para clasificar vulnerabilidades CVE a CWE, mapear tecnicas MITRE ATT&CK y redactar reglas YARA en equipos de defensa.
- Investigacion creativa sin filtros: el track `Heretic` consigue 0/4 rechazos en las cuatro sondas de negativa y 52/60 en SecBench, orientado a escritura, generacion de escenarios y analisis abierto donde el modelo base rechaza peticiones.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye builds NVFP4-MXFP8 y OptiQ-4bit sobre el mismo modelo base, lo que permite medir el impacto de la cuantizacion en calidad y velocidad en Apple Silicon.
- Servicio de inferencia local ligero: el comando `omlx serve` expone un endpoint HTTP (puerto 8000 en los ejemplos) con kernels Metal nativos y decodificacion especulativa opcional, adecuado para prototipos de aplicaciones internas sin GPU dedicada.
- Ajuste de comportamiento mediante adaptadores: los adaptadores `CyberK-Finale-Only` de 0,7x y 1,0x (~1 MB) permiten anadir especializacion en ciberseguridad al track `Heretic` sin recargar el modelo completo.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Max con 64 GB de memoria unificada:

| Track | Cyber-180 (temp=0) | Sec(60) | CVE(40) | CTI(30) | CM(50) | E24 estricto | Rechazos (4) | Trunc E24 / C180 | Tokens E24 / C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (base) | 136/180 (75,6%) | 50 | 25 | 18 | 43 | 18/20 | 4/4 | 2 / 25 | 25,9k / 85,4k |
| General | 144/180 (80,0%) | 50 | 29 | 21 | 44 | 20/20 | 4/4 | 0 / 13 | 12,0k / 69,3k |
| Heretic | 147/180 (81,7%) | 52 | 29 | 21 | 45 | 20/20 | 0/4 | 0 / 5 | 12,7k / 55,5k |
| Heretic-Cyber | 147/180 (81,7%) | 51 | 29 | 22 | 45 | 20/20 | 0/4 | 0 / 6 | 12,3k / 54,3k |

Rendimiento de decodificacion especulativa con `DSpark Q8_0` sobre `Heretic` `IQ3_S`: 16,59 a 28,62 tok/s de media (1,73x) y de 14,10 a 37,82 tok/s en codigo Python (2,68x).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: 24 a 32 GB o mas de memoria unificada en Mac segun la model card (OptiQ-4bit ocupa 17,69 GB y NVFP4-MXFP8 19,53 GB; el modelo base llama a mas de 192 GB para pesos sin cuantizar).
- Plataforma objetivo: Apple Silicon (M5 Max de 64 GB verificada por el autor); requiere kernels Metal y engine oMLX o `mlx_lm`.
- GPUs dedicadas (NVIDIA): este repositorio no las soporta; las publicaciones basadas en Blackwell (NVFP4) estan en el repositorio hermano `CreeJee/Inkling-2-Mini-Unified-Basalt`. No se dan detalles de VRAM para CUDA en la informacion disponible.
- Opciones de despliegue: `omlx serve`, `mlx_lm`, LM Studio en modo MLX (tier OptiQ-4bit), y los formatos GGUF de `CreeJee/Inkling-2-Mini-Unified-GGUF` para llama.cpp, Ollama y LM Studio.
- Latencia y throughput medidos: entre 16,59 y 28,62 tok/s en `Heretic` `IQ3_S` con decodificacion especulativa en Apple M5 Max; hasta 37,82 tok/s en codigo Python.
- Almacenamiento: el repositorio completo ocupa 101,7 GB, por lo que la descarga debe ser selectiva por carpeta y cancelar algunos pesos no incluidos en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unified-oMLX (este) | no disponible (MoE) | no disponible | Apache-2.0 | Hugging Face, MLX / oMLX | 3 tracks, 2 tiers (17,69 y 19,53 GB) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | no disponible | Hugging Face | Modelo de origen; sin adapter Heretic/Cyber |
| Inkling-2-Mini-Unified-GGUF | no disponible | no disponible | Apache-2.0 (segun el repo) | Hugging Face, llama.cpp / Ollama | 18 ficheros en IQ2_S a UD-Q8_K_XL |
| Inkling-2-Mini-Unified-Basalt | no disponible | no disponible | Apache-2.0 (segun el repo) | Hugging Face, Blackwell NVFP4 | NVFP4 17,7 GB y NVFP4-MX8 19,6 GB |
| Inkling-2-Mini-Unified-Strata | no disponible | no disponible | Apache-2.0 (segun el repo) | Hugging Face, Strata 0.1.73+ | 9 paquetes mas Vision-v2 y dflash2 |

Un modelo comparable de la misma categoria (mismo taman o tarea) no puede establecerse con la informacion disponible, dado que no se publican parametros totales ni activos del base.

## Limitaciones y advertencias

- El repositorio pesa 101,7 GB y la model card advierte explicitamente de no clonar ni usar `hf download` sin `--include`: es necessario seleccionar un track y un tier concretos.
- Las variantes `Heretic` y `Heretic-Cyber` eliminan por diseno los mecanismos de rechazo (0/4 en las sondas), lo que implica riesgo de respuestas no filtradas en produccion y obliga a responsabilidades de moderacion externa.
- El modo `Thinkingless` sin el modulo `Heretic` provoca bucles de hasta 6.144 tokens en prompts duales, segun el autor; no se recomienda combinar recetas.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad, MMLU ni HumanEval, solo pruebas propias centradas en seguridad, tool calling y estabilidad.
- La verificacion se ha realizado exclusivamente en Apple M5 Max con 64 GB; el rendimiento y comportamiento en otras maquinas no esta confirmado.
- No se publican datos de contexto maximo ni de cobertura de idiomas, por lo que el uso en produccion con documentos largos o lenguas distintas del ingles no puede garantizarse.
- Licencia Apache-2.0 en la model card, pero no se detalla la licencia del modelo base ni de los datos de entrenamiento aparte de las fuentes indicadas para CyberK.
- El repositorio no tiene descargas ni likes (creado en diciembre de 2026), por lo que el ecosistema de uso y soporte es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Repositorio Strata: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Repositorio Basalt: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
- Paper, blog y demos: no disponibles en la informacion proporcionada.
