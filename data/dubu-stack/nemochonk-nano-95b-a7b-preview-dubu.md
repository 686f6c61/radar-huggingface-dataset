# dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DUBU es una cuantizacion nativa en formato `.dubu` del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario dubu-stack. El modelo base es un Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token (de ahi el sufijo A7B), disenado para tareas de generacion de texto, razonamiento, matematicas y codigo. La contribucion de esta ficha no es el modelo en si, sino el empaquetado cuantizado para el runtime Dubu, con dos perfiles de memoria: 42 GB (3,587 bits por elemento) y 56 GB (4,813 bits por elemento).

La relevancia de esta publicacion radica en el rendimiento medido en hardware de consumo de gama alta: en una APU AMD Strix Halo (gfx1151, 128 GiB de memoria unificada, ROCm HIP) el perfil de 42 GB alcanza 472 tok/s en prefill y 34,39 tok/s en decodificacion, frente a los 201,82 tok/s y 14,86 tok/s de una cuantizacion MXFP4 equivalente en llama.cpp. Es decir, reduce el peso en 16 GiB y multiplica por 2,3 el rendimiento en decodificacion manteniendo una precision conductual identica del 87,5%.

El modelo se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, lo que condiciona su uso comercial. El repositorio ocupa 100 GB e incluye pesos en formato `.dubu`, no safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el sufijo A7B del modelo base |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--ctx 32768`); maximo oficial no disponible |
| Tipos de cuantizacion | Perfil 42gb: DQ3, DQ4, Q8_0, DQ3X, F32 (3,587 bits/elemento). Perfil 56gb: DQ4, Q8_0, DQ6, DQ5, F32 (4,813 bits/elemento) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | `.dubu` (formato nativo del runtime Dubu); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: de los 95B parametros totales, solo 7B se activan por token, lo que reduce el coste computacional de inferencia a niveles propios de un modelo denso de 7B mientras mantiene la capacidad de representacion de un modelo de 95B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar.

La innovacion tecnica de esta publicacion concreta es el formato `.dubu`, que cambia la representacion de los tensores respecto al checkpoint original en safetensors (63,29 GB) y los empaqueta para el runtime Dubu. El perfil 42gb reduce el tamano un 32,5% respecto al upstream y el perfil 56gb un 9,5%. Los bits por elemento indicados incluyen escalas y relleno dentro del payload del tensor. El runtime Dubu usa un backend HIP (ROCm) y soporta cache KV cuantizada en Q8, lo que permite servir el modelo con contextos largos en memoria unificada.

## Capacidades

- Generacion de texto en tareas generales de conocimiento (MMLU-Pro: 75-78,6 de exact_match en muestras pequenas).
- Razonamiento matematico: 68-92 en MATH-500 y 72-80 en GSM8K, con variacion segun el perfil de cuantizacion.
- Generacion de codigo: 84-88 de pass@1 en HumanEval+, un resultado alto para un modelo de 7B activos.
- Razonamiento de cadena de pensamiento (BBH CoT zero-shot: 81,5-92,6).
- Seguimiento de instrucciones (IFEval: 64-76 de precision estricta a nivel de prompt).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el rendimiento en BBH CoT sugiere capacidad de razonamiento multi-paso, pero no hay confirmacion de integracion con frameworks de agentes.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. No se menciona vision ni audio en la model card.

## Casos de uso

- Generacion de codigo en produccion: con 84-88 de pass@1 en HumanEval+, el modelo es adecuado para autocompletado y generacion de funciones en pipelines de CI/CD, especialmente en entornos con GPU AMD donde el backend HIP de Dubu ofrece ventaja.
- Razonamiento matematico asistido: los resultados de 92 en MATH-500 (perfil 56gb) lo hacen util para tutoria o resolucion de problemas paso a paso en aplicaciones educativas.
- Servicio de chat sobre hardware de consumo: el perfil 42gb cabe en 48 GB de memoria unificada (Strix Halo) y decodifica a 34 tok/s, suficiente para atencion al cliente o asistentes interactivos con contexto de 32K tokens.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye benchmarks conductuales (28/32, 87,5%) y auditoria en vivo (6/6 PASS) que permiten validar la calidad de la cuantizacion antes de desplegar, util en investigacion de compresion de modelos.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y cache KV en Q8, el modelo puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Razonamiento multi-paso en entornos locales: el rendimiento de 81,5-92,6 en BBH CoT lo hace apto para tareas de planificacion y resolucion de problemas en entornos sin conexion a la nube, donde la privacidad de los datos es critica.
- Inferencia en estaciones de trabajo con memoria unificada: la combinacion de perfil 42gb y backend HIP permite servir el modelo en equipos con APU AMD sin GPU dedicada, reduciendo costes de infraestructura frente a soluciones basadas en A100 o H100.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) para los dos perfiles de cuantizacion. Las muestras son pequenas (n=25 a n=28), lo que limita la significancia estadistica.

| Benchmark | Metrica | 42gb | 56gb |
|---|---|---|---|
| MMLU-Pro (n=28) | exact_match | 75 | 78,6 |
| IFEval (n=25) | prompt_level_strict_acc | 76 | 64 |
| Minerva MATH-500 (n=25) | exact_match | 68 | 92 |
| GSM8K flex (n=25) | exact_match | 80 | 72 |
| HumanEval+ (n=25) | pass@1 | 84 | 88 |
| BBH CoT zero-shot (n=27) | exact_match | 92,6 | 81,5 |

Rendimiento de inferencia medido en AMD Strix Halo (gfx1151, 128 GiB UMA, ROCm HIP, cache KV Q8):

| Motor / Formato | Variante | Peso (GiB) | pp512 (tok/s) | Decode tg (tok/s) | Conductual | Auditoria en vivo |
|---|---|---|---|---|---|---|
| Dubu (`.dubu`) | 42gb (3,587 bpw) | 39,78 | 472,1 | 34,39 | 28/32 (87,5%) | 6/6 PASS |
| Dubu (`.dubu`) | 56gb (4,813 bpw) | 53,37 | 500,0 | 30,82 | 28/32 (87,5%) | 6/6 PASS |
| llama.cpp (`llama-bench` 79513e8fb) | MXFP4 (ggml-org) | 55,78 | 201,82 | 14,86 | 87,5% | no disponible |
| llama.cpp (`llama-bench` 79513e8fb) | UD-Q4_K_XL (unsloth) | 49,70 | 199,57 | 25,00 | 87,5% | no disponible |
| llama.cpp (`llama-server` 6a72ead) | UD-Q4_K_XL (unsloth) | 49,70 | 194,17 | 24,06 | no disponible | no disponible |

El perfil 42gb usa 16 GiB menos que MXFP4 y 9,9 GiB menos que UD-Q4_K_XL, con 2,34x de prefill y 2,31x de decodificacion frente a MXFP4, y 2,37x de prefill y 1,38x de decodificacion frente a UD-Q4_K_XL, manteniendo la misma precision conductual del 87,5%.

## Requisitos de hardware

- VRAM estimada para inferencia: 42,71 GB (perfil 42gb) o 57,30 GB (perfil 56gb) en disco; en memoria, 39,78 GiB y 53,37 GiB respectivamente, mas la cache KV (que depende del contexto y del tipo de dato; en Q8 con 32K tokens puede anadir varios GiB).
- GPU recomendadas: el autor verifica el modelo en AMD Radeon 8060S (gfx1151, APU Strix Halo con 128 GiB de memoria unificada) mediante backend HIP. No hay datos de rendimiento en NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el perfil 42gb cabe en GPUs con 48 GB o mas de memoria (por ejemplo, RTX A6000 o configuraciones con memoria unificada de 64 GB). El perfil 56gb requiere al menos 64 GB. En una RTX 4090 (24 GB) no cabe ninguno de los dos perfiles.
- Opciones de despliegue: runtime Dubu (`dubu pull`, `dubu serve`) con backend HIP. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.dubu`; llama.cpp solo se usa como referencia comparativa con cuantizaciones GGUF del modelo base.
- Latencia y throughput estimados: en Strix Halo con el perfil 42gb, 472,1 tok/s en prefill (pp512) y 34,39 tok/s en decodificacion; con el perfil 56gb, 500,0 tok/s en prefill y 30,82 tok/s en decodificacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria (MoE de ~95B con ~7B activos) en la informacion proporcionada. La comparativa disponible es contra cuantizaciones del mismo modelo base en formato GGUF para llama.cpp:

