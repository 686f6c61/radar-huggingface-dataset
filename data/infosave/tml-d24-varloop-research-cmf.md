# infosave/TML-d24-varloop-research-cmf

## Resumen

TML-d24-varloop-research-cmf es una cuantizacion en formato CMF del modelo TML-d24-varloop-research de Thinking Machines, un transformer con arquitectura de mezcla de expertos (MoE) de 26,4B parametros totales en el que 12 capas intermedias se ejecutan un numero variable de veces en tiempo de inferencia (entre 1 y 5 pasadas, entrenado principalmente con 3). El modelo original es el contrapunto de investigacion de Inkling 2 Mini, con 3,4B parametros activos por token a una pasada, 5,4B a tres y 7,4B a cinco.

Esta version, publicada por el usuario infosave, empaqueta el modelo de lenguaje y el drafter DSpark de decodificacion especulativa en un unico archivo CMF de 15,12 GB para cortiq, un motor de inferencia escrito en Rust sin Python ni frameworks de ML, con soporte para CUDA, Vulkan, DX12, Metal y CPU. La cuantizacion es de 4 bits (q4tp) para expertos enrutados, atencion y matrices densas, con cabeza y drafter en 8 bits.

Su relevancia radica en que permite ejecutar un MoE de 26,4B en una sola GPU de 24 GB con velocidades medidas de 50,9 tok/s en una NVIDIA L4 a 3 pasadas, 129,5 tok/s en una RTX PRO 6000 Blackwell y 25,1 tok/s en un MacBook Air M4, ademas de ofrecer un interruptor en tiempo de ejecucion (`--loops`) para intercambiar calidad por velocidad. La torre de vision del modelo original no esta incluida en este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas intermedias en bucle variable (looped transformer) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B a 1 pasada, 5,4B a 3 pasadas, 7,4B a 5 pasadas |
| Longitud de contexto | No disponible (soporta prompts de al menos 32 768 tokens segun mediciones) |
| Tipos de cuantizacion | q4tp (4 bits) para expertos enrutados, atencion y matrices densas; cabeza y drafter en 8 bits |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivo unico para cortiq) |
| Tamano del archivo | 15,12 GB |
| Modelo base | thinkingmachines/TML-d24-varloop-research |
| Libreria | cortiq (Rust) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 12 capas intermedias que se ejecutan de forma iterativa un numero configurable de veces (1 a 5 pasadas). Fue entrenado con mayor peso en 3 pasadas, lo que explica que la perplejidad en WikiText-2 mejore de 9,930 a 1 pasada a 9,239 a 3 pasadas y 9,218 a 5 pasadas. Cada pasada adicional anade aproximadamente 1B de parametros activos por token.

Los expertos enrutados del modelo original se distribuyen en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), y en esta cuantizacion se decodifican y recodifican como q4tp. La atencion, su puerta de salida y las proyecciones de posicion relativa se redondean con GPTQ sobre 3 072 tokens de prosa, Rust y Python ajenos a los textos de evaluacion. El archivo incluye el drafter DSpark para decodificacion especulativa, que propone tokens que el modelo verifica en una sola llamada. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, ruso y chino.
- Razonamiento y matematicas, con la posibilidad de aumentar las pasadas de las capas en bucle para problemas complejos (por ejemplo, demostraciones matematicas con `--loops 5`).
- Generacion de codigo, con mejora de velocidad mediante decodificacion especulativa DSpark (78,2 tok/s en codigo frente a 50,6 sin ella en L4).
- Tool calling y function calling, segun las etiquetas del modelo.
- Soporte de agentes y razonamiento multi-paso: las conversaciones y agentes continuan leyendo solo lo nuevo de cada turno, sin releer el prompt completo.
- Modo de bucle variable en tiempo de ejecucion (`--loops N` o `CMF_INKLING_PASSES=N`) para ajustar calidad frente a velocidad.
- Decodificacion especulativa con drafter DSpark incluido en el archivo.
- Ejecucion en CUDA, Vulkan, DX12, Metal y CPU sin Python ni framework de ML.
- Gestion de memoria para tarjetas menores que el archivo, con expertos enrutados en memoria de host mapeada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo (se han medido prompts de 32 768 tokens) y, al leer solo lo nuevo en cada turno, reduce el coste de relectura en dialogos extensos.
- Generacion de codigo en produccion: con tool calling y decodificacion especulativa DSpark (78,2 tok/s en codigo en L4), puede integrarse en pipelines de CI/CD para sugerencias, revisiones o generacion de pruebas.
- Agentes autonomos multi-paso: la capacidad de continuar turnos sin releer el prompt completo y el bucle variable permiten ejecutar agentes que escalan el numero de pasadas segun la dificultad del paso.
- Razonamiento matematico asistido: con `--loops 5` se obtiene mayor calidad (perplejidad 9,218 frente a 9,930 a una pasada) para demostraciones y problemas complejos, a costa de velocidad (34,7 tok/s en L4).
- Despliegue en estaciones de trabajo con GPU consumer o Apple Silicon: cabe en una tarjeta de 24 GB (L4, RTX 4090, MacBook Air M4 con 24 GB) con 50,9 tok/s en L4 y 25,1 tok/s en M4 mediante Metal.
- Procesamiento por lotes en servidores con GPU de datacenter: en RTX PRO 6000 Blackwell alcanza 129,5 tok/s y 232,1 tok/s con DSpark en codigo, adecuado para generacion masiva de texto o JSON.
- Generacion estructurada de JSON: la decodificacion especulativa mejora el rendimiento a 68,7 tok/s en JSON frente a 50,6 sin ella en L4.
- Evaluacion e investigacion de arquitecturas con bucle variable: el interruptor de pasadas permite estudiar el compromiso calidad-latencia sin reentrenar.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (12 ventanas de 512 tokens, CUDA, 3 pasadas salvo indicacion):

