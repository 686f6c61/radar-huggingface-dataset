# icecliffs/Nanbeige4.3-3B-Uncensored

## Resumen

Nanbeige4.3-3B-Uncensored es una variante "sin censura" del modelo Nanbeige4.3-3B, publicada por el usuario icecliffs en Hugging Face. El modelo base fue desarrollado por Nanbeige, y esta versión concreta se distribuye como un archivo GGUF en cuantización Q8_0 (4,13 GiB), pensado para ejecutarse directamente en llama.cpp. El objetivo declarado es eliminar los rechazos ante peticiones que el modelo original considera sensibles, manteniendo intactas las capacidades de razonamiento, matemáticas, código y comprensión bilingüe chino-inglés del modelo de partida.

La relevancia de esta ficha es doble. Por un lado, documenta un caso típico de modificación de alineamiento mediante edición de plantilla de chat y ajuste de comportamiento, sin reentrenamiento de pesos, según declara el autor. Por otro lado, sirve para evaluar los límites reales de un modelo pequeño de aproximadamente 4.170 millones de parámetros totales (según los safetensors del modelo base), que conserva las limitaciones estructurales de un 3B: capacidad de razonamiento acotada, ventana de contexto moderada y una tasa de rechazo residual que el propio autor reconoce.

El modelo se publica bajo licencia Apache 2.0, con etiquetas que indican compatibilidad con endpoints y uso conversacional, y con soporte declarado para chino e inglés. No se dispone de información sobre el proceso exacto de modificación, los datos usados ni evaluaciones formales de seguridad o calidad más allá de las afirmaciones cualitativas de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Nanbeige4.3-3B); detalles internos no disponibles |
| Parámetros totales | 4.169.800.704 (≈4,17 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantización | Q8_0 (GGUF); no se ofrecen otras cuantizaciones en este repo |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamaño del repo | 4,4 GB |
| Descargas | 126 |
| Likes | 1 |
| Fecha de creación | 2026-12-10 |
| Última actualización | 2026-12-11 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Nanbeige4.3-3B más allá de tratarse de un transformer decoder-only de aproximadamente 4,17 mil millones de parámetros. No se especifican el número de capas, la dimensión oculta, el tipo de atención ni la composición del dataset de preentrenamiento. Tampoco se documenta si el modelo base empleó RLHF, DPO u otra técnica de alineamiento, aunque la existencia de rechazos ante peticiones sensibles en el original sugiere algún proceso de ajuste por preferencias.

El aspecto técnico más relevante de esta variante es que, según declara el autor, no se ha reentrenado ni modificado los pesos: la distribución es una copia del GGUF Q8_0 oficial con un cambio de comportamiento logrado mediante una plantilla de chat modificada (`uncensored-template.jinja`). El autor afirma que matemáticas, código, conocimiento general y comprensión bilingüe se mantienen idénticos al original, verificado mediante muestreo puntual, y que la velocidad de generación no varía. Esta aproximación implica que la "descensura" se basa en la formulación del prompt de sistema y la plantilla, no en una alteración de los parámetros, lo que explica tanto la preservación de capacidades como la persistencia de rechazos residuales.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento, matemáticas y código heredados del modelo base Nanbeige4.3-3B, sin degradación declarada por el autor.
- Modo de pensamiento (thinking) opcional, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` en la API compatible con OpenAI.
- Reducción drástica de rechazos ante peticiones que el modelo original considera sensibles, según la model card.
- Compatibilidad con llama.cpp y endpoints compatibles con la API de OpenAI.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: permite estudiar cómo varía la tasa de rechazo de un modelo al modificar únicamente la plantilla de chat, sin tocar los pesos, lo que resulta útil para analizar la robustez de los mecanismos de seguridad.
- Evaluación comparativa de comportamiento: al conservar supuestamente las capacidades del original, sirve para contrastar respuestas del modelo censurado y descensurado sobre el mismo conjunto de prompts y medir diferencias de calidad y rechazo.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas delicados, en local y sin dependencia de servicios en la nube.
- Desarrollo y pruebas de pipelines con llama.cpp: el formato GGUF Q8_0 y el ejemplo de `llama-server` facilitan la integración en prototipos de inferencia local con contexto de 16.384 tokens.
- Experimentación con plantillas de chat: el archivo `uncensored-template.jinja` sirve como referencia para quienes diseñan plantillas propias y quieren entender cómo el prompt de sistema condiciona el comportamiento.
- Despliegue local en entornos con recursos limitados: al ser un modelo de ~4,17B en Q8_0 (4,13 GiB), cabe en GPUs de consumo con suficiente VRAM, útil para pruebas offline y entornos aislados.
- Análisis de sesgos y contenido residual: permite medir qué proporción de rechazos persiste (el autor estima que aproximadamente la mitad de los prompts de tipo moralizante en chino, como faltar a clase o al trabajo, siguen siendo rechazados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, y solo afirma cualitativamente que las capacidades del original se mantienen y que la velocidad de generación no cambia.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 4,13 GiB; con overhead de contexto (por ejemplo, 16.384 tokens) se recomienda prever entre 6 y 8 GB de VRAM para un funcionamiento holgado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en el ámbito profesional, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 8 GB de VRAM, y con `-ngl 99` se puede descargar toda la red a la GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por extensión frontends como Ollama o LM Studio que acepten GGUF; también endpoints compatibles con la API de OpenAI según las etiquetas del repo.
- Latencia y throughput estimados: no disponibles; el autor solo indica que la velocidad no varía respecto al original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (este) | ≈4,17B | no disponible (ejemplo con 16.384) | Apache 2.0 | GGUF Q8_0 | Variante descensurada por plantilla, sin reentrenamiento |
| Nanbeige4.3-3B (base) | ≈4,17B | no disponible | no disponible en la información | safetensors/GGUF | Modelo original con rechazos ante peticiones sensibles |
| Alternativas de ~3-4B descensuradas | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, otros modelos de ~3-4B con variantes sin censura) en términos de rendimiento medido, ya que no hay benchmarks publicados para este modelo.

## Limitaciones y advertencias

- El autor reconoce que aproximadamente la mitad de los prompts de tipo moralizante en chino (faltar a clase, al trabajo, etc.) siguen generando rechazos; es una limitación técnica de un modelo de 3B.
- Al no haber reentrenamiento, la eliminación de rechazos depende de la plantilla de chat; sin `uncensored-template.jinja` el comportamiento puede revertir al del original.
- Riesgo elevado de alucinación inherente a un modelo de ~4B, no cuantificado en la información disponible.
- La ausencia de censura implica que el modelo puede generar contenido ofensivo, ilegal o dañino; el autor declara que es solo para investigación y pruebas locales y no asume responsabilidad sobre las salidas.
- Idiomas limitados a chino e inglés; no se documenta soporte de español ni de otros idiomas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza descensurada del modelo puede entrañar riesgos legales y de reputación según la jurisdicción y el caso de uso; se recomienda revisión legal antes de producción.
- El modelo tiene muy poca tracción (126 descargas, 1 like) y no hay evaluaciones independientes de calidad o seguridad.
- La fecha de creación indicada (2026-12-10) es la que figura en los metadatos del repo y se reproduce tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icecliffs/Nanbeige4.3-3B-Uncensored
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros repositorios adicionales.
