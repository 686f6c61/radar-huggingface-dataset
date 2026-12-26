# aikexue170/rewrite2-4b-bf16

## Resumen

Rewrite2 4B BF16 es un modelo de lenguaje de 4.539.265.536 parámetros orientado exclusivamente a la reescritura de texto en chino, distribuir por el usuario aikexue170. Se trata de un ajuste fino mediante LoRA de la base Qwen3.5-4B, entrenada sobre el conjunto de datos V12.5 de reescritura pura compuesto por 25.647 entradas. El repositorio se presenta como un archivo histórico de la segunda generación de la familia Rewrite2, y la propia model card recomienda migrar a la familia rewrite4-flash para casos de uso nuevos.

La tarea que resuelve es concreta: reescribir fragmentos de novela manteniendo el sentido pero comprimiendo la salida entre 0,6 y 0,9 veces la longitud del texto original. No soporta expansión, ni razonamiento libre, ni etiquetas think activas: la plantilla se fijó en modo sin razonamiento y el modelo genera directamente la prosa reescrita. Su relevancia actual es limitada por su condición de versión antigua, aunque resulta útil como material de estudio de ajustes con LoRA pequeña sobre bases de la familia Qwen3.5 y como referencia para tareas de estilo literario en chino.

El tamaño del repositorio es de 9,1 GB en dos shards, con pesos en BF16 (aproximadamente 8,45 GiB). La ventana de contexto utilizada en el ejemplo de despliegue es de 4096 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica MoE) |
| Longitud de contexto | 4096 en el ejemplo de despliegue con vLLM; máximo nativo no disponible |
| Tipos de cuantización | BF16 (publicado); existen variantes FP8 W8A8, NVFP4 W4A4 y GGUF Q8_0 / Q4_K_M en la familia Rewrite2 |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio principal); GGUF en la variante Q8_0 / Q4_K_M |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA con rango 32 y alpha 64 sobre un conjunto de datos V12.5 de reescritura pura de 25.647 entradas. No se indica que haya pasado por RLHF ni DPO ni que se hayan aplicado etapas posteriores de alineación. La plantilla de chat se fijó únicamente con un mensaje `user` y etiquetas think vacías, de modo que el modelo no entra en modo razonamiento aunque se active la opción correspondiente.

La innovación práctica del ajuste es operativa: el modelo hereda la capacidad de generación de Qwen3.5, pero se limita a tareas de reescritura sin expandir. La propia model card recomienda entregar una instrucción predefinida (`INSTRUCTION_rewrite.txt`) concatenada con el fragmento original de 500 a 1.200 caracteres chinos. Para textos de más de 1.500 caracteres aconseja segmentar el contenido. Este patrón de datos y plantilla es característico de un SFT de dominio estrecho más que de un modelo conversacional general.

## Capacidades

- Generación de texto en chino con estilo de reescritura literaria.
- Compresión controlada del original (aprox. 0,6 a 0,9 veces la longitud de entrada).
- Ejecución en modo sin razonamiento con etiquetas think vacías inyectadas por la plantilla.
- Compatibilidad con la API OpenAI a través de servidores como vLLM (`served-model-name` y ruta `/v1`).
- Soporte de decodificación con parámetros de repetición ajustados (temperature 0,7, top_p 0,9, top_k 50, repetition_penalty 1,08, max_tokens 1200-1600).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingüe más allá del chino.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas pese a la etiqueta `image-text-to-text` heredada del pipeline del Hub.

## Casos de uso

