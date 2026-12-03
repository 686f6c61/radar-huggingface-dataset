# jcursed/lunar-memories-26b-a4b-exl3-5bpw

## Resumen

Lunar-Memories-26B-A4B EXL3 5 bpw es una cuantización en formato EXL3 del modelo Sorihon/Lunar-Memories-26B-A4B, publicada por el usuario jcursed para su uso con TabbyAPI y el backend exllamav3. El modelo base es a su vez un merge de modelos creado con mergekit mediante el método Karcher Mean, que combina un checkpoint local no publicado (R11) con Gryphe/Gemma-4-26B-A4B-StyleTune-V2, ambos derivados de la familia Gemma 4 de arquitectura MoE.

La relevancia de esta publicación es práctica: ofrece una versión cuantizada a 5 bits (5,345 bpw efectivos) de un modelo MoE de aproximadamente 26.000 millones de parámetros totales, empaquetada en 18 GB en disco, lo que permite desplegarlo en hardware de consumo de gama alta con una pérdida de precisión moderada. El repositorio incluye únicamente los pesos cuantizados en safetensors para exllamav3, no el modelo original en bf16.

No se dispone de información publicada sobre la composición del dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks del modelo base ni de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma 4 (gemma4) |
| Parametros totales | 26B nominales en el nombre; 9.606.207.950 parámetros en los tensores safetensors del repo cuantizado |
| Parametros activos | A4B según nomenclatura del modelo base (aproximadamente 4B activos); no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,0 bpw objetivo, 5,345 bpw efectivos (embeddings, head y norms en mayor precisión); calibrado con 250 filas x 2048 tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (codebook mul1 + índice trellis) |

## Arquitectura y entrenamiento

El modelo base es un merge de dos checkpoints mediante el método Karcher Mean implementado en mergekit, con dtype bfloat16: un checkpoint local denominado R11 (no publicado en Hugging Face) y Gryphe/Gemma-4-26B-A4B-StyleTune-V2. La arquitectura subyacente es la de Gemma 4 en configuración MoE con 26B de parámetros totales y aproximadamente 4B activos por token, según la nomenclatura A4B del nombre del modelo.

La cuantización EXL3 aplica un esquema de codebook multiplicativo (mul1) con índice trellis, calibrado sobre 250 filas de 2048 tokens, manteniendo embeddings, cabeza de salida y capas de normalización en mayor precisión para preservar la calidad. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base incorporó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código, heredados del modelo base Gemma 4; sin datos específicos publicados.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles.
- Modo thinking o etiquetas think: no confirmado.
- Visión y audio: no disponibles.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: los 18 GB en disco y el formato EXL3 permiten cargar el modelo con TabbyAPI en GPUs con 24 GB de VRAM, útil para prototipado sin depender de la nube.
- Asistente conversacional autoalojado: el tag conversational y la arquitectura MoE con 4B activos permiten respuestas con latencia reducida en comparación con un modelo denso de 26B.
- Generación de texto creativo y estilizado: el merge incorpora StyleTune-V2, orientado a estilo, lo que lo hace adecuado para tareas de redacción con tono controlado.
- Experimentación con cuantización EXL3: sirve como referencia para evaluar la pérdida de calidad de 5 bpw frente al modelo base en bf16 en tareas propias.
- Integración en pipelines de inferencia con TabbyAPI: compatible con el backend exllamav3, lo que facilita exponerlo como API compatible con OpenAI en entornos internos.
- Evaluación comparativa de merges: útil para investigadores que quieran medir el efecto del método Karcher Mean frente a otros métodos de fusión sobre la misma base Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB para los pesos EXL3 más overhead de contexto y caché KV; se recomienda al menos 24 GB para contexto amplio.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, A6000, L40S; A100 y H100 para despliegues multiusuario.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM.
- Opciones de despliegue: TabbyAPI con backend exllamav3 (soporte exl3); no compatible con llama.cpp, Ollama ni vLLM en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jcursed/lunar-memories-26b-a4b-exl3-5bpw | 26B MoE (4B activos) | no disponible | Apache 2.0 | EXL3 safetensors | Cuantización 5 bpw para TabbyAPI |
| Sorihon/Lunar-Memories-26B-A4B | 26B MoE (4B activos) | no disponible | Apache 2.0 | safetensors bf16 | Modelo base sin cuantizar |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B MoE (4B activos) | no disponible | no disponible | safetensors | Uno de los checkpoints del merge |

## Limitaciones y advertencias

- La cuantización a 5 bpw introduce degradación de calidad respecto al modelo base en bf16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El modelo base es un merge experimental de un checkpoint local no publicado (R11) y un StyleTune, sin documentación sobre datos de entrenamiento ni evaluación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos para este checkpoint.
- Sesgos conocidos: no documentados; se heredan los de la familia Gemma 4 y los del corpus de los checkpoints fusionados.
- Idiomas soportados no declarados; el rendimiento fuera del inglés es incierto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos de origen del merge (Gemma y StyleTune) antes de producción.
- Formato EXL3 restringido a exllamav3 y TabbyAPI; no es portable a otros runners sin reconversión.
- El número de parámetros en safetensors (9.606.207.950) no coincide con los 26B nominales del nombre, probablemente por el empaquetado cuantizado; conviene validar la carga antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcursed/lunar-memories-26b-a4b-exl3-5bpw
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-26B-A4B
- Checkpoint fusionado StyleTune: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- mergekit: https://github.com/cg123/mergekit
- Paper del método Karcher Mean: https://arxiv.org/abs/2603.04972
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
