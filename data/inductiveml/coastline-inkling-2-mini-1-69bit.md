# inductiveML/Coastline-Inkling-2-Mini-1.69bit

## Resumen

Coastline-Inkling-2-Mini-1.69bit es una compresion de peso completo del modelo thinkingmachines/Inkling-2-Mini (26,1B parametros, MoE con bucle de 48 visitas) realizada por inductive.ml mediante su stack propietario de compresion y runtime. El artefacto ocupa 5,49 GB en disco (1,69 bits por peso) y se distribuye junto a un drafter especulativo de 4 bits de 178,7 MB, sumando unos 5,67 GB. Su relevancia radica en que permite ejecutar un modelo de razonamiento de 26B parametros en Macs de 8 GB de RAM unificada sin re-inflar los pesos a formatos de mayor precision.

El modelo esta disenado exclusivamente para Apple Silicon mediante la libreria coastline-mlx (v0.3.2+), con kernels Metal de tasa variable y decodificacion especulativa activada por defecto. Frente a otras cuantizaciones del mismo modelo base, Coastline logra la menor perplejidad en el tramo por debajo de 2,38 bpw en los cuatro splits evaluados de WikiText-2 y C4, manteniendo un 97,0% de retencion del modo thinking en 250 prompts.

La ficha describe un artefacto de inferencia, no un modelo entrenado desde cero: la arquitectura, los datos de entrenamiento y las capacidades subyacentes corresponden al modelo base de Thinking Machines, mientras que la contribucion de inductive.ml es la compresion a 1,69 bpw y el runtime MLX asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle de 48 visitas (looped MoE reasoning model), modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26,1B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona retencion de prefill de ventana de 1.024 tokens y soporte T > 1024) |
| Tipos de cuantizacion | 1,69 bpw (pesos del decoder, 5,49 GB) + drafter especulativo de 4 bits (178,7 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | coastline-mlx (MLX para Apple Silicon); tamano del repo 5,7 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE con mecanismo de bucle de 48 visitas orientado a razonamiento, con un vocabulario activo de 200.058 tokens y un parametro SOFTCAP de 30,0 aplicado sobre los log-probabilities top-64 en la evaluacion de divergencia KL. Coastline no reentrena el modelo: aplica una compresion propietaria de inductive.ml que reduce los pesos de texto de los 18,89 GB oficiales en NVFP4/MXFP8 a 5,49 GB (1,69 bpw), una reduccion de 3,44x, y anade un drafter especulativo de 4 bits de 178,7 MB para acelerar la decodificacion.

La innovacion tecnica principal es el runtime coastline-mlx, que ejecuta los pesos comprimidos de forma nativa en Metal sin re-inflarlos a MXFP8, con kernels Metal de tasa variable y zero-padding. Incluye decodificacion especulativa sin perdida (modo --speculative auto, K=5, activado por defecto), retencion de prefill de contexto largo con ventana de 1.024 tokens, streaming de etiquetas think con parametro reasoning_effort (off, low, medium, high) y un servidor HTTP/SSE compatible con la API de OpenAI. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso mediante el mecanismo de bucle de 48 visitas.
- Modo thinking con niveles de esfuerzo configurables (off, low, medium, high) y streaming de etiquetas think.
- Razonamiento matematico: 90,5% en GSM8K en modo raw y 90,0% en modo thinking.
- Generacion de codigo: 93,3% en HumanEval pass@8 y 57,3% en formato ChatML.
- Comprension de sentido comun: 83,3% en PIQA y 73,8% en WinoGrande.
- Decodificacion especulativa sin perdida integrada en el runtime, con aceptacion empirica alpha reportada por el autor.
- Servidor HTTP/SSE compatible con OpenAI para integracion como API.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y soporte de agentes: no disponible en la informacion proporcionada.
- Vision y audio: la model card menciona que el computo de tamano de texto excluye torres de vision, lo que sugiere que el modelo base podria incluir vision, pero no se detallan capacidades de vision en el artefacto.

## Casos de uso

- Inferencia local en Macs de 8 GB: el modelo ocupa 5,50 GB de RAM Metal activa en modo standalone (5,72 GB con el drafter cargado, 5,91 GB con caches KV vivas), lo que permite ejecutar un modelo de razonamiento de 26,1B en equipos Apple Silicon de gama de entrada sin conexion a la nube.
- Asistentes de codigo en portatiles Apple Silicon: con 60,7 tok/s en tareas de codigo y matematicas y 93,3% en HumanEval pass@8, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo locales sin GPU dedicada.
- Razonamiento matematico interactivo: el modo thinking con niveles de esfuerzo permite ajustar el coste computacional segun la dificultad del problema, con un 90,5% en GSM8K, util para tutoria o resolucion de problemas paso a paso.
- Servicio de API local compatible con OpenAI: el servidor HTTP/SSE integrado permite sustituir llamadas a APIs externas en prototipos y entornos con requisitos de privacidad, manteniendo el formato de peticiones y respuestas.
- Evaluacion y comparacion de cuantizaciones: el artefacto incluye metricas reproducibles (KL en C4, perplejidad en WikiText-2) que lo convierten en referencia para investigar el compromiso entre tamano y calidad en el rango sub-2-bit.
- Procesamiento de contexto largo en local: la retencion de prefill con ventana de 1.024 tokens y el soporte T > 1024 permiten tareas de resumen o analisis de documentos extensos en hardware de consumo, con 501,0 tok/s de procesamiento de prompt.
- Despliegue en pipelines de CI para validacion de modelos: el runtime determinista con decodificacion especulativa sin perdida facilita pruebas de regresion de calidad en integracion continua sobre runners Mac.

## Benchmarks y rendimiento

Metricas de calidad reportadas por el autor frente a cuantizaciones alternativas del mismo modelo base:

| Metrica | Coastline 1.69bit | Majorana-1 | Unsloth UD-IQ1_S | Oficial NVFP4/MXFP8 |
|---|---|---|---|---|
| Tamano en disco del decoder | 5,49 GB (1,69 bpw) | 5,59 GB (1,71 bpw) | 7,76 GB (2,38 bpw) | 18,89 GB |
| RAM activa del decoder | 5,50 GB | ~19 GB | ~8,2 GB | ~19,5 GB |
| WikiText-2 PPL (512 / 2K / 4K) | 9,83 / 7,31 / 6,80 | 10,25 / 7,51 / 6,95 | 9,65 / 7,16 / 6,66 | no disponible |
| C4-512 PPL | 12,95 | 13,57 | 12,65 | no disponible |
| Divergencia KL en C4 held-out | 0,1007 | 0,1323 | 0,0901 | 0,0000 |
| PIQA / WinoGrande | 83,3% / 73,8% | no disponible | no disponible | no disponible |
| GSM8K (raw / thinking) | 90,5% / 90,0% | no disponible | no disponible | no disponible |
| HumanEval (pass@8 / ChatML) | 93,3% / 57,3% | no disponible | no disponible | no disponible |
| Retencion thinking en 250 prompts | 97,0% | no disponible | no disponible | 100,0% |

Rendimiento en Apple Silicon MLX (M4 Max, GPU de 40 nucleos, 48 GB):

| Modo | Prefill pp512 | Decode tg128 (codigo / matematicas / prosa) |
|---|---|---|
| --speculative auto (4-bit, K=5, por defecto) | 501,0 tok/s | 60,7-61,3 tok/s en codigo y matematicas; 39,2-40,0 tok/s standalone |

## Requisitos de hardware

- VRAM/RAM unificada: 5,50 GB en modo standalone, 5,72 GB con el drafter de 4 bits cargado y 5,91 GB con caches KV y del drafter vivas durante la generacion.
- Cabe en Macs de 8 GB de RAM unificada o superiores (requisito minimo declarado por el autor).
- Hardware de referencia para las metricas: Apple M4 Max con GPU de 40 nucleos y 48 GB.
- No hay soporte para GPU NVIDIA, AMD ni CPU x86: el runtime coastline-mlx es exclusivo de Apple Silicon mediante Metal.
- Opciones de despliegue: coastline-mlx v0.3.2+ con servidor HTTP/SSE compatible con OpenAI; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 501,0 tok/s de prefill (pp512) y 60,7-61,3 tok/s de decodificacion en codigo y matematicas con decodificacion especulativa activada; 39,2-40,0 tok/s en modo standalone.
- Latencia: no disponible de forma explicita; se deriva del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Coastline-Inkling-2-Mini-1.69bit | 26,1B (MoE) | coastline-mlx | 5,49 GB + 178,7 MB drafter | no disponible | Apache 2.0 | coastline-mlx (Apple Silicon) |
| SyzygyResearch/Majorana-1 | 26,1B (MoE) | MLX / GGUF | 5,59 GB (1,71 bpw) | no disponible | no disponible | PyTorch MPS / llama.cpp-mach |
| Unsloth UD-IQ1_S | 26,1B (MoE) | GGUF | 7,76 GB (2,38 bpw) | no disponible | no disponible | llama.cpp |
| LookAtMyQuant-5.4GB | 26,1B (MoE) | MLX | 5,38 GB (1,65 bpw) | no disponible | no disponible | lookatmyquant MLX |

En el tramo sub-2,38 bpw, Coastline obtiene la menor perplejidad en los cuatro splits de WikiText-2 y C4, mientras que LookAtMyQuant-5.4GB mejora ligeramente la divergencia KL en C4 held-out (0,0970 frente a 0,1007). Majorana-1 ocupa un tamano similar pero requiere re-inflar los pesos a MXFP8 en ejecucion (~19 GB de RAM), lo que lo descarta para Macs de 8 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de thinkingmachines/Inkling-2-Mini.
- Riesgo de alucinacion: no cuantificado en la model card; la compresion a 1,69 bpw introduce una divergencia KL de 0,1007 frente al modelo sin cuantizar, lo que implica degradacion medible respecto al original.
- La cuantizacion agresiva (1,69 bpw) puede afectar tareas no evaluadas en la model card, especialmente generacion en idiomas distintos del ingles o dominios especializados.
- Restriccion de plataforma: solo funciona en Apple Silicon mediante coastline-mlx; no hay pesos GGUF ni safetensors estandar para otros backends.
- La licencia Apache 2.0 del artefacto cubre la distribucion, pero el uso comercial del runtime coastline-mlx y del stack de compresion propietario de inductive.ml puede estar sujeto a condiciones adicionales no detalladas.
- El drafter especulativo y los kernels Metal son especificos de la version v0.3.2+; versiones anteriores del runtime no son compatibles.
- El modelo base es un MoE con bucle de 48 visitas, lo que implica un coste computacional por token superior al de un transformer denso del mismo tamano; el throughput reportado (60,7 tok/s) es inferior al de modelos densos mas pequenos.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del ingles.
- Retencion del modo thinking del 97,0% frente al 100,0% del modelo oficial: un 3% de los prompts pierden el comportamiento de razonamiento esperado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inductiveML/Coastline-Inkling-2-Mini-1.69bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime coastline-mlx: https://github.com/inductiveML/coastline-mlx
- Sitio de inductive.ml: https://inductive.ml
- Cuantizacion comparada Majorana-1: https://huggingface.co/SyzygyResearch/Majorana-1
- Cuantizacion comparada Majorana-1S (1.5bpw): https://huggingface.co/SyzygyResearch/Majorana-1/tree/1.5bpw
- Cuantizaciones Unsloth GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Cuantizacion comparada LookAtMyQuant-4.7GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Cuantizacion comparada LookAtMyQuant-5.4GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
