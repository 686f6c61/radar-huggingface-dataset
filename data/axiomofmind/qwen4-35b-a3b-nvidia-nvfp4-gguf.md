# axiomofmind/Qwen4-35B-A3B-NVIDIA-NVFP4-GGUF

## Resumen

`axiomofmind/Qwen4-35B-A3B-NVIDIA-NVFP4-GGUF` es una conversión comunitaria a formato GGUF del checkpoint cuantizado en NVFP4 publicado por NVIDIA (`nvidia/Qwen4-35B-A3B-NVFP4`), que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B` del equipo Qwen. El repositorio empaqueta tres artefactos: el modelo principal en W4A4 NVFP4 (44,3 GB), un proyector de visión en BF16 (0,9 GB) y un modelo borrador MTP en Q8_0 (2,0 GB) para decodificación especulativa.

El interés de esta ficha radica en que permite ejecutar un modelo MoE multimodal de Qwen4 con pesos calibrados NVFP4 directamente en `llama.cpp` con soporte de NVFP4, algo que hasta hace poco requería stacks propietarios de NVIDIA. La conversión preserva los pesos de expertos enrutados en NVFP4, la tabla de embeddings por capa en FP8 E4M3 y el resto de pesos en mayor precisión, según indica el autor.

Se trata de una conversión no oficial, sin respaldo de NVIDIA, Qwen, Unsloth ni del proyecto llama.cpp, y el autor declara explícitamente que no reclama ningún benchmark de calidad: solo se ha verificado la carga de los tres archivos y la aceptación de la decodificación especulativa MTP en Windows con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen), con cabezal MTP para decodificación especulativa |
| Parametros totales | 55.518.127.233 (metadatos del Hub; el nombre comercial indica 35B, probablemente parámetros activos) |
| Parametros activos | no disponible (el nombre del modelo sugiere 3B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | 262.144 tokens (configuración de ejemplo del autor, 256K) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados), FP8 E4M3 (tabla de embeddings por capa), BF16 (proyector de visión), Q8_0 (borrador MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal de tipo image-text-to-text, según el `pipeline_tag` del repositorio. El checkpoint de NVIDIA aplica Model Optimizer para cuantizar los pesos de los expertos enrutados a NVFP4 (4 bits en pesos y activaciones) con calibración, manteniendo la tabla de embeddings por capa en FP8 E4M3 y el resto de componentes en mayor precisión. El proyector de visión se conserva en BF16.

La conversión añade un modelo borrador MTP (multi-token prediction) en Q8_0 procedente de la release GGUF de Unsloth, que habilita decodificación especulativa en `llama.cpp` con `--spec-type draft-mtp`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones de atención (lineal, sliding window, etc.) más allá del contexto de 256K configurado en el ejemplo.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`, plantilla Jinja con `--jinja`).
- Comprensión de imágenes mediante el proyector `mmproj` en BF16 (pipeline image-text-to-text).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, sin detalles específicos en la información disponible.
- Decodificación especulativa con modelo borrador MTP (`--spec-type draft-mtp`, hasta 3 tokens borrador por paso en el ejemplo).
- Contexto largo de hasta 262.144 tokens con caché KV cuantizada en Q8_0.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- **Asistente conversacional multimodal en local**: cargando el modelo principal junto con `mmproj-Qwen4-35B-A3B-BF16.gguf` se pueden enviar imágenes y texto en la misma conversación, útil para prototipos de análisis de capturas, documentos escaneados o diagramas sin depender de APIs externas.
- **Procesamiento de documentos largos**: con 262.144 tokens de contexto y caché KV en Q8_0, el modelo puede ingerir contratos, informes o bases de código extensas en una sola pasada, algo relevante para resumen y extracción de información estructurada.
- **Generación de código asistida en estación de trabajo**: el formato GGUF con `llama-server` permite exponer una API compatible con OpenAI y conectarla a extensiones de editor; la decodificación especulativa MTP reduce la latencia percibida en completados cortos.
- **Pipelines de inferencia con presupuesto de VRAM ajustado**: la cuantización NVFP4 W4A4 reduce el peso de los expertos a 4 bits, y la opción `--override-tensor "per_layer_token_embd.weight=CPU"` permite mantener la tabla de embeddings en CPU mapeada en memoria, liberando VRAM para el resto del modelo.
- **Evaluación y benchmarking de cuantizaciones**: al ser una conversión directa del checkpoint NVFP4 de NVIDIA, sirve como referencia para comparar calidad y throughput frente a otras cuantizaciones GGUF (Q4_K_M, Q8_0) del mismo modelo base en `llama.cpp`.
- **Despliegue en servidor con `llama-server`**: el ejemplo del autor usa `--parallel 1`, `--flash-attn on` y `--load-mode mmap`, configuración adecuada para un servicio de un solo usuario con carga perezosa de pesos.
- **Investigación sobre decodificación especulativa MTP**: el borrador Q8_0 permite medir tasas de aceptación de tokens especulativos en distintos dominios sin necesidad de un segundo modelo draft independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ningún benchmark de calidad y que solo verificó la carga de los tres archivos, la generación de texto y la aceptación de la decodificación especulativa MTP en Windows con CUDA (build `12966` de llama.cpp, commit `8c5da94e7`).

