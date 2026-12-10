# f0ld-dev/Qwen4-35B-A3B-UD-Q4_K_XL-qkvssm-Q6K-GGUF

## Resumen

Este repositorio contiene una recuantización no oficial del modelo Qwen4-35B-A3B, publicada por el usuario f0ld-dev bajo licencia Apache-2.0. Se trata de una modificación del cuantizado UD-Q4_K_XL de Unsloth en la que 90 tensores densos (las proyecciones `attn_qkv_gate`, `ssm_out` y `ssm_beta_alpha`) se recuantizan de q8_0 a q6_K con el objetivo de acelerar la generación de tokens en GPUs limitadas por ancho de banda de memoria, como iGPUs y APUs. El resto de tensores, incluidos todos los expertos, los embeddings, la capa de salida y la capa MTP, son copias idénticas byte a byte del archivo original de Unsloth.

El modelo base, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35 mil millones de parámetros nominales y 3 mil millones activos por token. Según los datos reales de safetensors del repositorio, el total de parámetros asciende a 56.376.690.560, lo que sugiere que el recuento nominal de 35B no refleja el total real de pesos almacenados. La arquitectura combina capas de atención con capas GDN (probablemente un mecanismo de estado recurrente o SSM) y utiliza 256 expertos de los que se activan 8 por token.

La relevancia de esta ficha radica en que ilustra una técnica de optimización práctica: el autor demuestra que las proyecciones densas, aunque representan solo el 7% del tamaño del archivo, suponen aproximadamente el 60% de los bytes leídos por token generado (1,86 de 3,10 GB). Recuantizar selectivamente esas proyecciones reduce el tamaño del archivo de 36,2 GB a 36,0 GB y mejora la velocidad de generación en un 7,6% en una Radeon 890M, con un coste de calidad medido en KLD muy contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GDN (atención + estado recurrente/SSM), 30 capas GDN y 10 capas de atención, más capa MTP |
| Parametros totales | 56.376.690.560 (según safetensors del repo); nominal 35B, 3B activos |
| Parametros activos | 3B (8 de 256 expertos por token) |
| Longitud de contexto | no disponible (se ha probado con prompts de 61k tokens) |
| Tipos de cuantizacion | GGUF Q4_K_XL con proyecciones densas en q6_K y resto en q8_0/q4_K; incluye mmproj-F16 para visión |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base Qwen suele ser multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de mezcla de expertos con 256 expertos y activación de 8 por token. La model card del repositorio de recuantización menciona 30 capas GDN (que parecen corresponder a un mecanismo de atención con estado recurrente o SSM, dado el nombre de tensores `ssm_out` y `ssm_beta_alpha`) y 10 capas de atención convencional. Incluye además una capa MTP (multi-token prediction) que puede usarse para decodificación especulativa. Los tensores `attn_qkv_gate` sugieren una proyección combinada de query, key, value y compuerta en las capas GDN.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El trabajo de este repositorio es exclusivamente de cuantización: no se ha reentrenado ni ajustado el modelo, solo se han recuantizado 90 tensores densos de q8_0 a q6_K mediante `llama-quantize --allow-requantize` y un archivo de tipos por tensor, sin matriz de importancia para esos tensores. La innovación técnica destacable es el análisis de sensibilidad por grupo de tensores: el autor mide el cambio de KLD para cada grupo y selecciona los dos más baratos en coste de calidad (`attn_qkv_gate` y `ssm_out`/`ssm_beta_alpha`), que aportan el 58% del ahorro posible de bytes con menos de un tercio del coste de calidad de recuantizar todo. Los tensores de hyper-conexiones (`hc_*`) se mantienen en q8_0 por ser los más sensibles por byte.

## Capacidades

- Generación de texto conversacional y de propósito general, con pipeline `text-generation`.
- Razonamiento multi-paso y modo de pensamiento (thinking), ya que la model card menciona pruebas con "thinking off" y etiquetas think en el modelo base.
- Generación de código: el autor evalúa el modelo con aproximadamente 600k caracteres de código fuente Rust y mide KLD específicamente sobre código.
- Procesamiento de imágenes: el repositorio incluye `mmproj-F16.gguf`, el proyector de visión de Unsloth sin modificar, por lo que la entrada de imágenes funciona igual que en el original.
- Recuperación de información en contextos largos: se ha verificado la recuperación de 6 hechos en un prompt de 61k tokens con resultado 6/6.
- Decodificación especulativa mediante la capa MTP (multi-token prediction), con hasta 2 tokens borrador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada, aunque el modelo base Qwen suele incluirlo.
- Capacidades multilingües: no disponible en detalle; el modelo base Qwen es habitualmente multilingüe, pero no se confirma en esta ficha.

## Casos de uso

