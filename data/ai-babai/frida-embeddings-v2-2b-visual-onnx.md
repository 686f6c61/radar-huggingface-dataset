# ai-babai/FRIDA-Embeddings-V2-2B-visual-onnx

## Resumen

FRIDA-Embeddings-V2-2B-visual-onnx es una exportación a ONNX del modelo multimodal de recuperación de documentos visuales FRIDA-Embeddings-V2-2B, desarrollado originalmente por ai-forever y convertido a formato ONNX por el usuario ai-babai. El modelo resuelve la tarea de recuperación de información sobre documentos que combinan texto e imágenes (páginas escaneadas, capturas, fotografías de documentos), generando embeddings densos y multivector para búsqueda semántica. Es relevante porque permite desplegar un modelo de 2B parámetros con capacidad visual en entornos de producción basados en ONNX Runtime, con paridad numérica verificada frente a la implementación original en PyTorch.

La arquitectura se basa en Qwen3.5 con ruta de visión, e incorpora dos cabezas de recuperación: una densa de 2048 dimensiones y otra multivector de interacción tardía (late-interaction) con 128 dimensiones por token, apta para scoring MaxSim. El export mantiene los pesos en FP32 y separa el grafo de texto y el de imagen, compartiendo un fichero de parámetros externos. Soporta ruso e inglés, y su licencia MIT (con aviso Apache 2.0 heredado de Qwen) facilita el uso comercial.

La conversión se ha validado con ONNX Runtime 1.32.0 en FP32, con cosenos mínimos de 0,99999999 para embeddings densos y 0,99998583 a nivel de token en Apple M4 Pro, y de 0,999472 en NVIDIA A40 para el coseno de token. El repo ocupa 8,9 GB y está pensado para reproducibilidad y validación numérica más que para despliegues de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con ruta de visión y doble cabeza de recuperación (densa + late-interaction) |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (export oficial); no se documentan otras cuantizaciones |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT (incluye aviso Apache 2.0 de Qwen) |
| Formato de pesos | ONNX (text.onnx, image.onnx, weights.data externo) |

## Arquitectura y entrenamiento

El modelo base FRIDA-Embeddings-V2-2B emplea una arquitectura Qwen3.5 con torre de visión y dos cabezas de salida: una proyección densa a 2048 dimensiones y una representación multivector de 128 dimensiones por token para interacción tardía. La exportación ONNX conserva ambas rutas en FP32 y separa el procesamiento de texto (`input_ids`, `attention_mask` int64 de forma `[1, S]`) del de imagen (añade `pixel_values` float32 `[P, 1536]` e `image_grid_thw` int64 `[1, 3]`). Ambos grafos comparten `weights.data` y devuelven `sentence_embedding` `[1, 2048]` y `multivector_embeddings` `[1, S, 128]`, con dimensiones de secuencia y parches dinámicas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card remite al checkpoint original de ai-forever para detalles de entrenamiento y evaluación. La innovación técnica destacable de esta versión es la exportación ONNX con paridad numérica verificada: en Apple M4 Pro se obtuvo un coseno mínimo de 0,99999999 para embeddings densos y 0,99998583 por token; en NVIDIA A40 con ONNX Runtime GPU 1.32.0 (CUDA 13) el coseno mínimo por token fue de 0,999472, desactivando TF32 en ambos runtimes. El adaptador de FastEmbed valida un límite de 2048 parches de visión antes de reservar el tensor.

## Capacidades

- Recuperación de documentos visuales: genera embeddings de páginas escaneadas, fotografías de documentos y capturas con texto e imagen.
- Embeddings densos de 2048 dimensiones para búsqueda semántica vectorial clásica.
- Embeddings multivector de 128 dimensiones por token para scoring MaxSim (late-interaction), útil para reranking fino.
- Procesamiento de una imagen fija o un texto por invocación.
- Soporte multilingüe para ruso e inglés.
- Integración con FastEmbed mediante el identificador `frida-embeddings-v2-2b`.
- No se documentan tool calling, function calling, modo agente ni multi-step reasoning en la información disponible.
- No se documentan capacidades de audio ni modo thinking.

## Casos de uso

- Búsqueda semántica sobre archivos escaneados: indexar páginas de PDF convertidas a imagen y recuperar fragmentos relevantes mediante embeddings densos de 2048 dimensiones, adecuado para digitalización de fondos documentales en ruso e inglés.
- Reranking con MaxSim: usar los multivectores de 128 dimensiones por token para reordenar los candidatos recuperados por la cabeza densa, mejorando la precisión en consultas largas o con terminología específica.
- Recuperación multimodal en bases de conocimiento corporativas: indexar capturas de pantalla, diagramas y documentos mixtos, ya que el grafo de imagen procesa `pixel_values` e `image_grid_thw` de forma nativa.
- Digitalización de archivos históricos o administrativos: el soporte de ruso y la ruta visual permiten procesar documentos sin OCR previo, reduciendo errores de transcripción en tipografías degradadas.
- Integración en pipelines ONNX Runtime: desplegar en infraestructura existente basada en ONNX Runtime con CUDA o CPU, evitando dependencias de PyTorch en producción.
- Búsqueda en aplicaciones de gestión documental: el adaptador de FastEmbed facilita incorporar el modelo a servicios de búsqueda con una API sencilla y control del límite de 2048 parches por imagen.
- Validación y auditoría de sistemas de recuperación: al mantener paridad numérica con el checkpoint original en FP32, sirve como referencia para verificar implementaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comprobaciones de paridad numérica y de recuperación (smoke tests), no métricas de calidad tipo MMLU, HumanEval o GSM8K, que por otra parte no aplican a un modelo de embeddings.

