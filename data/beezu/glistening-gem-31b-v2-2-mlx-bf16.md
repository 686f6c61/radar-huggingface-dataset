# beezu/Glistening-Gem-31B-v2.2-mlx-bf16

## Resumen

Glistening-Gem-31B-v2.2-mlx-bf16 es la conversión al formato MLX (Apple Silicon) del modelo Glistening-Gem-31B-v2.2, un merge creativo de 31B parámetros construido por sophosympatheia sobre la base de google/gemma-4-31B-it. Esta variante concreta la publica el usuario beezu, que ha convertido los pesos originales a bf16 en formato MLX usando mlx-lm 0.32.2 para su ejecución nativa en hardware Apple. El modelo está pensado para generación de texto creativo y conversacional, no para tareas de razonamiento o código de alta precisión.

El modelo es un merge de cinco ingredientes (Artemis-31B-v1.2, una versión experimental Artemis-31B-v1p, G4-MeroMero-v2-31B, G4-LuneLight-31B y gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic) fusionados mediante mergekit sobre la base Gemma 4 31B instruct. El objetivo declarado del autor es maximizar creatividad y coherencia en escritura, sacrificando deliberadamente la coherencia del modo de razonamiento (thinking mode), que el autor desaconseja explícitamente.

Es relevante para desarrolladores que trabajen en Mac con chip Apple Silicon y necesiten un modelo de 31B en bf16 ejecutable localmente vía MLX, con licencia Apache 2.0 y orientación a tareas creativas. Su naturaleza de merge experimental y su bajo número de descargas (123) lo sitúan como una opción de nicho, no como un modelo de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 31B instruct), fusionado mediante mergekit |
| Parámetros totales | 30.697.345.280 (≈30,7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (este repo); el ecosistema Gemma 4 admite cuantizaciones GGUF/MLX de terceros, no documentadas en esta ficha |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (bf16) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Se construye con mergekit sobre google/gemma-4-31B-it como base, combinando cinco modelos: TheDrummer/Artemis-31B-v1.2, TheDrummer's Artemis-31B-v1p (build experimental nunca publicado en el Hub, recuperado desquantizando BeaverAI/Artemis-31B-v1p-GGUF a bf16), zerofata/G4-MeroMero-v2-31B, zerofata/G4-LuneLight-31B y llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic. La arquitectura subyacente es la de Gemma 4 31B instruct (transformer decoder-only), por lo que hereda sus características de atención y tokenizador.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en los ingredientes; esos datos corresponden a los modelos originales y no se documentan en esta model card. La innovación técnica del modelo es precisamente el proceso de fusión: el autor indica que esta versión es una mejora incremental sobre sus releases previos de Glistening Gem, con "ligeramente mejor creatividad y coherencia". No se documentan técnicas como decodificación especulativa o atención lineal específicas de este merge.

## Capacidades

- Generación de texto creativo y conversacional en inglés, orientada a ficción, narrativa y diálogo.
- Escritura creativa con estilo y coherencia mejorados respecto a releases previos del mismo autor.
- Conversación multi-turno (pipeline text-generation, tag conversational).
- Modo de razonamiento (thinking mode) presente en la base Gemma 4, pero el autor lo desaconseja explícitamente por la pérdida de coherencia introducida por el merge.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y multi-step reasoning: no documentado; el autor desaconseja el uso de razonamiento.
- Contenido sin censura parcial (tag not-for-all-audiences y componente uncensored-heretic), con las salvedades de seguridad que ello implica.

## Casos de uso

- Escritura creativa y narrativa: el modelo está optimizado para generar prosa con estilo y coherencia, por lo que encaja en la generación de relatos, guiones y borradores literarios donde la creatividad prima sobre la precisión factual.
- Roleplay y personajes conversacionales: su orientación a diálogo y su componente uncensored lo hacen adecuado para chatbots de personaje con libertad expresiva, siempre con filtros de seguridad externos en producción.
- Generación de contenido de marketing y copy creativo: variaciones de eslóganes, textos publicitarios y brainstorming de ideas donde se busca diversidad estilística.
- Asistencia de escritura en local en Mac: al estar en formato MLX bf16, permite ejecutar un modelo de 31B en Apple Silicon sin depender de la nube, útil para escritores que trabajan con material confidencial.
- Prototipado de aplicaciones conversacionales en macOS: desarrolladores que quieran probar interacciones multi-turno con un modelo de 31B local antes de migrar a infraestructura de servidor.
- Experimentación con merges de modelos: investigadores interesados en evaluar el efecto de fusiones creativas sobre la coherencia conversacional pueden usar este modelo como caso de estudio reproducible vía mergekit.
- Generación de diálogo para videojuegos o narrativa interactiva: su tono creativo y su capacidad conversacional encajan en prototipos de NPCs con personalidad, con la advertencia de revisar el contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser bf16 con 30,7B parámetros, los pesos ocupan aproximadamente 61,4 GB (tamaño del repo); la inferencia requiere en torno a 62-70 GB de memoria unificada o VRAM, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: en el ecosistema MLX, chips Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64 GB+). En CUDA, A100 80 GB o H100 80 GB para bf16 sin cuantizar.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB (RTX 4090) en bf16; requeriría cuantización a 4-8 bits no incluida en este repo. En Apple Silicon, sí cabe en configuraciones de 64 GB o más.
- Opciones de despliegue: MLX (mlx-lm 0.32.2 o superior) es el backend nativo de este repo; para CUDA se necesitaría convertir los pesos o usar el modelo base en safetensors estándar con vLLM, TGI o llama.cpp (este último requeriría GGUF, no incluido aquí).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Orientación |
|---|---|---|---|---|---|
| Glistening-Gem-31B-v2.2-mlx-bf16 | 30,7B | no disponible | Apache 2.0 | MLX safetensors bf16 | Creatividad / conversación |
| google/gemma-4-31B-it (base) | ~31B | no disponible | Gemma license | safetensors | Instrucciones generales |
| sophosympatheia/Glistening-Gem-31B-v2.2 (original) | 30,7B | no disponible | Apache 2.0 | safetensors | Creatividad / conversación |
| TheDrummer/Artemis-31B-v1.2 (ingrediente) | ~31B | no disponible | no disponible | safetensors | Creatividad / roleplay |

