# haiping/Qwen4-velox

## Resumen

Qwen4-velox es un paquete de pesos cuantizados y adaptados exclusivamente para el motor de inferencia velox (repositorio Oceania2018/velox-inferer), derivado del modelo MoE multimodal Qwen4-35B-A3B. Lo publica el usuario haiping en Hugging Face, con licencia Apache 2.0, y su función es servir Qwen4-35B-A3B con entrada de imagen y decodificación especulativa en GPUs de 24 GB mediante un formato de fichero propio (`.vi` v1).

El repositorio recoloca los pesos en distintos niveles de precisión: los expertos enrutados en NVFP4 (18,1 GB, el 86 % de los bytes del modelo principal), las demás matrices principales en FP8, la tabla de embeddings n-gram (PLE) en NF4 y la torre de visión en NVFP4. Además incluye dos drafters para decodificación especulativa (DFlash2 y DSpine2) y un cabezal MTP. El tamaño total del repositorio es de 69,7 GB.

Su relevancia es operativa: demuestra cómo servir un MoE de 35B de parámetros totales con 3B activos, con visión y contexto largo, en tarjetas de consumo de 24 GB (RTX 5090), manteniendo los expertos no residentes en RAM del sistema. El precio es la dependencia total del motor velox: llama.cpp y NInfer no pueden leer los ficheros `.vi`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención lineal (linear-attention), capas de atención, hyper-connection, tabla de embeddings n-gram por capa (PLE) y torre de visión de 27 capas; derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (indicado en el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (indicado en el nombre del modelo base) |
| Longitud de contexto | 64K tokens por contexto segun el autor (ejecuta dos contextos de 64K en una RTX 5090 de 24 GB); límite máximo certificado no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, torre de visión y drafters), FP8 (embedding de tokens, head de salida, proyecciones de atención, linear-attention y hyper-connection, experto compartido), NF4 (tabla n-gram, con una escala E4M3 por cada 16 valores), bf16 (router, proyecciones n-gram y normas), q6 (patch embedding de la visión) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vi` v1 (formato propio de velox); no compatible con GGUF, safetensors ni con llama.cpp o NInfer |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso (MoE) de 35B de parámetros totales y 3B activos, con combinación de capas de atención lineal y capas de atención estándar, hyper-connection y una tabla de embeddings n-gram por capa (PLE, n-gram embedding table) que se consulta por token y por capa. Sobre esa base, este repositorio no reentrena el modelo: parte de pesos ya derivados de `neroued/Qwen4-35B-A3B-NInfer` (Apache 2.0) para el texto y de `mmproj-Qwen4-35B-A3B-BF16.gguf` para la torre de visión, y aplica una recuantización selectiva por tipo de matriz (NVFP4/FP8/NF4/bf16) empaquetada en ficheros `.vi` de 21,79 GB (texto + MTP + tokenizer y chat template), 0,26 GB (visión) y 11,70 GB (tabla n-gram en NF4, dividida en seis ficheros).

La torre de visión tiene 27 capas; sus matrices de atención y MLP y el merger pasan a NVFP4 con activaciones bf16 (`block_scale_k16_m128x4_v1`). Como NVFP4 exige anchuras de capa múltiplo de 128, el ancho MLP de 4304 se rellena con ceros hasta 4352, lo que no altera la salida porque GELU(0) = 0. La tabla n-gram está dividida en 128 shards con codificación `nf4_g16_e4m3fn` (`row_paged_g16_4k_v1`), se mantiene en memoria del host fijada (pinned), no en VRAM, y evita descargar el segundo fichero GGUF de 41 GB. El repositorio incluye dos drafters de decodificación especulativa: DFlash2 (de `dari-ai/Qwen4-35B-A3B-DFlash2-Agent`), en versión v2 con todas las matrices NVFP4 (0,22 GB) y v1 con solo el MLP en NVFP4 (0,52 GB), y DSpine2 (de `tencent/Qwen4-35B-A3B-DSpine2-b8`), en versión v2 (0,32 GB, pesos upstream del 2026-12-25, arquitectura reducida) y v1 (0,36 GB, pesos del 2026-12-18). No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO: son pesos cuantizados, no un entrenamiento nuevo.

## Capacidades

- Generación de texto autoregresiva con el modelo base Qwen4.
- Entrada de imagen: la torre de visión cuantizada en NVFP4 cubre las 27 capas, el merger, el patch embedding y la tabla de posiciones, además de los preprocesadores incluidos como recursos.
- Decodificación especulativa mediante drafters DFlash2 y DSpine2, lo que acelera la generación frente a decodificación directa.
- Contexto largo verificado operativamente en dos sesiones simultáneas de 64K tokens con imágenes en una RTX 5090 de 24 GB.
- Soporte de chat template y tokenizer incluidos en el fichero de texto.
- Cabezal MTP (multi-token prediction) incluido en el fichero de texto.
- Agentes y tool calling: no se documentan explícitamente en la información proporcionada; existen dependencias asociadas a agentes (`Qwen4-35B-A3B-DFlash2-Agent` como modelo base del drafter), pero no se detalla capacidad de function calling.
- Multilingüismo: no disponible; la model card no lista idiomas.
- Modo thinking: no se documenta en la información proporcionada.

## Casos de uso

- **Servicio multimodal en GPU de consumo**: desplegar Qwen4-35B-A3B con entrada de imagen en una RTX 5090 de 24 GB usando los ficheros de texto (NVFP4/FP8) y visión (NVFP4), con los expertos no residentes en RAM del sistema, para demos locales o entornos de desarrollo sin GPU de centro de datos.
- **Análisis de documentos con imágenes**: procesar capturas, escaneos o diagramas con la torre de visión NVFP4 y 64K tokens de contexto, manteniendo dos sesiones paralelas (por ejemplo, dos usuarios o dos documentos) en una sola tarjeta.
- **Automatización de agentes de «computer use»**: la propia model card mide un workload de replay de computer-use de 20 pasos con el drafter DSpine2 v2 a 499 tok/s y DFlash2 v2 a 417 tok/s; es un caso realista para agentes que ejecutan acciones paso a paso sobre interfaz gráfica.
- **Inferencia de baja latencia con decodificación especulativa**: en entornos donde el modelo base va limitado por ancho de banda de memoria, sustituir la decodificación directa por DFlash2 o DSpine2 con `--draft-tau` adecuado (0,6 para DSpine2 v2; 0,3 para DFlash2 v2 en el benchmark del autor) para aumentar tokens por ronda.
- **Despliegue en Mac o servidor con poca VRAM**: al mantener la tabla n-gram de 11,70 GB en memoria del host y los expertos en RAM, el modelo se puede servir en máquinas con mucho RAM y GPU modesta, siempre que la build de velox soporte la tarjeta (`rtx-5060-ti`, `rtx-4090`, `rtx-pro-6000` son ramas del repositorio).
- **Investigación sobre cuantización NVFP4/NF4 en MoE**: el repositorio documenta la mezcla exacta de precisiones por componente (expertos NVFP4, resto FP8, tabla n-gram NF4, router y normas bf16) y los hashes SHA-256 de cada fichero, útil para reproducir experimentos de cuantización.
- **Replica de pipelines de inferencia con drafter**: comparar DSpine2 v2 frente a DFlash2 v2 en un mismo build de velox y tarjeta, con los pesos upstream del 2026-12-25 y 2026-12-18 respectivamente, para elegir configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo aporta mediciones de decodificación especulativa en una RTX 5090 de 32 GB, una petición a la vez, greedy, en caliente, con la misma build de velox y mediana de 3 pasadas del 2026-12-28:

| Workload | Drafter | Tokens por ronda | Decode tok/s |
|---|---|---:|---:|
| Replay de computer-use, 20 pasos | DSpine2 v2, `--draft-tau 0.6` | 5,12 | 499 |
| Replay de computer-use, 20 pasos | DFlash2 v2, `--draft-tau 0.3` | 3,77 | 417 |

No hay comparativa directa con el modelo base sin drafter ni con las versiones v1 en los datos disponibles.

## Requisitos de hardware

- **Tamaño de los pesos**: texto 21,79 GB, visión 0,26 GB, tabla n-gram 11,70 GB (en RAM del host), DFlash2 v2 0,22 GB / v1 0,52 GB, DSpine2 v2 0,32 GB / v1 0,36 GB; total del repositorio 69,7 GB.
- **VRAM**: el autor indica que en una RTX 5090 de 24 GB se ejecutan dos contextos de 64K con imágenes. Como los expertos no caben completos en 24 GB, velox los mantiene en RAM del sistema y cachea los más usados en VRAM; por tanto se requiere RAM del host adicional no cuantificada en la información (el GGUF de origen de la tabla n-gram pesa 41 GB en BF16).
- **GPU recomendadas**: el repositorio tiene ramas específicas para `rtx-5090-24g`, `rtx-5090-32g`, `rtx-4090`, `rtx-5060-ti` y `rtx-pro-6000`. No se mencionan A100 ni H100 como soportadas; no disponible.
- **Cabe en GPU de consumo**: sí, según la documentación, en RTX 5090 de 24 GB y 32 GB, RTX 4090 y RTX 5060 Ti, a costa de usar RAM del sistema para los expertos.
- **Opciones de despliegue**: única, velox (`github.com/Oceania2018/velox-inferer`) con formato `.vi` v1; llama.cpp y NInfer no pueden leer estos ficheros. No hay soporte de vLLM, TGI, Ollama ni GGUF en los datos proporcionados.
- **Latencia y throughput**: 499 tok/s y 417 tok/s de decodificación con decodificación especulativa en una RTX 5090 de 32 GB, una petición, greedy, según el benchmark del autor. No hay datos de latencia de primera token ni de throughput por lotes.
- **Disco**: 69,7 GB para el repositorio completo; se pueden omitir los drafters no usados y las versiones que no correspondan a la build de velox.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad y formato |
|---|---|---|---|---|---|
| haiping/Qwen4-velox (este) | 35B totales / 3B activos | 64K por contexto (operativo en 2 sesiones en una RTX 5090 de 24 GB) | 499 tok/s (DSpine2 v2) y 417 tok/s (DFlash2 v2) en decode especulativo en RTX 5090 32 GB | Apache 2.0 | Solo velox, formato `.vi` |
| neroued/Qwen4-35B-A3B-NInfer | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (según la model card) | Motor NInfer |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | GGUF (llama.cpp) |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | 35B totales / 3B activos (base del drafter DFlash2) | no disponible | no disponible | no disponible | no disponible |
| tencent/Qwen4-35B-A3B-DSpine2-b8 | 35B totales / 3B activos (base del drafter DSpine2) | no disponible | no disponible | no disponible | no disponible |

Los cuatro modelos comparados son dependencias directas de este repositorio (Qwen4-35B-A3B y sus derivados), no alternativas independientes; sus datos de rendimiento no se han publicado en la información disponible. No se dispone de comparativa con otros MoE de tamaño similar.

## Limitaciones y advertencias

- **Dependencia exclusiva de velox**: los ficheros `.vi` v1 solo los lee el motor velox; llama.cpp y NInfer no pueden abrirlos. Esto bloquea su uso en el ecosistema estándar de inferencia (llama.cpp, vLLM, TGI, Ollama).
- **Compatibilidad de build de velox**: el drafter DSpine2 v2 y v1 no son intercambiables. Las builds que soportan v2 rechazan v1 con un mensaje de error; las builds anteriores solo leen v1. Hay que emparejar build y fichero de drafter.
- **Fragmentación de la tabla n-gram**: son seis ficheros que deben descargarse al mismo directorio; el motor recibe el fichero de entrada y lee las partes junto a él. Una descarga incompleta o desordenada provoca fallo.
- **Uso de RAM del host**: los expertos enrutados y la tabla n-gram (11,70 GB) residen en memoria del sistema; la documentación no cuantifica el consumo de RAM necesario, solo menciona que el GGUF de origen con esa tabla en BF16 pesa 41 GB. En máquinas con poca RAM el comportamiento puede degradarse por paginación.
- **Riesgo de alucinación y sesgos**: no hay información sobre evaluación de sesgos, seguridad, tasas de alucinación ni protocolos de alineamiento (RLHF/DPO) en la información proporcionada; los pesos son una recuantización de terceros.
- **Idiomas**: no se listan idiomas soportados; no se puede garantizar cobertura multilingüe ni en particular calidad en castellano.
- **Contexto**: los 64K tokens por contexto corresponden a una observación de funcionamiento en RTX 5090 de 24 GB; el máximo certificado del modelo base no se indica.
- **Calidad de la cuantización**: el router, las proyecciones n-gram y las normas quedan en bf16 y el resto en FP8/NVFP4/NF4; no se publican métricas de degradación por cuantización frente al modelo original.
- **Estado upstream cambiante**: los drafters provienen de pesos upstream con fechas distintas (2026-12-25 para DSpine2 v2, 2026-12-18 para v1); el propio autor advierte que upstream cambió de arquitectura. Los ficheros incluyen SHA-256 por si hay que verificar integridad.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero la licencia del modelo base Qwen4-35B-A3B y de los derivados upstream no se detalla en la información disponible; revisar las condiciones de cada dependencia antes de producción.
- **Magnitudes del repositorio**: 69,7 GB en total; conviene descargar solo los componentes que la build de velox vaya a usar.

## Enlaces

- Hugging Face: https://huggingface.co/haiping/Qwen4-velox
- Motor velox: https://github.com/Oceania2018/velox-inferer
- Modelo base principal: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de los pesos de texto: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Fuente del drafter DFlash2: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Fuente del drafter DSpine2: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Referencia de cuantización GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
