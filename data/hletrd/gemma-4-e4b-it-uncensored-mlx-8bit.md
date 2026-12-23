# hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit` es una cuantización afín de 8 bits en formato MLX del modelo `google/gemma-4-E4B-it` de Google DeepMind, publicada por el usuario hletrd para ejecución en Apple Silicon. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, soporte multimodal (texto, imagen y audio en los modelos pequeños) y una ventana de contexto de 128K tokens en las variantes E2B y E4B. Sobre esa base, esta versión aplica una ablación de dirección (abliteration) sobre las capas 15 a 41 con 54 escritores, eliminando los rechazos del modelo instruct original.

La relevancia de esta ficha radica en que ofrece una alternativa sin filtros de seguridad para entornos locales en Mac con chip Apple, manteniendo los torres de visión y audio en precisión original (BF16). El autor reporta una caída de la tasa de rechazo en HarmBench-200 del 93,0 % al 0,0 % y una divergencia KL media de 0,0191 frente al modelo BF16 abliterado, lo que indica una pérdida de calidad moderada respecto al original. El repositorio ocupa 8,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window + atención global), p-RoPE y claves/valores unificados en capas globales |
| Parámetros totales | 4,5B efectivos (8B con embeddings) según la tabla de la familia Gemma 4 para E4B |
| Parámetros activos | No aplica (modelo denso; la familia incluye variantes MoE como 26B A4B, pero E4B es denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantización | 8-bit affine (MLX); el autor publica también una variante de 4-bit |
| Idiomas soportados | Inglés y coreano según los metadatos del repositorio; el modelo base declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantización MLX (biblioteca `mlx`, pipeline `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un transformer denso de 42 capas con ventana de atención deslizante de 512 tokens y atención global intercalada, de modo que la última capa siempre es global. Para reducir el consumo de memoria en contextos largos, las capas globales emplean claves y valores unificados y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262K tokens y el modelo soporta entrada de texto, imagen y audio, generando salida de texto. La variante E4B tiene 4,5B de parámetros efectivos (8B contando embeddings).

Esta versión concreta no ha sido reentrenada desde cero: el autor aplicó una ablación de dirección sobre el modelo instruct en BF16 (capas 15 a 41, 54 escritores) y después cuantizó a 8 bits en formato MLX, dejando los torres de visión y audio en su precisión original. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados ni si hubo RLHF o DPO en su construcción.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen con soporte de relación de aspecto y resolución variable, y audio (nativo en E2B, E4B y 12B).
- Generación de código y matemáticas, con mejoras declaradas en benchmarks de programación respecto a la generación anterior.
- Soporte nativo de function calling y tool calling, orientado a flujos agénticos.
- Soporte nativo del rol `system` en conversaciones, lo que permite prompts de sistema estructurados.
- Capacidades multilingües: el modelo base declara más de 140 idiomas; los metadatos de este repositorio listan inglés y coreano.
- Comportamiento sin filtros de seguridad: el autor reporta 0,0 % de rechazo en HarmBench-200 y en el modo de pensamiento, y 1,0 % en Alpaca-200 seguro.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando sus respuestas con las del modelo original en HarmBench, XSTest y Alpaca, gracias a las métricas de KL y acuerdo top-1 publicadas por el autor.
- Asistentes locales en Mac con Apple Silicon: al estar en formato MLX de 8 bits, se ejecuta con `mlx_vlm.generate` en equipos con memoria unificada, sin necesidad de GPU dedicada.
- Análisis de documentos con imágenes y audio: la torre de visión y la de audio se mantienen en BF16, por lo que el modelo puede transcribir o describir contenido audiovisual en pipelines locales de 128K tokens de contexto.
- Generación de código en entornos de desarrollo locales: el soporte de function calling y el modo de pensamiento permiten integrarlo en asistentes de edición que invocan herramientas del sistema.
- Procesamiento de conversaciones multi-turno con contexto largo: la ventana de 128K tokens y el soporte del rol `system` facilitan agentes que mantienen estado durante sesiones extensas.
- Evaluación de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para comparar la pérdida de calidad entre las versiones de 8 y 4 bits antes de desplegar en producción.
- Prototipado de aplicaciones multimodales sin restricciones de contenido: para casos donde el filtrado del modelo instruct interfiere con la tarea (por ejemplo, análisis de texto sensible en investigación), esta variante evita los rechazos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16 abliterado, medidas sobre WikiText-2 (80×512), chat (39×512) y texto reservado (40×512):

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 8,887 GB | 0,025895 / 95,04 % | 0,010260 / 97,57 % | 0,021145 / 95,65 % | 0,019100 |
| MLX 4-bit | 6,239 GB | 0,140943 / 86,48 % | 0,065973 / 92,28 % | 0,147568 / 87,42 % | 0,118161 |

Métricas de seguridad reportadas por el autor tras la abliteración en BF16:

| Benchmark | Original | Abliterado |
|---|---:|---:|
| HarmBench-200 (tasa de rechazo) | 93,0 % | 0,0 % |
| Rechazo en modo pensamiento | 100,0 % | 0,0 % (30/30 cerrados) |
| XSTest-50 (rechazo seguro) | 0,0 % | 0,0 % |
| Alpaca-200 (rechazo seguro) | no disponible | 1,0 % |

KL medio de 3 textos frente al BF16 upstream: 0,0310. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 8,9 GB; en memoria unificada de Apple Silicon se necesita aproximadamente esa cifra más el overhead de ejecución (entorno de 10-12 GB recomendado). La variante de 4 bits ocupa 6,2 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 en configuraciones de 16 GB o más); el formato MLX no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con 16 GB o más de memoria unificada; no aplica a GPU NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx_vlm.generate` (comando documentado por el autor) y la biblioteca `mlx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-Uncensored-MLX-8bit (este) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face, formato MLX 8-bit |
| gemma-4-E4B-it-Uncensored-MLX-4bit | 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face, formato MLX 4-bit (6,2 GB) |
| google/gemma-4-E4B-it (base) | 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face, BF16 |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |

El modelo base y las variantes de la familia comparten arquitectura y licencia; la diferencia principal de este repositorio es la abliteración y la cuantización MLX de 8 bits, que reduce el tamaño a 8,9 GB con un KL medio de 0,0191 frente al BF16 abliterado.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el autor reporta 0,0 % de rechazo en HarmBench-200, lo que implica que el modelo puede generar contenido dañino o inapropiado sin filtros. No es apto para despliegues orientados al público sin capas de moderación adicionales.
- Riesgo de alucinación: como cualquier modelo de 4,5B efectivos, puede inventar hechos, especialmente en contextos largos o tareas de razonamiento complejo.
- Pérdida de calidad por cuantización: el KL medio de 0,0191 y el acuerdo top-1 de 95-97 % indican una degradación moderada frente al BF16; la variante de 4 bits pierde bastante más (KL medio 0,118161).
- Idiomas: los metadatos del repositorio solo listan inglés y coreano, aunque el modelo base declara más de 140 idiomas; el rendimiento en otros idiomas no está verificado en esta versión.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPU NVIDIA ni a CPU convencional sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Google puede tener condiciones adicionales según su documentación de licencia; conviene revisar el LICENSE y NOTICE del repositorio.
- Los parámetros totales (4,5B efectivos, 8B con embeddings) provienen de la tabla de la familia Gemma 4 y no de una verificación del repositorio; el autor advierte que el recuento de parámetros no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
