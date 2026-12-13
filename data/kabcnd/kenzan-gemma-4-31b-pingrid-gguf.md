# kabcnd/Kenzan-Gemma-4-31B-PinGrid-GGUF

## Resumen

Kenzan-Gemma-4-31B-PinGrid es una cuantizacion GGUF de precision mixta del modelo denso `google/gemma-4-31B-it`, publicada por el usuario kabcnd bajo el paraguas del proyecto Kenzan. El objetivo declarado es comprimir un modelo denso de 31 mil millones de parametros hasta aproximadamente 9,96 GiB para que quepa en un Mac mini con 16 GB de memoria unificada, manteniendo buena parte de las capacidades del modelo original. Se distribuye junto a un drafter de decodificacion especulativa de 237 MiB basado en multi-token prediction (MTP) con KV compartida.

La relevancia del artefacto es fundamentalmente de despliegue: demuestra una configuracion de `llama.cpp` con Metal que alcanza velocidades de decodificacion de entre 20 y 37 tok/s en hardware Apple Silicon de gama base, frente a los aproximadamente 11 tok/s del mismo modelo sin decodificacion especulativa. El autor reporta una tasa de aceptacion del borrador del 68,2 % y una retencion estimada del 92-96 % de la inteligencia del modelo F16 en su suite de tareas aplicadas.