| Prueba | Entorno | Resultado |
|---|---|---|
| Coseno mínimo, embeddings densos | Apple M4 Pro, ONNX Runtime 1.32.0 FP32 | 0,99999999 |
| Coseno mínimo por token | Apple M4 Pro, ONNX Runtime 1.32.0 FP32 | 0,99998583 |
| Diferencia escalar máxima por token | Apple M4 Pro | 0,0012172 |
| Coseno mínimo por token | NVIDIA A40, ONNX Runtime GPU 1.32.0 (CUDA 13), TF32 desactivado | 0,999472 |
| Coincidencia de rankings denso y MaxSim | 3 consultas sobre 5 páginas | coincidencia total |
| Latencia en caliente (páginas de 266 tokens) | NVIDIA A40, mediana de 3 repeticiones | 2,94–3,51 s |
| Memoria de dispositivo en validación | NVIDIA A40 (referencia + adaptador) | 16.959 MiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,9 GB en FP32; en la validación con A40 el uso conjunto de referencia y adaptador alcanzó 16.959 MiB, por lo que se recomienda al menos 16 GB de VRAM para cargar ambos grafos y trabajar con margen.
- GPU recomendadas: NVIDIA A40 (validada), A100, H100 para producción; RTX 4090 (24 GB) es viable para FP32 con una sola imagen o texto por invocación.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 16 GB o más; en GPUs de 8-12 GB no se garantiza la carga completa de ambos grafos en FP32.
- Opciones de despliegue: ONNX Runtime (CPU y GPU con CUDAExecutionProvider), FastEmbed con el identificador `frida-embeddings-v2-2b`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: mediana en caliente de 2,94–3,51 s por página de 266 tokens en A40 con 3 repeticiones; no se reporta throughput agregado.
- Nota de configuración: para reproducir la paridad con PyTorch hay que pasar `providers=[("CUDAExecutionProvider", {"use_tf32": "0"})]` al constructor de FastEmbed, ya que el ajuste por defecto de TF32 no alcanza el umbral de paridad por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-visual-onnx | 2B | no disponible | ru, en | MIT | ONNX | Export FP32 con paridad verificada; un ítem por invocación |
| ai-forever/FRIDA-Embeddings-V2-2B | 2B | no disponible | ru, en | MIT | PyTorch (safetensors) | Checkpoint original; referencia de entrenamiento y evaluación |
| Otros modelos de retrieval visual | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo procesa un texto o una imagen fija por invocación; no está pensado para lotes grandes en una sola llamada.
- Límite de 2048 parches de visión impuesto por el adaptador de FastEmbed; imágenes de mayor resolución deben redimensionarse o particionarse.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en castellano no está documentado.
- El export es FP32 y está orientado a reproducibilidad y validación numérica, no a minimizar latencia; no se ofrecen versiones cuantizadas.
- Riesgo de alucinación en la descripción de contenido visual no verificable; conviene validar los resultados de recuperación en dominios críticos.
- No se documentan sesgos conocidos del modelo base ni evaluaciones de robustez frente a documentos degradados.
- La licencia MIT se acompaña del aviso Apache 2.0 de Qwen, incluido como `LICENSE-Qwen`; conviene revisar ambas antes de uso comercial.
- El uso de TF32 por defecto en ONNX Runtime GPU rompe la paridad por token; hay que desactivarlo explícitamente.
- La ejecución en CUDA puede recurrir a kernels de CPU para algunas operaciones, con impacto en latencia.
- El modelo tiene pocas descargas (57) y ningún like en el momento de la consulta, lo que sugiere adopción limitada y poca validación comunitaria.

## Enlaces

- [Hugging Face: ai-babai/FRIDA-Embeddings-V2-2B-visual-onnx](https://huggingface.co/ai-babai/FRIDA-Embeddings-V2-2B-visual-onnx)
- [Modelo base: ai-forever/FRIDA-Embeddings-V2-2B](https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B)
- [Repositorio del exportador y procedencia](https://github.com/ai-babai/frida-visual-onnx)
- [Benchmarks de recuperación de texto, página y foto en ruso con rankings por consulta](https://github.com/ai-babai/frida-visual-onnx/tree/dad58000de00baebc6c5cc63effdee0defa4d47e/benchmarks)
- [Adaptador de FastEmbed y guía de uso](https://github.com/ai-babai/fastembed/blob/3d9c95173cdaa9008f3f501d0801ccb8ad6a3d6d/docs/examples/FRIDA_V2.md)
