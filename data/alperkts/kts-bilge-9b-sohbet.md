# AlperKTS/KTS-Bilge-9B-Sohbet

## Resumen

KTS-Bilge-9B-Sohbet es un modelo de chat e instrucciones en turco e inglés de 9.000 millones de parámetros, desarrollado por el usuario independiente AlperKTS (KTS) como ajuste fino del modelo base BILGEM-AI/Bilge-9B-base, que emplea la arquitectura Qwen3. El modelo está especializado en conversación directa: a diferencia de la variante KTS-Bilge-9B-Reasoning del mismo autor, no genera bloques de razonamiento con etiquetas think, sino respuestas naturales e inmediatas, lo que reduce la latencia en aplicaciones conversacionales.

El ajuste se realizó en dos fases, SFT con QLoRA y posteriormente DPO para alineamiento de preferencias, sobre una mezcla de datasets turcos e ingleses de instrucciones y conversación. Soporta una longitud de contexto máxima de 40.960 tokens y se distribuye en formato BF16 (safetensors) en este repositorio, con variantes GGUF, FP8, NVFP4 y MLX publicadas en repositorios hermanos.

Su relevancia radica en que cubre un nicho poco atendido: modelos conversacionales de calidad en turco con licencia comunitaria específica (bilge-community-1.0) y despliegue sencillo tanto en GPU de consumo como en CPU mediante GGUF. No es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, sino una versión comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9B (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (40K); los ejemplos de la model card usan 8.192 para ahorrar memoria de KV cache |
| Tipos de cuantizacion | BF16 en este repo; GGUF (Q8_0, Q5_K_M, Q4_K_M) en repo hermano; FP8, NVFP4 y MLX 4-bit/8-bit en la familia Reasoning |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (BF16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de 9B parámetros con arquitectura Qwen3 y plantilla de chat ChatML. Sobre esa base, AlperKTS aplicó un ajuste en dos etapas: primero SFT con QLoRA sobre datos de conversación e instrucciones en turco e inglés, y después DPO para alineamiento de preferencias. La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

Los datasets declarados incluyen MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, TFLai/OpenOrca-tr-1-million-sharegpt, merve/turkish_instructions, Quardo/Turkish-Chat_GPT-4O, teknium/OpenHermes-2.5, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y HuggingFaceH4/ultrafeedback_binarized. La innovación principal respecto a la variante Reasoning es la supresión del bloque de razonamiento: el modelo responde de forma directa, sin la sobrecarga de latencia que implica generar tokens de pensamiento.

## Capacidades

- Generación de texto conversacional en turco e inglés con respuestas directas y sin bloque de razonamiento.
- Instrucciones y seguimiento de formato (la model card menciona fidelidad a reglas de formato solicitadas).
- Matemáticas y lógica con verificación de pasos, según el prompt de sistema recomendado.
- Escritura creativa: textos literarios, poesía y traducción con turco natural.
- Resumen y traducción entre turco e inglés.
- Plantilla ChatML con roles system/user/assistant.
- No se documenta soporte de tool calling ni function calling en esta variante (sí existe en la variante Reasoning).
- No se documenta modo de razonamiento con etiquetas think en esta variante (deliberadamente ausente).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con hasta 40K tokens de contexto, suficiente para incluir historial extenso o documentación de producto, y responde sin latencia de razonamiento.
- Asistentes de chat integrados en aplicaciones web o móviles: el formato GGUF Q5_K_M (6,34 GiB) permite desplegar en una RTX 3090 o en CPU con llama.cpp u Ollama, con 97,7 tok/s medidos en RTX 3090 a 8K de contexto.
- Traducción y localización turco-inglés: el modelo está entrenado en ambos idiomas y la model card lo orienta explícitamente a tareas de traducción con turco fluido.
- Generación de contenido editorial y creativo en turco: poesía, textos literarios y redacción con estilo, aprovechando el ajuste DPO para respuestas naturales.
- Resumen de documentos largos: con 40K tokens de contexto puede resumir informes o hilos extensos en una sola pasada.
- Tutoría educativa de matemáticas y STEM en turco: el dataset veripazari/Turkish-STEM-DPO-Dataset y el prompt de sistema orientado a verificar pasos lo hacen adecuado para explicaciones paso a paso.
- Prototipado en Google Colab: el autor publica un notebook de Colab y el modelo cabe en GPU de 20-24 GB en BF16, lo que facilita pruebas sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones de rendimiento de inferencia en una RTX 3090:

| Versión | Tamaño | VRAM recomendada | Medición en RTX 3090 |
|---|---:|---|---|
| BF16 (este repo) | 16,8 GiB | 20-24 GB | ~33 tok/s (~18,7 GiB de VRAM pico) |
| GGUF Q8_0 | 8,94 GiB | 12 GB+ | 74,6 tok/s (+9,9 GiB VRAM, contexto 8K) |
| GGUF Q5_K_M (recomendada) | 6,34 GiB | 8-12 GB | 97,7 tok/s (+7,3 GiB VRAM, contexto 8K) |
| GGUF Q4_K_M | 5,56 GiB | 8 GB | 111,7 tok/s (+6,5 GiB VRAM, contexto 8K) |

## Requisitos de hardware

- VRAM para BF16: 20-24 GB recomendados; 18,7 GiB de pico medidos en RTX 3090.
- VRAM para GGUF: 8 GB con Q4_K_M, 8-12 GB con Q5_K_M, 12 GB+ con Q8_0.
- GPU recomendadas: RTX 3090 (mediciones oficiales), RTX 4090, A100, H100 para BF16 con contexto largo; GPUs de 8-12 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con BF16 y en GPUs de 8 GB o más con GGUF Q4_K_M o Q5_K_M; también en CPU vía llama.cpp u Ollama.
- Opciones de despliegue: Transformers, vLLM (snippet incluido en la model card con `--dtype bfloat16 --max-model-len 8192`), llama.cpp, Ollama y LM Studio (para GGUF); endpoints compatibles con text-generation-inference.
- Throughput medido en RTX 3090: ~33 tok/s en BF16, 74,6 tok/s en Q8_0, 97,7 tok/s en Q5_K_M y 111,7 tok/s en Q4_K_M (contexto 8K).
- Ajustes de muestreo recomendados: temperature 0,60, top_p 0,90, top_k 20, min_p 0,05, repetition_penalty 1,00 (el autor advierte que valores >1,0 degradan la morfología del turco y la generación de código).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet | 9B | 40K | Chat directo tr/en | bilge-community-1.0 | HF (BF16, GGUF) |
| KTS-Bilge-9B-Reasoning | 9B | 40K | Razonamiento con etiquetas think y tool calling | bilge-community-1.0 | HF (BF16, GGUF, MLX, FP8, NVFP4) |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | Modelo base | bilge-community-1.0 | HF |

La comparativa con modelos de otros autores (por ejemplo, Qwen3-8B u otros modelos turcos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; es una versión comunitaria independiente sin aprobación ni certificación.
- La licencia bilge-community-1.0 es una licencia comunitaria con condiciones específicas; deben revisarse sus términos antes de uso comercial (enlace en la model card).
- El modelo no genera razonamiento explícito con etiquetas think; para tareas que requieran cadena de pensamiento o tool calling conviene usar la variante KTS-Bilge-9B-Reasoning.
- No se han publicado benchmarks académicos (MMLU, HumanEval, GSM8K u otros), por lo que el rendimiento comparativo no está verificado.
- Riesgo de alucinación inherente a un modelo de 9B sin datos de evaluación publicados; se recomienda validación en el dominio de uso.
- El contexto máximo es de 40K tokens, pero las mediciones y ejemplos usan 8K para ahorrar KV cache; contextos mayores aumentan la VRAM necesaria.
- El autor advierte de que repetition_penalty >1,0 degrada la morfología del turco y la generación de código.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño del repo (36,1 GB) incluye múltiples artefactos y no debe usarse para inferir VRAM.
- La información sobre sesgos y datos de entrenamiento (composición exacta, número de tokens) no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Variante Reasoning: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Reasoning GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Reasoning MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Reasoning MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Reasoning FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Reasoning NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Notebook de Colab: https://colab.research.google.com/gist/alperktt/649751c48a6cc0fdede69793aeee65ad/KTS_Bilge_9B_Sohbet_Colab.ipynb
