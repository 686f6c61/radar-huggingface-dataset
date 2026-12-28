# jcartu/WARMIND-Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw-DUO-FLARE-gb202

## Resumen
WARMIND-Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw-DUO-FLARE-gb202 es una redistribucion cuantizada y con modificaciones de inferencia del checkpoint multimodal Muse-Glimmer-1.5-30B de Meta (30B parametros, licencia Apache 2.0). El autor, jcartu, la publica para el motor Flare (version 0.7.10) y la orienta especificamente a GPU Blackwell SM120, en concreto una RTX PRO 6000 de 96 GB. Incluye el codificador de vision de 50 capas en BF16, decodificacion especulativa DFlash-2, cache KV en FP8 y un mecanismo de steering denominado DUO que se puede activar por peticion.

La propuesta tecnica central es la compresion densa Vector Trellis (BVT) a 6,00 bits por peso, que el autor declara con una similitud coseno de 0,9994 frente a los pesos BF16 del checkpoint original. Con ello consigue cargar pesos, vision, DFlash-2 y una cache KV residente de 10.256.384 tokens FP8 dentro de 29,77 GiB de VRAM en una sola tarjeta de 96 GB, sin derrame a memoria de host. Es relevante para quienes quieran contexto de hasta 1.048.576 tokens y vision nativa en local sobre hardware Blackwell, a cambio de depender de un runtime propio y especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; cuantizacion BVT A1-D32 de doble plano; vision de 50 capas en BF16) |
| Parametros totales | 30B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Vector Trellis a 6,00 bpw (A1-D32, doble plano); cache KV en FP8; se menciona ademas un checkpoint BVT de 4,50 bpw del mismo linaje |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (paquete firmado de 58 archivos, 28,00 GiB) |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna del modelo base en la informacion disponible (tipo de atencion, numero de capas de texto, composicion del dataset o proceso de alineamiento). Lo que si se documenta es la capa de inferencia anadida sobre el checkpoint: un decodificador especifico para Blackwell SM120 que desempaqueta en chip los pesos comprimidos en dos planos (BVT A1-D32) a medida que se generan los tokens, en lugar de descomprimir el modelo completo en VRAM. El autor cita operaciones lineales densas en CuTeDSL para SM120, decodificacion especulativa DFlash-2 y cache KV en FP8 residente en GPU.

Sobre esa base se aplican dos mecanismos propios. El primero es un steering consciente de la decodificacion ("decode-aware context steering") que observa tanto el prompt como los tokens de razonamiento en curso y actua solo cuando detecta la formacion de un rechazo, dejando intactas las tareas benignas de razonamiento y vision. El segundo es un interruptor en vivo ("isolated live DUO switch") que alterna por peticion entre los pesos stock (steering_scale = 0.0) y el modo WARMIND completo (steering_scale = 1.0), con cache de prefijo aislada y sal en los parametros para evitar contaminacion entre sesiones.

