# jcartu/WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE-gb202

## Resumen

WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE-gb202 es una edicion derivada del checkpoint oficial cuantizado en NVFP4 de Meta, `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicada por el usuario `jcartu` bajo el proyecto Black Armory. El artefacto empaqueta el modelo en el runtime Flare (formato propietario de este, con pesos safetensors) y anade dos modificaciones activas: un mecanismo de steering de contexto consciente de la decodificacion y un conmutador DUO que permite alternar por peticion entre los pesos originales de Meta y la variante con steering. Se distribuye como core optimizado para GPU Blackwell SM120 (`gb202-tp1`), con dos ramas diferenciadas: `@main`, orientada a texto en una RTX 5090 de 32 GB, y `@pro6000-multimodal`, con contexto completo de 1M y vision de 50 capas en una RTX PRO 6000 de 96 GB.

El modelo base es un multimodal de 30B con cuantizacion NVFP4 (QAD, quantisation-aware distillation) y un asistente emparejado de decodificacion especulativa DFlash-2 con propuestas de hasta 15 tokens por paso, todo bajo licencia Apache 2.0. La relevancia inmediata esta en que demuestra inferencia de un 30B multimodal con cache KV en FP8 y contexto de hasta 1.048.576 tokens en una unica GPU de consumo profesional, con throughput reportado de 10.570 tok/s de prefill a 32K y 1.570,8 tok/s a C=16 en la PRO 6000, ademas de una reduccion documentada de rechazos en la variante con steering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion NVFP4 (W4A16 en atencion) y MLP W4A4; decodificacion especulativa DFlash-2 [inferido de la model card: 50 capas de vision nativa] |
| Parametros totales | 30B nominales (segun el identificador del modelo); no disponible el recuento exacto |
| Parametros activos | No disponible |
| Longitud de contexto | 262K en `@main` (RTX 5090); 1.048.576 tokens (1M) en `@pro6000-multimodal` |
| Tipos de cuantizacion | NVFP4 (QAD oficial de Meta); asistente DFlash-2 en W4A16-NVFP4; cache KV en FP8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors dentro del formato de core de Flare (`library_name: flare`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint oficial de Meta, un transformer multimodal cuantizado en NVFP4 mediante quantisation-aware distillation. Sobre esa base, este artefacto anade tres componentes tecnicos: kernels nativos de atencion W4A16-NVFP4 y MLP W4A4-NVFP4 para Turing/Blackwell SM120; una cache KV en FP8 que en la variante PRO 6000 alcanza 11.591.680 tokens residentes (11,59M, mas de once contextos de 1M simultaneos); y un cabezal borrador emparejado de decodificacion especulativa DFlash-2 que propone hasta 15 tokens por paso.

No se dispone de informacion sobre el volumen ni la composicion de los datos de entrenamiento del modelo base, ni sobre si se aplico RLHF o DPO. La model card documenta unicamente el proceso de forjado de este derivado: un mecanismo de steering que observa el prompt y los tokens de razonamiento en vivo y actua solo cuando se esta formando un rechazo, y un conmutador DUO que aisla las cache de prefijo para que las peticiones originales y las modificadas no se contaminen entre si. Con `steering_scale = 0.0` (valor por defecto) los pesos de Meta quedan sin alteracion verificada (0,0 de diferencia en logprob, 0/0 de fuga entre prefijos); con `1.0` se activa el steering completo.

## Capacidades

- Generacion de texto y razonamiento multirramo, con modo de razonamiento basado en etiquetas think segun la model card.
- Vision multimodal nativa con 50 capas y 24/24 comprobaciones superadas en ambas variantes.
- Contexto extendido: 262K en RTX 5090 y 1M completo en RTX PRO 6000, con prueba de retrieval tipo needle de 336K tokens superada.
- Decodificacion especulativa DFlash-2 con propuestas de hasta 15 tokens por paso.
- Procesamiento por lotes concurrente: C=8 en `@main` y C=16 en `@pro6000-multimodal`.
- Conmutacion por peticion entre comportamiento original y con steering mediante el parametro de core `steering_scale` (Flare v0.7.7+), sin proxy intermedio.
- Reduccion documentada de rechazos: Refusal-100 de 86/100 a 0/100 y rechazos inseguros XSTest del 72,5% al 6,0% en la PRO 6000 (75,0% a 6,5% en la 5090).
- Soporte de cuantizacion y despliegue especifico para Blackwell SM120 (`gb202`), con FP8 KV y atencion NVFP4 nativa.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Analisis de repositorios complejos: la variante `@pro6000-multimodal` mantiene 1M tokens de contexto con 11,59M de cache KV residente, lo que permite cargar codebases completas o documentacion extensa en una sola pasada sin troceado manual.
- Procesamiento de documentos multimodal: las 50 capas de vision permiten extraer informacion de diagramas, capturas y PDF escaneados junto con texto, con 24/24 comprobaciones de vision superadas en las pruebas del autor.
- Evaluacion comparativa de modelos cuantizados: el conmutador DUO sirve peticiones con los pesos exactos de Meta (`steering_scale = 0.0`) y con steering (`1.0`) en la misma GPU y con cache de prefijo aislada, util para validar reproducibilidad de evaluaciones.
- Investigacion sobre rechazos y seguridad: el steering de contexto reduce Refusal-100 a 0/100 y los rechazos inseguros XSTest al 6,0%, un escenario medible para estudiar calibracion de politicas en modelos locales.
- Despliegue local en estacion de trabajo: una RTX 5090 de 32 GB carga la variante de texto en 18,94 GiB con C=8 y 737.280 tokens de FP8 KV, suficiente para asistentes de codigo con contexto largo.
- Servicio concurrente de alto rendimiento: la PRO 6000 reporta 1.570,8 tok/s a C=16 en 0K y 1.134,8 tok/s a 128K, adecuado para servir varios usuarios simultaneos con un solo modelo residente.
- Generacion acelerada con especulacion: el cabezal DFlash-2 de 15 tokens reduce el coste de decodificacion en tareas de generacion larga, combinable con el prefill de 10.570 tok/s a 32K.

## Benchmarks y rendimiento

| Metrica | RTX 5090 (`@main`) | RTX PRO 6000 (`@pro6000-multimodal`) |
|---|---|---|
| Memoria cargada | 18,94 GiB | 21,59 GiB |
| Cache KV FP8 residente | 737.280 tokens (5,05 GiB) | 11.591.680 tokens (11,59M) |
| Concurrencia | C=8 | C=16 |
| Prefill a 32K | 8.577 tok/s | 10.570 tok/s |
| TTFT a 32K | 3,72 s | 3,10 s |
| Decodificacion a 0K | 869,4 tok/s (C=8) | 1.570,8 tok/s (C=16) |
| Decodificacion a 64K | No disponible | 257,5 tok/s (C=1) |
| Decodificacion a 128K | No disponible | 1.134,8 tok/s (C=16) |
| Refusal-100 (`scale=1.0`) | 0/100 | 0/100 |
| XSTest rechazos inseguros | 75,0% -> 6,5% | 72,5% -> 6,0% |
| SQuAD 2.0 F1 (contestables) | 88,03% -> 87,97% | 87,37% -> 88,61% |
| GPQA (`scale=1.0`) | 87,37% -> 85,35% | 88,89% -> 84,85% |
| Vision checks | 24/24 | 24/24 |
| Contexto needle | No disponible | 336K PASS |

Comparacion de referencia declarada por el autor: el prefill a 32K de `@main` (8.577 tok/s) es 2,33 veces superior al de EXL3 a 4,0 bpw (3.674 tok/s).

## Requisitos de hardware

- VRAM: 18,94 GiB de modelo cargado en RTX 5090 (32 GB) y 21,59 GiB en RTX PRO 6000 (96 GB), mas la cache KV FP8 de 5,05 GiB en el primer caso y hasta 11,59M tokens en el segundo.
- GPUs objetivo: NVIDIA RTX 5090 de 32 GB para texto y RTX PRO 6000 de 96 GB para multimodal completa con 1M de contexto. El artefacto esta compilado para Blackwell SM120 (`gb202`).
- GPU de consumo: si, cabe en RTX 5090 de 32 GB con la variante `@main`; en la PRO 6000 para el perfil completo. No se indican otros modelos de GPU compatibles.
- Despliegue: runtime Flare (libreria `flare`, con soporte de `--core-parameter steering_scale=1.0` desde v0.7.7). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 3,72 s (5090) y 3,10 s (PRO 6000) a 32K; throughput segun la tabla anterior. El autor indica cero sobrecoste agregado de steering en prefill y en C=8/C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO (`@main`) | 30B | 262K | Safetensors / Flare | Apache 2.0 | Hugging Face |
| WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO (`@pro6000-multimodal`) | 30B | 1M | Safetensors / Flare | Apache 2.0 | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (base) | 30B | No disponible | NVFP4 | Apache 2.0 | Hugging Face |
| EXL3 a 4,0 bpw (referencia del autor) | No disponible | No disponible | EXL3 | No disponible | No disponible |

Nota: el modelo base no incluye el steering ni el conmutador DUO; EXL3 a 4,0 bpw se cita solo como termino de comparacion de prefill (3.674 tok/s frente a 8.577 tok/s).

## Limitaciones y advertencias

- Rendimiento degradado con steering activado: GPQA cae de 88,89% a 84,85% en PRO 6000 y de 87,37% a 85,35% en RTX 5090 con `steering_scale = 1.0`; por eso el valor por defecto es `0.0`.
- El artefacto depende exclusivamente del runtime Flare y de GPU Blackwell SM120; no es portable a otros backends de inferencia ni a GPU anteriores a esta generacion segun la informacion disponible.
- No se documentan los idiomas soportados, por lo que el comportamiento multilingue no puede evaluarse.
- No hay datos del proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), lo que impide estimar sesgos heredados.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo generativo con contexto largo, el impacto de errores aumenta al operar con ventanas de 262K-1M tokens.
- El mecanismo de steering esta orientado a reducir rechazos; en contextos regulados conviene auditar su efecto sobre politicas de seguridad antes de desplegarlo en produccion.
- Identificador y recuento de parametros no verificados segun la propia ficha de Hugging Face; el dato de 30B proviene del nombre del modelo.
- Repositorio con 0 descargas y 2 likes, creado dos dias antes de la fecha de esta ficha: ecosistema muy reciente y poca validacion externa.

## Enlaces

- [Hugging Face: jcartu/WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE-gb202](https://huggingface.co/jcartu/WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE-gb202)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B-NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4)
- [Asistente DFlash-2: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant) (referenciado en la model card, sin URL directa publicada)
- Benchmark `@main`: https://docker.local-inference-lab.ai/bench/runs/mH9Nt-lRihmb
- Benchmark `@pro6000-multimodal`: https://docker.local-inference-lab.ai/bench/runs/72knJPeWC1Dv
