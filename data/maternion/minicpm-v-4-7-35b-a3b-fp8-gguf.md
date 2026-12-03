# maternion/MiniCPM-V-4.7-35B-A3B-FP8-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-FP8-GGUF es una conversión no oficial a formato GGUF del checkpoint FP8 oficial de MiniCPM-V 4.7 35B-A3B, un modelo multimodal image-text-to-text desarrollado por OpenBMB. La conversión, realizada por el usuario independiente maternion, preserva los pesos cuantizados originales en FP8 (F8_E4M3) sin descomprimirlos, manteniendo las escalas por canal de salida tal y como se publicaron. Está pensada para su uso con llama.cpp y su CLI multimodal `llama-mtmd-cli`.

El modelo combina una torre de texto basada en Qwen3.5 con una torre de visión y un proyector multimodal. La torre de texto emplea una arquitectura híbrida que mezcla atención completa con atención lineal (SSM) y una capa MoE con 120 proyecciones de expertos empaquetadas. El checkpoint base tiene 34.691.459.712 parámetros totales, con aproximadamente 3B activos por token según la nomenclatura A3B.

Su relevancia radica en que permite ejecutar un modelo multimodal de 35B con pesos FP8 preservados sobre llama.cpp en CPU, CUDA/HIP, Metal y Vulkan, algo que hasta la build b12818 de llama.cpp no era posible porque las escalas por canal se descartaban tras el reordenamiento de cabezas V y el modelo caía a BF16 (69,4 GB). Esta conversión mantiene los 160 tensores F8_E4M3 y reduce el fichero principal a 37,02 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa y atención lineal (SSM); torre de texto Qwen3.5 con capas MoE; torre de visión y proyector multimodal |
| Parametros totales | 34.691.459.712 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 4096` y `-c 8192`, sin especificar el máximo) |
| Tipos de cuantizacion | FP8 (F8_E4M3) con escalas por canal de salida; BF16 y F32 en tensores no cuantizados; proyector en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados para modelo principal, proyector y draft especulativo |

## Arquitectura y entrenamiento

La torre de texto reutiliza Qwen3.5 y combina atención completa con atención lineal (SSM). El checkpoint original cuantiza 160 proyecciones: 120 corresponden a expertos MoE empaquetados (gate, up, down, con una fila de escala por experto) y 40 a proyecciones de atención completa (q, k, v, o). El resto de tensores —atención lineal, embeddings, normas y sesgos— permanecen en BF16 o F32 tal y como se publicaron. La torre de visión y el proyector no están cuantizados en el checkpoint, por lo que el proyector solo contiene tensores BF16 y F32.

La conversión se realizó con `convert_hf_to_gguf.py` sobre el checkpoint `openbmb/MiniCPM-V-4.7-35B-A3B-FP8` (compressed-tensors, `float-quantized`, estrategia `channel`, 8 bits, sin escalas de bloque). El detalle técnico clave es que Qwen3.5 reordena los pesos de atención lineal por cabeza V para el broadcast de ggml; llama.cpp estándar rechazaba las escalas por canal tras ese reordenamiento y caía a BF16. El autor aplicó un `_transform_fp8_scale` local que reordena también las escalas, preservando los 160 tensores FP8. No se aplicó recuantización, imatrix ni pérdida adicional. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre la torre Qwen3.5.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text).
- Conversación multi-turno (tag `conversational` en el repo).
- Inferencia con decodificación especulativa mediante el draft oficial DSpark, cargable con `-md`.
- Ejecución en CPU, CUDA/HIP (ROCm), Metal y Vulkan con aplicación de escalas FP8.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, thinking mode o audio: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local: usar `llama-mtmd-cli` con `--image` y el proyector Q8_0 para generar descripciones o responder preguntas sobre fotografías sin depender de servicios en la nube, gracias a la torre de visión incluida en el `mmproj`.
- Asistente multimodal en estación de trabajo con GPU de consumo: al no caber completo en 16 GB de VRAM, se puede ejecutar con `-ngl` parcial y el resto en CPU mediante `mmap`, adecuado para prototipos y demos.
- Procesamiento por lotes de documentos escaneados: el modelo acepta imagen y texto, por lo que puede extraer y resumir información de capturas o páginas renderizadas en pipelines offline.
- Despliegue en servidores con aceleradores AMD: la build de llama.cpp con `-DGGML_HIP=ON` aplica las escalas FP8 en ROCm, lo que permite servir el modelo en hardware Instinct sin recompresión.
- Inferencia acelerada con draft especulativo: cargar `dspark-MiniCPM-V-4.7-35B-A3B-BF16.gguf` con `-md` reduce la latencia en generación de texto largo al usar decodificación especulativa.
- Experimentación en investigación sobre cuantización FP8: el repo documenta la preservación de escalas por canal y el reordenamiento de cabezas V, útil como referencia para convertir otros checkpoints compressed-tensors a GGUF.
- Evaluación de modelos MoE multimodales en entornos con poca VRAM: al requerir aproximadamente 37 GB de memoria o page cache, se puede montar en máquinas con 64 GB de RAM y GPU modesta usando `mmap`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero principal ocupa 37,02 GB y necesita aproximadamente 37 GB de memoria o un page cache `mmap` grande; no cabe completo en una GPU de 16 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte CUDA/HIP (ROCm), Metal y Vulkan. Por tamaño, encaja en A100 80 GB, H100, o GPUs de 48 GB o más para carga completa.
- GPU de consumo: no cabe entero en RTX 4090 (24 GB) ni en GPUs de 16 GB; requiere descarga parcial a CPU con `-ngl` reducido.
- Opciones de despliegue: llama.cpp build b12818 o superior (commit `a38695013`), con `llama-mtmd-cli` para multimodal y `llama-cli` para texto. El soporte Vulkan FP8 requiere la PR #29791 (commit `779b413a6`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| maternion/MiniCPM-V-4.7-35B-A3B-FP8-GGUF | 34,7B (aproximadamente 3B activos) | no disponible | GGUF FP8 preservado | Apache 2.0 | Conversión no oficial; requiere llama.cpp b12818+ |
| openbmb/MiniCPM-V-4.7-35B-A3B-gguf | 34,7B (aproximadamente 3B activos) | no disponible | GGUF F16 (69,4 GB) e IQ/Q | Apache 2.0 | Conversión oficial; mayor tamaño en F16 |
| openbmb/MiniCPM-V-4.7-35B-A3B-FP8 | 34,7B (aproximadamente 3B activos) | no disponible | Safetensors compressed-tensors FP8 | Apache 2.0 | Checkpoint original; requiere otro runtime |
| openbmb/MiniCPM-V-4.7-35B-A3B | 34,7B (aproximadamente 3B activos) | no disponible | Safetensors BF16 | Apache 2.0 | Pesos completos sin cuantizar |

## Limitaciones y advertencias

- Conversión no oficial e independiente: no está afiliada ni respaldada por OpenBMB.
- Requiere llama.cpp build b12818 o superior; las builds hasta b12816 rechazan los tipos o cargan sin escalas, produciendo resultados incorrectos.
- El modelo completo no cabe en GPUs de 16 GB; requiere aproximadamente 37 GB de memoria o page cache `mmap`.
- El proyector multimodal no tiene versión FP8; solo BF16 o Q8_0, y 27 tensores del proyector Q8_0 permanecen en F16 por longitud de fila no múltiplo de 32.
- El draft DSpark es un modelo separado y no está fusionado en el fichero principal.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar la procedencia y los términos del checkpoint base antes de producción.
- En la build indicada, `-no-cnv` no existe; debe usarse `-st` / `--single-turn` para una sola interacción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/MiniCPM-V-4.7-35B-A3B-FP8-GGUF
- Modelo base FP8: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-FP8
- Modelo original BF16: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-gguf
- Draft especulativo: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de soporte FP8: https://github.com/ggml-org/llama.cpp/commit/a38695013
- PR de escalas FP8/NVFP4: https://github.com/ggml-org/llama.cpp/pull/28898
- PR de Vulkan FP8: https://github.com/ggml-org/llama.cpp/pull/29791
- Commit Vulkan FP8: https://github.com/ggml-org/llama.cpp/commit/779b413a6