- Reescritura literaria de capítulos cortos: introducir fragmentos de 500 a 1.200 caracteres chinos junto con la instrucción fija y obtener una versión comprimida apta para sinopsis o capítulos condensados. La ventana de 4096 tokens permite documentar la instrucción completa y varios párrafos en una sola pasada.
- Preparación de resúmenes editoriales: usar el modelo para comprimir borradores de novela antes de enviarlos al editor, aprovechando su rango de salida 0,6-0,9 veces el original frente a un modelo de propósito general que tiende a expandir.
- Normalización de estilo en pipelines de publicación: aplicar el modelo a lotes de capítulos en formato txt o JSON y almacenar las salidas como material de segunda lectura. La API compatible con OpenAI permite integrarlo en scripts batching.
- Investigación sobre SFT de dominio estrecho: como referencia reproducible de un ajuste LoRA r=32 / alpha=64 sobre Qwen3.5-4B con un dataset pequeño (25.647 muestras). Útil para estudiar cómo se comporta una base de 4B en reescritura pura.
- Base para prototipos de escritura asistida en chino: combinado con una interfaz propia de chat, puede ofrecer a autores una opción de "condensar pasaje" antes de decisiones de edición.
- Evaluación de cuantizaciones: al existir variantes FP8, NVFP4 y GGUF, se puede comparar la pérdida de calidad de la tarea de reescritura entre precisiones y estimar compromisos de VRAM en tarjetas de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM de inferencia en BF16: aproximadamente 8,5 GiB según la model card (repositorio de 8,45 GiB en dos shards).
- GPU recomendadas: tarjetas con 16 GB o más de VRAM, según el propio autor.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más (por ejemplo RTX 4080 16 GB, RTX 4060 Ti 16 GB, RTX 5070 Ti) manteniendo la precisión BF16; las variantes cuantizadas reducen el requisito.
- Estimaciones por cuantización según la familia: BF16 ≈ 8,45 GiB, FP8 W8A8 ≈ 5,15 GiB, NVFP4 W4A4 ≈ 3,70 GiB, GGUF Q8_0 ≈ 4,48 GB y GGUF Q4_K_M ≈ 2,71 GB.
- Despliegue: vLLM (comando oficial con `--trust-remote-code --max-model-len 4096 --gpu-memory-utilization 0.50`), llama.cpp y Ollama si se emplea la variante GGUF, y servidores compatibles con la API OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewrite2 4B BF16 (este) | ≈4,54 B | 4096 en despliegue recomendado | Reescritura de novela en chino, sin expandir | Apache 2.0 | Hugging Face, variantes BF16 / FP8 / NVFP4 / GGUF |
| Qwen/Qwen3.5-4B (base) | ≈4 B (según nomenclatura) | no disponible | Modelo general de texto | Apache 2.0 | Hugging Face |
| Rewrite4-flash (mid checkpoint, familia recomendada por el autor) | no disponible | no disponible | Reescritura con RL | no disponible | Hugging Face (colección `beileng/rewrite4-flashbrpo-...`) |

No se dispone de datos de benchmarks ni de parámetros activos para los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo histórico y la propia model card recomienda usar rewrite4-flash para casos de uso nuevos.
- Solo realiza reescritura con compresión; no permite expandir y falla si se le pide una tarea general.
- No razona: la plantilla fija etiquetas think vacías, de modo que activar `enable_thinking` puede degradar la salida.
- Riesgo de repetición si no se aplica `repetition_penalty` (1,08 recomendado) o si no se acota `max_tokens`.
- Fragmentos de entrada por encima de 1.500 caracteres chinos deben dividirse; la ventana recomendada es de 4096 tokens en vLLM.
- Soporte lingüístico limitado al chino: el modelo no está ajustado para otros idiomas y la generación en castellano no está documentada ni es esperable.
- Riesgo de alucinación contenido en el modelo en tareas de reescritura libre: puede modificar detalles del original si no se acompaña de la instrucción `INSTRUCTION_rewrite.txt`.
- Existe una discrepancia entre el autor identificado en los metadatos del Hub (aikexue170) y las referencias a `beileng/...` en la model card; verificar el origen del checkpoint antes de desplegarlo en producción.
- La etiqueta `image-text-to-text` del Hub aparece junto a `text-generation`; el modelo es de texto y no se documenta uso multimodal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aikexue170/rewrite2-4b-bf16
- Colección rewrite4-flash (recomendada por el autor): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Colección Rewrite2: https://huggingface.co/collections/beileng/rewrite2-6addc8ba5cf87498190c1ed5
- Variante BF16 (referenciada en la model card): https://huggingface.co/beileng/rewrite2-4b-bf16
- Variante FP8 W8A8: https://huggingface.co/beileng/rewrite2-4b-fp8
- Variante NVFP4 W4A4: https://huggingface.co/beileng/rewrite2-4b-nvfp4
- Variante GGUF Q8_0 / Q4_K_M: https://huggingface.co/beileng/rewrite2-4b-gguf
