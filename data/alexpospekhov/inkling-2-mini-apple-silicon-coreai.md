# alexpospekhov/Inkling-2-Mini-Apple-Silicon-CoreAI

## Resumen

Inkling-2-Mini-Apple-Silicon-CoreAI es una compilación pre-empaquetada para Apple Core AI del modelo multimodal thinkingmachines/Inkling-2-Mini, un VLM con arquitectura Mixture-of-Experts de 26.4B parámetros. La publica el desarrollador independiente alexpospekhov dentro de su colección de ports para Apple Silicon, con el objetivo de ejecutar el modelo íntegramente en hardware de Apple sin Python ni MLX, usando Swift, Metal y el Apple Neural Engine. El paquete está pensado para inferencia on-device en un MacBook Pro con M3 Max de 48 GB.

El interés técnico del artefacto reside en el pipeline de despliegue: los 128 expertos del MoE se conservan en sus pesos originales NVFP4 (capas 0 a 19) y MXFP8 (capas 20 a 23) dentro de 13 kernels Metal fusionados distribuidos en 4 etapas AOT de Core AI, con un drafter especulativo DFlash 2 Tree-W6 en GPU y una torre de visión LUT8 de 318M parámetros en la ANE. El resultado medido es de 68.8 tok/s de media en decodificación SSE con solo 2.43 GB de RAM sucia, frente a 21.8 tok/s del runtime mlx-vlm de referencia.

Es relevante ahora porque demuestra que un VLM MoE de 26.4B puede servirse en un portátil con memoria residente muy baja, apoyándose en mmap de pesos de solo lectura en SSD y en una gestión de KV cache fuera de la GPU para contextos largos. La licencia Apache-2.0 del modelo base facilita su reutilización, aunque el binario precompilado está fuertemente acoplado a una combinación concreta de chip y versión de macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, 128 expertos, con torre de visión |
| Parametros totales | 26.4B |
| Parametros activos | no disponible |
| Longitud de contexto | 16K nativo en el buffer Core AI; hasta 256K mediante Virtual-Quest (KV en CPU) |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), LUT8 en la torre de visión; build de 8 bits |
| Idiomas soportados | multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | .h15c.aimodelc (Apple Core AI), safetensors auxiliares, GGUF no disponible |

## Arquitectura y entrenamiento

El modelo base es un VLM con backbone transformer MoE de 128 expertos y 26.4B parámetros totales; la model card de este port no detalla el número de parámetros activos por token ni la composición exacta del dataset de entrenamiento original. La innovación de este artefacto no está en el entrenamiento sino en el despliegue: los pesos de los expertos se mantienen en sus cuantizaciones originales NVFP4 y MXFP8 y se ejecutan mediante 13 kernels Metal fusionados organizados en 4 etapas AOT de Core AI, lo que evita conversiones en tiempo de ejecución.

El sistema incorpora decodificación especulativa con un drafter DFlash 2 Tree de anchura 6 en GPU, y una torre de visión cuantizada a LUT8 (318M parámetros) que se ejecuta en el Apple Neural Engine. Para contextos largos, el mecanismo Virtual-Quest almacena el KV global en memoria CPU INT8 paginada bajo demanda y empaqueta las páginas de 64 tokens más relevantes en el buffer Core AI de 16K, de modo que el KV en GPU no crece. Los pesos AOT de solo lectura (18.6 GB) residen en páginas mmap respaldadas por SSD que macOS puede descartar y releer sin escribir en swap, lo que mantiene la RAM sucia del proceso entre 2.4 y 2.9 GB en contexto corto.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento configurable mediante reasoning_effort (por defecto 0.9).
- Razonamiento matemático y de múltiples pasos: en el split completo de MathArena/aime_2026 alcanza un 83.3% de coincidencia exacta.
- Comprensión de imagen y texto (pipeline image-text-to-text) con torre de visión ejecutada en la Neural Engine.
- Soporte multilingüe según la model card del modelo base.
- Uso como agente local de programación: la grabación de demostración muestra un agente de codificación con 7 herramientas en sesiones en vivo.
- Decodificación especulativa integrada (DFlash 2 Tree-W6) para acelerar la generación.
- Contexto largo efectivo hasta 256K tokens mediante Virtual-Quest, con prueba de passkey superada al 50% de la ventana.
- Caché de prefijo multimodal con coste de visión cacheada de 0.0 ms en sesiones de seguimiento.
- Servidor compatible con SSE de OpenAI para integración directa.

