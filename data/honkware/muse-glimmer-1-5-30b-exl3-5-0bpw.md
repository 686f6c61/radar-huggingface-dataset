# Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-5.0bpw es una cuantización de 5,0 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Honkware en Hugging Face. El modelo original lo desarrolla meta-models y está orientado a tareas de imagen-texto-a-texto (image-text-to-text), es decir, entrada combinada de imagen y texto con salida textual. La cuantización emplea el formato EXL3 de ExLlamaV3, una librería de inferencia optimizada para GPUs de consumo y profesionales.

El repositorio ocupa 20,9 GB en disco y requiere aproximadamente 15,6 GiB de VRAM para cargarse, lo que lo sitúa en el rango de GPUs de 24 GB (como la RTX 4090) o superiores. Los metadatos del Hub indican 10.446.330.240 parámetros en los pesos, aunque el nombre comercial del modelo hace referencia a 30B; esta discrepancia no se explica en la información disponible.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware local con una pérdida de perplejidad de solo +0,22 % respecto a la referencia BF16 (PPL 6,58 frente a 6,56), según las mediciones del autor con `qbench` sobre `wiki2, 32x2048`. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no detallada en la información proporcionada) |
| Parámetros totales | 10.446.330.240 según metadatos del Hub (el nombre indica 30B; discrepancia no explicada) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 5,0 bpw (codebook `mul1`, head bits 6, vision tower 6 bits, out-scales auto); el autor publica variantes de 2,5 a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, mecanismos de atención, composición del dataset o proceso de entrenamiento). Lo que sí se documenta es el proceso de cuantización: se aplica EXL3 con 5,0 bits por peso, codebook `mul1`, 6 bits para las cabezas, 6 bits para el vision tower, escalas de salida automáticas y calibración con 250 filas y 2048 columnas, usando ExLlamaV3 1.7.4. El resultado son 20,9 GB de pesos que ocupan unos 15,6 GiB de VRAM.

El autor publica una tabla comparativa de cuantizaciones con métricas de calidad frente a la referencia BF16 (PPL 6,56): a 5,0 bpw la perplejidad es 6,58 (+0,22 %), con KL mediana de 0,0013 y KL media de 0,0042. Las variantes de menor precisión degradan progresivamente (2,5 bpw: PPL 6,89, +5,01 %; 3,0 bpw: +2,35 %; 4,0 bpw: +0,68 %). También se documenta soporte de decodificación especulativa mediante un drafter DFlash-2, con variantes del asistente desde 1,4 GB (3,0 bpw) hasta 3,0 GB (8,0 bpw), más la referencia BF16 de 5,5 GB.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante un vision tower cuantizado a 6 bits.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Decodificación especulativa con drafters DFlash-2 para acelerar la inferencia (soportado en ExLlamaV3 >= 1.7.5 y TabbyAPI mediante `draft_model`).
- Servidor HTTP compatible con la API de OpenAI mediante TabbyAPI.
- Integración en Python mediante la API directa de ExLlamaV3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni modo de pensamiento en la información disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo acepta pares imagen-texto y genera descripciones o respuestas sobre el contenido visual, ejecutándose en una GPU de 24 GB con la cuantización de 5,0 bpw (15,6 GiB de VRAM).
- Asistente conversacional multimodal autoalojado: mediante TabbyAPI se expone un endpoint compatible con OpenAI que permite integrar el modelo en aplicaciones de chat existentes sin cambiar el código cliente.
- Procesamiento por lotes de documentos con imágenes: la API de ExLlamaV3 permite embeber el modelo en pipelines de Python para clasificar, resumir o extraer información de capturas, diagramas o fotografías.
- Prototipado de aplicaciones de visión por computador asistida por lenguaje: el modelo combina percepción visual y generación textual, útil para generar anotaciones o preguntas y respuestas sobre conjuntos de imágenes.
- Evaluación de cuantizaciones en investigación: la tabla de bpw con métricas KL y PPL permite a investigadores comparar el compromiso entre calidad y memoria en un modelo multimodal de gran tamaño.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en hardware propio con licencia Apache 2.0, es adecuado para escenarios donde los datos de imagen no pueden salir de la infraestructura local.
- Aceleración de inferencia con decodificación especulativa: en GPUs de 24-32 GB se puede combinar el modelo principal con un drafter de 1,4-3,0 GB para reducir la latencia en cargas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de la cuantización frente a la referencia BF16:

