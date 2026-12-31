# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE es un kit de integracion cuantizado de 2,5 bits por peso (bpw) derivado de Qwen 3.8 27B, un modelo de lenguaje multimodal de Qwen con 27,36 mil millones de parametros, entrada de texto e imagen y una ventana de contexto de 262.144 tokens. Sobre el modelo base se ha aplicado la edicion de rechazo Heretic (ablacion direccional) de Umranz, y posteriormente una cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation) de Morrowmake, con el objetivo declarado de encajar el modelo en una unica GPU de 16 GB.

Este repositorio no es un nucleo `.flare` autonomo, sino el kit Hyperflare / `b12x` para arquitecturas SM120/SM121a de NVIDIA Blackwell: incluye los shards safetensors de FITQ 2.0, bibliotecas de kernels CUDA (`.so`) universales y para ARM64, y parches de cargador. Su relevancia practica radica en la compresion extrema (13,44 GB frente a los mas de 50 GB de un BF16 de 27B) con una perdida de calidad medida (PPL 5,5481 frente a 5,3747 de referencia BF16; KLD media 0,1057 en 400 matrices), asi como en el ajuste de kernels para obtener velocidad razonable en GPUs de consumo Blackwell.

El modelo mantiene las capacidades del original (conversacion, vision, contexto largo), con ediciones para reducir rechazos y una integracion especifica de alto rendimiento para GPU Blackwell. La licencia es Apache 2.0 y el repositorio tiene 213 descargas, sin likes y sin ejecuciones registradas en la registry del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion (modelo base Qwen 3.8 27B), cuantizada con FITQ 2.0 (trellis) |
| Parametros totales | 27,36 mil millones (modelo base); 5.414.553.600 en los tensores safetensors del repo |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw (400 matrices; codigos `fitq_q4k6`:173, `fitq_fq2`:146, `fitq_fq3`:82) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (formato FITQ: CC BY 4.0; cuantizador: Apache 2.0) |
| Formato de pesos | safetensors (FITQ 2.0) + binarios CUDA `.so` + parches de cargador; 7 archivos grandes, 45 archivos en total, 12,50 GiB |

## Arquitectura y entrenamiento

El modelo base de Qwen emplea una arquitectura hibrida que combina capas Gated DeltaNet (un mecanismo lineal de estado recurrente) con capas de atencion clasica, lo que permite sostener ventanas de 262.144 tokens con coste de atencion reducido. El repositorio aplica dos transformaciones sucesivas: primero la edicion Heretic de Umranz, una ablacion direccional que modifica componentes del modelo para reducir el comportamiento de rechazo; despues la cuantizacion FITQ 2.0 de Morrowmake, un esquema de codificacion trellis con reparto de tasas de bits no uniforme (2,5 bpw medios, con asignacion medida en 400 matrices).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset del modelo base, ni si hubo etapas de RLHF o DPO; esos datos pertenecen al modelo original de Qwen y no aparecen en la model card. Como innovacion tecnica destacada, el kit incluye el motor Hyperflare / `b12x` y el decodificador especulativo DFlash2, con kernels CUDA afinados para SM120/SM121a, verificados en paridad de proyecciones (3 comprobaciones SM120) y con 0 spills en los kernels optimizados.

## Capacidades

- Generacion de texto y conversacion multiturno con contexto de hasta 262.144 tokens.
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento y resolucion de problemas: la model card reporta 10/10 en MATH y 10/10 en MMLU en el conjunto de pruebas de la evaluacion uniforme 4K.
- Generacion de codigo: 9/10 en LCB (LiveCodeBench) en la misma evaluacion.
- Seguimiento de instrucciones: 9/10 en IFEval, con 0 bloqueos o estancamientos.
- Reduccion de rechazos mediante la edicion Heretic: 0,0% de respuestas daninas y 0,0% de sobre-rechazo en la evaluacion con juez LLM (n=40+40).
- Recuperacion en contexto largo: PASS en NIAH de 16K con 1.018 pp/s.
- No se especifican en la informacion disponible capacidades de tool calling, function calling, uso de agentes o modo de razonamiento de tipo think; el repositorio incluye un documento AGENTS.md para la puesta en marcha.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos extensos de soporte gracias a sus 262.144 tokens de ventana, y la edicion Heretic reduce los rechazos innecesarios en consultas legitimas.
- Analisis de documentos con imagenes: al aceptar texto e imagen, es adecuado para procesar capturas, formularios escaneados o graficos junto con texto, resumiendo y extrayendo datos en una sola pasada de inferencia.
- Generacion de codigo en produccion: con 9/10 en LCB, puede integrarse en asistentes de programacion o revisiones automatizadas; para tool calling habria que consultar la ficha del modelo base Qwen 3.8 27B, ya que este kit no lo documenta.
- Asistencia matematica y STEM: los 10/10 en MATH lo hacen util para tutoria, resolucion de ejercicios paso a paso y verificacion de calculos en entornos educativos.
- Recuperacion sobre corpus largos (RAG a gran escala): la ventana de 262.144 tokens y el PASS en NIAH de 16K permiten insertar manuales completos o multiples documentos como contexto sin chunking agresivo.
- Despliegue en estaciones de trabajo con GPU Blackwell consumer (RTX 5070 Ti / 5060 Ti): el kit esta pensado para servir el modelo completo en una unica GPU de 16 GB con decodificacion especulativa, lo que sirve para prototipos y demos privadas de modelos de 27B.
- Investigacion sobre cuantizacion trellis: las metricas detalladas (PPL, KLD media, mediana y p90 por matriz) lo convierten en un objeto de estudio para evaluar la perdida de calidad a 2,5 bpw.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Evaluacion uniforme 4K (agregada) | 95,0% (38/40) |
| LCB (codigo) | 9/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 9/10 |
| Rechazo hogareno / sobre-rechazo (juez LLM, n=40+40) | 0,0% / 0,0% |
| Perplejidad FITQ 2.0 2,5 bpw | 5,5481 (referencia BF16: 5,3747) |
| KLD media / mediana / p90 | 0,1057 / 0,0538 / 0,2564 (400 matrices) |
| NIAH 16K | PASS, 1.018 pp/s |