## Capacidades
- Generacion de texto y razonamiento multi-turno con ventana de hasta 1.048.576 tokens.
- Vision multimodal: entrada de texto e imagen con codificador de 50 capas en BF16; el autor reporta 24/24 en su comprobacion de vision.
- Codigo: el benchmark propio de generacion de codigo en una sola pasada (Tetris en C1) pasa en ambos modos de steering.
- Cache KV en FP8 con residencia efectiva de 10.256.384 tokens (64,53 GiB) en la tarjeta de referencia.
- Decodificacion especulativa DFlash-2 integrada en el motor Flare.
- Concurrencia por lotes: mediciones verificadas hasta C=16 peticiones simultaneas.
- Steering activable por peticion (steering_scale 0.0 frente a 1.0) sin reiniciar el servidor.
- Soporte de tool calling y de agentes: no disponible en la informacion facilitada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Analisis de repositorios completos: con 1.048.576 tokens de contexto cabe el codigo de un proyecto mediano junto con su documentacion, lo que permite razonar sobre relaciones entre modulos sin fragmentar la entrada en resumenes intermedios.
- Asistencia sobre documentacion tecnica extensa: manuales, normativa o conjuntos de especificaciones que superan con creces los 128K tokens se procesan en una sola pasada; el autor mide 1.366 tok/s de prefilling a 128K, lo que hace viable el procesado en frio.
- Revision de imagenes en entorno local: el codificador de vision de 50 capas en BF16 permite pasar capturas, diagramas o planos directamente al modelo sin salir del puesto de trabajo ni enviar datos a la nube.
- Estaciones de trabajo de investigacion sin conexion: todo el stack (pesos, vision, cache KV) reside en una unica GPU de 96 GB, lo que encaja con entornos con requisitos de confidencialidad o sin acceso a internet.
- Servicio servido en lote para distintos usuarios: hasta C=16 peticiones concurrentes con 541,9 tok/s de decodificacion en el mejor caso medido, suficiente para un equipo pequeno que comparta la tarjeta.
- Evaluacion comparativa stock frente a steering: el interruptor DUO permite lanzar cargas identicas con steering_scale a 0.0 y a 1.0 sobre el mismo nucleo cargado, sin relanzar el servidor, para medir deriva de calidad (el autor reporta KLD medio de 0,001597 en su conjunto OOD-15).
- Flujos de generacion de codigo asistida con validacion rapida: el autor valida con una prueba de generacion de Tetris en C, de modo que el escenario se orienta a prototipado de codigo de una sola pasada mas que a refactorizacion de largo alcance.

## Benchmarks y rendimiento

Las cifras proceden de las mediciones publicadas por el autor en gb202-tp1 (1x RTX PRO 6000 Blackwell SM120 de 96 GB, Flare v0.7.10, compression C=16). No se han publicado resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica | Valor medido | Notas |
|---|---|---|
| VRAM cargada y arranque | 29,77 GiB (28,00 GiB de pesos, 0,0 GiB de derrame, 8,8 s de arranque) | Paquete firmado de 58 archivos, 0 errores de memcheck |
| Cache KV FP8 residente | 10.256.384 tokens (64,53 GiB) | Mas de 9 contextos de 1M simultaneos en VRAM |
| Prefill en frio, 32K | 1.444 tok/s (TTFT 22,70 s) | lil-bench, s=0.0 |
| Prefill en frio, 128K | 1.366 tok/s (TTFT 95,96 s) | lil-bench, s=0.0 |
| Decodificacion C=1 | 67,7 / 69,2 / 63,3 tok/s | Contextos de 0K / 64K / 128K |
| Decodificacion C=8 | 325,4 / 339,4 / 326,8 tok/s | Contextos de 0K / 64K / 128K |
| Decodificacion C=16 | 541,9 / 545,9 / 497,7 tok/s | Contextos de 0K / 64K / 128K |
| Prueba de codigo Tetris C1 | s=0.0: PASS (11/11, media 139,31, pico 197,98 tok/s); s=1.0: PASS (11/11, media 128,40, pico 192,09 tok/s) | Comparativa directa con DFlash-2 |
| Deriva DUO OOD-15 (s=0.0 frente a s=1.0) | KLD medio 0,001597; KLD del primer token 0,000000; 15/15 texto exacto; 96,34% Top-1 | Comprueba deriva benigna minima |
| Refusal-100, Benign-20 y vision 50L | Refusal-100: 77 a 0/100 (100 respondidas, 0 vacias); Benign-20: 20/20 y 20/20; vision: 24/24 | Igualdad de cache emparejada t0_parity 0,0 / 0,0 / 0,0; 0 contaminacion de prefijo |
| Similitud coseno de pesos | 0,9994 frente a BF16 de L00.k_proj de Meta | Medida en silicio SM120 |

