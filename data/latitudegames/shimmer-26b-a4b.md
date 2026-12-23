# LatitudeGames/Shimmer-26B-A4B

## Resumen

Shimmer-26B-A4B es un ajuste fino de estilo de Gemma 4 26B-A4B, publicado por LatitudeGames (la empresa detrás de AI Dungeon) y distribuido con licencia Apache 2.0. Se trata de una variante de la StyleTune-V2 de Gryphe Padar cuyos pesos son idénticos a los del modelo base, pero con un matiz técnico poco habitual: el ajuste modifica un único tensor, la proyección de salida `lm_head`, dejando congelado el resto de la red.

El objetivo es puramente estilístico: reducir la dependencia de clichés y frases hechas en narración y roleplay, manteniendo intactas las capacidades de razonamiento y conocimiento del modelo subyacente. Según la model card, el entrenamiento se realizó durante una sola época sobre datos 100 % narrativos.

Su relevancia radica en que demuestra que un ajuste quirúrgico de la capa de salida puede alterar de forma medible la voz del modelo sin degradar el resto de competencias, y en que se publica junto a pesos cuantizados en GGUF para facilitar su despliegue local. El repositorio ocupa 53,1 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 26B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 4B (sufijo A4B, indica arquitectura MoE; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; safetensors en el repositorio principal |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Shimmer parte de Gemma-4-26B-A4B-StyleTune-V2 de Gryphe Padar y no reentrena el modelo completo. El ajuste consiste en modificar exclusivamente el tensor `lm_head`, la proyección final que mapea el estado oculto a la distribución de vocabulario. El resto de los pesos permanece congelado. El entrenamiento se llevó a cabo durante una única época sobre un conjunto de datos compuesto íntegramente por material narrativo.

La model card no especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación (como decodificación especulativa o atención lineal). El formato de prompt utilizado es la plantilla de chat nativa de Gemma 4.

## Capacidades

- Generación de texto narrativo con estilo expresivo y ritmo natural, orientado a ficción interactiva y roleplay.
- Reducción medible de clichés: la model card reporta un 52 % menos de clichés por cada 100 palabras frente al modelo instruct base (de 1,141 a 0,551).
- Diversidad léxica: solo un 19,9 % de vocabulario compartido en trigramas con el modelo base.
- Conserva las capacidades de razonamiento y conocimiento de Gemma 4 26B-A4B, ya que solo cambia la capa de salida.
- Soporte de conversación multi-turno mediante la plantilla de chat nativa de Gemma 4.
- Capacidades de tool calling, agentes o visión: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Ficción interactiva y aventuras de texto: el modelo está diseñado específicamente para narrativa ramificada y roleplay, con un estilo que evita las fórmulas repetitivas típicas de los modelos instruct genéricos. Es el caso de uso principal y el que motivó el ajuste.
- Roleplay conversacional en aplicaciones de chat: la reducción del 52 % de clichés y la baja superposición de trigramas con el base lo hacen adecuado para personajes con voz propia en sesiones largas.
- Generación de diálogos para videojuegos: permite producir líneas de personaje con variación estilística sin necesidad de reentrenar el modelo completo, algo útil en pipelines de contenido donde se itera el tono.
- Prototipado de narrativa ramificada: la ventana de contexto no está documentada, por lo que conviene validar empíricamente el tamaño máximo de historial antes de usarlo en árboles de decisiones extensos.
- Escritura creativa asistida: como asistente de redacción de relatos, su ajuste sobre datos narrativos reduce la tendencia a frases genéricas que delatan texto generado.
- Evaluación de técnicas de style-tuning: sirve como caso de estudio reproducible para investigar hasta qué punto un ajuste de `lm_head` altera el estilo sin degradar el rendimiento en tareas de razonamiento.
- Despliegue local con GGUF: la disponibilidad de pesos cuantizados facilita su uso en entornos con recursos limitados para aplicaciones de escritura o juegos de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye dos métricas de estilo evaluadas sobre 200 prompts de roleplay frente al modelo instruct base:

| Metrica | Base instruct | Shimmer-26B-A4B |
|---|---|---|
| Clichés por 100 palabras | 1,141 | 0,551 (-52 %) |
| Vocabulario compartido en trigramas | — | 19,9 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio en safetensors ocupa 53,1 GB, lo que sugiere pesos en precisión alta (probablemente BF16) y requiere al menos ~53 GB de VRAM para cargar el modelo completo sin cuantizar. Al ser un modelo MoE con 4B parámetros activos según el nombre, la VRAM necesaria para pesos es la del total, pero el cómputo por token se acerca al de un modelo de 4B.
- GPU recomendadas: no documentadas por el autor. Por tamaño, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU para los pesos completos.
- GPU de consumo: no cabe en GPUs de consumo en precisión completa; las versiones GGUF cuantizadas del repositorio hermano (`LatitudeGames/Shimmer-26B-A4B-GGUF`) son la vía para intentarlo, aunque el requisito exacto depende de la cuantización elegida y no está documentado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; para safetensors, frameworks estándar de inferencia (vLLM, TGI) siempre que soporten la arquitectura Gemma 4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shimmer-26B-A4B | 26B (4B activos, no verificado) | No disponible | Style-tune narrativo sobre Gemma 4 | Apache 2.0 | HF + GGUF |
| Gemma-4-26B-A4B-StyleTune-V2 (Gryphe) | 26B (4B activos, no verificado) | No disponible | Style-tune base del que deriva Shimmer | No disponible en la información | HF |
| Gemma 4 26B-A4B instruct (base) | 26B (4B activos, no verificado) | No disponible | Modelo instruct generalista | No disponible en la información | HF |

Shimmer y StyleTune-V2 comparten pesos idénticos según la model card; la diferencia es editorial (publicación bajo LatitudeGames con GGUF propio). Frente al instruct base, la única diferencia medible documentada es estilística. No se dispone de datos comparativos de rendimiento en tareas de razonamiento o código.

## Limitaciones y advertencias

- El ajuste cambia el estilo, no el conocimiento ni el razonamiento: la model card advierte explícitamente de que deben esperarse las mismas fortalezas y debilidades de Gemma 4 26B-A4B en todo lo que no sea estilo.
- Riesgo de alucinación: no evaluado en la información disponible; al conservar el comportamiento del base, hereda sus riesgos.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible, lo que impide planificar usos con historiales largos sin validación previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4, que no se detalla en la información proporcionada.
- Sesgos: no documentados; al ser un ajuste sobre datos narrativos, puede reforzar estereotipos presentes en ficción de entrenamiento.
- Repositorio con muy poca tracción (2 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria ni reportes de producción.
- El recuento de parámetros no está verificado y el tamaño del repo (53,1 GB) no debe usarse para inferir VRAM sin comprobar la precisión real de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LatitudeGames/Shimmer-26B-A4B
- Pesos GGUF: https://huggingface.co/LatitudeGames/Shimmer-26B-A4B-GGUF
- Modelo base (StyleTune-V2 de Gryphe): https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- Perfil del autor del style-tune original: https://huggingface.co/Gryphe
- Demo gratuita en AI Dungeon: https://aidungeon.com
