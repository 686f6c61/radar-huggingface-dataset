# bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-KF4-DenseINT8-QEngine es una cuantizacion lista para ejecutar del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario bpx03. El checkpoint emplea el formato de pesos propietario del motor QEngine, por lo que no carga en otros motores como llama.cpp o vLLM. El modelo base es un MoE (Mixture of Experts) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador.

La cuantizacion combina expertos enrutados en 4 bits con una rejilla simetrica no uniforme de 16 niveles ("kf"), escalas fp16 por grupo de 128 y redondeo GPTQ, mientras que el experto compartido, las claves/valores de embedding por capa y las capas densas (atencion y proyecciones Gated DeltaNet) se mantienen en INT8. El checkpoint incluye la cabeza MTP del modelo original, archivos para drafts y prompt lookup, y la torre de vision (usada solo con `--vision 1`).

La revision de 2026-12-11 introduce una correccion dirigida de pesos para reducir los bucles de razonamiento (repeticion de lineas de razonamiento y de un mismo token) observados en el modelo base en contexto largo. Segun las pruebas del autor, los bucles en prompts de agente con 111K-207K tokens bajan de 32 de 36 a 1 de 24, y las repeticiones de token unico de 18 de 100 a 4 de 100 (temperatura 0.6), con un aumento de KL frente al modelo BF16 de 0,0717 a 0,0771.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con proyecciones Gated DeltaNet y cabeza MTP), segun la model card |
| Parametros totales | 35B (segun identificador del modelo base; no verificado) |
| Parametros activos | 3B (segun identificador del modelo base; no verificado) |
| Longitud de contexto | Hasta 262K tokens en QEngine (segun la model card); 57.344 tokens en una GPU de 8 GB con QEngine 2.1.0 en Linux |
| Tipos de cuantizacion | Expertos enrutados: 4 bits (rejilla kf de 16 niveles, escala fp16 por grupo de 128, GPTQ); experto compartido, KV de embedding y capas densas: INT8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato propietario de QEngine (no compatible con llama.cpp, vLLM u otros motores) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos, segun el identificador. La model card del checkpoint menciona expertos enrutados, un experto compartido, proyecciones Gated DeltaNet en las capas densas y una cabeza MTP (multi-token prediction) que el modelo original incluye. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion es el elemento diferencial de este checkpoint: los expertos enrutados usan 4 bits con una rejilla simetrica no uniforme de 16 niveles (un bit de signo mas 8 magnitudes colocadas para pesos con distribucion normal, sin nivel cero), con escala fp16 por grupo de 128 y redondeo GPTQ. El experto compartido, las claves y valores de embedding por capa y las capas densas (atencion y proyecciones Gated DeltaNet) se mantienen en INT8. Segun el autor, ocupa los mismos bytes que el checkpoint A con expertos INT4. La revision de 2026-12-11 aplica una correccion dirigida de pesos para mitigar bucles de razonamiento, con un coste medido de 0,005 en KL frente al modelo BF16.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (la model card menciona "xhigh").
- Llamada a herramientas (tool calls), seguimiento de instrucciones y salida estructurada, segun la suite de tareas del autor.
- Tareas de agente y razonamiento multi-paso en contexto largo (hasta 262K tokens en QEngine).
- Extraccion de informacion, matematicas, deteccion de bugs y tareas de CLI, segun la suite de 150 escenarios del autor.
- Capacidades de vision a traves de la torre de vision incluida, activada con `--vision 1`.
- Decodificacion especulativa mediante cabeza MTP y un drafter opcional (DFlash2, 0,79 GB) que QEngine 2.4.0 descarga en el primer arranque.
- Multilingue: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes de codigo en contexto largo: el modelo mantiene hasta 262K tokens de contexto en QEngine y la revision actual reduce los bucles de razonamiento en prompts de agente de 111K-207K tokens, lo que lo hace adecuado para tareas de refactorizacion o analisis de repositorios completos.
- Asistente de programacion en estacion de trabajo local: con una RTX 3090 (24 GB) el autor reporta unos 450 tok/s en codigo y 290 tok/s en narrativa en un solo flujo, suficiente para autocompletado y chat interactivo sin depender de la nube.
- Servicio de chat multi-conversacion: con dos GPU el autor reporta unos 590/390 tok/s en un flujo y unos 1.660 tok/s agregados en 16 conversaciones, lo que permite servir varios usuarios concurrentes en hardware de gama alta de consumo.
- Despliegue en hardware modesto: QEngine 2.0.0 o posterior ejecuta el checkpoint en una GPU de 8, 12 o 16 GB en modo de poca VRAM (unos 80/136/240 tok/s en narrativa medidos en una RTX 3090 con memoria limitada), util para prototipos en portatiles o equipos de sobremesa.
- Procesamiento de documentos extensos con vision: la torre de vision incluida (con `--vision 1`) permite extraer informacion de imagenes y documentos junto con texto en una sola ventana de contexto larga.
- Automatizacion de tareas de CLI y extraccion estructurada: la suite del autor cubre tool calls, salida estructurada y tareas de CLI, escenarios habituales en pipelines de automatizacion interna.
- Evaluacion de cuantizaciones: al publicar metricas de KL frente a BF16 (0,0771) y comparativas con otros checkpoints (A-INT6 con KL 0,041), el checkpoint sirve como referencia para estudiar el compromiso entre tamano, velocidad y fidelidad en MoE cuantizados.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye resultados de pruebas propias del autor para la revision de 2026-12-11:

| Prueba (este checkpoint) | Revision anterior | Revision actual |
|---|---:|---:|
| Bucles de razonamiento: 6 prompts de agente propensos a bucles, 111K-207K tokens, esfuerzo xhigh, respuestas con bucle | 32 de 36 | 1 de 24 |
| Mismos prompts: respuestas que agotan el limite de razonamiento (22K tokens) | 25 de 36 | 1 de 24 |
| Bucles de razonamiento: 21 prompts de agente en contexto largo x 4 muestras, xhigh | 24 de 84 | 1 de 84 |
| Bucles de razonamiento: 32 prompts cotidianos x 2 muestras x 2 niveles de esfuerzo | 0 de 128 | 0 de 128 |
| Repeticion de token unico (un token 4+ veces seguidas en 64 tokens muestreados), temperatura 0,6 | 18 de 100 | 4 de 100 |
| Igual, temperatura 1,0 | 5 de 100 | 1 de 100 |
| KL del siguiente token frente al modelo BF16, 10 casos de prueba (menor es mejor) | 0,0717 | 0,0771 |
| Suite de tareas (150 escenarios: tool calls, seguimiento de instrucciones, salida estructurada, extraccion, matematicas, deteccion de bugs, tareas de agente y CLI; una ejecucion), superados con thinking off / on | 112 / 120 de 150 | 117 / 123 de 150 |

Comparativa de checkpoints del mismo autor:

| Checkpoint | Expertos | KL del siguiente token frente a BF16 | Velocidad frente a A | Tarjetas |
|---|---|---:|---|---|
| A-KF (este) | rejilla kf de 4 bits | 0,072 | aproximadamente igual (paso de decodificacion +1-2 %) | 1 o 2 |
| A-INT6 | 6 bits | 0,041 | 2 tarjetas: aproximadamente -8 a -10 % en una conversacion | no disponible |

## Requisitos de hardware

