# LatitudeGames/Shimmer-Pro-31B

## Resumen

Shimmer-Pro-31B es un ajuste fino estilístico de Gemma 4 31B desarrollado por LatitudeGames, la empresa detrás de AI Dungeon, orientado a narrativa interactiva, aventuras de texto y roleplay. Se trata de la versión grande de Shimmer, aplicando el mismo enfoque sobre un modelo base más capaz y consistente. La particularidad técnica es que no se reentrenó el modelo completo: solo se modificó un tensor, la proyección de salida `lm_head`, congelando el resto de los pesos.

El modelo parte de Gryphe/Gemma-4-31B-StyleTune y, según el autor, los pesos son idénticos a esa versión. El ajuste se realizó sobre datos 100 % narrativos, de modo que el estilo de escritura cambia mientras las capacidades subyacentes de Gemma 4 permanecen intactas. Está publicado con licencia Apache 2.0, en inglés, y con pesos en formato safetensors; existe además una versión cuantizada en GGUF.

Su relevancia radica en que demuestra un enfoque de ajuste extremadamente ligero (un único tensor) capaz de alterar de forma medible el estilo de generación: el autor reporta un 60 % menos de clichés por cada 100 palabras y solo un 21,7 % de vocabulario compartido en trigramas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 31B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (versión cuantizada publicada aparte); safetensors sin cuantizar en el repo principal |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 31B a través de Gryphe/Gemma-4-31B-StyleTune. La innovación del ajuste es que, a diferencia de la mayoría de finetunes que actualizan todos los pesos, Shimmer-Pro-31B modifica exactamente un tensor: el `lm_head`, la proyección final que decide el siguiente token. El resto del modelo permaneció congelado durante el entrenamiento.

El entrenamiento se realizó con datos exclusivamente narrativos (100 % narrativos), lo que explica que el cambio afecte al estilo de escritura y no al conocimiento ni al razonamiento. El autor indica que los pesos son idénticos a los de Gemma-4-31B-StyleTune de Gryphe Padar, con quien colaboró en el lanzamiento. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto narrativo con estilo expresivo y ritmo natural, orientado a ficción y storytelling.
- Roleplay y aventuras de texto (text adventure), caso de uso principal del ajuste.
- Conversación multi-turno mediante la plantilla de chat nativa de Gemma 4.
- Razonamiento, código y matemáticas heredados del modelo base Gemma 4 31B (no mejorados por el ajuste).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Aventuras de texto interactivas: el modelo está específicamente entrenado con datos narrativos para mantener coherencia y ritmo en narrativa ramificada, siendo el motor detrás de la experiencia de AI Dungeon (requiere suscripción en esa plataforma).
- Roleplay conversacional: su ajuste de estilo reduce clichés (60 % menos por cada 100 palabras según el autor), lo que mejora la naturalidad en sesiones largas de interpretación de personajes.
- Generación de ficción asistida: escritores pueden usarlo para borradores de narrativa con estilo menos formulaico, aprovechando la baja superposición de trigramas (21,7 %) respecto al base.
- Prototipado de juegos narrativos: desarrolladores pueden integrarlo como backend de diálogo en juegos de texto o RPG, usando la plantilla de chat nativa de Gemma 4.
- Evaluación de técnicas de ajuste ligero: investigadores pueden estudiar cómo un único tensor (`lm_head`) altera el estilo sin tocar el resto de la red, como caso de estudio de style-tuning.
- Despliegue local con cuantización: gracias a la versión GGUF publicada, es viable ejecutarlo en entornos con recursos limitados para experimentación con narrativa generada.

## Benchmarks y rendimiento

El autor reporta dos métricas comparativas frente al modelo instruct base, evaluadas sobre 200 prompts de roleplay:

| Metrica | Base instruct | Shimmer-Pro-31B |
|---|---|---|
| Clichés por 100 palabras | 1,23 | 0,52 (60 % menos) |
| Vocabulario compartido en trigramas | — | 21,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el tamaño del repositorio es de 65,4 GB en safetensors, lo que orienta a un despliegue en GPU de gama alta o con cuantización GGUF.
- GPU recomendadas: no especificadas por el autor; por tamaño (31B) cabría esperar A100/H100 o GPUs con suficiente VRAM para pesos completos, y GPUs consumer solo con cuantización agresiva.
- Cabe en consumer GPU: no confirmado; depende de la cuantización GGUF elegida (no se detallan niveles en la información disponible).
- Opciones de despliegue: la model card solo menciona la versión GGUF para pesos cuantizados; no se documentan vLLM, llama.cpp, Ollama ni TGI explícitamente.
- Latencia y throughput: no disponibles.
- Configuración de inferencia recomendada: temperature 1.0, min_p 0.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shimmer-Pro-31B | 31B | No disponible | Style-tune narrativo (solo `lm_head`) | Apache 2.0 | HF + GGUF |
| Gryphe/Gemma-4-31B-StyleTune | 31B | No disponible | Style-tune base (pesos idénticos) | No disponible | HF |
| Shimmer-26B-A4B | 26B (A4B) | No disponible | Style-tune narrativo, hermano menor | No disponible | HF |

Shimmer-Pro-31B comparte pesos con Gemma-4-31B-StyleTune, por lo que su diferencia real es la publicación bajo Apache 2.0 y su integración en AI Dungeon. Frente a Shimmer-26B-A4B, el autor lo describe como el hermano mayor sobre un modelo base más inteligente y consistente.

## Limitaciones y advertencias

- El ajuste cambia el estilo de escritura, no el conocimiento ni el razonamiento: hereda las fortalezas y debilidades de Gemma 4 31B en todo lo demás.
- Solo soporta inglés según la model card.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo narrativo, la generación de contenido ficticio es esperable.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el acceso a la experiencia alojada en AI Dungeon requiere suscripción.
- El recuento de parámetros (31B) está sin verificar según Hugging Face; no debe inferirse VRAM a partir de él.
- No se documentan contexto máximo, soporte de tool calling ni rendimiento en tareas no narrativas.
- El modelo tiene muy poca tracción en Hugging Face (1 descarga, 1 like en el momento de la ficha), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LatitudeGames/Shimmer-Pro-31B
- Versión GGUF: https://huggingface.co/LatitudeGames/Shimmer-Pro-31B-GGUF
- Modelo base (StyleTune): https://huggingface.co/Gryphe/Gemma-4-31B-StyleTune
- Hermano menor (Shimmer-26B-A4B): https://huggingface.co/LatitudeGames/Shimmer-26B-A4B
- Perfil del autor del StyleTune: https://huggingface.co/Gryphe
- Demo / plataforma: https://aidungeon.com