| Metrica | q4tp CMF | Referencia f32 |
|---|---:|---:|
| WikiText-2 ppl (512 tokens) | 9,239 | 9,134 |
| WikiText-2 ppl (4 096 tokens) | 7,580 | 7,499 |
| Rust ppl | 3,047 | 3,030 |
| Python ppl | 2,883 | 2,857 |

Efecto del numero de pasadas (NVIDIA L4, CUDA, cortiq 0.9.14, sin decodificacion especulativa):

| Pasadas | WikiText-2 ppl | Decode (tok/s) | Primer token tras 2 048 tokens (s) | RTX PRO 6000: decode (tok/s) |
|---:|---:|---:|---:|---:|
| 1 | 9,930 | 98,5 | 0,61 | 271,0 |
| 2 | 9,627 | 66,7 | 0,99 | 174,6 |
| 3 | 9,239 | 50,6 | 1,37 | 127,9 |
| 4 | 9,231 | 41,4 | 1,80 | 101,3 |
| 5 | 9,218 | 34,7 | 2,21 | 83,9 |

Rendimiento por hardware (3 pasadas):

| Hardware | Decode (tok/s) | Notas |
|---|---:|---|
| NVIDIA L4 (CUDA) | 50,9 | Prompt de 2 048 tokens en 1,38 s; 32 768 tokens en 32,0 s |
| NVIDIA L4 (CUDA, DSpark) | 78,2 (codigo) / 68,7 (JSON) | Frente a 50,6 sin DSpark |
| NVIDIA RTX PRO 6000 Blackwell | 129,5 | Prompt de 2 048 tokens en 0,26 s; 232,1 tok/s con DSpark en codigo |
| RTX PRO 6000 (Vulkan) | 35,7 | Misma tarjeta sobre Vulkan |
| MacBook Air M4 (24 GB, Metal) | 25,1 | 10,8 tok/s en CPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo completo ocupa 15,12 GB, por lo que cabe en una GPU de 24 GB sin configuracion adicional (medido en NVIDIA L4).
- GPU recomendadas: NVIDIA L4, RTX PRO 6000 Blackwell, Apple Silicon M4 con 24 GB; no se ha medido en tarjetas menores para este archivo, aunque el hermano Inkling-2-Mini-cmf se midio a 63,3 tok/s en una RTX 3060 de 12 GB.
- Tarjetas menores que 15,1 GB: con cortiq 0.9.24 o superior, las capas densas, la cabeza y el drafter permanecen en la GPU y los expertos enrutados se colocan por frecuencia de uso, con el resto en memoria de host mapeada. `CMF_MAX_SEQ` limita las posiciones en GPU, `CMF_GPU_VRAM_MB` simula una tarjeta menor y `CMF_HYB_HOST_EXPERTS=0` desactiva expertos en host (la CPU ejecuta el modelo).
- Despliegue: cortiq (Rust) con caracteristicas CUDA, Vulkan, DX12, Metal o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token tras 2 048 tokens en 1,37 s (L4, 3 pasadas) y 0,26 s (RTX PRO 6000); decode de 34,7 a 98,5 tok/s en L4 segun pasadas; 129,5 a 271,0 tok/s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research-cmf (q4tp) | 26,4B totales / 3,4-7,4B activos | No disponible | WikiText-2 ppl 9,239 (3 pasadas) | Apache 2.0 | Hugging Face, formato CMF |
| TML-d24-varloop-research (f32) | 26,4B totales / 3,4-7,4B activos | No disponible | WikiText-2 ppl 9,134 (3 pasadas) | Apache 2.0 | Hugging Face, Transformers |
| Inkling-2-Mini-cmf | No disponible | No disponible | 63,3 tok/s en RTX 3060 (12 GB) | No disponible | Hugging Face, formato CMF |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision del modelo original no esta incluida en este archivo: no hay capacidades de vision.
- Solo se declaran los idiomas ingles, ruso y chino; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion q4tp introduce una perdida de calidad medible: la perplejidad en WikiText-2 pasa de 9,134 (referencia f32) a 9,239, y en ventanas de 4 096 tokens de 7,499 a 7,580.
- El modelo fue entrenado predominantemente con 3 pasadas; otros valores de `--loops` pueden subestimar lo que lograria un modelo entrenado para ellos.
- Las velocidades medidas en tarjetas menores de 15,1 GB no se han verificado para este archivo concreto, solo para su hermano Inkling-2-Mini-cmf.
- Requiere cortiq 0.9.24 o superior; no hay soporte documentado para motores de inferencia habituales como vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no se han publicado evaluaciones de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/TML-d24-varloop-research-cmf
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio CMF: https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Hermano Inkling-2-Mini-cmf: https://huggingface.co/infosave/Inkling-2-Mini-cmf
