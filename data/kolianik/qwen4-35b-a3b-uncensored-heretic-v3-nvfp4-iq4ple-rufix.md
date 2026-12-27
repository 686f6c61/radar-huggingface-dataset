# KoliaNik/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix

## Resumen

Qwen4-35B-A3B Uncensored Heretic v3 NVFP4 (iq4ple) — Russian-Fix LoRA head — Basalt pack es un empaquetado de inferencia en un solo fichero del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token. Lo publica el usuario KoliaNik a partir de tres artefactos previos: los pesos densos "Heretic v3" (una variante sin censura de OS-Software), la cuantización NVFP4 en formato Basalt de Delamain21 y una LoRA de corrección del ruso (0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA) fusionada en la cabeza de salida.

El pack integra en un único fichero `.basalt` de 31,753 GiB los expertos enrutados en NVFP4, las proyecciones densas en int8, la cabeza de salida (248.320 × 2.048 int8, de la que 213.844 filas cambian tras la fusión de la LoRA), la tabla de n-gramas PLE en IQ4_NL, un projector de visión BF16 de 861 MiB y un borrador de decodificación especulativa DFlash 2.

Su relevancia es práctica: permite servir un MoE de 35B con visión, ventana de contexto de hasta 524.288 tokens (en la configuración del autor), modo thinking y una ruta de ejecución listada sobre una GPU consumer Blackwell de 12 GB (RTX 5070) en Windows. No es un modelo nuevo, sino un ensamblado reproducible de piezas ya publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas × 256 expertos enrutados, top-8; con hyper-connections (hc_fp8), tabla PLE de n-gramas y borrador especulativo MTP/DFlash 2 |
| Parametros totales | 35B (indicado por el nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | A3B, es decir, 3B activos por token (MoE top-8) |
| Longitud de contexto | 524.288 tokens en la configuración del autor (`max-context: 524288`, KV en NVFP4); el límite nativo del modelo base no se detalla |
| Tipos de cuantizacion | NVFP4 (expertos y KV cache), dense_i8 (proyecciones densas y cabeza de salida, int8 con escalas fp32), IQ4_NL (tabla PLE de n-gramas, 128×160.003.584 filas), Q8_0 (embedding de tokens), hc_fp8 (hyper-connections), BF16 (projector de visión) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache-2.0 (modelos base y LoRA) |
| Formato de pesos | Basalt v2, 16 secciones, fichero único `Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix.basalt` de 34.094.859.346 bytes (31,753 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 40 capas y 256 expertos por capa, de los que se activan 8 por token, lo que da 35B parámetros totales con 3B activos. Sobre esa base se acumulan tres modificaciones: la intervención "Heretic v3", que aplica 44 ediciones en peso en los bloques 18 a 39 de las proyecciones densas (`dense_i8`) para reducir los mecanismos de rechazo/censura; una LoRA de rango 1 y alpha 1,0 orientada a corregir el ruso, aplicada exclusivamente sobre la cabeza de salida (`lm_head`, matriz 248.320 × 2.048) fusionada en BF16 y redondeada una sola vez a int8; y la cuantización NVFP4 de los expertos realizada con calibración GPTQ con retroalimentación de error.

No hay información sobre el número de tokens de entrenamiento original, la composición del dataset ni si el modelo base empleó RLHF o DPO ("uncensored" sugiere alineamiento reducido por tamizaje, pero la model card no lo documenta). Sí se detallan las innovaciones de empaquetado: la tabla PLE de n-gramas en IQ4_NL (128 × 160.003.584 filas), hyper-connections en fp8, un borrador especulativo DFlash 2 (por defecto) con soporte de cribado de vocabulario de borrador a 2 bits, y un projector de visión BF16 de 861 MiB para visión dinámica. Se eliminaron las secciones `mtp/dense`, `mtp/dense.index`, `mtp/experts` y `vision/text_vocab`, lo que ahorra 276 MiB. El fichero tiene SHA-256 `6936ffbf60edfb4c3cd5ff6bbcfe6621256563b1b7a1092b0f8e020cbb6c5147`.

## Capacidades

- Generación de texto y razonamiento en ruso e inglés, con modo thinking configurable (`reasoning-effort` en los niveles low, high y xhigh, más "none").
- Capacidad de visión multimodal (pipeline image-text-to-text), con projector de 861 MiB y soporte de vídeo mediante FFmpeg.
- Decodificación especulativa mediante borrador DFlash 2, con ahorro de latencia y presupuesto de tokens de razonamiento de 16.384.
- Contexto largo: hasta 524.288 tokens en la configuración documentada, con KV cache cuantizada en NVFP4 y prefill de 8.192.
- Servido mediante API compatible con OpenAI y Anthropic en `http://127.0.0.1:18100/v1`, con descubrimiento de modelos y exposición de `reasoning.supported_efforts = [xhigh, high, low, none]`.
- Perfil "uncensored": peso editado para reducir respuestas de rechazo predefinidas.
- Compatible con clientes tipo agente (la model card documenta ajustes de Hermes) y con `max-running: 2` para peticiones concurrentes.

## Casos de uso

- Atención al cliente en ruso e inglés: el modelo puede sostener conversaciones multi-turno con historial extenso gracias a la ventana de 524.288 tokens (si se sirve con ese `max-context`) y con visión para adjuntos de imagen o vídeo procedentes del usuario.
- Asistente de escritorio local con GPU consumer: el pack está optimizado para correr en una RTX 5070 de 12 GB con Windows 11, sirviendo un modelo de 31,75 GiB mediante memoria paginable y `resident-budget-gib: 11.2`, lo que permite asistentes personales en local sin servicios en la nube.
- Traducción y corrección de textos rusos: la LoRA Russian-Fix fue fusionada específicamente en la cabeza de salida y modifica 213.844 de 248.320 filas, adecuada para tareas de generación y revisión en ese idioma.
- Análisis de imágenes y vídeo en procesos automatizados: el projector BF16 integrado en el pack y el pipeline `image-text-to-text` permiten clasificar o describir contenido audiovisual sin un sidecar separado; el vídeo se procesa con el FFmpeg incluido en la build de referencia.
- Despliegue de agentes con razonamiento controlado: el servidor expone tres niveles de `reasoning-effort` (low, high, xhigh) y un presupuesto de 16.384 tokens, lo que encaja con clientes agénticos que requieren planificación multi-paso (Hermes, por ejemplo, está probado en la documentación).
- Prototipado de investigaciones sensibles a filtros: los pesos "Heretic v3" aplican 44 ediciones en capas 18-39 para reducir rechazos, útil en estudios de seguridad de alineación y evaluación de comportamientos no censurados.
- Servicio local de chat compatible con OpenAI: el endpoint `chat_completions` permite conectar clientes existentes sin cambios de código, útil en entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas de throughput o latencia; únicamente documenta la verificación de funcionamiento sobre RTX 5070 12 GB, Ryzen 7 7700 y 32 GB DDR5 en Windows 11 x64.

## Requisitos de hardware

- Tamaño en disco: 31,753 GiB en un único fichero `.basalt` (16 secciones). Requiere RAM y VRAM combinados para alojar el archivo; la configuración probada usa un presupuesto residente de 11,2 GiB y una reserva de VRAM de 448 MiB.
- VRAM: en el perfil del autor, la VRAM disponible para el modelo es la RTX 5070 12 GB (Blackwell, sm_120), con KV cache en NVFP4 y hasta 24 swaps adaptativos (`adapt-swaps: 24`). El límite del VMM fijado en Windows WDDM se sitúa en torno a 11-12 GiB.
- RAM del sistema: 32 GB DDR5 en la máquina de referencia; el presupuesto automático es el 45 % de la RAM, es decir, 14,12 GiB.
- GPU recomendadas: la build combina cuBLAS 13 y Python 3.14.11 y está probada en RTX 5070 (sm_120); cualquier GPU Blackwell o Hopper con CUDA 13 debería poder ejecutar el formato, aunque no se han publicado otros perfiles de hardware.
- Cabe en GPU consumer: sí, en la RTX 5070 12 GB según el autor, con la configuración documentada.
- Opciones de despliegue: Basalt v2 (formato nativo, servidor OpenAI/Anthropic-compatible en el puerto 18100), build precompilada de Windows x64 (v0.11.0, commit `7336e21b0f9c3d07411e5d868077b5addf15f687`) con Python, cuBLAS y FFmpeg; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La única cifra disponible es la configuración `prefill: 8192`, `max-running: 2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KoliaNik/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix (este) | 35B (3B activos) | 524.288 en config de autor | Apache-2.0 | HF (0 descargas, 0 likes) | Pack Basalt v2 de 31,753 GiB, LoRA ruso fusionada, visión integrada |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B (3B activos) | no disponible | Apache-2.0 | HF | Peso base sin la fusión rusa ni la cuantización NVFP4 completa |
| Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt | 35B (3B activos) | no disponible | Apache-2.0 | HF | Variante Basalt NVFP4 sin LoRA rusa |
| jesdga/Qwen4-35B-A3B-Basalt | 35B (3B activos) | no disponible | no disponible | HF | Layout oficial de valoraciones que este pack reutiliza |

No hay información pública en la model card que permita comparar rendimiento (benchmarks, throughput o calidad) frente a estas variantes ni frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos y alineación: los pesos "Heretic v3" están editados para reducir rechazos mediante 44 modificaciones en capas 18 a 39; el modelo puede producir contenido que modelos base estándar bloquean, con implicaciones legales y de política de uso en producción.
- Riesgo de alucinación: no hay evaluación documentada; el modo thinking y el contexto largo agravan el riesgo de respuestas coherentes pero incorrectas en tareas factuales.
- Idiomas: la model card declara únicamente ruso e inglés; no hay garantía de calidad fuera de esos idiomas. La LoRA Russian-Fix se aplica solo sobre la cabeza de salida, de modo que el ajuste al ruso no cubre capas internas.
- Licencia: Apache-2.0 en base y LoRA, pero la fusión y el ensemble de pesos modificados sin declaración explícita de quién es su responsable final pueden requerir revisión legal por parte del usuario.
- Estado del artefacto: 0 descargas y 0 likes en el momento de creación (2026-12-27), creado a las 17:51 y actualizado a las 17:51, sin validación comunitaria documentada; la verificación del SHA-256 es imprescindible antes de servirlo.
- Compatibilidad: formato propietario Basalt v2; fuera de la build de Basalt (Github, Windows x64, CUDA 13, Python 3.14.11) no hay soporte documentado en otras herramientas.
- Dependencia de Windows: la configuración descrita se apoya en el VMM fijado de Windows WDDM (límite 11-12 GiB); el comportamiento en Linux no está validado por el autor.
- Eliminación de secciones: se quitaron `mtp/dense`, `mtp/dense.index`, `mtp/experts` y `vision/text_vocab`; el modelo depende de DFlash 2 como borrador y de un projector de visión externo al head, de modo que adaptar el pack a otro runtime exige reponer esas secciones.
- Número de filas de la cabeza: 213.844 de 248.320 filas fueron modificadas por la LoRA; cualquier análisis posterior de la cabeza está sesgado por ese cambio al ruso.

## Enlaces

- Modelo: https://huggingface.co/KoliaNik/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-iq4ple-rufix
- Base uncensored: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Base NVFP4 Basalt: https://huggingface.co/Delamain21/Qwen4-35B-A3B-Uncensored-Heretic-v3-NVFP4-Basalt
- Base original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- LoRA ruso: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Windows: https://github.com/kolianik/basalt/releases/tag/qwen4-rufix-win64-7336e21b0
- Issue relacionado (memoria paginable): https://github.com/jesdga95/basalt/issues/5029
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
