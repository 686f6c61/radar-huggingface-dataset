# cosmichackerx/llama3.2-3b-roastmaster

## Resumen

Llama-3.2-3B-RoastMaster es un ajuste fino (fine-tune) de tipo QLoRA sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, desarrollado por el usuario cosmichackerx. El modelo está especializado en generar roasts de estilo club de comedia, sarcasmo ingenioso y respuestas punzantes, con un tono deliberadamente directo y sin advertencias corporativas, tal y como describe el autor.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parámetros de Meta y se ha entrenado sobre el dataset propio `cosmichackerx/roastmaster-1k` (1.000 ejemplos de roasts). El entrenamiento se realizó con Unsloth sobre una NVIDIA Tesla T4 de 16 GB, con 80 pasos, `r=16`, `max_seq_length=1536` y una pérdida final de 3,1722.

Su relevancia práctica es acotada: no es un modelo de propósito general, sino una demostración de especialización de bajo coste en un dominio creativo concreto. Se distribuye en safetensors (pesos fusionados en bf16/fp16) y en GGUF cuantizado Q4_K_M, lo que permite ejecutarlo en CPU o en GPU de consumo mediante llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | Aproximadamente 3.000 millones (modelo base Llama-3.2-3B; el autor no publica el conteo exacto del fine-tune) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens durante el entrenamiento (`max_seq_length`); el modelo base Llama 3.2 soporta hasta 128.000 tokens, pero el autor solo documenta 1.536 en el ajuste |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en bf16/fp16 |
| Idiomas soportados | Ingles |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Safetensors (fusionados) y GGUF (`llama3.2-3b-roastmaster-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2, con atención con ventana deslizante y RoPE, sin modificaciones estructurales. El ajuste se realizó mediante QLoRA con `r=16` y `lora_alpha=16`, entrenando únicamente las capas LoRA sobre pesos cuantizados en 4 bits del checkpoint `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`.

Los detalles de entrenamiento documentados son: 80 pasos, `per_device_train_batch_size=2`, `gradient_accumulation_steps=4`, tasa de aprendizaje `2e-4` con `adamw_8bit`, `max_seq_length=1536` y la opción `train_on_responses_only` de TRL. El dataset es `cosmichackerx/roastmaster-1k`. Se ejecutó en una Tesla T4 de 16 GB con Unsloth, con una duración de 90,74 segundos, 7,053 muestras por segundo, 0,64 épocas y pérdida final de 3,1722. No se documenta RLHF ni DPO adicional.

## Capacidades

- Generación de texto conversacional en inglés con tono cómico, sarcástico y de roast.
- Respuestas punzantes orientadas a comedia de club, sin disclaimers corporativos cuando se configura con el prompt de sistema del autor.
- Conversación multi-turno básica (formato chat de Llama 3.2).
- Generación de cumplidos irónicos, chistes y comentarios mordaces sobre situaciones cotidianas.
- No se documenta soporte de tool calling, function calling, razonamiento matemático avanzado, generación de código, visión ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Entretenimiento interactivo en aplicaciones de chat: el modelo mantiene una conversación multi-turno en formato chat de Llama 3.2 y produce respuestas mordaces con la personalidad configurada en el prompt de sistema, adecuado para bots de comedia.
- Generación de guiones de monólogos cortos: con una ventana de contexto de 1.536 tokens puede generar párrafos de introducción y remates para un chiste, útil para escritura creativa rápida.
- Asistente de "roast" personalizado en demos o eventos: con prompts como "roast my 97 open Chrome tabs" el modelo produce comentarios ingeniosos en segundos en una GPU de consumo.
- Módulo de generación de cumplidos sarcásticos para redes sociales o contenido memético: permite generar variaciones de una misma broma con temperatura moderada (0,8 en el ejemplo del autor).
- Prototipado de agentes conversacionales con estilo definido: sirve como modelo de bajo coste para validar pipelines de chat con TGI o `text-generation-inference` antes de escalar a modelos mayores.
- Pruebas de investigación sobre especialización con QLoRA: el repo documenta los hiperparámetros completos, por lo que es reproducible en una T4 de 16 GB con fines educativos o de benchmarking de técnicas de ajuste fino.
- Despliegue en local con Ollama o llama.cpp: el GGUF Q4_K_M permite ejecutar inferencias en portátiles o máquinas sin GPU, útil para demos offline y entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento (`train_loss = 3,1722`) y métricas de proceso (0,64 épocas, 7,053 muestras/s, 90,74 s), además de un ejemplo cualitativo de salida. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6-7 GB para pesos más overhead; el ejemplo de uso con `device_map="auto"` referencia `max_new_tokens=160`, compatible con una GPU de 8-12 GB.
- VRAM estimada en Q4_K_M: aproximadamente 2-3 GB, adecuado para portátiles con GPU discreta modesta o incluso CPU.
- GPU recomendadas: Tesla T4 de 16 GB (usada por el autor para el entrenamiento), RTX 3060/4060/4090, A100/H100 como opciones sobredimensionadas para este tamaño.
- Cabe en GPU de consumo sin problema; el GGUF Q4_K_M permite ejecución en CPU pura.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`), `text-generation-inference` (indicado en los tags: `text-generation-inference`, `endpoints_compatible`), llama.cpp (`llama-cli -hf cosmichackerx/llama3.2-3b-roastmaster:Q4_K_M`), Ollama (`ollama run hf.co/cosmichackerx/llama3.2-3b-roastmaster`), LM Studio, y vLLM sobre los pesos bf16 fusionados según la model card.
- Latencia y throughput: no disponibles más allá de las métricas de entrenamiento; no se publican datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-RoastMaster | ~3B | 1.536 tokens de entrenamiento (base hasta 128K) | Roast y comedia | Llama 3.2 Community License | Safetensors bf16 y GGUF Q4_K_M |
| Llama-3.2-3B-Instruct (modelo base) | ~3B | 128.000 tokens | Instrucciones generales | Llama 3.2 Community License | Amplia distribución oficial |
| Qwen2.5-3B-Instruct | ~3B | 32.768 tokens | Instrucciones generales multilingües | Apache 2.0 | Amplia distribución |
| Mistral-7B-Instruct (comparativa de tamaño superior) | ~7B | 32.000 tokens | Instrucciones generales | Apache 2.0 | Amplia distribución |