## Requisitos de hardware

- **VRAM estimada**: el archivo principal ocupa 44,3 GB en disco; con `--gpu-layers all` y contexto de 256K con caché KV Q8_0, el consumo de VRAM supera con holgura los 48 GB, por lo que se recomienda GPU de 80 GB o repartir capas entre GPU y CPU. Reduciendo el contexto o manteniendo la tabla de embeddings en CPU (`--override-tensor "per_layer_token_embd.weight=CPU"`) el requisito baja, aunque no se proporcionan cifras exactas.
- **GPU recomendadas**: A100 80 GB, H100 80 GB o H200 para carga completa en GPU con contexto largo. En GPUs consumer de 24 GB (RTX 4090, RTX 3090) solo es viable con offload parcial de capas a CPU y contextos reducidos.
- **Cabe en consumer GPU**: no de forma completa; sí parcialmente con `--gpu-layers` ajustado y `--load-mode mmap`.
- **Opciones de despliegue**: `llama.cpp` (build con soporte NVFP4, probado con build 12966) y `llama-server`; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- **Latencia y throughput**: no disponible. La decodificación especulativa MTP con `--spec-draft-n-max 3` está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `axiomofmind/Qwen4-35B-A3B-NVIDIA-NVFP4-GGUF` | 55,5B totales (metadatos) | 262.144 (config. ejemplo) | NVFP4 W4A4 + FP8 + BF16 + Q8_0 (GGUF) | Apache 2.0 | Hugging Face, conversión comunitaria |
| `nvidia/Qwen4-35B-A3B-NVFP4` | no disponible | no disponible | NVFP4 (checkpoint Model Optimizer) | Apache 2.0 (heredada) | Hugging Face, oficial NVIDIA |
| `Qwen/Qwen4-35B-A3B` | no disponible | no disponible | BF16/FP16 (original) | Apache 2.0 | Hugging Face, oficial Qwen |
| `unsloth/Qwen4-35B-A3B-GGUF` | no disponible | no disponible | GGUF (incluye MTP Q8_0) | Apache 2.0 (heredada) | Hugging Face, comunidad Unsloth |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Conversión no oficial**: el autor declara que no está hecha ni respaldada por NVIDIA, Qwen, Unsloth ni el proyecto llama.cpp; para producción conviene validar la calidad frente al checkpoint original.
- **Sin benchmarks de calidad**: no hay evidencia publicada de que la cuantización NVFP4 W4A4 preserve la precisión del modelo base en tareas de razonamiento, código o visión.
- **Requisito de build específico**: necesita una versión de `llama.cpp` con soporte NVFP4 (probado con build 12966, commit `8c5da94e7`); builds antiguas no cargarán los pesos correctamente.
- **Huella de memoria elevada**: 44,3 GB de pesos principales más el proyector y el borrador MTP; el contexto de 256K con caché KV Q8_0 exige hardware de gama alta.
- **Idiomas no documentados**: la model card no lista idiomas soportados, por lo que el comportamiento multilingüe debe verificarse empíricamente.
- **Riesgo de alucinación**: inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique en esta conversión.
- **Licencia Apache 2.0**: permite uso comercial, pero se deben respetar los términos y avisos de los modelos upstream (Qwen, NVIDIA, Unsloth).
- **Tabla de embeddings por capa**: el propio ejemplo del autor la mantiene en CPU, lo que implica que parte de la inferencia depende de la memoria del sistema y del ancho de banda PCIe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axiomofmind/Qwen4-35B-A3B-NVIDIA-NVFP4-GGUF
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF de Unsloth (origen del MTP): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