- Inferencia en iGPUs y APUs: el recuantizado está diseñado específicamente para GPUs limitadas por ancho de banda de memoria, como la Radeon 890M (RDNA3.5) con LPDDR5X a ~120 GB/s. En este escenario se obtiene un 7,6% más de velocidad de generación (19,90 frente a 18,49 tok/s en tg128), lo que lo hace adecuado para portátiles y mini-PCs sin GPU dedicada.
- Asistentes conversacionales locales: el modelo puede gestionar conversaciones multi-turno con contexto largo, como demuestra la prueba de recuperación de 6 hechos en 61k tokens, adecuado para chatbots de escritorio que necesitan recordar información de documentos extensos.
- Generación de código en local: con un rendimiento medido sobre código Rust y un KLD de 0,0134 frente a Q8_0, es viable para autocompletado y generación de código en entornos de desarrollo sin conexión, integrable en llama.cpp o llama-server.
- Análisis de documentos con imágenes: gracias al proyector de visión mmproj-F16 incluido, puede procesar capturas, diagramas o documentos escaneados junto con texto, útil para extracción de información de PDFs y herramientas de accesibilidad.
- Decodificación especulativa en producción: la capa MTP permite usar `llama-server --spec-type draft-mtp --spec-draft-n-max 2`, alcanzando 26,6-27,3 tok/s en la Radeon 890M, lo que mejora la latencia en aplicaciones interactivas.
- Prototipado e investigación de cuantización: el repositorio documenta meticulosamente el método (KLD por grupo de tensores, comandos de llama-quantize, hashes SHA256), por lo que sirve como referencia reproducible para estudiar el compromiso entre tamaño, velocidad y calidad en cuantizaciones GGUF.
- Despliegue en entornos con restricciones de memoria: con 36,0 GB en un solo archivo (frente a 36,2 GB en dos partes del original), simplifica la gestión de archivos y reduce ligeramente los requisitos de almacenamiento.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre una Radeon 890M (Ryzen AI 9 HX 370, LPDDR5X ~120 GB/s, Vulkan RADV, llama.cpp b13005). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | UD-Q4_K_XL original | Este archivo |
|---|---|---|
| Generación de tokens, tg128 (tok/s) | 18,49 | 19,90 (+7,6%) |
| Con MTP, 2 tokens borrador (tok/s) | 25,8-26,0 | 26,6-27,3 |
| KLD vs Q8_0, código | 0,0122 | 0,0134 |
| KLD vs Q8_0, prosa | 0,0142 | 0,0151 |
| Mismo token top vs Q8_0, código | 97,64% | 97,57% |
| Mismo token top vs Q8_0, prosa | 96,17% | 96,19% |
| Recuperación, 6 hechos en 61k tokens | 6/6 | 6/6, respuesta idéntica |
| Tamaño de archivo | 36,2 GB (2 partes) | 36,0 GB (1 archivo) |

Como referencia de escala, el autor indica que cambiar solo el micro-batch del modelo original (`-ub 1024` frente a `2048`) produce un KLD de ~0,0068 en los mismos textos, lo que sitúa el coste de calidad de este recuantizado en un orden de magnitud comparable.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 36,0 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o memoria unificada) para cargar el modelo completo en GPU. Con offload parcial a CPU se puede reducir el requisito, a costa de velocidad.
- GPU recomendadas: el autor mide en una Radeon 890M (iGPU RDNA3.5, gfx1150) con memoria unificada LPDDR5X. Para GPUs dedicadas se requieren al menos 40-48 GB de VRAM (A100 40GB/80GB, H100, RTX A6000) para carga completa; en GPUs de consumo como RTX 4090 (24 GB) no cabe completo y requeriría offload.
- Cabe en consumer GPU: no de forma completa en GPUs de consumo actuales de 24 GB o menos; sí en iGPUs/APUs con memoria unificada de 64 GB o más, que es el objetivo del autor.
- Opciones de despliegue: llama.cpp (llama-bench, llama-server, llama-perplexity), y por compatibilidad GGUF también Ollama y otros frontends basados en llama.cpp. El repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput: 19,90 tok/s en generación (tg128) y 26,6-27,3 tok/s con MTP en la Radeon 890M. El autor advierte que en GPUs no limitadas por ancho de banda de memoria la mejora de velocidad es menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B UD-Q4_K_XL qkvssm) | 56,4B totales, 3B activos | no disponible | Apache-2.0 | GGUF | Recuantización selectiva para iGPUs; 19,90 tok/s en Radeon 890M |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 35B nominales, 3B activos | no disponible | Apache-2.0 | GGUF | Original de Unsloth, optimizado para calidad por tamaño; 18,49 tok/s en la misma GPU |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | Apache-2.0 | safetensors | Modelo original del equipo Qwen, referencia de calidad (BF16) |

No se dispone de datos de benchmarks estándar para comparar el rendimiento de razonamiento o código con modelos de otras familias; la comparación disponible se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una recuantización no oficial: no está publicada por el equipo Qwen ni por Unsloth, y el autor lo indica explícitamente.
- Pérdida de calidad medible: el KLD frente a Q8_0 aumenta de 0,0122 a 0,0134 en código y de 0,0142 a 0,0151 en prosa; el porcentaje de mismo token top baja ligeramente en código (97,64% a 97,57%), aunque sube mínimamente en prosa.
- Las mediciones se realizaron en una sola GPU (Radeon 890M) y con dos textos (código Rust y documentación técnica en inglés); no son extrapolables a otros dominios ni a otros idiomas.
- La referencia de calidad es Q8_0, no BF16, por lo que todos los valores de KLD son ligeramente bajos; la comparación entre archivos no se ve afectada según el autor.
- La mejora de velocidad es menor en GPUs no limitadas por ancho de banda de memoria; el beneficio está pensado para iGPUs y APUs.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo en la model card.
- Idiomas soportados: no disponible; la model card no detalla la cobertura lingüística, y las pruebas se hicieron con textos en inglés y código.
- Licencia Apache-2.0 permite uso comercial, pero al ser una modificación no oficial conviene verificar la procedencia y los hashes SHA256 incluidos en el repositorio antes de usarla en producción.
- El requisito de memoria (36 GB) limita su despliegue a equipos con memoria unificada amplia o GPUs de datacenter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/f0ld-dev/Qwen4-35B-A3B-UD-Q4_K_XL-qkvssm-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp (repositorio del motor de inferencia): https://github.com/ggml-org/llama.cpp
