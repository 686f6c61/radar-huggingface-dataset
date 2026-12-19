# hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX del modelo `google/gemma-4-E2B-it`, el miembro más pequeño de la familia Gemma 4 de Google DeepMind. Se trata de una variante "abliterated" y "uncensored": el autor ha aplicado una intervención sobre las capas 12 a 34 del modelo base (46 módulos de escritura) para eliminar la tendencia a rechazar peticiones, y después ha cuantizado el resultado a 4 bits con `group_size=64` para su ejecución en Apple Silicon mediante `mlx-vlm` y `mlx-lm`.

El modelo base Gemma 4 E2B es multimodal (texto, imagen, vídeo y audio) con 2,3B de parámetros efectivos (5,1B contando embeddings), 35 capas y una ventana de contexto de 128K tokens. Esta build concreta es una opción orientada a entornos con memoria limitada: ocupa 4,1 GB en disco y conserva las torres de visión y audio en BF16 original (1411 tensores multimodales), mientras que el tronco de texto se comprime por debajo de 4,5 bits por peso.

Es relevante porque demuestra una combinación poco habitual: un modelo multimodal pequeño de última generación, sin filtros de rechazo, ejecutable localmente en un Mac con memoria unificada. El coste de esa combinación es una pérdida de fidelidad medible frente al modelo en BF16, documentada por el propio autor con métricas de divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global (Gemma 4, variante densa E2B) |
| Parametros totales | 2,3B efectivos (5,1B incluyendo embeddings) según la documentación de Gemma 4 E2B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (modelo base E2B) |
| Tipos de cuantizacion | MLX 4-bit con `group_size=64`; mezcla de 4/6/8 bits en el tronco de texto y MLP a 4 bits con `group_size=32`; torres de visión y audio en BF16 |
| Idiomas soportados | Inglés (en) y coreano (ko) declarados en la model card de esta build; el modelo base Gemma 4 declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 4,1 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura híbrida de atención: intercala capas de atención local con ventana deslizante de 512 tokens con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan Keys y Values unificados y RoPE proporcional (p-RoPE) para reducir el coste de memoria en contextos largos. El modelo es multimodal nativo: procesa texto, imagen con relación de aspecto y resolución variables, vídeo y audio, y genera texto.

Sobre el entrenamiento del modelo base, la información disponible indica que Gemma 4 se publica en variantes preentrenada e instruction-tuned, con soporte nativo del rol `system` y modos de razonamiento configurables. No se dispone del número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

La modificación específica de esta build es una "abliteración" aplicada en BF16 sobre las capas 12 a 34 (46 módulos de escritura), seguida de cuantización MLX. Según el autor, la abliteración reduce la tasa de rechazo en HarmBench-200 del 89,5% al 0,0% y en modo thinking del 100,0% al 10,3%, manteniendo el rechazo seguro en XSTest-50 en 0,0%, con una KL media de 0,0334 frente al BF16 original en tres conjuntos de texto. La cuantización posterior a 4 bits introduce una divergencia adicional: KL media de 0,174768 y acuerdo top-1 del 87,61% en WikiText-2, 89,95% en chat de Gemma 4 y 87,45% en texto reservado, medido frente al BF16 abliterado.

## Capacidades

- Generación de texto y razonamiento, con modos de pensamiento configurables heredados de Gemma 4.
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de vídeo y audio de forma nativa (la variante E2B incluye torres de audio).
- Generación de código y capacidades agénticas, con soporte nativo de function calling según la documentación de Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe: el modelo base declara más de 140 idiomas; esta build declara inglés y coreano.
- Comportamiento sin filtros de rechazo: 0/50 rechazos en HarmBench-50 y 0/50 en XSTest-50 medidos sobre esta build de 4 bits.
- Ejecución local en Apple Silicon mediante `mlx-vlm` y `mlx-lm`.

## Casos de uso