- VRAM: el checkpoint se ejecuta en una GPU de 24 GB o en dos GPU (no requiere P2P entre ellas). El tamano del repositorio es de 47,0 GB, por lo que no cabe en una sola GPU de 24 GB sin el modo de poca VRAM de QEngine.
- Modo de poca VRAM (QEngine 2.0.0 o posterior): funciona en una GPU de 8, 12 o 16 GB, con velocidades de unos 80/136/240 tok/s en narrativa en un solo flujo (medidos en una RTX 3090 con memoria limitada).
- GPU compatibles: GeForce RTX serie 3000, 4000 y 5000. No se mencionan GPU de datacenter (A100, H100) en la informacion disponible.
- Sistemas operativos: Linux (Docker) y Windows (instalador de un clic).
- Motor: exclusivamente QEngine 1.7.3 o posterior (las versiones anteriores rechazan el checkpoint al cargar). No carga en llama.cpp, vLLM ni otros motores.
- Rendimiento reportado por el autor (QEngine 2.1.0): una RTX 3090, unos 450 tok/s en un flujo con codigo y 290 tok/s en narrativa, con 262K de contexto; dos tarjetas, unos 590/390 tok/s; 16 conversaciones, unos 1.660 tok/s agregados.
- Contexto en GPU de 8 GB: 57.344 tokens en Linux con QEngine 2.1.0 (40.960 en la version 2.0 y en Windows), con hasta 16 conversaciones permitidas.
- Decodificacion especulativa: sin el drafter DFlash2, QEngine 2.3.0 y anteriores usan solo la cabeza MTP, con aproximadamente 0,55-0,75x de las velocidades de un flujo indicadas. QEngine 2.4.0 descarga el drafter (0,79 GB) en el primer arranque, con revision fijada y verificacion sha256 (`QE_FETCH_ASSETS=0` lo desactiva).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KF4-DenseINT8-QEngine (este) | 35B totales / 3B activos (segun identificador) | hasta 262K en QEngine | KL 0,0771 frente a BF16; suite de 150 escenarios: 117/123 superados | no disponible | Hugging Face, solo motor QEngine |
| Qwen4-35B-A3B-INT6-DenseINT8-QEngine | 35B totales / 3B activos (segun identificador) | no disponible | KL 0,041 frente a BF16; 2 tarjetas: -8 a -10 % en una conversacion | no disponible | Hugging Face, solo motor QEngine |
| Qwen/Qwen4-35B-A3B (modelo base, BF16) | 35B totales / 3B activos (segun identificador) | no disponible | referencia de KL | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo funciona en QEngine 1.7.3 o posterior; no es portable a llama.cpp, vLLM, Ollama, TGI ni otros motores.
- Los bucles de razonamiento se reducen pero no desaparecen: la model card indica que pueden seguir ocurriendo, solo con menor frecuencia. QEngine 2.2.0 anade una proteccion por defecto que corta un bloque de razonamiento atrapado en un ciclo corto de tokens.
- La correccion de pesos aumenta el KL frente al modelo BF16 en 0,005 (de 0,0717 a 0,0771), es decir, aleja ligeramente la distribucion de salida del modelo original.
- La cuantizacion de expertos a 4 bits introduce perdida de fidelidad frente a BF16 (KL 0,072-0,077) y frente al checkpoint INT6 (KL 0,041).
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir del identificador.
- No se especifican licencia ni idiomas soportados, por lo que no se puede confirmar el uso comercial ni la cobertura multilingue.
- El modo de poca VRAM (GPU de 8, 12 o 16 GB) es considerablemente mas lento (80-240 tok/s frente a 290-450 tok/s en una GPU de 24 GB) y reduce el contexto inicial en GPU de 8 GB a 57.344 tokens en Linux y 40.960 en Windows.
- La torre de vision solo se usa con `--vision 1`; no se documentan sus capacidades en detalle.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras de la suite de tareas provienen de una unica ejecucion del autor.
- Riesgo de alucinacion y sesgos: no disponible (no se documentan en la informacion proporcionada).

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint alternativo A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Incidencias de QEngine: https://github.com/bpx03/QEngine/issues
- Revision anterior del checkpoint: `hf download bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine --revision 0fbdad1552017b2173dc9294707af86ed78ee1d8`