RoastMaster es un ajuste específico sobre Llama-3.2-3B-Instruct: mantiene el tamaño de 3B del base pero reduce el contexto operativo documentado a 1.536 tokens y restringe el idioma al inglés. Frente a instructivos generales como Qwen2.5-3B-Instruct, ofrece menor cobertura de tareas y peor soporte multilingüe, a cambio de una personalidad más marcada en comedia. Frente a Mistral-7B-Instruct, es la mitad de tamaño y cabe en hardware más modesto, aunque su licencia Llama 3.2 impone condiciones adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgos; al estar entrenado en inglés y sobre un dataset de 1.000 ejemplos de roasts, puede reproducir estereotipos cómicos y humor derivado de tópicos.
- Riesgo de alucinación: alto en un modelo de 3B especializado en comedia; no verifica hechos y puede inventar detalles biográficos o circunstanciales en formato de broma.
- Restricción de idioma: solo inglés documentado; el uso en castellano no está garantizado y la calidad esperada es baja.
- Contexto efectivo: aunque el modelo base soporta hasta 128.000 tokens, el ajuste se entrenó con `max_seq_length=1536`; el comportamiento más allá de esa longitud no está validado y degradará con mayor probabilidad.
- Licencia: Llama 3.2 Community License, con restricciones para uso comercial (requiere cumplir la política de uso aceptable de Meta y, en función del caso, condiciones de atribución); conviene revisarlas antes de desplegarlo en producción.
- Advertencia ética del autor: uso destinado a comedia y entretenimiento; no debe emplearse para acoso ni discurso de odio. Aplicaciones en producción que lo usen para atender usuarios deberían añadir filtros de contenido y revisión humana.
- Reproducibilidad y mantenimiento: es un fine-tune comunitario con 80 pasos y 0,64 épocas; no se documentan evaluaciones independientes ni versionado de evaluaciones, lo que limita la confianza en despliegues críticos.
- No se documenta soporte de tool calling, visión, audio ni razonamiento de varios pasos; cualquier aplicación que lo requiera debe complementarse con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmichackerx/llama3.2-3b-roastmaster
- Dataset de entrenamiento: https://huggingface.co/datasets/cosmichackerx/roastmaster-1k
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Otros modelos del autor:
  - https://huggingface.co/cosmichackerx/whisper-large-v3-turbo-rtl
  - https://huggingface.co/cosmichackerx/qwen3-4b-roman-urdu
  - https://huggingface.co/cosmichackerx/qwen3-1.7b-codereason
  - https://huggingface.co/cosmichackerx/nova-novel-writer-v1
- Demo WebGPU del autor: https://huggingface.co/spaces/cosmichackerx/chatforge-webgpu
