# 56guaiguai/Qwen4-35B-A3B-Tarkh-Mobile-GGUF

## Resumen

Qwen4-35B-A3B-Tarkh-Mobile-GGUF es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario 56guaiguai bajo el paraguas del proyecto Tarkh (repositorio de RubenTorney). El objetivo declarado es ejecutar un modelo híbrido MoE de aproximadamente 35.000 millones de parámetros totales en dispositivos con recursos limitados: smartphones Android de 12-16 GB de RAM y Raspberry Pi 5 de 16 GB, sin necesidad de GPU dedicada.

El modelo base es un transformer híbrido MoE con atención Gated DeltaNet, predicción multi-token (MTP) nativa con variante DFlash2 y capacidad de visión nativa (ViT). La model card reporta cifras de rendimiento medidas en un Galaxy S24 Ultra de 12 GB (sin root) y en una Raspberry Pi 5, con tasas de entre 13 y 32 tok/s según la variante de cuantización y el modo de decodificación (CLI, servidor HTTP SSE, MTP).

La relevancia de esta ficha reside en que documenta una familia de cuantizaciones agresivas (podado de expertos entre el 0 % y el 62,5 %, cuantización IQ4XS/Q4Core/SymQ2) orientadas a inferencia en ARM64 con kernels i8mm y Vulkan. El repositorio ocupa 92,4 GB e incluye pesos principales, drafters MTP y proyectores de visión. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet, MTP nativo (Dec-7 / DFlash2) y visión ViT nativa |
| Parametros totales | 39.401.452.672 (dato de safetensors del modelo base); la nomenclatura comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B; no verificado de forma independiente) |
| Longitud de contexto | Hasta 64K en la variante 96E-BF16-BalREAP según la model card; no se especifica para el resto |
| Tipos de cuantizacion | IQ4XS, Q4Core, SymQ2, Q2, PerBlockPV, BF16-BalREAP; variantes con y sin poda de expertos (96E, 128E, 256E) |
| Idiomas soportados | No disponible (la app Tarkh soporta 16 idiomas de interfaz, no necesariamente el modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con drafters MTP y proyectores de visión separados en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de mezcla de expertos (MoE) con atención Gated DeltaNet, una variante de atención lineal recurrente que reduce el coste computacional en contextos largos. Incluye predicción multi-token (MTP) nativa en la variante Dec-7, con un módulo DFlash2 para decodificación especulativa, y un codificador de visión ViT nativo que permite entrada de imágenes. La nomenclatura "A3B" indica aproximadamente 3.000 millones de parámetros activos por token, aunque este dato no se ha podido verificar de forma independiente a partir de los metadatos disponibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. La model card de esta cuantización no documenta el proceso de entrenamiento original; se limita a describir el pipeline de cuantización y poda de expertos (REAP, BalREAP) y los kernels de inferencia (quanta_core v6.3, kernels i8mm densos y MoE, caché LRU de expertos en RAM, Vulkan KGSL con `--vk-lock`, `--moe-hot-bias`).

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo CLI y servidor HTTP SSE.
- Razonamiento y matemáticas: la model card reporta mejoras de hasta +59,7 % en tareas de matemáticas con `--moe-hot-bias 0.50` en la variante 256E.
- Generación de código: reporta +38,2 % en Python en la misma configuración.
- Salida estructurada JSON: se documenta decodificación exacta K=8 con 100 % de coincidencia en formato JSON.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el ecosistema Tarkh incluye un modelo aparte llamado Tarkh-Agent-Mobile.
- Visión: codificador ViT nativo; se reporta una codificación de imagen 256×256 en 2,93 s en Raspberry Pi 5.
- Decodificación especulativa MTP con drafters dedicados (Dec-7 Q40Core, Q40All) y aceptación reportada de hasta el 87,5 %.
- Multilingüismo: no disponible para el modelo; la app Tarkh ofrece interfaz en 16 idiomas.

## Casos de uso

- Inferencia local en smartphone Android de gama alta: la variante 96E-Turbo (10,10 GiB) cabe en 12 GB de RAM y ofrece hasta 32,34 tok/s en CLI en un Galaxy S24 Ultra, lo que permite asistentes conversacionales offline sin conexión.
- Asistente de código en movilidad: con la variante 256E y `--moe-hot-bias`, el modelo mantiene tasas de 16-17 tok/s en SSE con mejoras reportadas en Python, adecuado para autocompletado y revisión de código en el dispositivo.
- Servidor HTTP local en Raspberry Pi 5: la variante 256E-Unpruned sirve SSE a 14,41 tok/s con 0,32 s de TTFT, útil para prototipos de IoT o domótica con LLM embebido.
- Procesamiento de documentos con imágenes: el ViT nativo permite describir o extraer información de capturas y fotos en 2,93 s por imagen 256×256 en Pi 5, aplicable a digitalización de tickets o notas manuscritas.
- Generación de JSON estructurado para integraciones: la decodificación exacta K=8 con 100 % de coincidencia en formato JSON facilita pipelines que necesitan salida parseable sin post-procesado.
- Despliegue en GPUs de 8 GB: la variante 128E-Q2-PV (11,92 GiB en disco, 6,54 GiB de RAM activa) reporta 132,6 tok/s (168,0 con MTP) y 4.546 tok/s en pp2048 sobre una RTX 3090, adecuada para prototipado en estaciones de trabajo modestas.
- Evaluación de cuantizaciones agresivas: la familia de variantes con poda del 0 %, 50 % y 62,5 % de expertos permite comparar el compromiso calidad/velocidad (PPL de 9,71 a 12,78; KLD de 0,472 a 0,850) en un mismo hardware.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la model card en hardware concreto (Galaxy S24 Ultra 12 GB y Raspberry Pi 5 16 GB), no benchmarks académicos estándar.

| Metrica | 256E-Unpruned-v2 | 96E-Turbo | 128E-Q2-PV |
|---|---|---|---|
| Tamano en disco | 15,42 GiB | 10,10 GiB | 11,92 GiB |
| RAM activa | 5,90 GiB | 4,74 GiB | 6,54 GiB |
| Poda de expertos | 0 % (256E) | 62,5 % (96E) | 50 % (128E) |
| Calidad (live / PPL) | 8,9 / 10 | PPL 12,78 / KLD 0,850 | PPL 10,91 / KLD 0,651 |
| tok/s CLI S24 Ultra | 17,83 (B=1) | 32,34 (MTP, 85,7 % acc) | no disponible |
| tok/s SSE S24 Ultra | 16,30 (JSON exacto K=8) | 25,73 (DFlash2) / 22,32 (MTP) | no disponible |
| tok/s Pi 5 | 15,20 CLI / 14,41 SSE | 13,10 | no disponible |
| pp (prefill) | 31,3 tok/s (pp256) | 67,0 tok/s (pp128) | 4.546 tok/s (pp2048, RTX 3090) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 4,54 GiB (96E-BF16-BalREAP) y 10,90 GiB (256E-Q2-PV) de memoria activa según variante; el archivo en disco va de 10,10 a 21,63 GiB.
- Smartphones: Galaxy S24 Ultra de 12 GB funciona con las variantes 96E y 256E; se recomienda 12-16 GB de RAM para las variantes mayores.
- Raspberry Pi 5 de 16 GB: soporta las variantes 96E-Turbo (3,53 GiB de RAM) y 256E-Unpruned con tasas de 13-15 tok/s.
- GPUs consumer: la variante 128E-Q2-PV cabe en GPUs de 8 GB (RTX 3070/4060) y reporta 132,6 tok/s en RTX 3090; las variantes 256E requieren 12-16 GB de VRAM.
- Apple Silicon: las variantes de 10,90 GiB de RAM activa caben en Macs de 16 GB unificados.
- Opciones de despliegue: llama.cpp con kernels quanta_core v6.3, servidor HTTP SSE integrado, app Tarkh v1.3.1 (APK ARM64 de 19,68 MB), Vulkan KGSL en Android, cliente de escritorio en Rust de 700 KB.
- Latencia: TTFT de 0,14-0,32 s en SSE según dispositivo; draft MTP de 23,6 ms en Pi 5.
- Throughput: 13-32 tok/s en móvil y Pi 5; 132,6-168,0 tok/s en RTX 3090 para la variante 128E-Q2-PV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-Mobile (esta ficha) | 39,4B totales / ~3B activos | hasta 64K (96E) | Apache 2.0 | Hugging Face (GGUF) | Cuantizaciones para ARM64, móvil y Pi 5 |
| Qwen/Qwen4-35B-A3B (base) | 39,4B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Pesos originales en safetensors; requiere hardware de servidor |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile | 15B totales / 2,5B activos | no disponible | no disponible | Hugging Face (RTorney) | Alternativa más pequeña del mismo ecosistema Tarkh, 0 % podada |
| Nanbeige4.3-3B-Tarkh-Boost | 3B | no disponible | no disponible | Hugging Face (RTorney) | Modelo denso pequeño del mismo ecosistema, orientado a móvil |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento y calidad proceden exclusivamente de la model card del autor; no hay verificación independiente ni benchmarks académicos publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que impide validar la reproducibilidad por terceros.
- Las variantes con poda de expertos (96E, 128E) degradan la perplejidad de forma medible: PPL de 12,78 y KLD de 0,850 en 96E-Turbo frente a PPL 9,71 y KLD 0,472 en 256E-Q2-PV.
- Riesgo de alucinación no cuantificado para el modelo base ni para las cuantizaciones; la poda agresiva puede incrementarlo.
- Idiomas soportados no documentados; el rendimiento multilingüe real es desconocido.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones de los pesos originales de Qwen y de los componentes auxiliares (drafters MTP, proyectores ViT).
- El despliegue depende de un stack propietario (quanta_core v6.3, app Tarkh) con kernels específicos para ARM64 i8mm y Vulkan KGSL; no es portable directamente a otros runtimes sin adaptación.
- El contexto máximo solo se documenta para la variante 96E-BF16-BalREAP (64K); para el resto no está especificado.
- La fecha de creación del repositorio (2026-12-12) y la nomenclatura "Qwen4" no se corresponden con versiones públicas conocidas de Qwen en el momento de redactar esta ficha; conviene tratar la información con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/56guaiguai/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub de Tarkh: https://github.com/RubenTorney/tarkh
- Releases de la app Tarkh: https://github.com/RubenTorney/tarkh/releases/latest
- Guía de la app: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor de cómputo USB: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Nanbeige4.3-3B Tarkh Boost: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF
- Tarkh-Agent-Mobile: https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- MiniCPM5-15B-A2.5B Tarkh Mobile: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Inkling-2-Mini Tarkh Mobile: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
