# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF

## Resumen

Esta ficha documenta `mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF`, una colección de cuantizaciones GGUF estáticas del modelo `sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags`, publicado por el usuario mradermacher. El modelo subyacente parte de Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según se desprende de la nomenclatura del identificador.

Sobre esa base se han aplicado adaptadores LoRA orientados a roleplay en japonés, generación de etiquetas Danbooru para Stable Diffusion/A1111 y contenido NSFW, junto con una técnica de "abliteration" o "heretic" que elimina restricciones de seguridad. El resultado es un modelo conversacional sin censura, optimizado para prompts de imagen y roleplay multilingüe (japonés, inglés y chino).

La relevancia práctica de esta publicación reside en que ofrece múltiples niveles de cuantización (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) en formato GGUF, lo que permite ejecutar el modelo en GPUs de consumo con distintas restricciones de VRAM. El repositorio incluye además archivos mmproj para capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (según nomenclatura del ID; recuento no verificado) |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura del ID; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Japonés (ja), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (múltiples archivos por cuantización) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre ese checkpoint se ha entrenado un adaptador LoRA (el modelo card menciona "lora" y "unsloth" en los tags) con dos conjuntos de datos: `dartags/danbooru-2408-blind-captions` para generación de etiquetas Danbooru y `Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted`, 20.000 conversaciones sintéticas de roleplay en japonés generadas con DeepSeek-V3-0324.

La modificación "heretic" o "abliterated" elimina las capas de rechazo del modelo base, de forma que el modelo no declina peticiones de contenido NSFW. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card no menciona innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en japonés, inglés y chino.
- Roleplay multilingüe sin restricciones de contenido (modelo abliterated).
- Generación de etiquetas Danbooru (tags) para prompts de Stable Diffusion y A1111.
- Capacidades multimodales: el repositorio incluye archivos `mmproj-Q8_0.gguf` (0,7 GB) y `mmproj-f16.gguf` (1,0 GB), lo que indica soporte de entrada de imágenes/visión (no detallado en la model card).
- Capacidad de seguir instrucciones sobre personajes y escenarios.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta un modo "thinking" explícito (etiquetas think) en la model card.

## Casos de uso

- Generación de prompts para Stable Diffusion: el modelo produce listas de etiquetas Danbooru coherentes con una descripción textual, adecuado para pipelines de A1111.
- Roleplay de personajes en japonés: conversaciones multi-turno con personajes ficticios, aprovechando el ajuste fino sobre el dataset sintético en japonés.
- Chatbot de entretenimiento para adultos: modelo sin cortes de contenido, orientado a plataformas de ficción interactiva.
- Traducción creativa JA-EN-ZH en contexto conversacional: el soporte trilingüe permite adaptar diálogos entre estos idiomas.
- Etiquetado automático de imágenes (captioning inverso): a partir de descripciones, generar tags consistentes con el formato Danbooru.
- Prototipado de asistentes de escritura creativa en japonés: relatos, guiones y diálogos con estilo anime/manga.
- Análisis de imágenes (si se usa con mmproj): descripción de contenido visual en japonés o inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cada cuantización GGUF):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB
  - Q3_K_M: 29,6 GB
  - Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB
  - Q4_K_M: 36,7 GB
  - Q5_K_S: 40,8 GB
  - Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - mmproj (visión): 0,7 GB (Q8_0) o 1,0 GB (F16), adicional.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K/Q8_0; RTX 4090 (24 GB) no cabe en ninguna cuantización completa, pero puede ejecutar el modelo con offloading parcial a RAM o con una cuantización IQ2/IQ3 no incluida en este repo.
- Cabe en consumer GPU: no en RTX 4090 con ninguna cuantización completa del repo (la más pequeña, Q2_K, ocupa 25,7 GB). Requiere GPU profesional o hardware con ≥32 GB de VRAM para Q2_K-Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, KoboldCpp, LM Studio; el formato GGUF es compatible con estas herramientas. No se menciona soporte en vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan comparar rendimiento. Comparativa cualitativa por disponibilidad y licencia:

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF | 35B (MoE, ~3B activos) | No disponible | Apache 2.0 | Cuantizaciones GGUF, fine-tune NSFW/roleplay JA, abliterated |
| sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags | 35B (MoE) | No disponible | Apache 2.0 | Modelo base adaptado con LoRA; pesos originales |
| Qwen4-35B-A3B (base oficial) | 35B (MoE) | No disponible | No disponible | Modelo base sin fine-tune NSFW ni abliteration |

No se documentan comparativas con otros GGUF de roleplay japonés (por ejemplo, variantes de Qwen2.5 o Yukawa) en la información disponible.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está etiquetado como `not-for-all-audiences`; no es apto para entornos productivos sensibles.
- Sesgos y alucinaciones: al tratarse de un fine-tune sin evaluación pública, no existen mediciones de sesgo ni de tasa de alucinación.
- Abliteration: al eliminar los mecanismos de rechazo, el modelo puede generar contenido dañino o ilegal sin moderación; requerirá filtros externos en producción.
- Idiomas: solo se declaran japonés, inglés y chino; el comportamiento en castellano no está documentado.
- Contexto: la longitud de contexto no se especifica en el material; no debe asumirse la del Qwen4 base sin verificación.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el contenido generado (NSFW, etiquetas Danbooru) puede tener restricciones legales según la jurisdicción; el término "heretic"/abliterated no exime de responsabilidad al operador.
- Tamaño: con cuantizaciones mínimas de 25,7 GB, el modelo no es desplegable en GPUs consumer estándar sin offloading.
- Recuento de parámetros no verificado: la indicación "Alcance del recuento de parámetros sin verificar" del material original advierte de que las cifras 35B/3B provienen del nombre del repositorio.
- Repositorio: 413 GB en total; descargar solo la cuantización deseada.

## Enlaces

- [Modelo GGUF en Hugging Face](https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF)
- [Modelo base adaptado](https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags)
- [Variante con cuantizaciones ponderadas i1](https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF)
- [Dataset Danbooru blind captions](https://huggingface.co/datasets/dartags/danbooru-2408-blind-captions)
- [Dataset de roleplay japonés sintético](https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted)
- [Página de resumen de cuantizaciones de mradermacher](https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF)
- [Guía de uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfico de perplejidad de cuantizaciones (ikawrakow)](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas sobre cuantizaciones (Artefact2)](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [FAQ y solicitudes de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [nethype GmbH](https://www.nethype.de/)