## Casos de uso

- Agente de codificación local en el portátil: el modelo puede ejecutar sesiones de agente con 7 herramientas y entrada de imágenes, con decodificación de seguimiento de 60.7 a 86.1 tok/s y 3.4 GB de RAM sucia, adecuado para asistentes de desarrollo sin conexión a la nube.
- Asistencia conversacional on-device: gracias al modo conversacional y al contexto de 16K nativo (ampliable a 256K), puede gestionar diálogos multi-turno con historial largo sin salir del equipo.
- Análisis de documentos e imágenes en local: la torre de visión en la ANE permite procesar capturas, fotos o diagramas junto a texto, útil en flujos de extracción de información sensible que no deben salir del dispositivo.
- Razonamiento matemático y resolución de problemas: con un 83.3% en AIME 2026 en el split completo, es viable para tutoría o verificación de cálculos en aplicaciones educativas.
- Procesamiento de contextos extensos: con Virtual-Quest hasta 256K tokens, sirve para resumir o consultar bases de código, expedientes o transcripciones largas manteniendo el KV fuera de la GPU.
- Servicio local compatible con la API de OpenAI: el binario expone un endpoint SSE en el puerto 8070, lo que permite sustituir llamadas a la nube por inferencia local en herramientas que ya hablan el protocolo de OpenAI.
- Prototipado de aplicaciones Swift nativas: al integrarse como librería coreai con Swift 6.4 y Xcode 27.3, encaja en apps macOS que necesiten inferencia embebida sin dependencias de Python.

## Benchmarks y rendimiento

Decodificación SSE sin pérdida en un MacBook Pro M3 Max de 48 GB:

| Runtime | Media 4 dominios (tok/s) | JSON (tok/s) | RAM sucia (GB) |
|---|---:|---:|---:|
| Pure Apple Core AI (macOS 27.3b2) | 68.8 | 82.5 | 2.43 |
| Pure Apple Core AI (macOS 27.3b3) | 66.4 | 80.7 | 2.42 |
| Lossless SwiftRuntime W=6 | 65.7 | 85.7 | 20.8 |
| Upstream mlx-vlm 0.8.2 + DSpark | 31.5 | 31.2 | 21.0 |
| Upstream mlx-vlm 0.8.2 plain | 21.8 | 22.1 | 21.0 |

Escalado de contexto largo (Virtual-Quest, crecimiento de KV en GPU de 0 MB):

| Contexto | Prefill (tok/s) | Decode (tok/s) | RAM sucia (GB) | Passkey @ 50% |
|---:|---:|---:|---:|:---:|
| 44K (linear b=3) | 393.9 | 55.3 | 3.53 | PASS |
| 128K (linear b=3) | 315.5 | 44.3 | 5.35 | PASS |
| 205K (Tree-W6) | 383.5 | 45.4 | 6.84 | PASS |
| 256K (linear b=3) | 349.5 | 22.2 | 8.12 | PASS |

Benchmark oficial de split completo:

| Benchmark | Split | Coincidencia exacta | Decode mediana (tok/s) |
|---|---|---:|---:|
| MathArena/aime_2026 | Full 30/30 | 83.3% (25/30) | 63.4 |

La ejecución de AIME se realizó en una sesión continua de 66.2 minutos, generando 237,546 tokens con effort 0.85, decodificación greedy y 16K tokens máximos; la RAM sucia se mantuvo entre 2.7 y 2.9 GB sin errores de runtime ni fallos OOM de kernel, y los 5 fallos agotaron el límite de 16K tokens.

## Requisitos de hardware

