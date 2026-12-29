# ggufvault/Qwen3-VL-Embedding-8B-GGUF

## Resumen

Qwen3-VL-Embedding-8B es un modelo multimodal de generación de embeddings (representaciones vectoriales de texto e imagen) desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto, `ggufvault/Qwen3-VL-Embedding-8B-GGUF`, es una cuantización en formato GGUF del modelo original `Qwen/Qwen3-VL-Embedding-8B`, preparada por el usuario ggufvault para su ejecución local con llama.cpp, Ollama, LM Studio, Jan, Open WebUI y otros runtimes compatibles con GGUF.

El modelo resuelve el problema de la búsqueda y el recuperado multimodal: convierte imágenes, documentos visuales y texto en vectores comparables mediante similitud coseno, lo que permite construir sistemas de recuperación aumentada (RAG) que operan sobre imágenes y documentos escaneados además de texto. Su relevancia actual radica en que ofrece un rendimiento de vanguardia en tareas de embeddings visuales (77,9 de media global según los benchmarks publicados por el autor del modelo base) con una licencia permisiva Apache 2.0 y ahora con pesos cuantizados que reducen el requisito de memoria para despliegues locales.

La arquitectura subyacente es `Qwen3VLForConditionalGeneration` (familia `qwen3_vl`), con aproximadamente 8.140 millones de parámetros totales según la model card (7.568.405.504 parámetros en los metadatos del Hub). El repositorio ocupa 15,2 GB e incluye cuantizaciones estáticas Q8_0 y Q6_K, junto con el archivo `mmproj` necesario para el procesamiento visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (`qwen3_vl`) |
| Parametros totales | 8,14B (7.568.405.504 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estático: Q8_0 y Q6_K; variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3-VL-Embedding-8B`, derivado de la línea `Qwen/Qwen3-VL-8B-Instruct`. La arquitectura es un transformer multimodal de la familia Qwen3-VL orientado a la extracción de características y similitud de frases (pipeline `image-text-to-text`, tarea `feature-extraction` / `sentence-similarity`). El repositorio GGUF conserva la plantilla de chat ChatML del modelo original (5.518 caracteres, compatible con `--jinja`), así como los valores por defecto de muestreo de `generation_config.json`: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.0`.

La cuantización se realizó con llama.cpp mediante cuantización estática y archivo `mmproj` para el codificador visual. El corpus de calibración empleado por ggufvault es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir de forma estratificada chat multi-turno, llamadas a herramientas, razonamiento matemático y código. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición exacta de su dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales: representaciones vectoriales de texto, imágenes y documentos visuales comparables mediante similitud coseno.
- Procesamiento de imágenes mediante el archivo `mmproj` (codificador visual incluido en el repositorio GGUF).
- Extracción de características (`feature-extraction`) y cálculo de similitud de frases (`sentence-similarity`).
- Compatibilidad con la librería `sentence-transformers` según las etiquetas del repositorio.
- Procesamiento de documentos visuales (VisDoc): clasificación, QA, recuperación y detección fuera de dominio según los benchmarks publicados.
- Procesamiento de vídeo: tareas de clasificación, QA, recuperación y MRET según los benchmarks publicados.
- Compatibilidad con plantilla ChatML y modo `--jinja` de llama.cpp.
- No se dispone de información sobre soporte de tool calling, agentes o razonamiento multi-paso en la documentación proporcionada.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar imágenes de productos y consultas en lenguaje natural en un mismo espacio vectorial para recuperar el artículo más similar; el modelo está diseñado específicamente para tareas de recuperación imagen-texto (Image RET 80,0 en los benchmarks del modelo base).
- RAG sobre documentos escaneados: convertir páginas de PDF e imágenes de formularios en embeddings para un sistema de recuperación aumentada; la puntuación VisDoc Overall de 83,3 indica un rendimiento sólido en documentos visuales.
- Moderación y clasificación de contenido visual: usar el modelo para clasificar imágenes en categorías predefinidas comparando sus embeddings con prototipos textuales o visuales (Image CLS 74,4).
- Deduplicación y clustering de imágenes: agrupar grandes colecciones de imágenes por similitud semántica en un espacio vectorial compartido, útil en gestión de activos digitales.
- Recuperación de vídeo por contenido: indexar fotogramas o clips de vídeo y recuperar segmentos relevantes a partir de consultas textuales (Video RET 57,0, Video Overall 66,1).
- Sistemas de recomendación multimodal: representar ítems (imagen + texto descriptivo) y perfiles de usuario en el mismo espacio para calcular afinidad.
- Búsqueda semántica en bases de conocimiento mixtas: combinar texto e imágenes en un único índice vectorial para aplicaciones de atención al cliente o documentación técnica.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card del modelo base `Qwen/Qwen3-VL-Embedding-8B` y son cifras de referencia previas a la cuantización.

| Modelo | Tamano | Image Overall | Video Overall | VisDoc Overall | All |
|---|---|---|---|---|---|
| VLM2Vec | 2B | 59,7 | 28,6 | 44,0 | 47,7 |
| VLM2Vec-V2 | 2B | 64,9 | 34,6 | 69,2 | 59,2 |
| GME-2B | 2B | 51,9 | 33,6 | 76,8 | 55,3 |
| GME-7B | 7B | 56,0 | 38,4 | 79,3 | 59,1 |
| Ops-MM-embedding-v1 | 8B | 72,7 | 53,8 | 74,4 | 68,9 |
| IFM-TTE | 8B | 77,9 | 59,2 | 79,5 | 74,1 |
| RzenEmbed | 8B | 75,9 | 55,7 | 81,3 | 72,9 |
| Seed-1.6-embedding-1215 | desconocido | 78,0 | 67,7 | 82,2 | 76,9 |
| Qwen3-VL-Embedding-2B | 2B | 75,0 | 61,1 | 80,2 | 73,4 |
| **Qwen3-VL-Embedding-8B** | 8B | **80,1** | **66,1** | **83,3** | **77,9** |

La model card también incluye una tabla de benchmarks de embeddings de texto (MTEB-style) con modelos como NV-Embed-v2 (7B, Mean Task 56,29), GritLM-7B (7B, Mean Task 60,92) y BGE-M3 (0,6B, Mean Task 59,56); los valores correspondientes a Qwen3-VL-Embedding-8B en esa tabla no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 15,2 GB; la cuantización Q8_0 de un modelo de ~8B requiere aproximadamente 8-9 GB de VRAM más la memoria del `mmproj` para visión; Q6_K reduce el requisito a aproximadamente 6-7 GB.
- GPU recomendadas: para Q8_0, GPU con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100); para Q6_K, GPU con 8-10 GB (RTX 3070, RTX 4060 Ti 16GB).
- Cabe en GPU de consumo: sí, en modelos con al menos 8-12 GB de VRAM según la cuantización elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos compatibles con GGUF según la model card); también compatible con `transformers` y `sentence-transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (All) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-8B (este, GGUF) | 8,14B | no disponible | 77,9 | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-VL-Embedding-2B | 2B | no disponible | 73,4 | Apache 2.0 (según modelo base) | Hugging Face |
| Seed-1.6-embedding-1215 | desconocido | no disponible | 76,9 | no disponible | no disponible |
| IFM-TTE | 8B | no disponible | 74,1 | no disponible | no disponible |
| RzenEmbed | 8B | no disponible | 72,9 | no disponible | no disponible |
| GME-7B | 7B | no disponible | 59,1 | no disponible | no disponible |

La comparativa se basa en los benchmarks publicados en la model card del modelo base; la información sobre contexto, licencia y disponibilidad de los modelos alternativos no está completa en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; al tratarse de un modelo entrenado con datos web, es previsible que herede sesgos de dichos datos.
- Riesgo de alucinación: no disponible en la documentación; al ser un modelo de embeddings, el riesgo se manifiesta en representaciones sesgadas o imprecisas más que en texto generado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar la licencia del modelo base `Qwen/Qwen3-VL-Embedding-8B` por si impone condiciones adicionales.
- Caveats para producción: las cifras de benchmarks corresponden al modelo base sin cuantizar; la cuantización Q8_0/Q6_K puede degradar ligeramente la calidad de los embeddings. La cuantización fue realizada por un tercero (ggufvault), no por el equipo Qwen, por lo que no hay garantía oficial de equivalencia numérica. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Modelo de la línea Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variantes iMatrix iQuant: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
