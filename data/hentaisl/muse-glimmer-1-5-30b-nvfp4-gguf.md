# HentaiSL/Muse-Glimmer-1.5-30B-NVFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-GGUF es una conversión a formato GGUF de los pesos NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario HentaiSL en Hugging Face. El modelo original es un image-text-to-text (visión y lenguaje) de aproximadamente 27.854.794.813 parámetros (etiquetado como 30B), cuantizado nativamente en NVFP4 mediante ModelOpt y orientado a inferencia con llama.cpp en GPUs Blackwell (sm_120) con soporte de NVFP4.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~28B parámetros en un único archivo de 16,40 GiB (o 14,61 GiB en la variante Compact), manteniendo los pesos NVFP4 nativos del backbone y del lm_head. Según la model card, la precisión resultante se sitúa entre Q4_K y Q5_K, con un prefill notablemente más rápido que cuantizaciones Q4_K de tamaño similar en hardware Blackwell. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.813 (~27,85B, etiquetado 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 nativo (417 tensores backbone + lm_head), F32 (886 tensores), BF16 token_embd (estándar) o Q4_K token_embd (Compact); proyector de visión INT4 opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `general.file_type = 39 (MOSTLY_NVFP4)` |
| Tamano del repo | 35,0 GB |
| Descargas | 1.238 |
| Likes | 0 |
| Pipeline | image-text-to-text |
| Libreria | gguf |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original (tipo de atención, número de capas, dimensión oculta ni composición del dataset de entrenamiento). Lo que sí se documenta es el proceso de conversión: los pesos de origen son `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (cuantizados con ModelOpt NVFP4) y se convirtieron con `convert_hf_to_gguf.py` de llama.cpp aplicando parches para el unpermute de RoPE en Q/K de los pesos NVFP4, la síntesis de QK-norm a partir de `qk_scale_factor` y la dequantización del embedding.

La innovación técnica destacable es la preservación de los pesos y escalas NVFP4 nativos en el GGUF, en lugar de recuantizar a Q4_K. El modelo incluye un proyector de visión opcional (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`, 1,55 GiB, INT4) procedente de `meta-models/Muse-Glimmer-1.5-30B-GGUF` para entrada de imágenes. La variante Compact solo cuantiza `token_embd` de BF16 a Q4_K; los otros 1303 tensores (backbone, lm_head, escalas y normas) son idénticos byte a byte a la versión estándar.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el proyector de visión INT4 opcional.
- Razonamiento y generación de código: no documentado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo thinking, audio u otras capacidades especiales: no disponible.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede mantener diálogos con entrada de imagen y texto usando el proyector INT4, desplegado con llama.cpp en una GPU Blackwell de consumo o profesional.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o documentos escaneados combinando el proyector de visión con la generación de texto del backbone.
- Inferencia en estación de trabajo con VRAM limitada: la variante Compact (14,61 GiB) permite cargar el modelo en GPUs de 16-24 GB, dejando margen para el contexto y el proyector de visión.
- Servicio de chat autoalojado: al ser compatible con endpoints y con llama.cpp, puede exponerse tras una API compatible con OpenAI para aplicaciones internas.
- Prototipado de aplicaciones visión-lenguaje: útil para evaluar pipelines image-text-to-text antes de invertir en hardware o modelos mayores, gracias a la licencia Apache-2.0.
- Despliegue en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial sin restricciones adicionales documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que la precisión se estima entre Q4_K y Q5_K, que el prefill es significativamente más rápido que cuantizaciones Q4_K similares en GPUs Blackwell con soporte NVFP4, y que la velocidad de decode es aproximadamente la misma.

## Requisitos de hardware

- VRAM estimada: ~16,4 GiB para la versión estándar y ~14,6 GiB para Compact (el `token_embd` de Compact se mantiene en CPU por defecto en llama.cpp, por lo que el ahorro es de RAM/disco, no de VRAM). Añadir ~1,55 GiB si se usa el proyector de visión INT4.
- GPU recomendadas: Blackwell (sm_120) con soporte NVFP4 para aprovechar el prefill acelerado; el modelo puede ejecutarse en otras GPUs mediante llama.cpp, aunque sin la ventaja NVFP4.
- GPU de consumo: cabe en GPUs de 24 GB (p. ej. RTX 4090) en versión estándar o Compact; en 16 GB solo con la variante Compact y contexto reducido.
- Opciones de despliegue: llama.cpp (builds con soporte NVFP4), endpoints compatibles; vLLM, Ollama o TGI no están documentados para este GGUF.
- Latencia y throughput: no disponibles en cifras concretas; solo la comparación cualitativa de prefill/decode frente a Q4_K.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; aplica el riesgo habitual de modelos generativos de ~28B.
- Limitaciones de contexto e idioma: longitud de contexto e idiomas soportados no disponibles.
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales documentadas; el autor del GGUF no añade condiciones adicionales.
- Requiere builds de llama.cpp con soporte NVFP4 para aprovechar el formato; en hardware no Blackwell el rendimiento puede degradarse respecto a cuantizaciones estándar.
- La variante Compact no reduce VRAM (solo RAM/disco) porque llama.cpp mantiene `token_embd` en CPU por defecto.
- El proyector de visión es opcional y debe cargarse aparte para entrada de imágenes.
- El repositorio tiene 0 likes y 1.238 descargas; es una conversión de terceros, no oficial de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/HentaiSL/Muse-Glimmer-1.5-30B-NVFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Proyector de visión: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
