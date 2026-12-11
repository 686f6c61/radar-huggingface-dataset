# EverPaper/everparakeet-tdt-0.6b-v3-mini

## Resumen

EverParakeet Mini es la variante más pequeña de la familia EverParakeet, un port del modelo de reconocimiento automático del habla (ASR) NVIDIA parakeet-tdt-0.6b-v3 al Apple Neural Engine. Lo desarrolla Everpaper y se distribuye como activo Core AI (macOS 27) y paquete Core ML (macOS 15 y posteriores). El modelo está marcado explícitamente como experimental por su autor y no sustituye a las variantes Standard o Compact de la misma familia.

El modelo resuelve el problema de ejecutar ASR multilingüe de 25 idiomas europeos íntegramente en el Neural Engine de Apple Silicon, sin GPU dedicada ni servicios en la nube. Para ello comprime el encoder original de NVIDIA mediante paletas mixtas de 2 y 4 bits aprendidas durante el fine-tuning: 141 de las 240 capas paletizadas quedan a 2 bits y 99 a 4 bits. El resultado es el menor footprint de la familia, a cambio de un coste de precisión visible.

Es relevante ahora porque permite transcripción multilingüe local en Mac con un repositorio de solo 0,6 GB, aunque su WER medio en FLEURS-25 (14,10 %) es peor que el de Standard (13,39 %) y Compact (12,85 %). El autor lo publica para quienes necesitan el mínimo espacio y para investigación sobre encoders de baja precisión, no como opción de uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) de NVIDIA, encoder parakeet-tdt-0.6b-v3 con paletas mixtas de 2/4 bits; empaquetado Core AI y Core ML |
| Parámetros totales | 0,6 mil millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Encoder con paletas mixtas de 2 bits (141 de 240 capas) y 4 bits (99 de 240 capas) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core AI asset (macOS 27) y paquete Core ML (macOS 15+) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA parakeet-tdt-0.6b-v3, un transducer TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros entrenado por NVIDIA para ASR multilingüe. Everpaper no reentrena el modelo desde cero: aplica un fine-tuning sobre el encoder para aprender paletas de cuantización mixtas de 2 y 4 bits, de modo que la representación comprimida se adapta a los pesos en lugar de cuantizar a ciegas. El decoder y el tokenizer proceden del modelo original de NVIDIA.

El fine-tuning incluyó el split de entrenamiento de FLEURS, por lo que parte de la mejora en ese benchmark es in-domain y no se traslada por completo a audio de otros dominios, tal como advierte el autor. El modelo se distribuye como activo Core AI para macOS 27 y como paquete Core ML para macOS 15 y posteriores, ejecutándose en el Neural Engine de Apple Silicon.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos, con salida de transcripción.
- Ejecución local en el Neural Engine de Apple Silicon mediante Core ML y Core AI.
- Empaquetado ligero (repositorio de 0,6 GB) orientado a dispositivos con poco espacio.
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face.
- No se documentan capacidades de traducción, diarización, marcas de tiempo, tool calling ni agentes.

## Casos de uso

- Transcripción local en Mac: el modelo puede transcribir audio sin enviar datos a la nube, ejecutándose en el Neural Engine con el paquete Core ML, lo que resulta adecuado para entornos con requisitos de privacidad.
- Investigación sobre encoders de baja precisión: sirve como banco de pruebas para estudiar el impacto de paletas mixtas de 2/4 bits en la precisión de ASR, dado que el autor lo publica con ese propósito explícito.
- Aplicaciones con restricción severa de espacio: su repositorio de 0,6 GB lo hace viable en apps donde Standard o Compact no caben, siempre asumiendo mayor WER.
- Dictado multilingüe en herramientas de escritorio para macOS: cubre 25 idiomas con un único modelo, útil en flujos de trabajo que alternan entre lenguas europeas.
- Prototipado rápido de funciones de voz en apps de Apple Silicon: la integración vía Core ML permite añadir transcripción a un proyecto macOS sin infraestructura de servidor.
- Subtitulado de material en inglés y lenguas europeas en pipelines locales: con WER de 5,94 % en inglés FLEURS y 3,77 % en español, es aceptable para contenido no crítico, aunque el autor recomienda Standard o Compact para uso general.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en un único Mac con el mismo harness y normalizador de texto. La columna de NVIDIA usa su propia normalización y no es comparable uno a uno.

