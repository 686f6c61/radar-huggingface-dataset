# Brooooooklyn/Qwen4-35B-A3B-NVFP4-MXFP8

## Resumen

Qwen4-35B-A3B-NVFP4-MXFP8 es una cuantización dinámica del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen (Alibaba). Esta versión, publicada por el usuario Brooooooklyn, combina dos formatos de cuantización de baja precisión (NVFP4 y MXFP8) para reducir el peso del checkpoint a 45,1 GB y permitir su ejecución en sistemas de memoria unificada con arquitectura NVIDIA Blackwell, concretamente DGX Spark y RTX Spark (sm_121), mediante el runtime mlx-node / Portato.

El modelo base Qwen4-35B-A3B emplea 256 expertos enrutados distribuidos en 40 capas, con atención QSA y capas GDN (probablemente una variante de atención lineal o híbrida), además de un tower de visión, lo que lo convierte en un modelo multimodal image-text-to-text. El checkpoint declara 55.447.825.043 parámetros totales en sus safetensors, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token; la discrepancia entre ambas cifras no está aclarada en la información disponible.

La relevancia de esta ficha radica en su enfoque práctico: demuestra una receta de cuantización mixta que preserva bit-exact los expertos enrutados en NVFP4 mientras cuantiza las proyecciones densas a MXFP8, manteniendo en BF16/FP32 las capas sensibles (vision tower, routers, normas, hyper-connections). Está pensada para desplegar un modelo MoE multimodal de gran tamaño en hardware de consumo profesional con memoria unificada, algo que con pesos BF16 sería inviable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA, capas GDN, hyper-connections, tower de visión y MTP inline; pipeline image-text-to-text |
| Parametros totales | 55.447.825.043 (según safetensors); la nomenclatura del modelo base indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token según la nomenclatura del modelo base (no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas E4M3) en expertos MoE enrutados; MXFP8 (E4M3 + UE8M0, group_size=32) en proyecciones densas, shared expert y lm_head; FP8 E4M3 en Per-Layer Embeddings; BF16/FP32 en vision tower, routers, embed_tokens, normas, hyper-connections, GDN a/b y conv, y MTP inline |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 45,1 GB) + tokenizer-compat/ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa a lo largo de 40 capas, combinando bloques de atención QSA con capas GDN (que incluyen proyecciones in_proj_qkv/z, out_proj y parámetros a/b/conv), hyper-connections y un tower de visión para entrada image-text-to-text. Incorpora además MTP (multi-token prediction) inline, lo que habilita decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

