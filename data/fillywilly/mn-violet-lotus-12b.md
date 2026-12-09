# Fillywilly/MN-Violet-Lotus-12B

## Resumen

MN-Violet-Lotus-12B es un modelo de lenguaje de 12.250 millones de parametros obtenido mediante fusion (merge) de varios modelos derivados de Mistral-Nemo, desarrollado por el usuario Fillywilly (y documentado originalmente por FallenMerick). El objetivo es un modelo especializado en escritura creativa, narrativa, aventuras de texto y roleplay (RP), con un enfasis declarado en la "inteligencia emocional" y la adherencia a personalidades de personaje amplias y variadas.

Tecnicamente es un transformer denso de arquitectura Mistral-Nemo (12B), con pesos en formato safetensors y bfloat16, distribuido bajo licencia CC-BY-4.0. No incorpora innovaciones arquitectonicas propias: su valor reside en la receta de fusion, que combina modelos afinados para RP y creatividad sobre un ancla instructiva general (Mistral-Nemo-Instruct-2407) para preservar coherencia y evitar derivas excesivamente verbosas.

Es relevante para quienes construyen aplicaciones de ficcion interactiva, RP o generacion de prosa en ingles y buscan un modelo de tamano medio (12B) desplegable en GPU de consumo, con cuantizaciones GGUF disponibles y un ajuste fino orientado a estilo narrativo mas que a tareas de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral-Nemo) |
| Parametros totales | 12.247.782.400 (12,25B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-Nemo soporta 128k, pero no se confirma para este merge) |
| Tipos de cuantizacion | GGUF disponibles (incluye variantes i1-GGUF); pesos originales en bfloat16 |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 24,5 GB); GGUF en repos de terceros |

## Arquitectura y entrenamiento

El modelo es una fusion de pesos, no un entrenamiento desde cero. Se construyo con mergekit usando el metodo Model Stock (arxiv:2403.19522), anclado sobre mistralai/Mistral-Nemo-Instruct-2407. La receta combina en primer lugar Violet_Twilight-v0.2 y Lumimaid-v0.2-12B mediante SLERP para establecer una base solida de roleplay; despues incorpora MN-12B-Lyra-v4 por su creatividad y rendimiento en RP, y Mahou-1.5-mistral-nemo-12B para contener la verbosidad excesiva. El merge final Model Stock empuja los pesos hacia el comportamiento deseado manteniendo Nemo Instruct como referencia estable.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO especificas de este merge; esos datos pertenecen a los modelos base individuales y no se detallan en la model card. La innovacion tecnica destacable es la propia receta de fusion: el uso combinado de SLERP y Model Stock con un ancla instructiva para equilibrar creatividad, coherencia y concision.

## Capacidades

- Generacion de texto narrativo y prosa creativa en ingles (ficcion, relatos, descripciones).
- Roleplay multi-turno con adherencia a personalidades de personaje amplias y variadas.
- Aventuras de texto interactivas (text adventure) con continuidad narrativa.
- Conversacion general en ingles, heredada del ancla Mistral-Nemo-Instruct.
- Se declara un enfasis en "inteligencia emocional" en las respuestas (segun el autor, sin metrica publica verificable).
- Soporte de tool calling / function calling: no confirmado para este merge en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo esta orientado a creatividad, no a tareas agenticas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Escritura de ficcion asistida: el modelo genera prosa narrativa coherente y con estilo, adecuado para borradores de relatos, dialogos y descripciones donde prima la calidad literaria sobre el razonamiento logico.
- Roleplay conversacional: gracias a su base de RP (Violet Twilight, Lumimaid, Lyra), mantiene personajes consistentes a lo largo de conversaciones multi-turno, util para chatbots de personaje y plataformas de entretenimiento.
- Aventuras de texto interactivas: puede actuar como narrador y motor de juego, respondiendo a las acciones del jugador y manteniendo el estado narrativo dentro de la ventana de contexto disponible.
- Generacion de contenido para videojuegos: dialogo de NPC, descripciones de objetos y misiones, y variaciones narrativas generadas dinamicamente en ingles.
- Prototipado de asistentes creativos: al ser un 12B desplegable en GPU de consumo, sirve para iterar rapidamente en local sobre ideas de producto de escritura asistida antes de escalar a modelos mayores.
- Fine-tuning posterior: su licencia CC-BY-4.0 y su formato safetensors permiten ajustarlo con LoRA/QLoRA sobre datasets propios de estilo o dominio narrativo.
- Educacion y talleres de escritura: generacion de ejemplos y variaciones de texto para ensenar tecnicas narrativas, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta una puntuacion de 80,00 en su benchmark local de "EQ" (inteligencia emocional) con 100% de respuestas parseadas a 8 bits, sin metodologia publica ni comparacion reproducible con otros modelos.