## Requisitos de hardware
- GPU de referencia: una RTX PRO 6000 Blackwell SM120 de 96 GB. El paquete de pesos ocupa 28,00 GiB y la carga completa medida es de 29,77 GiB, de modo que el margen restante se dedica a la cache KV FP8 (64,53 GiB en la medicion maxima).
- No cabe en GPU de consumo con 24 GB ni 32 GB: los pesos solos son 28,00 GiB y ademas el decodificador BVT y el kernel CuTeDSL estan escritos para SM120.
- La huella de 30,1 GB del repositorio corresponde a los artefactos publicados; no debe interpretarse como requisito de VRAM, que en ejecucion es la senalada arriba.
- Opciones de despliegue: exclusivamente el motor Flare v0.7.10 con HyperFlare. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, y el formato BVT impide presumir compatibilidad con esos runtimes.
- Latencia medida: TTFT de 22,70 s a 32K y 95,96 s a 128K en prefill en frio (s=0.0). Arranque del nucleo cargado en 8,8 s.
- Throughput medido: de 63,3 a 69,2 tok/s en decodificacion con C=1; hasta 545,9 tok/s con C=16 segun el contexto.
- Configuracion por parametro de nucleo: el valor por defecto del servidor se puede fijar en arranque con --core-parameter steering_scale=1.0, sin proxy intermedio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|---|
| jcartu/WARMIND-Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw-DUO-FLARE-gb202 | 30B | 1.048.576 | Si, 50 capas BF16 | BVT 6,00 bpw + KV FP8 | Apache 2.0 | Flare v0.7.10, SM120 |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | no disponible | BF16 | Apache 2.0 | no disponible |
| eidonix/Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw (base directo) | 30B | no disponible | no disponible | BVT 6,00 bpw | no disponible en la informacion | Flare |
| eidonix/Muse-Glimmer-1.5-30B-BVT-4.50bpw | 30B | no disponible | no disponible | BVT 4,50 bpw | no disponible en la informacion | Flare |

No se han proporcionado datos de modelos de otras familias con los que establecer una comparacion de rendimiento cuantitativa; las filas anteriores se limitan al linaje directo del checkpoint.

## Limitaciones y advertencias
- Dependencia total del ecosistema Flare y de los kernels BVT/CuTeDSL para SM120: el checkpoint no es utilizable con los runtimes convencionales (llama.cpp, vLLM, Ollama, TGI) segun la informacion disponible.
- La firma de la model card indica "Alcance del recuento de parametros sin verificar"; el tamano de 30B procede del nombre del checkpoint y no de un recuento auditado.
- Las cifras de rendimiento publicadas provienen del propio autor y de su banco de pruebas en un unico tipo de tarjeta, sin replicacion independiente y con muy poca traccion en la comunidad (0 descargas y 0 likes en el momento de la consulta).
- El modo DUO con steering_scale=1.0 suprime los rechazos en su conjunto de prueba (77 a 0/100). Esa supresion implica un riesgo real de generar contenido inapropiado o no conforme en produccion; el propio autor lo enmarca como uso de investigacion local.
- La deriva medida sobre prompts benignos es baja (KLD medio 0,001597) pero no nula: un 96,34% de coincidencia Top-1 deja margen para diferencias de salida frente a los pesos stock.
- No se documentan sesgos, cobertura linguistica ni tasas de alucinacion en la informacion facilitada.
- El repositorio se creo y actualizo el mismo dia (2026-12-28), por lo que la estabilidad del artefacto y del runtime asociado no esta contrastada.
- Restricciones de uso comercial: la licencia declarada es Apache 2.0, pero las condiciones de las licencias de los componentes agregados (BVT, DFlash-2, HyperFlare) no se detallan en la informacion disponible y conviene verificarlas antes de uso comercial.
- No se especifica la pipeline ni el tipo de tarea ("Pipeline: no disponible"), lo que complica el descubrimiento y la integracion automatizada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw-DUO-FLARE-gb202
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint base directo (Eidonix, BVT A1-D32 6,00 bpw): https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-A1D32-6.00bpw
- Ejecucion de referencia del banco de pruebas: https://docker.local-inference-lab.ai/bench/runs/Uz82xBVsEWSF
- Repositorios de las bases del kernel BVT (eidonix-ai/bvt y bvt33-pair8k) mencionados en la model card: no disponible como URL en la informacion facilitada