| BPW | Tamaño | VRAM | KL mediana | KL media | PPL | ΔPPL |
|---|---|---|---|---|---|---|
| 2,5 | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01 % |
| 3,0 | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35 % |
| 3,5 | 16,5 GB | 11,5 GiB | 0,0058 | 0,0187 | 6,65 | +1,30 % |
| 4,0 | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68 % |
| 4,5 | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47 % |
| **5,0** | **20,9 GB** | **15,6 GiB** | **0,0013** | **0,0042** | **6,58** | **+0,22 %** |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09 % |

Mediciones realizadas con `qbench` sobre `wiki2, 32x2048` frente a la referencia BF16 (PPL 6,56).

## Requisitos de hardware

- VRAM estimada para esta cuantización: 15,6 GiB (20,9 GB en disco).
- GPU recomendadas: RTX 4090 (24 GB) o superiores; A100 y H100 con amplio margen. En GPUs de 16 GB no cabe el modelo principal, pero las variantes de 3,0-3,5 bpw (9,7-11,5 GiB) sí son viables.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizaciones inferiores (3,0-3,5 bpw); para 12 GB habría que recurrir a 2,5 bpw (8,3 GiB).
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API Python de ExLlamaV3. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI.
- Decodificación especulativa: compatible con drafters DFlash-2 de 1,4 GB (3,0 bpw), 1,7 GB (4,0 bpw), 2,4 GB (6,0 bpw) y 3,0 GB (8,0 bpw), que añaden su tamaño al consumo de VRAM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación documentada es interna, entre las distintas cuantizaciones EXL3 del mismo modelo base (ver tabla de benchmarks) y frente a la referencia BF16 del modelo original Muse-Glimmer-1.5-30B.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-5.0bpw | 10.446.330.240 (metadatos) | no disponible | Apache 2.0 | EXL3 / safetensors |
| Muse-Glimmer-1.5-30B (BF16) | no disponible | no disponible | Apache 2.0 | safetensors |
| Muse-Glimmer-1.5-30B-exl3-3.0bpw | 10.446.330.240 (metadatos) | no disponible | Apache 2.0 | EXL3 / safetensors |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo es generativo y no se documentan evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; el modelo base también declara Apache 2.0.
- El repositorio está marcado con `inference: false` en la model card, por lo que no es ejecutable directamente en el espacio de inferencia de Hugging Face; requiere ExLlamaV3 o TabbyAPI.
- Discrepancia de parámetros: el nombre indica 30B pero los metadatos del Hub registran 10.446.330.240 parámetros; conviene verificar el modelo base antes de planificar el despliegue.
- La cuantización introduce una degradación medible (+0,22 % de perplejidad a 5,0 bpw); para tareas sensibles a la precisión puede ser preferible 6,0 bpw o la referencia BF16.
- El formato EXL3 es específico de ExLlamaV3 y no es portable a otros motores de inferencia (llama.cpp, vLLM, TGI).
- El vision tower está cuantizado a 6 bits, lo que puede afectar a tareas de percepción visual fina; no se documentan evaluaciones específicas de visión.
- El repositorio tiene pocas descargas (207) y likes (3), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- TabbyAPI (servidor compatible con OpenAI): https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Asistente BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantización 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Cuantización 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Cuantización 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Cuantización 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Cuantización 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Cuantización 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Cuantización 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
