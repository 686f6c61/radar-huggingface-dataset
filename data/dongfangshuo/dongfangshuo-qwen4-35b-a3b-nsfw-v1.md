# dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 es un ajuste fino (LoRA fusionado a BF16) del modelo MoE Qwen4-35B-A3B, desarrollado por el usuario dongfangshuo. El modelo está especializado en generación de texto creativo en chino simplificado para contenido adulto (NSFW), con énfasis en novelas largas, roleplay en entornos tipo SillyTavern y partidas de rol de mesa. Mantiene la capacidad multimodal de imagen-a-texto del modelo base.

El modelo parte de una cadena de derivaciones que incluye Qwen/Qwen4-35B-A3B, OpenUncensored/Qwen4-35B-A3B-Uncensored y Gryphe/Qwen4-35B-A3B-StyleTune. Su relevancia radica en ofrecer una alternativa sin censura para escritura creativa en chino con un modelo MoE de gran tamaño (etiqueta "35B-A3B", sin verificar), con pesos completos en BF16 y cuantizaciones GGUF y NVFP4 publicadas en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer multimodal imagen-texto |
| Parametros totales | 35B (según etiqueta del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (según etiqueta; sin verificar) |
| Longitud de contexto | No disponible en la model card; el autor recomienda ventana de 64K a 131K tokens, con degradación por encima de 256K |
| Tipos de cuantizacion | BF16 (repo principal), GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, NVFP4 (W4A4 gs16) en repo GGUF |
| Idiomas soportados | Chino simplificado (zh) principalmente; inglés básico funcional pero con regresión en escritura creativa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~106 GiB), LoRA separado (0.49 GiB), GGUF, NVFP4 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer de arquitectura MoE con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text) y etiqueta qwen4_moe. El ajuste fino se realizó mediante LoRA sobre las capas de expertos L20..39 con rango r=8 y sobre lm_head con rango r=128, según se detalla en el repositorio. Los pesos LoRA se publican por separado junto con un recipe.json.

El entrenamiento se centró exclusivamente en chino simplificado para contenido adulto: novelas largas, roleplay y partidas de rol. El autor advierte de que el modelo emplea etiquetas think con razonamiento configurable (reasoning_effort y reasoning_budget_tokens), y recomienda fijar reasoning_effort en "low" con un presupuesto de 1024 tokens, sin desactivar la cadena de pensamiento. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto creativo en chino simplificado, orientado a narrativa larga (el autor indica que el rango de 4.000 caracteres por salida es el óptimo, con estabilidad hasta 8.000-12.000 caracteres y hasta cerca de 20.000 con esquema detallado).
- Roleplay multi-turno en entornos tipo SillyTavern, con soporte para personajes múltiples y barras de estado complejas.
- Comprensión de imágenes (pipeline image-text-to-text), con codificador visual mmproj-BF16 en el repositorio GGUF.
- Razonamiento configurable mediante etiquetas think con presupuesto de tokens ajustable (reasoning_effort, reasoning_budget_tokens).
- Capacidad multilingüe limitada: chino funcional y inglés básico para preguntas, código y traducción, pero con regresión notable en escritura creativa en inglés.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.
- Contenido sin censura (uncensored) para temáticas adultas.

## Casos de uso

