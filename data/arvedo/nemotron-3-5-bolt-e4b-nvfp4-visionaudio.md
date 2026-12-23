# arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio

## Resumen
Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio es una cuantización de 4 bits (NVFP4, esquema W4A4) del modelo multimodal nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, publicada por el usuario arvedo. El modelo base es un derivado post-entrenado de google/gemma-4-E4B-it, con arquitectura de tipo transformer y capacidad omni-modal (texto, imagen y audio), ventana de contexto de 128k y soporte para seis idiomas. Esta versión cuantizada reduce el checkpoint de 14,89 GiB en BF16 a 5,92 GiB (6,35 GB), manteniendo, según el autor, el 99,01 % del rendimiento del modelo original en 16 suites compartidas.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de contexto largo en GPUs NVIDIA Blackwell y Rubin con requisitos de VRAM muy reducidos, algo crítico para despliegues en producción con vLLM. El autor ofrece además variantes low-memory (4,73 GiB) y GGUF para llama.cpp y entornos móviles, ampliando el abanico de hardware compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión y audio), derivado de google/gemma-4-E4B-it y post-entrenado como NVIDIA-Nemotron-3.5-Bolt-E4B |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado; se mencionan 3,49B parámetros en las tablas de embedding Token y PLE) |
| Parametros activos | No disponible |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en capas transformer; MXFP8 (E4M3 + escalas E8M0 por bloques de 32) en encoders de visión y audio; FP8 en embeddings (edición estándar); variante low-memory con PLE en NVFP4 y lm_head FP8; GGUF (Q8_0 / IQ4_NL) en repo hermano |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es), italiano (it), japonés (ja) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (vLLM) y GGUF en repositorio hermano |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de la familia Nemotron 3.5 Bolt, post-entrenado a partir de google/gemma-4-E4B-it. La cuantización se ha realizado con NVIDIA ModelOpt sobre el checkpoint BF16 de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, aplicando NVFP4 en las capas transformer con calibración a 128k de contexto y MXFP8 en los encoders de visión y audio. Las tablas de embedding Token y Per-Layer Embedding (PLE), de 3,49B parámetros con forma [262144, 13312], se almacenan en FP8 en la edición estándar y en NVFP4 en la edición low-memory.

El autor indica que la versión v2 mejora sobre la v1 (legacy) en +1,15 pp en 18 suites compartidas, con mejoras destacadas de +5,90 pp en instrucciones en alemán, +5,62 pp en MathArena y +3,50 pp en contexto largo de 128K. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades
- Generación de texto y razonamiento multimodal (entrada image-text-to-text).
- Comprensión de imágenes y audio (capacidades de visión y audio restauradas en esta cuantización).
- Procesamiento de contexto largo: ventana de 128k tokens.
- Soporte multilingüe en seis idiomas: inglés, alemán, francés, español, italiano y japonés.
- Conversación multi-turno (pipeline "conversational").
- Generación acelerada en contexto largo: el autor reporta 2x más velocidad en vLLM gracias a DFlash (decodificación especulativa, n=7).
- Compatibilidad con despliegue en vLLM, llama.cpp y entornos móviles mediante la variante GGUF.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes o audio adjuntos (capturas, grabaciones) gracias a sus capacidades de visión y audio y a su ventana de 128k tokens, lo que permite mantener historiales largos sin truncar.
- Análisis de documentos largos con imágenes: procesamiento de informes extensos con tablas y figuras en contexto de 128k, útil para extracción de información y resúmenes.
- Transcripción y comprensión de audio en producción: integración en pipelines de atención telefónica o reuniones para transcribir y responder sobre contenido de audio en varios idiomas.
- Asistentes multilingües europeos: despliegue en aplicaciones que requieren cobertura de alemán, francés, español, italiano e inglés con un único modelo.
- Inferencia en GPUs Blackwell/Rubin con VRAM limitada: el checkpoint de 5,92 GiB permite servir el modelo en GPUs de gama profesional con menos de 8 GiB de pesos, liberando VRAM para KV cache en contexto largo.
- Despliegue en dispositivos móviles o entornos sin vLLM: mediante la variante GGUF (4,65 GB en modo móvil con lazy-PLE) y llama.cpp, para aplicaciones de escritorio o edge.
- Evaluación comparativa de cuantizaciones: útil como referencia para investigadores que estudian la degradación de NVFP4 frente a BF16 en tareas multimodales y de contexto largo.