La comparación directa con alternativas de la misma categoría (merges creativos de 31B) es limitada porque los datos de benchmarks y contexto no están publicados en las model cards consultadas. La diferencia clave de esta variante frente al original es el formato MLX, que la hace ejecutable en Apple Silicon, y frente a la base Gemma 4 es la orientación creativa y la reducción de censura.

## Limitaciones y advertencias

- El autor desaconseja explícitamente el uso del thinking mode: el merge maximiza creatividad a costa de la coherencia del razonamiento, por lo que las tareas que dependen de cadenas de pensamiento pueden degradarse.
- Riesgo de artefactos en la generación: el autor recomienda subir Min-P y usar ajustes de sampler conservadores para estabilizar la salida.
- Riesgo de alucinación: al ser un modelo orientado a creatividad y sin benchmarks publicados, no hay garantías de precisión factual; no debe usarse para tareas que requieran veracidad estricta sin verificación.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está garantizado.
- Contenido sin censura parcial: el tag not-for-all-audiences y el ingrediente uncensored-heretic implican que el modelo puede generar contenido sensible; requiere filtros y moderación en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia de Google que conviene revisar para asegurar el cumplimiento en despliegues comerciales.
- Naturaleza experimental: es un merge de nicho con 123 descargas y 0 likes; no hay validación comunitaria extensa ni benchmarks que respalden su calidad frente a alternativas.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que dificulta planificar aplicaciones con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beezu/Glistening-Gem-31B-v2.2-mlx-bf16
- Modelo base del merge: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Base original Gemma 4 31B instruct: https://huggingface.co/google/gemma-4-31B-it
- Ingrediente Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Ingrediente Artemis-31B-v1p (GGUF de referencia): https://huggingface.co/BeaverAI/Artemis-31B-v1p-GGUF
- Ingrediente G4-MeroMero-v2-31B: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Ingrediente G4-LuneLight-31B: https://huggingface.co/zerofata/G4-LuneLight-31B
- Ingrediente Ortenzya The Creative Wordsmith: https://huggingface.co/llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic
- Paper de referencia (arxiv:2406.11617): https://arxiv.org/abs/2406.11617
