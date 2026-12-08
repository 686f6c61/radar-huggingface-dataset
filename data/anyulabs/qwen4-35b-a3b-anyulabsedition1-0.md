# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0 es un ajuste fino (post-training) del checkpoint oficial Qwen/Qwen4-35B-A3B, desarrollado por AnyuLabs. Se trata de un modelo MoE multimodal (image-text-to-text) bilingue ingles-chino, con 35B parametros totales y 3B activos, que conserva el codificador de vision nativo y el cabezal MTP del modelo base. AnyuLabs lo presenta como una edicion orientada a codigo, razonamiento, salida estructurada y estabilidad multi-turno de largo alcance.

El modelo mantiene la licencia Apache-2.0 del checkpoint original y no elimina los circuitos de seguridad del base, sino que reduce los rechazos falsos en prompts tecnicos benignos. La innovacion principal declarada es la calibracion Kullback-Leibler (KLC), que protege las capas criticas de control, atencion, router y frontera a mayor precision mientras comprime los expertos enrutados del MoE, permitiendo cuantizaciones agresivas con perdida de calidad contenida.

La relevancia actual radica en su empaquetado para hardware de consumo: los paquetes GGUF y MLX separan la tabla PLE (Per-Layer N-gram Embeddings) a RAM del host, de modo que GPUs de 16-24 GB solo cargan el nucleo de 12,8-18,4 GB. El repositorio maestro en BF16 pesa 105,87 GiB e incluye 39,1 GiB de PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas estandar, cabezal MTP y codificador de vision nativo; incluye tabla PLE (Per-Layer N-gram Embeddings) de 20B |
| Parametros totales | 35B (backbone MoE) + 20B PLE + 2B cabezal MTP |
| Parametros activos | 3B |
| Longitud de contexto | Validado hasta 164K en evaluacion multi-turno; longitud maxima oficial no disponible |
| Tipos de cuantizacion | BF16, GGUF (IQ2_XS, IQ3_S y otros), NVFP4 (W4A16), MLX-KLC 4-bit, 3-bit y 2-bit |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, NVFP4, MLX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial Qwen4-35B-A3B, un MoE de 35B parametros totales con 3B activos por token. A esta base se anade una tabla PLE de 20B parametros (39,1 GiB en BF16) que actua como embeddings N-gram por capa, un cabezal MTP (multi-token prediction) de 2B y un codificador de vision conservado sin modificar respecto al checkpoint original. El post-entrenamiento se ejecuto en arquitectura NVIDIA Blackwell y se valido de forma cruzada en Apple GPU Family 9/10 (Metal/MLX).

Los objetivos de post-entrenamiento declarados son tres: mantener o mejorar el codigo determinista, el razonamiento matematico, el cumplimiento estricto de JSON y la recuperacion en contexto largo en ingles y chino, evitando bucles de razonamiento no terminantes en modo Thinking-ON y Thinking-OFF; eliminar frases plantilla repetitivas y deriva de repeticion entre turnos en conversaciones largas (validado hasta 164K de contexto sin presets de system prompt); y preservar los limites de seguridad reduciendo rechazos falsos. El entrenamiento uso datos de preferencia sinteticos destilados en parte de un modelo profesor interno privado de AnyuLabs (Anyu-LLM2.0-Purple). La tecnica KLC (Kullback-Leibler Calibration) protege aproximadamente el 8% de capas criticas a mayor precision al comprimir los expertos enrutados.

## Capacidades

- Generacion de texto y prosa natural bilingue (ingles y chino) con reduccion de plantillas repetitivas.
- Razonamiento matematico, incluyendo problemas de competicion y trampas, en modo Thinking-ON y Thinking-OFF.
- Generacion de codigo algoritmico determinista.
- Salida estructurada con cumplimiento estricto de esquemas JSON.
- Recuperacion en contexto largo (evaluada con needle retrieval entre 9,5K y 18,3K, y estabilidad multi-turno hasta 164K).
- Capacidades de vision (image-text-to-text) gracias al codificador de vision nativo preservado.
- Estabilidad multi-turno de estado y continuidad en conversaciones largas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Modo de razonamiento dual (Thinking-ON / Thinking-OFF) con terminacion acotada sin fugas de delimitadores.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene codigo algoritmico determinista y salida estructurada, lo que permite integrarlo en pipelines que requieren respuestas reproducibles a temperatura 0,0.
- Extraccion de datos con JSON estricto: su alineacion en cumplimiento de esquemas JSON lo hace adecuado para tareas de parseo y transformacion de documentos donde la validez del formato es critica.
- Atencion al cliente multi-turno: la validacion de estabilidad hasta 164K de contexto sin presets de sistema permite gestionar conversaciones largas sin deriva de repeticion entre turnos.
- Procesamiento de documentos con vision: al conservar el codificador de vision, puede describir o extraer informacion de imagenes combinadas con texto en un mismo flujo.
- Asistentes tecnicos y de sysadmin: la reduccion de rechazos falsos en prompts tecnicos benignos lo hace util para tareas de administracion de sistemas y soporte tecnico sin bloqueos innecesarios.
- Razonamiento matematico asistido: el modo Thinking-ON acotado a 4096 tokens permite resolver problemas de competicion sin bucles no terminantes.
- Despliegue en hardware de consumo: los paquetes GGUF y MLX con PLE en RAM permiten ejecutar el modelo en GPUs de 16-24 GB y en Apple Silicon de 24 GB o mas, habilitando prototipado local de aplicaciones bilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre sus propias suites (Hard Suite de 30 aserciones deterministicas, Eval Suite v2 de 71 prompts, continuidad multi-turno de 20 y evaluacion a 164K de contexto). No son benchmarks academicos estandar y no se han verificado de forma independiente.