| FLEURS test, media de 25 idiomas (WER %) | Valor |
|---|---|
| EverParakeet Mini (experimental) | 14,10 |
| EverParakeet Compact | 12,85 |
| EverParakeet Standard v1.1 | 13,39 |
| EverParakeet v1.0 | 13,75 |
| FluidAudio Parakeet v3 Core ML | 13,59 |
| EverParakeet v1.1 MLX (bf16) | 12,78 |
| NVIDIA publicado (no comparable) | 11,97 |

| English Open ASR Leaderboard, media de 9 sets (WER %) | Valor |
|---|---|
| EverParakeet Mini (experimental) | 6,23 |
| EverParakeet Compact | 5,85 |
| EverParakeet Standard v1.1 | 5,72 |
| EverParakeet v1.0 | 5,80 |
| FluidAudio Parakeet v3 Core ML | 5,83 |
| EverParakeet v1.1 MLX (bf16) | 5,56 |
| NVIDIA original (publicado) | 5,58 |

WER por idioma en FLEURS de Mini (selección): inglés 5,94; español 3,77; italiano 3,24; francés 6,10; alemán 6,09; portugués 5,12; ruso 6,52; griego 36,87; letón 26,50; esloveno 26,90; danés 20,91.

WER de Mini en sets del English Open ASR Leaderboard: AMI-Cleaned 9,38; Earnings22-Cleaned-AA-chunked 8,02; Gigaspeech-Cleaned 8,06; LS Clean 1,75; LS Other 3,89.

## Requisitos de hardware

- Ejecución en el Neural Engine de Apple Silicon; no requiere GPU dedicada.
- Core ML: macOS 15 o posterior. Core AI: macOS 27.
- Repositorio de 0,6 GB, el menor de la familia EverParakeet.
- No se documentan requisitos de VRAM ni modelos de GPU concretos (A100, H100, RTX 4090), al estar orientado a Apple Silicon.
- Opciones de despliegue: paquete Core ML y activo Core AI; la familia incluye además una variante MLX (bf16) para GPU mediante MLX y una variante completa en .nemo y transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS-25 | WER English OASL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EverParakeet Mini | 0,6 B | no disponible | 14,10 | 6,23 | CC-BY-4.0 | Core ML / Core AI |
| EverParakeet Compact | 0,6 B | no disponible | 12,85 | 5,85 | CC-BY-4.0 | Core ML / Core AI |
| EverParakeet Standard v1.1 | 0,6 B | no disponible | 13,39 | 5,72 | CC-BY-4.0 | Core ML / Core AI |
| FluidAudio Parakeet v3 Core ML | 0,6 B | no disponible | 13,59 | 5,83 | no disponible | Core ML |
| NVIDIA parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | 11,97 (normalización propia) | 5,58 | no disponible | .nemo / transformers |

## Limitaciones y advertencias

- Marcado como experimental por el autor; no recomendado para uso general frente a Standard o Compact.
- Peor precisión que el resto de la familia: 14,10 % de WER medio en FLEURS-25 y 6,23 % en el English Open ASR Leaderboard.
- El fine-tuning incluyó el split de entrenamiento de FLEURS, por lo que parte de la métrica es in-domain y no se generaliza a otros audios.
- Idiomas con WER muy alto: griego (36,87 %), esloveno (26,90 %), letón (26,50 %), danés (20,91 %) y maltés (22,75 %); poco fiables para producción en esas lenguas.
- Las cifras de NVIDIA no son comparables uno a uno con las del autor por diferencias de normalización de texto.
- Dependencia de plataforma: Core ML exige macOS 15+ y Core AI macOS 27; no es portable a otros sistemas en este formato.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene verificar las condiciones del modelo base de NVIDIA.
- No se documentan sesgos específicos ni tasas de alucinación; en ASR el riesgo se manifiesta como sustituciones y omisiones de palabras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EverPaper/everparakeet-tdt-0.6b-v3-mini
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante Standard: https://huggingface.co/EverPaper/everparakeet-tdt-0.6b-v3-coreai
- Variante Compact: https://huggingface.co/EverPaper/everparakeet-tdt-0.6b-v3-compact
- Variante MLX: https://huggingface.co/EverPaper/everparakeet-tdt-0.6b-v3-mlx
- Variante completa: https://huggingface.co/EverPaper/everparakeet-tdt-0.6b-v3
- Sitio del autor: https://everpaper.app