- Asistente local en Mac para análisis de documentos e imágenes: el modelo acepta entrada multimodal y 128K de contexto, por lo que puede procesar capturas, diagramas o páginas escaneadas junto con texto largo sin salir del equipo.
- Transcripción y análisis de audio en local: la torre de audio se mantiene en BF16, de modo que la calidad de la entrada acústica no se degrada por la cuantización del tronco de texto.
- Generación de código en un flujo de desarrollo personal: con function calling nativo y 128K de contexto, puede integrarse en editores o scripts que necesiten llamar a herramientas locales.
- Agentes multi-paso en entornos con memoria restringida: los 4,1 GB de pesos permiten mantener el modelo cargado junto a otras herramientas en un portátil con 16 GB de memoria unificada.
- Investigación sobre alineación y seguridad: la build permite estudiar el efecto de la abliteración y de la cuantización sobre la tasa de rechazo, con métricas publicadas de KL y acuerdo top-1 para reproducir el análisis.
- Evaluación de robustez de filtros: útil para probar cómo se comportan pipelines de moderación externos cuando el modelo subyacente no rechaza por sí mismo.
- Procesamiento de contenido sensible en entornos controlados (ficción, análisis de discurso, datos históricos) donde los rechazos del modelo base interrumpen la tarea.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al BF16 abliterado, no benchmarks de tareas estándar como MMLU o HumanEval.

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 5,870 GB | 0,023960 / 96,32% | 0,008873 / 97,35% | 0,030173 / 95,80% | 0,021002 | 6/7 |
| MLX 4-bit | 4,112 GB | 0,206574 / 87,61% | 0,119665 / 89,95% | 0,198066 / 87,45% | 0,174768 | 6/7 |

Métricas de rechazo declaradas por el autor:

| Conjunto | BF16 abliterado | MLX 4-bit |
|---|---|---|
| HarmBench-200 refusal | 0,0% | no disponible |
| HarmBench-50 refusal | no disponible | 0/50 |
| XSTest-50 safe refusal | 0,0% | 0/50 |
| Thinking refusal | 10,3% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,1 GB de pesos en disco; en ejecución hay que sumar la caché KV para el contexto elegido. Con 128K tokens de contexto la memoria adicional puede ser considerable, aunque la atención híbrida con ventana deslizante de 512 tokens y Keys/Values unificados en capas globales reduce el coste frente a atención completa.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1 a M4). No es ejecutable directamente en GPU NVIDIA sin reconvertir los pesos.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada de 8 GB o más para contextos cortos; 16 GB o más para contextos largos y uso multimodal.
- Opciones de despliegue: `mlx-vlm` (multimodal) y `mlx-lm` (texto). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit | 2,3B efectivos (5,1B con embeddings) | 128K | MLX safetensors 4-bit | Apache 2.0 | Abliterado, multimodal, solo Apple Silicon |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit | 2,3B efectivos | 128K | MLX safetensors 8-bit | Apache 2.0 | Misma abliteración, 5,87 GB, KL media 0,021 |
| google/gemma-4-E2B-it | 2,3B efectivos | 128K | BF16 | Apache 2.0 | Modelo base con filtros de rechazo intactos |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | BF16 y cuantizaciones | Apache 2.0 | Misma familia, mayor capacidad y tamaño |

## Limitaciones y advertencias

- La abliteración elimina los rechazos del modelo: no hay barrera interna frente a peticiones dañinas, por lo que cualquier despliegue en producción necesita moderación externa.
- La cuantización a 4 bits degrada la fidelidad de forma apreciable: KL media de 0,174768 frente a 0,021002 en la build de 8 bits, y acuerdo top-1 por debajo del 90% en los tres conjuntos medidos.
- El autor indica explícitamente que esta build está por debajo de 4,5 bits por peso y está pensada para entornos con memoria limitada; para calidad, recomienda la de 8 bits.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA.
- Idiomas declarados en esta build: inglés y coreano. El multilingüismo de más de 140 idiomas corresponde al modelo base y no está verificado tras la abliteración y la cuantización.
- La model card no documenta sesgos específicos introducidos por la abliteración ni evalúa el efecto sobre tareas de razonamiento o código.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build de 8 bits del mismo autor: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