| Modelo (Q8_0 Core + PLE-Q8_0 salvo indicacion) | Hard Suite (30) | Eval v2 | Continuidad (20) | Thinking-ON | 164K Avg 10g | 164K Cutoffs / fugas think |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B oficial (BF16 / Q8_0) | 25/30 (23/30 Q8) | 95,00% | baseline | 0/2 (stall de presupuesto) | 0,0710 | 0 / 0 |
| Edition1.0 Final | 27/30 (90,0%) | 97,19% | 20/20 (100%) | 3/3 (0 fugas) | 0,0303 | 0 / 0 |

Retencion KLC en cuantizacion (Hard Suite de 30):

| Formato | Huella | Hard Suite | Retrieval 18K |
|---|---|---:|---:|
| MLX-KLC 4-bit | 32,83 GiB (5,07 bpw) | 27/30 (90,0%) | 6/6 |
| MLX-KLC 3-bit | 25,85 GiB (3,99 bpw) | 22/30 (73,3%) | 6/6 |
| MLX-KLC 2-bit | 21,59 GiB (3,33 bpw) | 21/30 | 6/6 |
| GGUF IQ3_S | 18,4 GB VRAM | 27/30 | no disponible |
| GGUF IQ2_XS | 14,02 GB VRAM | 25/30 (83,3%) | 6/6 |
| Uniforme 2-bit (referencia) | 23,93 GiB pico (MLX) / GGUF | 0/30 (MLX) / 9/30 (GGUF) | no disponible |

NVFP4: ΔKL medio 0,0375 y 94,09% de top-1 frente a BF16.

## Requisitos de hardware

- VRAM para BF16 completo: 105,87 GiB (incluye 39,1 GiB de PLE); requiere multiples GPUs de datacenter.
- NVFP4 (W4A16): 64,90 GiB totales, con nucleo de aproximadamente 25,8 GiB; pensado para NVIDIA Blackwell con vLLM.
- GGUF: nucleo de 12,84-38,23 GB en VRAM, con PLE en RAM del host (0 MB de VRAM); el nucleo IQ2_XS ocupa 14,02 GB y el IQ3_S 18,4 GB.
- MLX-KLC en Apple Silicon: 4-bit 32,83 GiB (48 GB+), 3-bit 25,85 GiB (36 GB+), 2-bit 21,59 GiB (24 GB).
- Cabe en GPUs de consumo de 16-24 GB solo con las cuantizaciones GGUF mas agresivas y PLE en RAM; en Apple Silicon desde 24 GB con MLX 2-bit.
- Opciones de despliegue: transformers (BF16), llama.cpp (GGUF, CUDA/CPU), vLLM (NVFP4 en Blackwell), MLX (Apple GPU Family 9/10).
- Throughput declarado en MLX: 58,3 tok/s (4-bit), 59,0 tok/s (3-bit), 59,1 tok/s (2-bit). Latencia y throughput en otras plataformas: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0 | 35B (3B activos) + 20B PLE | validado 164K | Apache-2.0 | BF16, GGUF, NVFP4, MLX |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B (3B activos) + 20B PLE | no disponible | Apache-2.0 | BF16, Q8_0 |
| Alternativas de mismo tamano o categoria | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base muestra mejoras declaradas en Hard Suite (27/30 frente a 25/30), Eval v2 (97,19% frente a 95,00%), continuidad multi-turno (20/20 frente a baseline) y estabilidad Thinking-ON (3/3 frente a 0/2). No se dispone de datos de terceros para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks son internos del autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- Riesgo de alucinacion inherente a los modelos de lenguaje, aunque el autor declara tolerancia cero en sus pruebas de grounding tecnico.
- Las cuantizaciones agresivas degradan el rendimiento: el 2-bit uniforme colapsa (0/30 en MLX), y solo la calibracion KLC mantiene resultados aceptables.
- El despliegue en GPUs de consumo exige separar la PLE a RAM del host, lo que anade latencia y requisitos de memoria del sistema.
- La reduccion de rechazos falsos podria, en teoria, ampliar la superficie de respuestas ante prompts ambiguos; el autor afirma que los circuitos de seguridad del base permanecen intactos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece SLA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- MLX 4-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- MLX 3-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- MLX 2-bit 24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