| Benchmark | Resultado | Notas |
|---|---|---|
| EQ local del autor | 80,00 (100% parseado, 8-bit) | Metrica propia, no estandarizada ni reproducible publicamente |
| MMLU / HumanEval / GSM8K | no disponible | Sin datos publicados |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24-25 GB (pesos) mas overhead de KV cache; requiere GPU de 32 GB o superior (A100 40GB, H100, L40S) o reparto multi-GPU.
- Cuantizacion de 8 bits: en torno a 13-14 GB de VRAM; cabe en RTX 4090 (24 GB) y A6000.
- Cuantizacion de 4 bits (GGUF Q4): aproximadamente 7-8 GB; cabe en RTX 4070 Ti, RTX 4080, RTX 3090 y GPUs consumer de 8-12 GB con margen para contexto moderado.
- Despliegue: compatible con transformers y text-generation-inference (tags del repo); GGUF para llama.cpp, Ollama y LM Studio; tambien viable en vLLM para pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MN-Violet-Lotus-12B | 12,25B | no confirmado (base Nemo 128k) | RP / escritura creativa | CC-BY-4.0 | Hugging Face + GGUF de terceros |
| Mistral-Nemo-Instruct-2407 | 12B | 128k | Instruct general | Apache 2.0 | Hugging Face oficial |
| NeverSleep/Lumimaid-v0.2-12B | 12B | no confirmado | RP / conversacional | no disponible en la informacion | Hugging Face |
| Sao10K/MN-12B-Lyra-v4 | 12B | no confirmado | Creatividad / RP | no disponible en la informacion | Hugging Face |

Frente a Mistral-Nemo-Instruct, este merge sacrifica parte de la generalidad y del soporte multilingue en favor de estilo narrativo y RP. Frente a sus componentes individuales (Lumimaid, Lyra), la receta busca reducir verbosidad y mejorar consistencia de personaje, aunque no hay benchmarks publicos que lo cuantifiquen de forma independiente.

## Limitaciones y advertencias

- Modelo orientado casi exclusivamente al ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos generativos; en contextos de ficcion es esperable, pero debe controlarse en usos informativos.
- Sesgos heredados de los modelos base y de sus datasets de entrenamiento; no se documenta ninguna mitigacion especifica.
- La metrica "EQ" del autor es propia, sin metodologia publica; no debe tomarse como evidencia comparable a benchmarks estandar.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las licencias de los modelos base de la fusion (algunas no detalladas en la informacion disponible).
- No confirmado soporte de tool calling ni comportamiento agentico fiable; no recomendado para pipelines de automatizacion que dependan de llamadas a funciones.
- Al ser un merge sin entrenamiento adicional, puede heredar inconsistencias de sus componentes; se recomienda evaluacion propia antes de produccion.
- La ficha del autor original (FallenMerick) referencia una receta con un modelo no publicado (MN-Twilight-Maid-SLERP-12B), lo que dificulta la reproduccion exacta del merge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fillywilly/MN-Violet-Lotus-12B
- Model card original referenciada: https://huggingface.co/FallenMerick/MN-Violet-Lotus-12B
- GGUF (backyardai): https://huggingface.co/backyardai/MN-Violet-Lotus-12B-GGUF
- GGUF (mradermacher): https://huggingface.co/mradermacher/MN-Violet-Lotus-12B-GGUF
- GGUF i1 (mradermacher): https://huggingface.co/mradermacher/MN-Violet-Lotus-12B-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Componente: https://huggingface.co/Epiculous/Violet_Twilight-v0.2
- Componente: https://huggingface.co/NeverSleep/Lumimaid-v0.2-12B
- Componente: https://huggingface.co/flammenai/Mahou-1.5-mistral-nemo-12B
- Componente: https://huggingface.co/Sao10K/MN-12B-Lyra-v4
- Metodo Model Stock (paper): https://arxiv.org/abs/2403.19522
- mergekit (repositorio): https://github.com/cg123/mergekit
