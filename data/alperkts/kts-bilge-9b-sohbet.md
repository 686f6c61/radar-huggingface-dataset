# AlperKTS/KTS-Bilge-9B-Sohbet

## Resumen

KTS-Bilge-9B-Sohbet es un modelo de chat e instrucciones en turco e inglés, afinado por el desarrollador independiente AlperKTS (KTS) sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo está orientado a respuestas directas y fluidas en turco, con soporte secundario de inglés, y se distribuye en precisión BF16 (16,8 GiB) junto con variantes GGUF cuantizadas para despliegue en GPU de consumo.

La ficha técnica se basa en la model card pública: el modelo deriva de una arquitectura de la familia Qwen3 (etiqueta `qwen3`), con alrededor de 9.000 millones de parámetros según el nombre del modelo, y se entrenó mediante SFT con QLoRA seguido de DPO sobre un conjunto agregado de datasets turcos e inglés (Marul-SFT-TR, Turkish-Chat, Turkish-SFT-Dataset, OpenOrca-tr, Turkish-Instructions, Turkish-Chat GPT-4O, OpenHermes-2.5, DPO turco de STEM, entre otros). Su relevancia actual radica en ser una de las pocas alternativas abiertas específicamente optimizadas para conversación en turco con licencia comunitaria y despliegue sencillo en llama.cpp, Ollama, LM Studio y vLLM.

