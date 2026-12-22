# 7catdev/DeepSeek-V4.1-Flash-1214-EXL3-1.55bpw-Hybrid-Basalt-7catdev

## Resumen

DeepSeek-V4.1-Flash-1214 EXL3 1.55 bpw Hybrid (Basalt · 7catdev) es un paquete de pesos en formato `.basalt` v2 publicado por el usuario 7catdev, que empalma (splice) dos releases públicos bajo licencia MIT sin recuantizar: los expertos enrutados en EXL3 `mul1` a 1.5499 bpw procedentes de Mia-AiLab y el resto del modelo (backbone, Engram en Q6_K, base del drafter DSpark, torre de visión y tokenizador) procedente del pack STQ-Basalt de florian862-art. El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer MoE multimodal con torre de visión, decodificación especulativa DSpark y un módulo Engram de memoria externa.

El pack está diseñado para ejecutarse con el runtime Basalt (`BasaltTP` v0.1.0-deepseek41-exl3) en configuraciones de memoria mixta RAM+VRAM, con hasta 1M tokens de contexto en KV FP8. Ocupa 266.806 GiB en disco pero solo 116.598 GiB de huella activa, gracias a que los 150.208 GiB del Engram se cargan desde disco mediante `--ple-io direct`. La relevancia de este release es práctica: permite servir un MoE de gran escala con contexto de un millón de tokens en hardware de consumo (dos RTX 5070 Ti de 16 GiB más 128 GiB de DDR5), algo inviable con los pesos originales en BF16.

Conviene subrayar que no es un modelo nuevo ni un fine-tune: es un reempaquetado bit-exacto de pesos ya existentes, con scripts de reproducción incluidos y verificación de hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (con torre de visión, drafter DSpark y módulo Engram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; el pack declara `3 x 128` expertos enrutados en el sidecar DSpark) |
| Longitud de contexto | 1.048.576 tokens (1M), con KV en FP8 |
| Tipos de cuantizacion | EXL3 `mul1` a 1.5499 bpw (expertos enrutados), Q6_K (Engram), MXFP8/BF16 (backbone y atención), BF16 (visión), Q8_0 (base DSpark), FP8 (KV cache) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (pack híbrido) y sidecar binario `DSPXEXL3` v1 (`dspark_exl3.bin`); safetensors en los repos de origen |
| Tamano del repo | 289,1 GB |
| Huella activa | 116.598 GiB (RAM+VRAM) |
| Tamano en disco | 266.806 GiB |
| Libreria | basalt |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con capacidades de visión, sobre el que este pack aplica una cuantización mixta por secciones. Los expertos enrutados (`w1`, `w3`, `w2`) se almacenan en EXL3 con multiplicador `mul1` a 1.5499 bpw (98.718 GiB), el módulo Engram se guarda en Q6_K (150.208 GiB) y se lee desde disco, el backbone y las proyecciones de atención usan MXFP8/BF16 (9.550 GiB), la base del drafter DSpark va en GGUF (7.413 GiB) y la torre de visión en BF16 (0.905 GiB). El sidecar opcional `dspark_exl3.bin` (2.39 GiB) contiene los expertos enrutados adaptativos DSpark a 1.50 bpw de Mia-AiLab (`3 x 128` expertos, con `mul1 == 0x83DCD12D` verificado).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: esta información no aparece en la documentación del pack. Las innovaciones técnicas destacables del pack son la decodificación especulativa mediante el drafter DSpark (con `BASALT_DSPARK_EXL3_KEEP=64` y `BASALT_DSPARK_MARKOV_FP8=1`), la carga de Engram desde disco con `--ple-io direct` y el reparto de GPU en modo `split`. Los scripts de reproducción verifican `mul1 == 0x83DCD12D` en cada experto y proyección y transponen las trellises al layout output-major `[n/16, k/16, words]` de Basalt. El `sha256` esperado del pack final es `33793116ce1528a79466573af28923cd3b15867277b93a632d2eff39fe5b5f65`.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala, con ventana de contexto de hasta 1.048.576 tokens.
- Capacidades de visión mediante torre `mmproj` en BF16, con modo `--vision dynamic`.
- Decodificación especulativa con drafter DSpark y sidecar EXL3 opcional.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el contexto de 1M tokens lo hace viable, pero no se documenta.
- Capacidades multilingües: no disponible.
- Módulo Engram de memoria externa con carga desde disco (`--ple-io direct`).
- Modo thinking: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Servicio de chat con contexto de un millón de tokens en hardware de consumo: el pack ocupa 116.598 GiB activos y cabe en 155 GiB combinados (128 GiB DDR5 + 2x 16 GiB GPU), lo que permite procesar documentos completos o repositorios enteros sin trocear.
- Análisis de documentos largos con visión: la torre `mmproj` en BF16 y el modo `--vision dynamic` permiten procesar imágenes junto a texto en la misma ventana de contexto, útil para revisión de informes con gráficos o capturas.
- Inferencia especulativa de baja latencia: el drafter DSpark con `BASALT_DSPARK_EXL3_KEEP=64` y `BASALT_DSPARK_MARKOV_FP8=1` reduce el tiempo del drafter de 3.17 ms a 1.53 ms según las mediciones del autor, lo que mejora el throughput en generación interactiva.
- Despliegue en estaciones de trabajo con dos GPUs de 16 GiB: el modo `--gpu-mode split` con KV FP8 reparte el modelo entre dos RTX 5070 Ti y la RAM del sistema, sin necesidad de GPUs de centro de datos.
- Evaluación de cuantizaciones extremas (1.55 bpw): investigadores que comparan calidad frente a bpw pueden reproducir el pack con los scripts incluidos y verificar el hash, sin recuantizar.
- Reproducción de benchmarks de runtime: el pack incluye resultados medidos con `basalt-bench` en `conv`, `struct`, `prose`, `pp16384` y `pp65536`, útil para validar configuraciones de runtime antes de producción.
- Base para experimentos de decodificación especulativa: el sidecar `dspark_exl3.bin` se puede sustituir o ajustar (`BASALT_DSPARK_EXL3_KEEP`) para medir el impacto del drafter en latencia.

