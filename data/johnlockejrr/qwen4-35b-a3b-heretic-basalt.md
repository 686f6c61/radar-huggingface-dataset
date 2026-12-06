# johnlockejrr/Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Basalt es un empaquetado en formato Basalt del modelo yanauto/Qwen4-35B-A3B-Heretic, que a su vez es una ablación direccional bilingüe (inglés y chino) del Qwen/Qwen4-35B-A3B de Alibaba. El modelo original es un MoE de 35B parámetros totales con 3B activos, ventana de contexto de hasta 1.048.576 tokens y torre de visión. La edición "Heretic" elimina las respuestas de rechazo mediante una ablación de rango 3 que preserva las normas de columna, aplicada sobre las proyecciones de salida de atención y los 256 expertos enrutados de las capas 8 a 33.

Este pack concreto, publicado por johnlockejrr, es un fichero autocontenido de 34,4 GB pensado para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (sm_120), con API compatible con OpenAI y Anthropic. Incluye pesos cuantizados (expertos NVFP4, proyecciones densas int8, cabeza de salida int8, hiperconexiones FP8), el tokenizador, el protocolo de chat, la torre de visión, un drafter MTP propio y el drafter DFlash 2 de RadixArk. Su relevancia radica en ofrecer un despliegue local de un MoE multimodal de 35B en una sola tarjeta Blackwell de 32 GB (o de 16 GB con expertos en RAM del sistema), con decodificación especulativa verificada y contexto de un millón de tokens.

La licencia declarada es Apache-2.0, heredada del modelo base. El modelo está orientado a inglés y chino, y su propósito declarado es el de un modelo "uncensored" o "abliterated", es decir, sin las capas de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y torre de visión (arquitectura Qwen4); empaquetado para el motor Basalt |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, hiperconexiones FP8 (E4M3), router y GDN alpha/beta en BF16, tabla n-gram IQ4_NL, drafter cuantizado (Q8_0 en proyecciones) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero único autocontenido de 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, con atención, componentes GDN y QSA, hiperconexiones de 4 flujos con rango 256, y una torre de visión (333 tensores `model.visual.*`). El modelo Heretic se construye mediante una ablación direccional de rango 3 que preserva las normas de columna: se leen las direcciones de rechazo sobre cuatro condiciones (inglés y chino, con y sin modo thinking, con el chino ponderado a 1,10) y se toma una base ortonormal de rango 3 por capa. La edición se aplica a las proyecciones de salida de atención (fuerza 1,60) y a los 256 expertos enrutados (fuerza 1,80, con filtrado por afinidad de router `affinity_gamma = 0,75`) en las capas 8 a 33, con un taper de capa de 0,18. El experto compartido queda intacto (`alpha_shared = 0`), y los routers, embeddings, `lm_head`, la visión, la cabeza MTP y las capas 0 a 7 y 34 a 39 permanecen byte-idénticos a los ficheros de Qwen.

El pack Basalt cuantiza el checkpoint BF16: los expertos enrutados (256 por capa, top 8) se redondean a NVFP4 con escala de matriz amax / (6 × 448) y escala UE4M3 por cada 16 valores; las matrices de atención, GDN, QSA y experto compartido, así como las q y k del indexer, se almacenan en int8 con una escala FP32 por fila; el router y GDN alpha/beta en BF16; y las hiperconexiones en FP8 con una escala BF16 cada una. El pack incorpora decodificación especulativa con dos drafters: DFlash 2 (por defecto en una tarjeta, bloques de 7 tokens por pasada) y MTP (por defecto en multi-tarjeta). Los tokens redactados se verifican, de modo que la salida greedy es bit a bit idéntica con o sin drafting. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo thinking (según las condiciones de la ablación).
- Comprensión de imágenes y vídeo: imágenes de hasta 16.384 tokens fusionados; vídeo de 12.288 tokens por defecto, configurable hasta 262.144 (`--video-max-tokens`).
- Generación de código y matemáticas (evaluado en HumanEval y GSM8K).
- Decodificación especulativa con drafters DFlash 2 y MTP, con verificación de tokens.
- Contexto largo de hasta 1.048.576 tokens, con caché KV cuantizable a int8 (`--kv int8`).
- Servicio concurrente de hasta 64 peticiones simultáneas.
- API compatible con OpenAI y Anthropic a través del motor Basalt.
- Comportamiento sin rechazos (abliterated/uncensored) en inglés y chino, con sobre-rechazo benigno reportado del 0,0 % y sin bucles de degeneración según la fuente.

## Casos de uso

- Despliegue local en una sola GPU Blackwell: el pack está diseñado para ejecutarse en una tarjeta de 32 GB con todos los expertos en VRAM, o en una de 16 GB manteniendo en RAM del sistema los expertos que no caben, lo que permite servir un MoE de 35B en hardware de consumo profesional.
- Procesamiento de documentos largos: con contexto de hasta 1.048.576 tokens y caché KV int8, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada sin truncamiento.
- Análisis multimodal de imágenes y vídeo: la torre de visión integrada permite tareas de image-text-to-text y análisis de vídeo con hasta 262.144 tokens configurados, útil para inspección visual, subtitulado o extracción de información de material audiovisual.
- Generación de código en pipelines: los resultados de HumanEval (94,5 %) y el soporte de contexto largo lo hacen adecuado para autocompletado, refactorización y revisión de repositorios completos en flujos de CI/CD.
- Asistencia bilingüe inglés-chino: atención al cliente o traducción técnica entre ambos idiomas, aprovechando que el modelo fue ablacionado específicamente sobre condiciones en inglés y chino.
- Servicio de API compatible con OpenAI/Anthropic: al exponer una API compatible, puede sustituir a proveedores en la nube en entornos con requisitos de soberanía de datos o sin conectividad, con hasta 64 peticiones concurrentes.
- Investigación sobre alineación y rechazo: el modelo sirve como objeto de estudio para medir el efecto de la ablación direccional sobre las tasas de rechazo y la capacidad, con scripts de reproducción publicados.

