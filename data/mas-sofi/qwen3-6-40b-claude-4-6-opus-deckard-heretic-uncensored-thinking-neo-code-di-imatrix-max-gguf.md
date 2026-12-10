# Mas-sofi/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF

## Resumen

Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF es una cuantización GGUF publicada por el usuario Mas-sofi sobre el modelo denso de 40.000 millones de parámetros de DavidAU, que a su vez deriva de un Qwen 3.6 de 27B expandido a 40B. El modelo base combina varias fases de ajuste fino: primero un proceso de "abliteration" (Heretic) para eliminar el alineamiento y la censura, después un entrenamiento con datasets propios de DavidAU orientados a carácter y profundidad narrativa, y finalmente una destilación del dataset de razonamiento de Claude 4.6 Opus para estabilizar y acortar las cadenas de razonamiento.

La relevancia de esta ficha está en que se trata de un modelo "uncensored" orientado a escritura creativa, rol y generación de código, con una ventana de contexto declarada de 256K tokens y un pipeline declarado como image-text-to-text, aunque no hay evidencia en la información disponible de que el modelo procese imágenes reales. La publicación de Mas-sofi es únicamente una colección de cuantizaciones GGUF con matrices de importancia dobles (imatrix) para preservar precisión en contextos largos y conversaciones multi-turno.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para ejecución local mediante llama.cpp u Ollama. No hay descargas ni likes registrados en el momento de la consulta, lo que indica que es una publicación muy reciente o de escasa difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), 96 capas, 1275 tensores |
| Parametros totales | 39.072.596.736 (39,07B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 256K tokens (según model card del autor base) |
| Tipos de cuantizacion | GGUF con imatrix doble (NEO-CODE-Di-IMatrix-MAX); niveles IQ2_M, IQ4_XS, Q6, Q8_0 mencionados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 259,9 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 96 capas y 1275 tensores, resultado de expandir un Qwen 3.6 de 27B hasta 40B parámetros (un 50% más de tensores que el modelo original). El proceso de entrenamiento descrito por el autor sigue cuatro etapas: primero se aplica "Heretic" para eliminar el alineamiento y la censura; después se ajusta con cinco datasets internos de DavidAU (PkDick-Deckard) orientados a carácter, profundidad y punto de vista narrativo; a continuación se expande a 40B; y finalmente se entrena con el dataset TeichAI/claude-4.5-opus-high-reasoning-250x para acortar y estabilizar el razonamiento. Según el autor, el modelo incorpora razonamiento de longitud variable: más corto para tareas simples y más largo para las complejas.

La contribución específica de esta publicación (Mas-sofi) es la cuantización: se generaron dos datasets imatrix, se midieron sus estadísticas y se fusionaron en una única matriz de importancia usada para producir los quants NEO-CODE-Di-IMatrix-MAX, con ajustes adicionales de tensores medidos y verificados. El autor declara que IQ2_M conserva un 83-84% de la precisión BF16, IQ4_XS un 94% y Q8_0 un 98,4%. No se detalla el número de tokens de entrenamiento ni la composición exacta de los datasets.

## Capacidades

- Generación de texto y razonamiento con longitud variable (cadenas más cortas o más largas según la complejidad).
- Generación de código y matemáticas, reforzada por los quants orientados a "coder".
- Escritura creativa y de ficción: relatos, tramas, subtramas, continuación de escenas, roleplaying y todos los géneros.
- Modo "thinking" mediante etiquetas think, heredado del dataset de razonamiento de Claude 4.6 Opus.
- Multilingüe limitado a inglés y chino según los metadatos de idioma.
- Sin censura ni filtros de contenido (abliterated/heretic), incluyendo contenido NSFW si se solicita.
- Pipeline declarado image-text-to-text: no hay evidencia en la información disponible de que procese imágenes de forma efectiva.

## Casos de uso

- Escritura de ficción asistida: el modelo puede generar tramas, subtramas y continuar escenas manteniendo coherencia en géneros como ciencia ficción o romance, gracias a su contexto de 256K tokens para mantener arcos narrativos largos.
- Roleplaying y personajes con carácter: el ajuste con datasets de "carácter" y la ausencia de censura lo hacen adecuado para simulaciones de personajes con respuestas directas y sin filtros moralizantes.
- Generación de código en local: los quants NEO-CODE-Di-IMatrix-MAX están optimizados para preservar precisión en tareas de programación, por lo que puede integrarse en flujos de trabajo con llama.cpp para autocompletado o generación de funciones.
- Razonamiento multi-paso en local: el modo thinking de longitud variable permite usarlo en problemas de matemáticas o lógica donde se necesita una cadena de razonamiento explícita sin depender de la nube.
- Conversaciones largas y multi-turno: la ventana de 256K y los quants con imatrix doble están diseñados para mantener estabilidad en conversaciones extensas, útil en asistentes de documentación técnica.
- Investigación sobre alineamiento y censura: al ser un modelo abliterated, sirve como objeto de estudio para medir cómo el proceso de eliminación de alineamiento afecta a capacidades y sesgos.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_M e IQ4_XS permiten ejecutar un modelo de 40B en GPUs con VRAM limitada, lo que facilita pruebas locales sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que el modelo supera al modelo base en 6 de 7 benchmarks y menciona métricas de retención de precisión de los quants (83-84% en IQ2_M, 94% en IQ4_XS, 98,4% en Q8_0 respecto a BF16), pero no se incluyen tablas con valores de MMLU, HumanEval, GSM8K ni comparaciones numéricas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo denso de 39B, una cuantización de 4 bits requiere aproximadamente 20-24 GB de VRAM, y una de 8 bits en torno a 40-45 GB; estas cifras son estimaciones orientativas, no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Para cuantizaciones de 4 bits cabría esperar GPUs de 24 GB (RTX 3090/4090) o superiores; para 8 bits, A100 80GB o H100.
- Cabe en GPU de consumo: previsiblemente en RTX 3090/4090 con cuantizaciones IQ2_M o IQ4_XS, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo TGI/vLLM, pero no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Mas-sofi GGUF) | 39,07B denso | 256K | Apache 2.0 | GGUF | Cuantización con imatrix doble de un fine-tune uncensored |
| Modelo base (DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking) | 39,07B denso | 256K | Apache 2.0 | safetensors/BF16 | Fine-tune sin cuantizar del que deriva esta publicación |
| Qwen 3.6 27B (origen) | 27B denso | no disponible | no disponible | no disponible | Modelo original del que se expandió el base |
| DavidAU/Qwen3.6-27B-Fable-Fusion-711 | 27B denso | no disponible | no disponible | GGUF | Alternativa del mismo autor citada en la model card |

