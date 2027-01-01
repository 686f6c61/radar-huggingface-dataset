# keptn/qwen4-35b-a3b-exl3

## Resumen
`keptn/qwen4-35b-a3b-exl3` es el repositorio de cuantizaciones EXL3 de Qwen4-35B-A3B. Se trata de contenedores de precisión mixta generados con KTQ-v1 (Knapsack Trellis Quant) sobre el modelo base `Qwen/Qwen4-35B-A3B`. El trabajo lo publica el usuario `keptn` y usa el plugin `radiance-ktq` para cargar el formato en el runtime Radiance.

El modelo base es un MoE multimodal que el autor cuantiza con una escala de perfil de 15 contenedores, con lo que se puede ajustar el punto de memoria y calidad según el hardware disponible: desde una tarjeta de 24 GiB, pasando por una de 32 GiB, hasta configuraciones de 2x 32 GiB en TP2.

El interés práctico de esta ficha es su despliegue: los archivos EXL3 están optimizados para GPUs ROCm/RDNA4, incorporan torres de visión y vídeo en BF16 y suman decodificación especulativa (cabezal MTP nativo o DFlash2). La cuantización permite decodificación de 224,8 t/s en una sola GPU de 230 W, algo inalcanzable en BF16 con este tamaño.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer + torres Vision/Video), cuantización EXL3-V3 (`mad`), cuantización de precisión mixta KTQ-v1 |
| Parámetros totales | 35B (el modelo base se llama Qwen4-35B-A3B); no disponible en la información proporcionada el desglose exacto |
| Parámetros activos | ~3B (nombre A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (configs TP2); 256k en una sola GPU de 32 GiB con `vision-tower-placement: ram` |
| Tipos de cuantización | EXL3-V3 mixed-precision, capa por capa asimétrica `down_proj > gate_up`, PLE en `i8` (o 4-bit o BF16 según perfil), `wht6` opcional, `f16` state cache opcional |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE multimodal con torres de visión y vídeo (probablemente ViT + encoder de vídeo). Esta versión de `keptn` no reentrena el modelo: produce contenedores cuantizados EXL3-V3 donde el trunk del transformer usa precisión mixta (asignada por programación dinámica tipo Knapsack), las torres multimodales se mantienen en BF16 y el módulo de PLE (probablemente el embedding de distintos niveles de tokens, del inglés *parameterized layer embedding*) se cuantiza a `i8` o BF16 según el perfil.

Cada contenedor incluye un cabezal de decodificación especulativa: o bien el MTP (Multi-Token Prediction) nativo de Alibaba, etiqueta `1207`, con `k=6` pasos, o bien el draft `DBlaze-FT` de `nxtlvltech` (DFlash2, `n=7`) sobre los mismos pesos, por lo que la decodificación especulativa se puede activar o desactivar sin cambiar la calidad.

## Capacidades

- Generación de texto y razonamiento en modo thinking (activado/desactivado).
- Soporte de tool calling / function calling.
- Comprensión de imagen y de vídeo multi-frame, con torres Vision/Video en BF16.
- Retrieval en contexto largo, validado hasta 34,5k con tareas de needle retrieval al 10/50/90 %.
- Decodificación especulativa integrada (MTP nativo o DFlash2) para acelerar la generación.
- Razonamiento de varios pasos y edición de ficheros; el autor cita específicamente "reasoning, summarization, and file editing" como aplicaciones donde DFlash2 rinde bien.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en un solo servidor de 24 GiB: el perfil `m365-w4nlple-mtp` ocupa 29,92 GiB en disco y ofrece 224,8 t/s en TP1 a 230 W, suficiente para atender conversaciones multiturno con contexto largo en una única GPU.
- Asistente multimodal de análisis de imágenes y vídeo: las torres de visión y vídeo se mantienen en BF16, por lo que las capacidades de comprensión visual no se degradan respecto al modelo base.
- Coding agent con llamadas a herramientas: el modelo soporta tool calling y la edición de ficheros está validada; el cabezal MTP nativo mejora el rendimiento a `c=2..8` (hasta 404,5 t/s combinados en TP2), lo que encaja con un agente iterativo que emite muchas llamadas cortas.
- Servidor de razonamiento con contexto largo en una GPU de 32 GiB: con `vision-tower-placement: ram` se libera la torre de visión (852 MiB) y se alcanza 256k de contexto en una Radeon R9700, suficiente para resúmenes de documentos extensos o recuperación con needle a 34,5k.
- Motor de resúmenes y edición de ficheros con DFlash2: el draft DFlash2 (`n=7`) ofrece picos de 376,3 t/s a `b=1` y destaca en resumen y edición de ficheros, útil para pipelines que generan diff y resúmenes automáticos.
- Búsqueda semántica y RAG sobre corpus grandes: el modelo mantiene la coherencia hasta decenas de miles de tokens, por lo que puede resolver preguntas sobre documentos con contexto largo sin trocear en exceso.
- Despliegue en fleet de GPUs Radeon R9700 32 GiB en TP2: el perfil `m575-bf16lite-mtp` ocupa 46,54 GiB en disco y reproduce un 95,38 % del Top-1 de BF16 (KLD 0,0154), lo que permite servir el modelo con calidad casi BF16 en un par de tarjetas de gama profesional.
- Prototipado en 2x 32 GiB con máxima precisión: `m650-bf16trunk-bf16ple-mtp` alcanza KLD 0,0141 y 95,55 % de Top-1; ideal si el objetivo es evaluar el modelo antes de cuantizarlo más o comparar contra otros modelos en igualdad de condiciones.

## Benchmarks y rendimiento

Los datos disponibles se refieren exclusivamente a la comparación de cada contenedor frente al modelo base en BF16 en el conjunto `eval160_v2`:

| Contenedor | Top-1 vs BF16 (`eval160_v2`) | KLD medio (`eval160_v2`) | Decode `b=1` |
|---|---:|---:|---:|
| `m365-w4nlple-mtp` | 93,32 % (-2,33 pp) | 0,03306 | 224,8 t/s (TP1, 230 W) |
| `m575-bf16lite-mtp` | 95,38 % (-0,27 pp) | 0,01540 | 198,0 t/s (TP1, `vis=ram`, 230 W) |
| `m650-bf16lite-i8ple-mtp` | 95,48 % (-0,17 pp) | 0,01461 | 266,1 t/s (TP2, 230 W) |
| `m650-bf16trunk-bf16ple-mtp` | 95,55 % (-0,10 pp) | 0,01412 | no publicado en `info` (TP2, 64 GiB+ RAM) |

Rendimiento adicional citado por el autor:
- `m464-mtp` en TP2 con flags de máxima velocidad: 404,5 t/s combinados a 300 W y 378,5 t/s a 210 W; 991,8 t/s combinados a `c=8`.
- `m464-dflash2` en TP2 a 300 W: 376,3 t/s combinados a `b=1`.

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~30 GiB (perfil `m365-w4nlple-mtp`, 29,92 GiB en disco) hasta ~69 GiB (perfil `m650-bf16trunk-bf16ple-mtp`, 69,32 GiB en disco).
- RAM del host: entre ~20,3 GiB (perfiles `bf16lite`/`i8ple`) y ~39,1 GiB (perfil `bf16trunk`/`bf16ple`) para PLE y datos estáticos.
- GPU recomendadas explícitamente: Radeon R9700 de 32 GiB (ROCm/RDNA4). El perfil `m365-w4nlple-mtp` está pensado para una GPU de 24 GiB + 16 GiB de RAM.
- Configuración de producción: 2x R9700 32 GiB en TP2 para los perfiles `m650-bf16lite-i8ple-mtp` y `m650-bf16trunk-bf16ple-mtp`.
- Opciones de despliegue: Radiance 2.9.0+ con el plugin `radiance-ktq` (`ktq-2.9.0-r0.6.11+`). El autor ofrece configuraciones listas: `qwen4-35b-a3b-tp2.yaml` (default sin pérdida), `qwen4-35b-a3b-tp2-fast.yaml` (máxima velocidad) y `qwen4-35b-a3b-tp1.yaml` (una tarjeta de 32 GiB, 256k de contexto).
- Latencia y throughput: desde 198 t/s (TP1) hasta 404,5 t/s combinados (TP2 con flags de velocidad); 991,8 t/s a `c=8` en TP2 `m464`.

## Comparativa con modelos similares

No se dispone de datos en la información proporcionada para comparar con modelos similares (mismo tamaño y misma tarea, cuantización EXL3 sobre MoE multimodal).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/qwen4-35b-a3b-exl3` | 35B totales / ~3B activos | Hasta 1M (TP2) | Top-1 95,55 % vs BF16 (perfil top) | Apache 2.0 | Radiance + `radiance-ktq` |
| `Qwen/Qwen4-35B-A3B` (BF16) | 35B totales / ~3B activos | No disponible en la información proporcionada | Referencia (no disponible) | Apache 2.0 (según el autor de esta ficha) | No disponible |
| Alternativas cuantizadas de la misma categoría | — | — | — | — | — |

## Limitaciones y advertencias

- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la información proporcionada; en el modelo base es el esperable en un MoE de este tamaño.
- Idiomas soportados: no disponibles.
- Contexto: 256k en una GPU de 32 GiB (con `vis=ram`) y 1M en TP2; para contextos mayores se necesita TP más grande, no documentado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base también es Apache 2.0 según el autor de la ficha; conviene verificar las condiciones de la model card original en `Qwen/Qwen4-35B-A3B`.
- Restricción de plataforma: los contenedores `.rad` están diseñados para Radiance y el plugin `radiance-ktq`, con flags específicos de ROCm/RDNA4. No son cargables con llama.cpp, Ollama, vLLM ni TGI, y el uso en CUDA no está documentado.
- Requiere `radiance` 2.9.0+ y `radiance-ktq` 2.9.0-r0.6.11 o superior; versiones anteriores no cargan estos contenedores.
- Peso en disco elevado: 15 contenedores con tamaños entre ~29,9 GiB y ~69,3 GiB; el repo completo mide 1585,5 GB.
- El rendimiento publicado (224,8-404,5 t/s) se ha medido exclusivamente en GPUs AMD RDNA4; no hay datos de throughput en GPU NVIDIA.
- Indicar también que los contenedores han pasado la auditoría de planos binarios y los release gates del plugin, pero no se ha publicado una evaluación extrínseca independiente sobre benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Config TP2 sin pérdida: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2.yaml
- Config TP2 de máxima velocidad: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2-fast.yaml
- Config TP1 para una tarjeta de 32 GiB: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp1.yaml
- Draft DFlash2: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