## Benchmarks y rendimiento
Los datos disponibles provienen de la model card del autor y comparan la cuantización NVFP4 v2 con el modelo BF16 original y con la versión v1 (legacy):

| Metrica | Resultado |
|---|---|
| Retención frente a BF16 original (16 suites compartidas) | 99,01 % |
| Mejora frente a v1 legacy (18 suites compartidas) | +1,15 pp |
| Mejora en instrucciones en alemán (frente a v1) | +5,90 pp |
| Mejora en MathArena (frente a v1) | +5,62 pp |
| Mejora en contexto largo 128K (frente a v1) | +3,50 pp |
| Suite de texto (20.565 preguntas), edición estándar | 79,09 % |
| Suite de texto (20.565 preguntas), edición low-memory | 78,74 % |
| Suite de visión y audio (2.203 preguntas), edición estándar | 73,81 % |
| Suite de visión y audio (2.203 preguntas), edición low-memory | 73,72 % |
| Paridad entre ediciones estándar y low-memory | 99,9 % en visión/audio |

No se han publicado en la información disponible resultados detallados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos cuantizados.

## Requisitos de hardware
- VRAM estimada para pesos: 5,92 GiB (6,35 GB) en la edición estándar; 4,73 GiB (5,08 GB) en la edición low-memory; con DFlash n=7 el autor reporta 7,12 GiB (estándar) frente a 5,93 GiB (low-memory).
- GPU recomendadas: NVIDIA Blackwell y Rubin (requisito para NVFP4 y MXFP8). No se indica compatibilidad con arquitecturas anteriores (Ampere, Hopper) en la información disponible.
- Cabe en GPUs de consumo de gama alta con 8-12 GB de VRAM si se dispone de arquitectura Blackwell; no se confirma compatibilidad con RTX 4090 (Ada Lovelace).
- Opciones de despliegue: vLLM (con flag `--revision low-memory` para la variante reducida), llama.cpp mediante el repositorio GGUF hermano, y modo móvil con lazy-PLE.
- Throughput: el autor reporta 2x más velocidad en generación de contexto largo en vLLM frente a la versión v1. No se proporcionan cifras absolutas de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio (este) | No verificado (PLE 3,49B) | 128k | Texto, visión, audio | openmdw-1.1 | Hugging Face (arvedo) |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | No disponible | 128k (según base) | Texto, visión, audio | No disponible | Hugging Face (NVIDIA) |
| google/gemma-4-E4B-it | No disponible | No disponible | Texto, visión | No disponible | Hugging Face (Google) |
| Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF | No verificado | 128k | Texto, visión, audio | openmdw-1.1 | Hugging Face (arvedo) |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye otros modelos cuantizados de referencia.

## Limitaciones y advertencias
- Requiere GPUs NVIDIA Blackwell o Rubin para aprovechar NVFP4 y MXFP8; no se garantiza funcionamiento en arquitecturas anteriores.
- El recuento de parámetros no está verificado por el autor, por lo que las estimaciones de tamaño deben tomarse con cautela.
- La licencia openmdw-1.1 ("other") debe revisarse antes de uso comercial; no se detallan restricciones específicas en la información disponible.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas de error específicas.
- La cuantización a 4 bits puede degradar tareas no cubiertas por las suites de evaluación reportadas.
- El soporte de tool calling y function calling no está confirmado explícitamente.
- El modelo es una cuantización de terceros (arvedo), no una publicación oficial de NVIDIA; la reproducibilidad de los resultados depende de las herramientas y versiones de vLLM empleadas.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces
- Repositorio principal: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio
- Repositorio GGUF: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo origen Gemma 4: https://huggingface.co/google/gemma-4-E4B-it
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Patrocinador (cDemy): https://cdemy.de/