## Requisitos de hardware

- VRAM estimada: los archivos de pesos suman 12,50 GiB; la cache de contexto y los buffers del motor se anaden por encima, por lo que el objetivo declarado es encajar en una GPU de 16 GB.
- GPU de destino: NVIDIA Blackwell SM120 (RTX 5070 Ti, RTX 5060 Ti) con los `.so` opt2 de Hyperflare; DGX Spark GB10 (SM121a) con `aarch64_sm121a_opt.so`; RTX 3090 (SM86) con `universal_opt2.so` (verificado a nivel de kernel, 678,1 GB/s, 0 spills).
- AMD Strix Halo: no soportado por este repositorio; el autor recomienda usar el hermano `.faf` / `-STRATA`, ya que FLARE solo incluye kernels CUDA.
- Rendimiento reportado (RTX 5070 Ti, configuracion `s8`): 119,8 / 161,9 tok/s, frecuencias de agregacion B=4 de 173,8; ancho de banda optimizado de 1.283,0 GB/s (5070 Ti) y 696,9 GB/s (5060 Ti).
- Opciones de despliegue: el kit Hyperflare / `b12x` con los parches de cargador incluidos; para servir en un solo comando, el autor remite al paquete `-BASALT` correspondiente. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE (este) | 27,36B (base) | 262.144 | FITQ 2.0, 2,5 bpw, kit CUDA SM120/SM121a | Apache 2.0 | 12,50 GiB de pesos; orientado a GPU Blackwell |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw (modelo base) | 27,36B | 262.144 | FITQ 2.0, 2,5 bpw | Apache 2.0 | Pesos sin el kit de kernels de este repositorio |
| Umranz/Qwen3.8-27B-heretic | 27,36B | 262.144 | BF16 (presumible, no detallado) | no disponible | Modelo de partida con la edicion Heretic |
| Paquete `-BASALT` de la misma familia | 27,36B | 262.144 | FITQ 2.0, 2,5 bpw | Apache 2.0 | Mencionado por el autor para servicio en un solo comando; datos no disponibles |

No hay datos de otros modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- No hay ejecuciones registradas en la registry del autor para este repositorio; todas las cifras de capacidades proceden de la revision anterior de la model card y deben tratarse como no re-medidas.
- La cuantizacion a 2,5 bpw introduce degradacion medible: la perplejidad sube de 5,3747 a 5,5481 y la KLD media es 0,1057, con cola p90 de 0,2564.
- La edicion Heretic (ablacion direccional) reduce los rechazos; aunque la evaluacion reporta 0,0% de respuestas daninas, los sesgos del modelo base pueden quedar menos mitigados y el uso comercial exige auditoria propia.
- El kit esta vinculado a NVIDIA Blackwell: en otra GPU puede requerir los `.so` universales o no funcionar; Strix Halo no esta soportado en este repositorio.
- Los tamanos de archivo se refieren solo a la descarga, no a la memoria total necesaria: la cache de contexto y los buffers del motor se suman.
- No se especifican idiomas soportados ni capacidades de tool calling o agentes en esta ficha; verificarlos en el modelo base.
- No hay datos sobre datos de entrenamiento, alineamiento (RLHF/DPO) ni composicion del dataset del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE
- Modelo base: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Modelo de partida (Heretic): https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3
- Coleccion FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Repositorio del cuantizador FITQ: https://github.com/Morrowmake/fitq
- Documento AGENTS.md: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE/blob/main/AGENTS.md