No es una publicación oficial de TÜBİTAK ni de BİLGEM: la propia model card indica que se trata de una versión comunitaria independiente sin certificación ni aprobación institucional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (etiqueta `qwen3` en la model card; detalles internos no disponibles) |
| Parámetros totales | ~9.000 millones según el nombre del modelo (recuento no verificado en la información disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (configuración recomendada en los ejemplos de llama.cpp y vLLM de la model card) |
| Tipos de cuantización | BF16 (repo principal); GGUF Q8_0, Q5_K_M (recomendada) y Q4_K_M en el repo GGUF; el autor enlaza además variantes MLX 4-bit/8-bit, FP8 y NVFP4 para el modelo hermano de razonamiento |
| Idiomas soportados | Turco (principal) e inglés |
| Licencia | `bilge-community-1.0` (etiqueta `other`; enlace a https://bilge.gov.tr/license) |
| Formato de pesos | Safetensors (repo principal, transformers); GGUF en el repo `KTS-Bilge-9B-Sohbet-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `BILGEM-AI/Bilge-9B-base`, un modelo base de aproximadamente 9.000 millones de parámetros de la familia Qwen3. Sobre esa base, KTS realizó un proceso de ajuste supervisado (SFT) con QLoRA y posteriormente una fase de optimización por preferencias (DPO). La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual de cada dataset, pero sí enumera las fuentes utilizadas: MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, TFLai/OpenOrca-tr-1-million-sharegpt, merve/turkish_instructions, Quardo/Turkish-Chat_GPT-4O, teknium/OpenHermes-2.5, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y HuggingFaceH4/ultrafeedback_binarized.

El formato de conversación empleado es ChatML, según las etiquetas del repositorio. La model card recomienda un prompt de sistema en turco orientado a respuestas fluidas, verificación de pasos en matemáticas y lógica, y estilo natural en textos literarios, poesía y traducción. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícito en esta variante (el autor remite al modelo hermano `KTS-Bilge-9B-Reasoning` para el modo de razonamiento paso a paso).

## Capacidades

- Generación de texto conversacional en turco e inglés con respuestas directas y fluidas.
- Instrucciones generales y conversación multi-turno en formato ChatML.
- Matemáticas y lógica: el prompt de sistema recomendado enfatiza la verificación de pasos antes de dar la respuesta final.
- Redacción creativa: prosa, poesía y traducción con estilo natural en turco.
- Capacidad de seguimiento de instrucciones de formato (el prompt recomienda respetar las restricciones de formato solicitadas).
- Soporte de despliegue en servidores compatibles con la API de OpenAI (vLLM) y en llama.cpp / llama-server con plantilla Jinja.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en esta variante.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo está afinado específicamente para diálogo fluido en turco y puede gestionar conversaciones multi-turno dentro de una ventana de 8.192 tokens, suficiente para historiales de sesión típicos.
- Generación de contenido editorial en turco: redacción de artículos, correos y textos de marketing con estilo natural, aprovechando el ajuste sobre datasets turcos de instrucciones y chat.
- Traducción turco-inglés en contexto conversacional: el modelo soporta ambos idiomas y puede alternar entre ellos, aunque no se declara como traductor especializado.
- Asistente educativo para matemáticas y lógica en turco: el prompt de sistema recomendado guía al modelo a verificar pasos, lo que resulta útil en tutoría de ejercicios de secundaria y bachillerato.
- Despliegue local en estaciones de trabajo con GPU de consumo: las variantes GGUF Q4_K_M (5,56 GiB) y Q5_K_M (6,34 GiB) permiten ejecutar el modelo en GPUs de 8-12 GB con velocidades de 97-111 tokens/s en una RTX 3090 según las mediciones del autor.
- Prototipado rápido en Google Colab: el autor publica un notebook de Colab para probar el modelo sin infraestructura propia.
- Integración en backends compatibles con OpenAI: mediante vLLM se puede exponer una API `/v1/chat/completions` y sustituir llamadas a modelos propietarios en aplicaciones internas en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de velocidad de inferencia en una RTX 3090:

| Versión | Tamaño | VRAM recomendada | Rendimiento en RTX 3090 |
|---|---|---|---|
| BF16 | 16,8 GiB | 20-24 GB | ~33 tok/s (~18,7 GiB de VRAM pico) |
| GGUF Q8_0 | 8,94 GiB | 12 GB+ | 74,6 tok/s (+9,9 GiB VRAM, contexto 8K) |
| GGUF Q5_K_M (recomendada) | 6,34 GiB | 8-12 GB | 97,7 tok/s (+7,3 GiB VRAM, contexto 8K) |
| GGUF Q4_K_M | 5,56 GiB | 8 GB | 111,7 tok/s (+6,5 GiB VRAM, contexto 8K) |

## Requisitos de hardware

- BF16: 16,8 GiB de pesos; se recomiendan 20-24 GB de VRAM. En una RTX 3090 el autor mide ~33 tok/s con ~18,7 GiB de VRAM pico.
- GGUF Q8_0: 8,94 GiB; requiere 12 GB+ de VRAM; 74,6 tok/s en RTX 3090 con contexto de 8K.
- GGUF Q5_K_M (recomendada por el autor): 6,34 GiB; cabe en GPUs de 8-12 GB; 97,7 tok/s en RTX 3090.
- GGUF Q4_K_M: 5,56 GiB; cabe en GPUs de 8 GB; 111,7 tok/s en RTX 3090.
- GPUs recomendadas: RTX 3090 (mediciones oficiales del autor), RTX 4090, A100 o H100 para BF16 con mayor concurrencia; GPUs de 8 GB en cuantización Q4_K_M.
- Opciones de despliegue documentadas: llama.cpp / llama-server (con `--jinja`), Ollama (`ollama run hf.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF:Q5_K_M`), LM Studio, vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 8192`) y Transformers.
- Parámetros de muestreo recomendados: temperature 0,60, top_p 0,90, top_k 20, min_p 0,05, presence_penalty 0,00, repeat_penalty 1,00, max_tokens 1024.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet | ~9B | 8.192 tokens | tr, en | bilge-community-1.0 | Hugging Face (BF16 y GGUF) |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face (modelo base) |
| KTS-Bilge-9B-Reasoning | ~9B | No disponible en la información | tr, en (según etiquetas del repo) | bilge-community-1.0 (presumiblemente, no confirmado) | Hugging Face (BF16, GGUF, MLX, FP8, NVFP4) |
| Qwen3-8B | 8B | No disponible en la información | Multilingüe (no detallado) | No disponible en la información | Hugging Face |

La comparativa con modelos de otros desarrolladores no se puede completar con datos verificados en la información proporcionada; los únicos modelos directamente relacionados documentados son el base de BİLGEM y la variante de razonamiento del mismo autor.

## Limitaciones y advertencias

- El modelo no es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; la model card lo declara explícitamente como versión comunitaria independiente sin certificación ni aprobación institucional.
- Riesgo de alucinación inherente a los modelos de 9B; la model card recomienda verificar pasos en matemáticas y lógica, lo que sugiere que el modelo puede equivocarse en tareas de razonamiento complejo.
- La ventana de contexto documentada en los ejemplos es de 8.192 tokens; no se indica soporte para contextos mayores.
- El ajuste está centrado en turco; el rendimiento en inglés es secundario y no se documentan evaluaciones en otros idiomas.
- La licencia `bilge-community-1.0` es una licencia comunitaria con enlace a https://bilge.gov.tr/license; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que debe revisarse el texto completo antes de desplegar en producción.
- El recuento de parámetros (~9B) proviene del nombre del modelo y no está verificado; el tamaño del repo (36,1 GB) incluye todos los archivos y no debe usarse para inferir VRAM.
- No se documenta soporte de tool calling, function calling ni agentes; si se necesita integración con herramientas externas, habría que evaluarlo empíricamente.
- El modelo se creó en diciembre de 2026 según los metadatos, con 243 descargas y 5 likes en el momento de la consulta; la comunidad y el soporte son reducidos.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Variante de razonamiento (BF16): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante de razonamiento GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante de razonamiento MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Variante de razonamiento MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Variante de razonamiento FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante de razonamiento NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Notebook de Colab: https://colab.research.google.com/gist/alperktt/649751c48a6cc0fdede69793aeee65ad/KTS_Bilge_9B_Sohbet_Colab.ipynb
- Modelfile para Ollama: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF/blob/main/Modelfile
