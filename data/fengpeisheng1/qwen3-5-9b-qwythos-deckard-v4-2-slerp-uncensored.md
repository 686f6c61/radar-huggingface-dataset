# fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored

## Resumen

Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored es un modelo multimodal de tipo image-text-to-text obtenido mediante la fusión (merge) de dos modelos derivados de la arquitectura Qwen3.5: empero-ai/Qwythos-9B-Claude-Mythos-5-1M y DavidAU/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking. El autor del repositorio es el usuario de Hugging Face fengpeisheng1 y la fusión se ha realizado con mergekit usando el método SLERP en precisión bfloat16.

El modelo cuenta con 9.409.813.744 parámetros y una arquitectura que combina un módulo de lenguaje con 32 capas (incluyendo self_attn, linear_attn y MLP) y un módulo visual con 27 bloques, lo que confirma su carácter multimodal. El pipeline declarado en el Hub es image-text-to-text, compatible con la librería transformers y con endpoints.

Su relevancia es limitada y de nicho: se trata de un experimento de fusión comunitaria publicado el 29 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, sin model card descriptiva más allá de la configuración de mergekit y sin licencia ni idiomas declarados. Resulta útil únicamente como punto de partida para quien quiera reproducir o evaluar fusiones de modelos Qwen3.5 de 9B con capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (módulo de lenguaje de 32 capas con self_attn, linear_attn y MLP; módulo visual de 27 bloques) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es el resultado de una fusión SLERP (Spherical Linear Interpolation) generada con mergekit. La configuración YAML declara como modelo base empero-ai/Qwythos-9B-Claude-Mythos-5-1M y combina sus pesos con DavidAU/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking. La interpolación se aplica por capas en los rangos 0-32 del módulo de lenguaje y 0-27 del módulo visual, con coeficientes `t` variables según el tipo de módulo: en self_attn los valores van de 0.0 a 0.4, en linear_attn de 0.1 a 0.4, en MLP de 0.4 a 0.0, y en el módulo visual un `t` fijo de 0.3. El bloque `default` de la configuración establece `t: 0.0`.

La presencia de capas `linear_attn` junto a `self_attn` y MLP es coherente con una arquitectura híbrida del linaje Qwen3.5, aunque no se dispone de documentación adicional sobre el diseño exacto, la ventana de contexto efectiva ni los tokens de entrenamiento de los modelos de origen. No se indica si los modelos base recibieron RLHF, DPO u otro tipo de ajuste, ni la composición de sus datasets. Tampoco hay información sobre innovaciones técnicas adicionales en la fusión más allá de la propia interpolación esférica por módulos.

## Capacidades

- Generación de texto conversacional en formato chat, según el tag `conversational`.
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`), con un módulo visual de 27 bloques integrado en la arquitectura.
- Hereda las capacidades de los modelos base Qwen3.5-9B y Qwythos-9B, que incluyen razonamiento de tipo "thinking" según el nombre del modelo de origen (Claude-Mythos-5-1M y Deckard-V4.2-Uncensored-Heretic-Thinking); no se detallan en la model card.
- El nombre del linaje indica un ajuste orientado a reducir filtros de contenido ("Uncensored", "Heretic"), aunque no se documenta el alcance real de este ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Evaluación experimental de fusiones: sirve como referencia para investigadores que quieran medir el efecto de la interpolación SLERP entre dos derivados de Qwen3.5-9B con orientaciones distintas (uno de ellos con sufijo "1M", probablemente asociado a contexto extendido, y otro con ajuste "Uncensored").
- Descripción de imágenes y generación de pies de foto: al ser un modelo image-text-to-text, puede emplearse en tareas de captioning y respuesta a preguntas sobre imágenes, siempre que se valide la calidad real de su módulo visual.
- Asistente conversacional multimodal en entornos de investigación: permite prototipar diálogos multi-turno con entrada de imagen en local, sin depender de APIs comerciales.
- Reproducción de pipelines de mergekit: la configuración YAML publicada es directamente reutilizable para replicar la fusión o ajustar los valores de `t` por módulo y estudiar su impacto.
- Exploración de ajustes "uncensored" para investigación sobre alineación y sesgos: el modelo puede usarse para estudiar cómo la fusión de dos modelos con ajustes distintos modifica el comportamiento ante peticiones sensibles, siempre en un marco controlado.
- Benchmarking comparativo de modelos de 9B multimodales: útil como uno de los puntos de comparación en evaluaciones propias de modelos Qwen3.5 fusionados, dado su tamaño de 9.4B parámetros y formato safetensors estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros en bfloat16, los pesos ocupan aproximadamente 18,8 GB, cifra que coincide con el tamaño del repositorio. En cuantización de 8 bits se situaría en torno a 9,4 GB y en 4 bits en torno a 4,7 GB, aunque el modelo no publica versiones cuantizadas.
- GPU recomendadas: para inferencia en bfloat16 sin cuantizar se requiere una GPU con al menos 24 GB de VRAM (RTX 3090, RTX 4090, L40S, A6000) o superior (A100 40/80 GB, H100) si se quiere margen para el contexto y el procesamiento de imágenes.
- Cabe en GPU de consumo: sí, en RTX 3090 o RTX 4090 a bfloat16; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) solo sería viable con cuantización de 8 bits o inferior, opción no publicada por el autor.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según el tag `endpoints_compatible`; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, y la ausencia de pesos GGUF limita el uso inmediato en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored | 9,41B | no disponible | no disponible | Hugging Face, safetensors, 0 descargas | Fusión SLERP de dos derivados de Qwen3.5-9B |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | 9B (aprox., según nombre) | no disponible (el sufijo "1M" sugiere contexto de 1M, sin confirmar) | no disponible | Hugging Face, modelo base | Uno de los dos modelos fusionados |
| DavidAU/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking | 9B (aprox., según nombre) | no disponible | no disponible | Hugging Face, modelo base | Segundo modelo fusionado; ajuste "uncensored" y modo thinking según nombre |

No se dispone de datos de rendimiento de estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, disponibilidad y linaje.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; debe consultarse la licencia de los modelos base (Qwen3.5 y sus derivados) antes de cualquier despliegue en producción.
- Idiomas no declarados: no hay garantía de cobertura multilingüe, especialmente en castellano.
- Longitud de contexto no documentada: aunque uno de los modelos base tenga "1M" en su nombre, la ventana efectiva tras la fusión SLERP no está verificada.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones publicadas; el modelo es una fusión experimental sin validación conocida.
- Sesgos y seguridad: el linaje incluye ajustes "Uncensored" y "Heretic", lo que probablemente reduce las barreras de contenido; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Calidad del módulo visual incierta: la fusión interpola los bloques visuales con un `t` fijo de 0.3 sin documentar evaluaciones de visión.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones de 8/4 bits, lo que dificulta el despliegue en hardware de consumo.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; no existe comunidad ni soporte asociado.
- El nombre del repositorio y de los modelos base hace referencia a "Claude" y "Opus", pero se trata de nombres de modelos comunitarios derivados de Qwen3.5, no de modelos de Anthropic.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored
- Modelo base 1: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo base 2: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking
- mergekit: https://github.com/cg123/mergekit
- SLERP (Wikipedia): https://en.wikipedia.org/wiki/Slerp