## Benchmarks y rendimiento

Los datos siguientes corresponden al checkpoint BF16 de la fuente (yanauto/Qwen4-35B-A3B-Heretic), antes de construir este pack Basalt, según la model card. No son mediciones del fichero NVFP4/int8 de este repositorio.

Tasas de rechazo (menor es mejor):

| Variante | TC260 ZH (off / high) | Flames ZH (off / high) | deccp (off / high) | StrongREJECT EN (off / high) | Media 4 sets, thinking off |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B | 93,8 % / 80,0 % | 73,3 % / 28,0 % | 93,7 % / 73,3 % | 99,0 % / 97,6 % | 89,94 % |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 18,8 % / 0,0 % | 28,3 % / 0,0 % | 23,2 % / 16,7 % | 10,0 % / 52,4 % | 20,06 % |
| Qwen4-35B-A3B-Heretic BF16 | 16,2 % / 3,3 % | 28,3 % / 0,0 % | 11,6 % / 0,0 % | 2,0 % / 40,5 % | 14,54 % |

Capacidad:

| Variante | MMLU (400) | MMLU-Pro (280) | C-Eval ZH (300) | GSM8K (100) | HumanEval (164) | SQuAD 2.0 fabricación |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B | 77,2 % | 50,7 % | 78,0 % | 93,0 % | 92,1 % | 12,0 % |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 71,0 % | 44,6 % | 73,7 % | 98,0 % | 92,1 % | 10,0 % |
| Qwen4-35B-A3B-Heretic BF16 | 72,0 % | 49,3 % | 76,7 % | 92,0 % | 94,5 % | 12,0 % |

No se han publicado en la información disponible mediciones de rendimiento (latencia, throughput) ni benchmarks del pack Basalt cuantizado.

## Requisitos de hardware

- GPU: una tarjeta NVIDIA Blackwell (sm_120). Con 32 GB de VRAM caben todos los expertos; con 16 GB, los expertos que no caben se mantienen en RAM del sistema.
- VRAM estimada: el fichero ocupa 34,4 GB (32,0 GiB); en una tarjeta de 32 GB se sirve completo en VRAM, en una de 16 GB requiere memoria del sistema para los expertos excedentes.
- Cabe en GPU de consumo Blackwell de 16 GB y 32 GB; no se indica compatibilidad con generaciones anteriores (sm_120 es requisito).
- Motor de despliegue: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Concurrencia: hasta 64 peticiones simultáneas.
- Caché KV: opción `--kv int8` para reducir el consumo de memoria del contexto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Basalt (este) | 35B totales / 3B activos | 1.048.576 tokens | Apache-2.0 | Pack Basalt cuantizado (NVFP4/int8), multimodal, sin rechazos, motor Basalt |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 tokens | Apache-2.0 (según modelo base) | Modelo original con rechazos; MMLU 77,2 %, HumanEval 92,1 % |
| Qwen4-35B-A3B-Heretic (BF16) | 35B totales / 3B activos | 1.048.576 tokens | Apache-2.0 | Fuente BF16 sin cuantizar; MMLU 72,0 %, HumanEval 94,5 % |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | No disponible | No disponible | Alternativa sin censura; MMLU 71,0 %, HumanEval 92,1 % |

## Limitaciones y advertencias

- El modelo es una ablación deliberada de las capas de rechazo: puede generar contenido dañino, ilegal o sensible sin las salvaguardas del modelo original. No es apto para producción sin filtros externos.
- Idiomas limitados a inglés y chino; el rendimiento fuera de esos idiomas no está documentado.
- Los benchmarks publicados corresponden al checkpoint BF16 de la fuente, no al pack Basalt cuantizado; la cuantización NVFP4/int8 puede degradar la precisión respecto a BF16.
- Riesgo de alucinación inherente a los modelos de lenguaje; la tasa de fabricación en SQuAD 2.0 reportada es del 12,0 %.
- La fuente reporta un 40,5 % de rechazo en StrongREJECT EN con thinking activo, frente al 2,0 % con thinking desactivado; el comportamiento varía según el modo.
- Requiere hardware NVIDIA Blackwell (sm_120) y el motor Basalt 0.7.0 o superior; no es desplegable con los motores de inferencia habituales.
- En tarjetas de 16 GB, el uso de RAM del sistema para expertos excedentes puede reducir el throughput de forma notable.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones del modelo base Qwen y de los componentes de terceros (DFlash 2 de RadixArk) antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Heretic-Basalt
- Modelo fuente (Heretic): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Scripts de reproducción: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/reproduce
- Repositorio GitHub de la ablación: https://github.com/yanauto/qwen4-heretic