- Escritura de novelas adultas en chino: el modelo mantiene coherencia narrativa en salidas de 4.000 a 12.000 caracteres con parámetros de muestreo recomendados (temperatura 0,72, top_p 0,92, repetition_penalty 1,03), lo que lo hace adecuado para generación por capítulos.
- Roleplay en SillyTavern: con ventana de contexto de 64K a 131K tokens y soporte de barras de estado, puede gestionar conversaciones multi-personaje con seguimiento de estado.
- Partidas de rol de mesa asistidas: aunque el autor no lo recomienda para este uso, el modelo puede mantener tramas y fichas de personaje en sesiones largas si se le proporciona un esquema detallado.
- Generación de contenido para comunidades de escritura creativa en chino: al estar sin censura, permite temáticas que modelos alineados rechazan.
- Procesamiento de imágenes con descripción en chino: gracias al pipeline image-text-to-text y al codificador visual mmproj, puede generar descripciones o narrativa a partir de imágenes.
- Traducción y asistencia en inglés básico: el autor indica que preguntas cotidianas, código y traducción inglés-chino siguen funcionando, aunque sin mejoras respecto al modelo base.
- Investigación sobre ajuste fino con LoRA en modelos MoE: el repositorio publica los pesos LoRA y el recipe.json, lo que permite reproducir o adaptar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- BF16 completo: ~106 GiB en 33 shards; requiere múltiples GPU de alta gama (A100 80GB, H100 80GB) o carga en CPU con memoria suficiente.
- GGUF Q4_K_M (recomendado por el autor): 41,3 GiB; probado en Basalt v0.10 con 32 GB de VRAM, con la opción de descargar las capas PLE a CPU mediante la opción -ot en llama.cpp.
- GGUF Q3_K_M: 37,1 GiB; pensado para llama.cpp con PLE en CPU (pendiente de pruebas según el autor).
- GGUF Q5_K_M: 44,6 GiB; para entornos con alta VRAM o memoria RAM.
- GGUF Q6_K: 48,1 GiB; para entornos con alta VRAM o memoria RAM.
- GGUF Q8_0: 55,9 GiB; requiere 64 GB o más de VRAM o memoria.
- NVFP4 (W4A4 gs16): 67,4 GB; orientado a GPU RTX 50 (Blackwell) con vLLM (pendiente de pruebas).
- Codificador visual mmproj-BF16: 0,84 GiB adicionales para uso multimodal en GGUF.
- Opciones de despliegue: Transformers, vLLM, llama.cpp, Basalt v0.10. No se mencionan Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 | 35B-A3B (sin verificar) | 64K-131K recomendado | NSFW en chino, roleplay, novelas | Apache 2.0 | Hugging Face (repo principal + GGUF) |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B-A3B (sin verificar) | No disponible | Estilo creativo, multilingüe | No disponible | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B (sin verificar) | No disponible | Sin censura, multilingüe | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B (sin verificar) | No disponible | Modelo base multimodal | No disponible | Hugging Face |

El autor señala que, para escritura en inglés o roleplay en inglés, conviene usar Qwen4-35B-A3B-Uncensored-Abliterated o Gryphe/Qwen4-35B-A3B-StyleTune en lugar de este modelo.

## Limitaciones y advertencias

- El ajuste está orientado exclusivamente al chino simplificado: la escritura creativa en inglés presenta regresión, con aparición de caracteres chinos, repeticiones o cortes prematuros.
- Contexto: por encima de 64K tokens el modelo puede recordar incorrectamente valores numéricos o contraseñas; el autor desaconseja superar 256K.
- Razonamiento: no se debe desactivar la cadena de pensamiento ni asignar presupuestos altos, ya que provoca fragmentación de frases. Se recomienda reasoning_effort "low" y 1024 tokens de presupuesto.
- Muestreo: repetition_penalty debe mantenerse en 1,03 y nunca alcanzar 1,06 o más, ya que provoca pérdida de puntuación, alteración de nombres y texto incoherente.
- Contenido NSFW: el modelo está diseñado para contenido adulto sin censura, lo que implica riesgos legales y de política de uso según la jurisdicción y la plataforma.
- El recuento de parámetros (35B-A3B) no está verificado por la plataforma; no debe inferirse el tamaño real de los pesos ni los requisitos de VRAM a partir de esa etiqueta.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a restricciones legales específicas para material adulto.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria inexistente.

## Enlaces

- Repositorio principal: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- Repositorio GGUF y NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
- Carpeta LoRA: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1/tree/main/lora
- Modelo base StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa para inglés: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
