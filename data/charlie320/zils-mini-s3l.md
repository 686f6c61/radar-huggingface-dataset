# Charlie320/zils-mini-s3l

## Resumen

zils-mini-s3l es un modelo de decisión de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) publicado por el usuario Charlie320 en Hugging Face. Se trata de un fine-tune de Qwen/Qwen3.5-4B en el formato de "chassis" del ecosistema Zils, entrenado en BF16 con pesos de lenguaje ajustados y la torre de visión heredada del modelo padre. Su propósito es servir como "body" (cuerpo) para el pool de modelos `d3-mini` del subred Bittensor 127, un entorno de subastas y agregación de modelos de decisión.

El modelo parte de una media ponderada uniforme de tres cuerpos z3-mini con licencia Apache-2.0: qhoenix/zils-mini-decision-l13_avg678, joamCriff123/zils-mini-sx3 y el propio Charlie320/zils-mini-hx3. Sobre ese punto de partida se aplicó un único fine-tune LoRA de rango 64 con AdamW a learning rate 5e-5, una época y semilla 912, que después se fusionó en los pesos base. La capa de respuesta y la torre de visión permanecen sin cambios respecto al padre.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho dentro de un ecosistema de subred, con cero descargas y cero likes en el momento de la consulta, y sin model card que documente benchmarks, idiomas o pipeline. No obstante, su receta de entrenamiento (46.756 ítems de examen en formato decisión, generados a partir de datos públicos) y su linaje de modelos base resultan informativos para quien investigue técnicas de model souping y fine-tuning de bajo rango sobre Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), con torre de visión heredada del padre |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,54 mil millones de parámetros, adaptado al "chassis layout" del ecosistema Zils. El modelo conserva la torre de visión del padre y mantiene sin modificar la capa de respuesta, lo que sugiere que el ajuste se concentra en las capas de representación intermedias orientadas a la tarea de decisión.

El entrenamiento consta de dos fases. Primero se calculó una media ponderada uniforme de tres cuerpos z3-mini (qhoenix/zils-mini-decision-l13_avg678 en revisión 091c6ebe, joamCriff123/zils-mini-sx3 en revisión 2a84fc71 y Charlie320/zils-mini-hx3 en revisión 98c77915). Sobre esa media se aplicó un fine-tune LoRA de rango 64 con AdamW, learning rate 5e-5, una época y semilla 912, que se fusionó posteriormente. Los datos de entrenamiento son 46.756 ítems de examen en formato decisión, escritos con la receta pública de autoría de Zils (scripts/author_exam.py): 7.120 generados por Claude Opus y 39.636 por un modelo local abierto, Qwen3.8-27B. Se usaron splits de entrenamiento de familias de tareas conocidas y filas de pools públicos de tareas de dominio nuevo (archivos de tareas BIG-bench y splits de otros datasets públicos, en su mayoría validación/test retenidos), excluyendo las tareas BIG-bench empleadas por los exámenes semilla públicos. No se usaron ítems de exámenes de validadores, ítems de exámenes semilla públicos ni filas de relay.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de la base Qwen3.5-4B.
- Tarea principal: respuesta a ítems en formato de examen de decisión (decision-model), orientada a la evaluación dentro del pool `d3-mini` del subred Bittensor 127.
- Capacidades de visión: la torre de visión del padre se mantiene sin cambios, por lo que se conserva la modalidad visual de Qwen3.5-4B (alcance exacto no documentado en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- Modo thinking: no disponible; no se mencionan etiquetas think en la información proporcionada.

## Casos de uso

- Evaluación en subredes de modelos de decisión: el modelo está diseñado como "body" para el pool `d3-mini` del subred Bittensor 127, donde se compara con otros cuerpos mediante exámenes en formato decisión. Se usaría como participante en esas evaluaciones, no como asistente general.
- Investigación en model souping: sirve como ejemplo reproducible de media ponderada de tres checkpoints seguida de un LoRA de rango 64, útil para estudiar cómo afecta el souping a las capacidades de un modelo de 4,5B.
- Estudio de fine-tuning de bajo rango sobre Qwen3.5-4B: la receta (rango 64, lr 5e-5, una época, semilla 912) es un caso concreto para analizar la transferencia de tareas de decisión con datos sintéticos.
- Generación de datos de examen sintéticos: el pipeline documentado (46.756 ítems, 7.120 de Claude Opus y 39.636 de Qwen3.8-27B) puede replicarse para crear conjuntos de evaluación en dominios nuevos.
- Experimentos de destilación de modelos grandes a modelos pequeños: el uso de un modelo de 27B para generar datos de entrenamiento de un modelo de 4,5B es un caso práctico de destilación vía datos.
- Base para fine-tunes posteriores en tareas de clasificación o decisión: al ser Apache-2.0 y estar en safetensors BF16, puede reutilizarse como punto de partida para ajustes específicos, siempre que se respeten las condiciones de los datasets de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos (4,54 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB para pesos; en 4 bits, alrededor de 2,3-3 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en BF16, y en GPUs de 8 GB con cuantización de 8 o 4 bits, pero esto no está confirmado por el autor.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con frameworks como Transformers, vLLM o TGI, pero la model card no documenta ninguna opción de despliegue ni conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Charlie320/zils-mini-s3l | 4,54B | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune LoRA de Qwen3.5-4B para el pool `d3-mini` de Bittensor 127 |
| Qwen/Qwen3.5-4B | aproximadamente 4B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva; arquitectura y torre de visión originales |
| Charlie320/zils-mini-hx3 | no disponible | no disponible | Apache-2.0 (según linaje) | Hugging Face | Cuerpo de la misma línea, usado como uno de los tres componentes de la media inicial |
| qhoenix/zils-mini-decision-l13_avg678 | no disponible | no disponible | Apache-2.0 | Hugging Face | Miembro del soup mini de 2026-11-11, componente de la media inicial |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse con datos sintéticos generados por Claude Opus y Qwen3.8-27B, puede heredar sesgos de esos generadores.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: la model card no especifica longitud de contexto ni idiomas soportados, lo que impide garantizar su comportamiento fuera del inglés o de la tarea de decisión.
- Restricciones de licencia: los pesos son Apache-2.0, pero la model card advierte explícitamente de que se deben comprobar los términos de los datasets de origen antes de reutilizar el modelo, ya que los datos de entrenamiento provienen de datasets públicos con condiciones propias.
- Uso comercial: la licencia Apache-2.0 permite uso comercial de los pesos, pero la procedencia de los datos de entrenamiento puede imponer restricciones adicionales no resueltas en la documentación.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin model card extendida; no es un modelo validado para producción.
- Especificidad de la tarea: está diseñado como cuerpo para un pool de decisión concreto; su rendimiento fuera de ese contexto no está documentado.
- Fecha de creación: la model card indica 2026-11-11, una fecha futura respecto a la mayoría de referencias disponibles; conviene verificar la vigencia de los enlaces y revisiones citadas.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-s3l
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-4B
- Componente del soup: https://huggingface.co/qhoenix/zils-mini-decision-l13_avg678
- Componente del soup: https://huggingface.co/joamCriff123/zils-mini-sx3
- Cuerpo de la línea propia: https://huggingface.co/Charlie320/zils-mini-hx3
- Linaje de hx3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Linaje de hx3: https://huggingface.co/Maincode/Matilda-Decision-v1-Mini
- Linaje de hx3: https://huggingface.co/PelaAI/KnowLine-4B-Gen5
- Script de autoría de exámenes citado en la model card: scripts/author_exam.py (ruta interna del repositorio, no se proporciona URL completa)
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