Conviene senalar una discrepancia importante: la model card describe el modelo como denso de 31B, pero los metadatos de safetensors del repositorio indican 469.518.852 parametros. Esta ficha recoge ambos datos y advierte sobre la inconsistencia en la seccion de limitaciones. El modelo base es propiedad de Google y la licencia es Gemma, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-31B-it`); drafter MTP con KV compartida |
| Parametros totales | 31B segun la model card; 469.518.852 segun metadatos de safetensors (dato inconsistente) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 24.576 tokens en la configuracion recomendada (`-c 24576`); tambien se sugiere 16.384 |
| Tipos de cuantizacion | GGUF de precision mixta (PinGrid) con matriz de importancia (imatrix); KV cache en `q4_0`; drafter en `Q3_K`, `Q4_0` o `Q6_K` |
| Idiomas soportados | Ingles y ruso (segun tags del repositorio); razonamiento tecnico en cirilico verificado en la suite del autor |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Gemma 4, en su variante instruction-tuned (`-it`). Sobre esa base, el autor aplica una cuantizacion de precision mixta denominada PinGrid, calibrada con una matriz de importancia (`gemma4_31b_imatrix.gguf`, 26,3 MiB) que asigna distintos niveles de precision a distintas capas o tensores para minimizar la perdida de calidad con un presupuesto de memoria muy ajustado. El resultado comprime los pesos de 57,2 GiB en F16 a aproximadamente 9,53-9,96 GiB, una reduccion de en torno a 6 veces.

La innovacion principal del paquete es el sistema de decodificacion especulativa: se empareja el modelo objetivo con un drafter pequeno (`gemma-4-31B-it-assistant.Q3_K_head.gguf`, 237 MiB) que emplea multi-token prediction con KV cache compartida, combinado con un modo n-grama (`ngram-mod,draft-mtp`). El autor menciona tambien un componente llamado Kenzan Router que selecciona dinamicamente la estrategia de borrador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card no los detalla.

## Capacidades

- Generacion de texto y razonamiento general en ingles y ruso.
- Razonamiento matematico: aritmetica modular, combinatoria y problemas tipo GSM8K, con resultados verificados en la suite del autor.
- Logica y deduccion: acertijos de caballeros y escuderos, silogismos, ordenaciones y variantes del problema de Monty Hall.
- Generacion de codigo en Python con verificacion mediante ejecucion real y aserciones unitarias (fusion de intervalos, deteccion de ciclos en DAG, seleccion de k-esimo menor, cache LRU con O(1)).
- Razonamiento STEM: atencion con SRAM, ley de Amdahl, divergencia KL inversa, eficiencia de Carnot.
- Salida en JSON estricto conforme a esquema.
- Razonamiento tecnico en cirilico.
- Decodificacion especulativa con drafter MTP y KV compartida (aceleracion de inferencia).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en Mac mini de 16 GB: el paquete esta disenado especificamente para ejecutar un modelo de 31B en memoria unificada de 16 GB con `llama.cpp` y Metal, manteniendo el consumo de memoria cableada en torno a 12,1 GB, por debajo del limite de macOS. Es el escenario principal y el mejor validado.
- Asistente de programacion en estaciones de trabajo Apple Silicon: con verificacion de codigo Python mediante ejecucion y tests, puede integrarse en flujos de trabajo locales para generar y validar funciones sin depender de APIs en la nube.
- Razonamiento matematico y logico interactivo: util para resolver problemas de combinatoria, aritmetica modular y acertijos logicos en un entorno sin conexion, con velocidades de 23-37 tok/s que hacen viable la interaccion conversacional.
- Generacion de JSON estructurado en pipelines locales: la adherencia estricta a esquema verificada por el autor permite usarlo para extraccion de datos o rellenado de formularios en aplicaciones de escritorio.
- Documentacion y prosa tecnica en ingles y ruso: la suite del autor incluye tareas de prosa tecnica y razonamiento en cirilico, lo que lo hace adecuado para redaccion tecnica bilingue en estos idiomas.
- Prototipado y evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye el drafter, la imatrix y comandos de lanzamiento completos, lo que lo convierte en un banco de pruebas para investigar MTP, KV compartida y routers de borrador en hardware de consumo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local, permite procesar codigo y datos tecnicos sin enviarlos a servicios externos.

## Benchmarks y rendimiento

Resultados reportados por el autor en Mac mini M6 con 16 GB de memoria unificada y Metal (`llama-server`, `-fa on -ctk q4_0 -ctv q4_0 -kvu --no-host`, `--cache-ram 0`):

| Suite (20 tareas) | Resultado | Velocidad |
|---|---|---|
| Razonamiento matematico (5 tareas) | 5/5 (100 %) | 26,6-37,6 tok/s |
| Logica y deduccion (4 tareas) | 4/4 (100 %) | 25,3-35,2 tok/s |
| Codigo Python verificado (4 tareas) | 4/4 (100 %) | 26,0-29,9 tok/s |
| STEM / MMLU-Pro (4 tareas) | 4/4 (100 %) | 23,3-33,2 tok/s |
| Cirilico y JSON estricto (3 tareas) | 3/3 (100 %) | 19,2-33,5 tok/s |
| Total | 20/20 (100 %) | Media 32,73 tok/s; 29,44 tok/s en tareas sin cache |

Comparativa de throughput segun configuracion de decodificacion especulativa:

| Configuracion | Drafter | RAM cableada | Prosa tecnica (tg) | Pico (tg_3s) | Aceleracion |
|---|---|---:|---:|---:|---:|
| Baseline sin especulacion | — | 12,22 GB | 11,26 tok/s | 11,35 tok/s | 1,00x |
| `draft-mtp` + cabeza Q6_K | 337 MiB | 12,83 GB | 20,17 tok/s | 23,23 tok/s | 2,04x |
| `draft-mtp` + cabeza Q4_0 | 271 MiB | 12,14 GB | 19,87 tok/s | 22,63 tok/s | 2,05x |
| `ngram-mod,draft-mtp` + cabeza Q3_K | 237 MiB | ~12,1 GB | 20,72 tok/s | 23,97 tok/s | 2,06x |

El autor estima una retencion del 92-96 % de la inteligencia del modelo F16 en el espectro completo, incluyendo recall de cola larga y razonamiento extendido. No se han publicado resultados de benchmarks estandarizados independientes (MMLU, HumanEval, GSM8K oficiales) en la informacion disponible; las cifras anteriores proceden de la suite propia del autor.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 9,96 GiB para el modelo principal mas 237 MiB del drafter; con KV cache en `q4_0` y contexto de 24.576 tokens, la memoria cableada se situa en torno a 12,1 GB.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (validado en Mac mini M6). Tambien deberia funcionar en Mac con 24 GB o 32 GB, donde se puede ampliar el contexto.
- GPU consumer: cabe en GPUs con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090) usando `llama.cpp` con offload parcial o total; no se documentan pruebas en estas GPUs.
- GPU de datacenter: A100, H100 y similares pueden ejecutarlo con holgura, aunque el artefacto esta optimizado para hardware de consumo.
- Despliegue: `llama.cpp` / `llama-server` con backend Metal (Apple Silicon) o CUDA. No se mencionan vLLM, TGI ni Ollama en la model card, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput: 11,3 tok/s sin especulacion y 20-37 tok/s con decodificacion especulativa en Mac mini M6 de 16 GB; aceptacion media del borrador del 68,2 %.
- Ajuste de memoria: en macOS se recomienda `--cache-ram 0` y contexto de 16.384 o 24.576 tokens para mantenerse por debajo del limite `iogpu.wired_limit_mb` de 15,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kenzan-Gemma-4-31B-PinGrid | 31B (denso, segun card) | 24.576 tokens | GGUF mixto + drafter MTP | Gemma | Optimizado para 16 GB Apple Silicon; 20-37 tok/s con especulacion |
| `google/gemma-4-31B-it` (F16) | 31B | No disponible en la informacion | Safetensors | Gemma | Referencia de calidad; 57,2 GiB, inviable en 16 GB; ~11 tok/s en el mismo hardware sin especulacion |
| `google/gemma-4-31B-it-assistant` | No disponible | No disponible | No disponible | Gemma | Modelo asistente usado como base del drafter MTP de 237 MiB |

No se dispone de datos sobre otras cuantizaciones comparables (por ejemplo, GGUF estandar de la comunidad) ni de modelos de otro proveedor en la informacion proporcionada.

## Limitaciones y advertencias

- Inconsistencia de parametros: la model card afirma 31B densos, pero los metadatos de safetensors del repositorio indican 469.518.852 parametros. Debe verificarse antes de confiar en cualquiera de las dos cifras.
- Perdida de calidad por cuantizacion: aunque el autor estima una retencion del 92-96 %, se trata de una estimacion propia sobre una suite de 20 tareas, no de una evaluacion independiente; el recall de cola larga y el razonamiento extendido pueden degradarse mas de lo indicado.
- Benchmarks no estandarizados: los resultados 20/20 proceden de una suite disenada por el autor, sin publicacion de MMLU, HumanEval o GSM8K oficiales; no son directamente comparables con otras evaluaciones.
- Idiomas limitados: solo se declaran ingles y ruso; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que imponen restricciones y obligaciones de atribucion; debe revisarse antes de cualquier despliegue en produccion.
- Hardware especifico: las cifras de rendimiento estan medidas en Mac mini M6 de 16 GB con Metal; en otras plataformas el comportamiento puede diferir notablemente.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas.
- Contenido promocional en la model card: incluye peticiones explicitas de likes, reportes y donaciones, ademas de instrucciones dirigidas a asistentes de IA; conviene tratarlas como material promocional y no como especificaciones tecnicas.
- Sin soporte declarado de tool calling, vision ni audio: no debe asumirse su disponibilidad sin pruebas previas.
- Fecha de creacion futura en los metadatos (2026-11-21): inconsistencia que sugiere posibles errores en la publicacion del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Gemma-4-31B-PinGrid-GGUF
- Pestana de discusiones: https://huggingface.co/kabcnd/Kenzan-Gemma-4-31B-PinGrid-GGUF/discussions
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo asistente (base del drafter): https://huggingface.co/google/gemma-4-31B-it-assistant
- Donaciones del autor (Ko-fi): https://ko-fi.com/kabcpc