No se dispone de datos de rendimiento comparativo verificables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente uncensored y abliterated: no aplica filtros de seguridad, por lo que puede generar contenido NSFW, ofensivo o peligroso sin restricción. No es apto para producción orientada al público general sin capas de moderación externas.
- Riesgo elevado de alucinación: es un fine-tune derivado de destilación y expansión de parámetros, sin benchmarks publicados que validen su fiabilidad factual.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está garantizado.
- El pipeline declarado image-text-to-text no está respaldado por evidencia en la información disponible; no debe asumirse capacidad de visión.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede acarrear responsabilidades legales según la jurisdicción y el contexto de uso.
- Publicación con 0 descargas y 0 likes: no hay validación de la comunidad ni pruebas de terceros sobre la calidad real de estas cuantizaciones.
- El modelo base es un experimento de expansión de parámetros (27B a 40B) sin paper ni metodología publicada; la calidad de la expansión no está verificada de forma independiente.
- El tamaño del repo (259,9 GB) implica requisitos de almacenamiento considerables si se descargan varias cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mas-sofi/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Alternativa citada (Fable-Fusion-711 27B): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Versión ampliada citada (Fable-Fusion-6 Core Deckard Eleanor): https://huggingface.co/DavidAU/Qwen3.6-40B-Fable-Fusion-6-Core-Deckard-Eleanor-Heretic-Uncensored-NM-DAU-NEO-MAX-MTP-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Dataset de carácter: https://huggingface.co/datasets/DavidAU/PkDick-Deckard-5-Datasets