## Benchmarks y rendimiento

El autor publica mediciones de `basalt-bench` en un equipo Ryzen 9 9900X con 2x RTX 5070 Ti 16 GiB y 123 GiB DDR5, con `--gpu 0,1 --gpu-mode split --kv fp8 --ple-io direct -t conv,struct,prose -p 16384,65536 -r 2 --seed 1`:

| Config | conv | struct | prose | pp16384 | pp65536 | GPU 1 slots | Drafter ms | CPU pool |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (`248a35977`) | 71±3 | 173±1 | 66±1 | 2614±147 | 3250±6 | 50 | 3.17 | 45.2 GB/s |
| `v0.1.0-deepseek41-exl3` (`keep=64`, `FP8 markov_w2`, `pw=11`) | 81±0 | 239±2 | 81±0 | 3115±64 | 3929±0 | 52 | 1.53 | 51.0 GB/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores miden rendimiento del runtime (tokens por segundo en distintas tareas y tiempos de prefill), no calidad del modelo.

## Requisitos de hardware

- Huella activa de 116.598 GiB en RAM+VRAM; el pack completo en disco ocupa 266.806 GiB, con 150.208 GiB de Engram leídos desde disco mediante `--ple-io direct`.
- Configuración de referencia del autor: 128 GiB de DDR5 más 2x 16 GiB de GPU, con 1M de contexto en KV FP8.
- GPU recomendadas: el autor valida 2x RTX 5070 Ti 16 GiB en modo `split`; no se documentan pruebas en A100, H100 ni otras GPUs de centro de datos.
- Cabe en GPUs de consumo solo en combinación con RAM del sistema (dos GPUs de 16 GiB más 128 GiB DDR5); no cabe en una única GPU de consumo.
- Despliegue: runtime Basalt (`BasaltTP` v0.1.0-deepseek41-exl3) con `basalt serve`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: drafter 1.53 ms con la configuración recomendada (frente a 3.17 ms en la base); pool de CPU a 51.0 GB/s; prefill de 3115±64 ms para 16384 tokens y 3929±0 ms para 65536 tokens.
- Reproducción del pack: requiere unos 393 GB de disco libre adicionales si se parte del pack de 1.75 bpw de florian862-art (106 GB de expertos más 286.5 GB de salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 EXL3 1.55 bpw Hybrid (este) | no disponible (MoE) | 1.048.576 | `.basalt` v2 | MIT | Huella activa 116.598 GiB; requiere runtime Basalt |
| florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt (1.750 bpw) | no disponible (MoE) | no disponible | `.basalt` | MIT | Fuente del backbone, Engram y visión de este pack; base para la reproducción incremental |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark | no disponible (MoE) | no disponible | safetensors | MIT | Fuente de los expertos EXL3 a 1.55 bpw y del sidecar DSpark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible (MoE) | no disponible | safetensors | MIT | Modelo base original |

No se dispone de datos comparativos de rendimiento entre estos packs en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: es un reempaquetado bit-exacto de pesos existentes; cualquier limitación del modelo base se hereda íntegramente.
- La cuantización a 1.55 bpw en los expertos enrutados es extremadamente agresiva; no se publican evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen la degradación frente a los pesos originales.
- El pack depende de un runtime específico (Basalt `BasaltTP` v0.1.0-deepseek41-exl3); no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El Engram se lee desde disco (`--ple-io direct`): el rendimiento depende del almacenamiento y de la RAM disponible; sin 128 GiB de DDR5 el despliegue no es viable.
- La decodificación especulativa requiere el sidecar `dspark_exl3.bin` y variables de entorno concretas (`BASALT_DSPARK_EXL3`, `BASALT_DSPARK_EXL3_KEEP`, `BASALT_DSPARK_MARKOV_FP8`); sin ellas el rendimiento cae a la configuración base.
- No se documentan idiomas soportados ni sesgos conocidos; la ausencia de esa información impide evaluar el comportamiento multilingüe.
- Licencia MIT en el pack y en los tres repositorios de origen, por lo que el uso comercial está permitido, pero conviene verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay validación comunitaria independiente de los resultados publicados.
- Riesgo de alucinación: no cuantificado en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/7catdev/DeepSeek-V4.1-Flash-1214-EXL3-1.55bpw-Hybrid-Basalt-7catdev
- Runtime BasaltTP (release): https://github.com/7catdev/BasaltTP/releases/tag/v0.1.0-deepseek41-exl3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack STQ-Basalt 1.750 bpw: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-1.750bpw.basalt
- Repositorio STQ-Basalt: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Repositorio Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