- Chip y sistema operativo: exclusivamente Apple M3 Max con macOS 27.3 Beta 2 o superior, Xcode 27.3+ y Swift 6.4; el bundle .h15c.aimodelc no es universal.
- Memoria: el equipo de referencia es un MacBook Pro M3 Max de 48 GB; se recomienda elevar el límite de GPU cableada con `sudo sysctl iogpu.wired_limit_mb=40960`.
- Descarga de pesos: 19.67 GB (18.6 GB de pesos AOT de solo lectura en mmap); se requiere SSD con espacio libre suficiente.
- VRAM/RAM: la RAM sucia del proceso se mantiene entre 2.4 y 2.9 GB en contexto corto, aunque el working set gráfico ronda los 25 GB.
- Contexto largo: añade aproximadamente 4.4 GB de RAM sucia para el pool KV en CPU a 205K, con cero crecimiento de KV en GPU.
- Despliegue: binario SwiftCoreAIOnly compilado con `swift build -c release`, servidor SSE en el puerto 8070; no se soportan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Alternativas: para M2, M3 base, M3 Pro, M4, M5 o macOS 15+ existe el repo universal Inkling-2-Mini-Apple-Silicon-MLX, o bien reexportar con `exporters/25a_export_coreai_v49_tree_w6.py --arch auto`.
- Latencia y throughput medidos: 68.8 tok/s de media, 82.5 tok/s en JSON, prefill de 393.9 tok/s a 44K y 349.5 tok/s a 256K; a 256K el refresco de páginas CPU llega a 266.8 ms y baja la decodificación a 22.2 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (Core AI, este repo) | 26.4B MoE | 16K nativo / 256K Virtual-Quest | 68.8 tok/s, 2.43 GB RAM sucia (M3 Max) | Apache-2.0 | Solo M3 Max, macOS 27.3b2+ |
| Inkling-2-Mini (MLX, repo universal) | 26.4B MoE | no disponible en la información | no disponible | Apache-2.0 | Apple Silicon en general |
| Inkling-2-Mini vía mlx-vlm 0.8.2 plain | 26.4B MoE | no disponible | 21.8 tok/s, 21.0 GB RAM sucia | Apache-2.0 | Apple Silicon |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (tamaño o tarea) para ampliar la comparativa.

## Limitaciones y advertencias

- Acoplamiento estricto a hardware y sistema: el bundle precompilado solo funciona en M3 Max con macOS 27.3 Beta 2+ y Xcode 27.3+; en cualquier otra configuración hay que usar el repo MLX o reexportar.
- Estado beta del sistema operativo: las mediciones se hicieron sobre versiones Beta de macOS 27.3, con variación entre Beta 2 (68.8 tok/s) y Beta 3 (66.4 tok/s).
- Contexto nativo limitado a 16K en el buffer Core AI; los 256K dependen del mecanismo Virtual-Quest y degradan la decodificación hasta 22.2 tok/s por el refresco de páginas en CPU.
- Prefill en frío lento a contextos muy largos: 8.9 minutos para el prefill inicial a 205K tokens.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible análisis específicos de sesgos ni tasas de alucinación del modelo base.
- Límite de generación: en AIME, los 5 fallos se debieron a agotar el corte de 16K tokens, lo que sugiere que tareas de razonamiento muy largas pueden truncarse.
- Dependencia de mmap en SSD: el rendimiento y el consumo de RAM dependen de que macOS pueda descartar y releer páginas de pesos desde el disco; un SSD lento o con presión de espacio puede degradar la inferencia.
- Requiere ajuste manual del límite de GPU cableada en equipos de 48 GB para evitar fallos de asignación.
- Aunque la licencia del modelo es Apache-2.0, el binario precompilado y su toolchain (Xcode 27.3+, Swift 6.4) imponen requisitos prácticos de compilación y despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexpospekhov/Inkling-2-Mini-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SwiftCoreAIOnly: https://github.com/alexpospekhov/inkling-2-mini-apple-silicon
- Notas técnicas (ARTICLE.md): https://github.com/alexpospekhov/inkling-2-mini-apple-silicon/blob/main/ARTICLE.md
- Colección Apple Silicon: https://huggingface.co/collections/alexpospekhov/inkling-2-mini-for-apple-silicon-6b0c0d29294d30cac49efa8d
- Repo universal MLX: https://huggingface.co/alexpospekhov/Inkling-2-Mini-Apple-Silicon-MLX
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- DOI: 10.57967/hf/12189