| Modelo / Formato | Parametros | Contexto | Rendimiento (decode tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DUBU 42gb | 95B totales / 7B activos | 32.768 (ejemplo) | 34,39 | mistral-5-ecosystem-open-weight-license | Hugging Face (dubu-stack) |
| NemoChonk-Nano-95B-A7B-Preview-DUBU 56gb | 95B totales / 7B activos | 32.768 (ejemplo) | 30,82 | mistral-5-ecosystem-open-weight-license | Hugging Face (dubu-stack) |
| NemoChonk-Nano-95B-A7B-Preview MXFP4 (llama.cpp) | 95B totales / 7B activos | no disponible | 14,86 | mistral-5-ecosystem-open-weight-license | Hugging Face (ggml-org) |
| NemoChonk-Nano-95B-A7B-Preview UD-Q4_K_XL (llama.cpp) | 95B totales / 7B activos | no disponible | 25,00 | mistral-5-ecosystem-open-weight-license | Hugging Face (unsloth) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card. Al ser una cuantizacion del modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasa de alucinacion. Los benchmarks disponibles (MMLU-Pro, MATH-500, HumanEval+) miden precision en tareas cerradas, no veracidad en generacion abierta.
- Limitaciones de contexto o idioma: el contexto maximo oficial no esta documentado; el ejemplo de despliegue usa 32.768 tokens. Los idiomas soportados no estan disponibles, por lo que no se puede garantizar un rendimiento multilingue.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license condiciona el uso comercial. Es obligatorio revisar `LICENSE.md` antes de cualquier despliegue en produccion.
- Caveats para produccion: los benchmarks declarados usan muestras muy pequenas (n=25 a n=28) y no estan verificados (`verified: false`), por lo que su fiabilidad estadistica es baja. El formato `.dubu` solo es compatible con el runtime Dubu (verificado con el commit b6299df6 y backend HIP), lo que limita la portabilidad a otros motores de inferencia. El rendimiento medido corresponde a una unica plataforma (AMD Strix Halo); no hay datos en NVIDIA ni en otras arquitecturas. El perfil 42gb muestra una caida notable en MATH-500 (68 frente a 92 del perfil 56gb), lo que sugiere que la cuantizacion agresiva degrada tareas de razonamiento matematico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint upstream (commit 8b1fcd46): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Licencia: `LICENSE.md` dentro del repositorio (enlace directo no disponible en la informacion proporcionada)