La innovación de esta versión es la receta de cuantización dinámica: los expertos MoE enrutados se conservan bit-exact en NVFP4 procedentes de RadixArk/Qwen4-35B-A3B-NVFP4, mientras que las proyecciones densas (QSA q/k/v/o, GDN in_proj_qkv/z y out_proj), el shared expert y el lm_head se cuantizan de BF16 a MXFP8 con group_size=32. Los Per-Layer Embeddings (PLE / Engram) se almacenan en FP8 E4M3 y se transmiten desde SSD o caché de páginas del sistema operativo. Las capas sensibles para la precisión y para la aceptación especulativa (vision tower, routers, embed_tokens, normas, hyper-connections, GDN a/b y conv, MTP inline) se mantienen sin cuantizar en BF16/FP32. El checkpoint se empareja automáticamente con RadixArk/Qwen4-35B-A3B-Dflash2 para decodificación especulativa, con una media de aproximadamente 2,9 tokens aceptados por ciclo, equivalente al modelo denso en BF16.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text gracias al tower de visión integrado.
- Procesamiento de imágenes junto con texto en una única ventana de contexto (pipeline image-text-to-text).
- Decodificación especulativa mediante MTP inline y el modelo auxiliar Dflash2, con aproximadamente 2,9 tokens aceptados por ciclo.
- Ejecución en memoria unificada con streaming de Per-Layer Embeddings desde SSD o caché de páginas, lo que reduce el working set activo a unos 23 GB.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark o RTX Spark: el checkpoint está optimizado para sm_121 y memoria unificada, con un working set activo de aproximadamente 23 GB, lo que permite ejecutar un MoE multimodal de gran tamaño en un único nodo de escritorio con arquitectura Blackwell.
- Asistencia multimodal sobre documentos: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en un mismo prompt.
- Prototipado de agentes con decodificación especulativa: el emparejamiento con Dflash2 y la preservación del MTP inline en BF16 permiten acelerar la generación en bucles de razonamiento multi-paso sin degradar la tasa de aceptación respecto al modelo denso en BF16.
- Inferencia con memoria limitada: gracias al streaming de PLE en FP8 desde SSD o caché de páginas, el modelo puede ejecutarse en sistemas donde el checkpoint completo de 45,1 GB no cabe íntegramente en memoria, manteniendo solo el conjunto activo residente.
- Evaluación de recetas de cuantización: sirve como referencia práctica para estudiar el impacto de combinar NVFP4 en expertos con MXFP8 en capas densas, comparando la calidad frente al modelo base BF16 y al checkpoint NVFP4 original.
- Investigación en arquitecturas MoE híbridas: la presencia de atención QSA, capas GDN y hyper-connections lo convierte en un banco de pruebas para estudiar el comportamiento de modelos híbridos bajo cuantización agresiva.
- Integración en pipelines mlx-node / Portato: el formato y los tags del repositorio indican compatibilidad directa con ese runtime, lo que facilita su uso en flujos de inferencia local sobre Apple Silicon o Blackwell según el soporte del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento aportado es la tasa de aceptación especulativa: aproximadamente 2,9 tokens aceptados por ciclo al emparejar con RadixArk/Qwen4-35B-A3B-Dflash2, valor que iguala al modelo denso en BF16.

## Requisitos de hardware

- VRAM / memoria estimada: working set activo de aproximadamente 23 GB en mlx-node con los PLE en FP8 transmitidos desde caché de páginas del sistema operativo; el checkpoint completo ocupa 45,1 GB en disco.
- GPU recomendadas: sistemas NVIDIA Blackwell de memoria unificada, específicamente DGX Spark y RTX Spark (sm_121). El formato NVFP4 requiere soporte de hardware Blackwell.
- GPU de consumo: no cabe esperar compatibilidad con GPUs consumer convencionales (RTX 4090, etc.) porque el formato NVFP4 y el target sm_121 están orientados a Blackwell con memoria unificada; no se dispone de información sobre otros backends.
- Opciones de despliegue: mlx-node / Portato es el runtime indicado por el autor. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles, salvo la tasa de aceptación especulativa de aproximadamente 2,9 tokens por ciclo con Dflash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MXFP8 (este) | 55.447.825.043 según safetensors | no disponible | NVFP4 + MXFP8 + FP8 + BF16 mixta | Apache 2.0 | Hugging Face, runtime mlx-node |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismos que el base | no disponible | NVFP4 en expertos, resto sin especificar | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B según nomenclatura | no disponible | BF16 | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face, modelo auxiliar para decodificación especulativa |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo entre estas variantes.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación muy reciente y sin validación comunitaria.
- La discrepancia entre el nombre "35B-A3B" y los 55.447.825.043 parámetros declarados en los safetensors no está explicada en la model card; conviene verificar la configuración real antes de dimensionar el despliegue.
- La cuantización NVFP4 en expertos y MXFP8 en capas densas puede introducir degradación de calidad frente al modelo BF16; no se aportan métricas de pérdida de precisión.
- El streaming de Per-Layer Embeddings desde SSD o caché de páginas hace que el rendimiento dependa fuertemente de la velocidad del almacenamiento y de la presión de memoria del sistema.
- El target sm_121 y el runtime mlx-node limitan la portabilidad: no hay información sobre compatibilidad con CUDA convencional, ROCm u otros backends.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni restricciones adicionales del modelo base más allá de la licencia Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del checkpoint NVFP4 de origen por si imponen requisitos adicionales.
- No se han publicado benchmarks que permitan avalar el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Brooooooklyn/Qwen4-35B-A3B-NVFP4-MXFP8
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo auxiliar para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime mlx-node: https://github.com/mlx-node/mlx-node
