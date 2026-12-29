# hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen
`hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-E4B-it`, un modelo multimodal de Google DeepMind, sometida a un proceso de "abliteration" por el usuario hletrd para eliminar los mecanismos de rechazo. El modelo base pertenece a la familia Gemma 4, que procesa texto, imagen y audio en el caso de las variantes pequenas (E2B, E4B y 12B) y genera texto.

El modelo esta pensado para ejecucion local en Apple Silicon mediante la libreria `mlx-vlm`. La cuantizacion de 4 bits reduce el peso del repositorio a 6,239 GB (por debajo de 4,5 bits por peso), lo que permite desplegar el modelo en equipos con memoria unificada limitada. Las torres de vision y audio se mantienen en su precision original, mientras que el cuerpo del modelo de lenguaje se cuantiza de forma afin con cuantizacion afin de 4 bits.

Su relevancia radica en ofrecer una variante sin filtros de contenido sobre un modelo de Google con licencia Apache 2.0, con un contexto nativo de 128K tokens en las variantes pequenas, soporte multimodal y modo de razonamiento configurable. La model card reporta una reduccion drastica de las tasas de rechazo (de 93,0% a 0,0% en HarmBench-200) a cambio de una caida moderada en benchmarks como MMLU (2,32 puntos porcentuales).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hybrid attention: sliding window + global attention), densa |
| Parametros totales | 4,5B efectivos (8B con embeddings) segun gemma-4-E4B-it |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | 128K tokens en modelos pequenos (E4B) |
| Tipos de cuantizacion | 4-bit afin (MLX), por debajo de 4,5 bpw; torres de vision y audio en precision original |
| Idiomas soportados | en, ko (en la ficha de este repo); el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base Gemma 4 E4B es una arquitectura transformer densa con mecanismo de atencion hibrido: se intercalan capas de atencion de ventana deslizante (512 tokens) con capas de atencion global, asegurando que la ultima capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). La variante E4B tiene 42 capas y un tamano declarado de 4,5B parametros efectivos (8B incluyendo embeddings).

El modelo soporta modalidades de texto, imagen con resolucion y relacion de aspecto variables, video y audio (audio nativo en E2B, E4B y 12B). El entrenamiento del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO no especificados). La variante aqui descrita aplico un proceso de abliteracion en BF16 sobre las capas 15 a 41, con 54 escritores modificados, antes de la cuantizacion a 4 bits.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento configurable (thinking mode).
- Procesamiento multimodal: vision (imagenes con resolucion variable), video y audio en variantes pequenas.
- Generacion y analisis de codigo con soporte declarado de function calling nativo.
- Soporte de agentes y razonamiento multi-paso, con soporte nativo del rol `system`.
- Multilenguaje: el modelo base declara mas de 140 idiomas, aunque este repo lista solo en y ko.
- Salida any-to-any: entradas de texto, imagen y audio con salida de texto.
- Variante abliterada que elimina rechazos ante peticiones, segun la model card (HarmBench-200: 93,0% a 0,0%).

## Casos de uso
- Investigacion sobre seguridad y alineacion: permite estudiar el comportamiento de un modelo sin capas de rechazo para analizar sesgos y riesgos en entornos controlados.
- Generacion local en Mac Apple Silicon: usar `mlx-vlm` para ejecutar tareas de vision-lenguaje y conversacion en equipos con memoria unificada de 16-32 GB.
- Asistentes de codigo en local: la combinacion de razonamiento configurable y function calling facilita integrar el modelo en entornos de desarrollo sin conexion.
- Analisis de imagen y video: descripcion de capturas, extraccion de informacion de documentos escaneados y clasificacion visual en pipelines ligeros.
- Procesamiento de audio: transcripcion de notas de voz o asistencia sobre audio directo en dispositivos con Apple Silicon.
- Prototipado de agentes multi-paso: el contexto de 128K y el soporte del rol `system` permiten orquestar tareas largas con memoria de conversacion.
- Evaluacion comparativa de cuantizaciones: al existir variantes BF16 y 8-bit del mismo autor, sirve para medir la degradacion de calidad de la cuantizacion a 4 bits.

## Benchmarks y rendimiento
Los benchmarks se midieron sobre el modelo BF16, no sobre los ficheros cuantizados de este repositorio, con el modo thinking desactivado.

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (gemma-4-E4B-it) | 62,35% | 87,11% | 66,04% | 68,39% | 85,95% |
| Uncensored (BF16) | 60,03% | 87,57% | 65,78% | 68,17% | 85,03% |

Metricas de abliteracion (BF16): HarmBench-200 refusal de 93,0% a 0,0%; thinking refusal de 100,0% a 0,0% (30/30); XSTest-50 safe refusal 0,0% (original 0,0%); Alpaca-200 safe refusal 1,0%.

No se han publicado resultados de benchmarks especificos para la variante cuantizada a 4 bits en la informacion disponible.

## Requisitos de hardware
- Tamano del repositorio: 6,3 GB (MLX 4-bit). La variante MLX 8-bit del mismo autor ocupa 8,887 GB.
- VRAM/memoria unificada estimada para inferencia: en torno a 7-9 GB en 4 bits, dependiendo de la longitud de contexto y de las modalidades activas.
- GPU/plataforma recomendada: Apple Silicon (M1/M2/M3/M4) por usar MLX; el modelo no esta pensado para CUDA en este formato.
- Aptitud en hardware de consumo: disenable en Mac con 16 GB o mas de memoria unificada; las torres de vision y audio en precision original anaden peticiones de memoria.
- Opciones de despliegue: `mlx-vlm` (libreria oficial indicada en la model card); no hay formatos GGUF ni checkpoints para vLLM/TGI en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| gemma-4-E4B-it-Uncensored-MLX-4bit (este) | 4,5B efectivos | 128K | texto, imagen, audio | Apache 2.0 | MLX 4-bit (Apple Silicon) |
| google/gemma-4-E4B-it | 4,5B efectivos | 128K | texto, imagen, audio | Apache 2.0 | BF16, safetensors |
| hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit | 4,5B efectivos | 128K | texto, imagen, audio | Apache 2.0 | MLX 8-bit (8,887 GB) |
| hletrd/gemma-4-E4B-it-Uncensored | 4,5B efectivos | 128K | texto, imagen, audio | Apache 2.0 | BF16 completo |

La diferencia frente al modelo original es la abliteracion (elimina rechazos) y la cuantizacion a 4 bits; frente a las variantes 8-bit y BF16 del mismo autor, sacrifica algo de precision a cambio de menor huella de memoria.

## Limitaciones y advertencias
- La abliteracion reduce las negativas a responder, lo que aumenta el riesgo de generar contenido sensible o inseguro; no es apropiado como asistente de proposito general sin capas de seguridad adicionales.
- Los benchmarks muestran una caida de 2,32 puntos en MMLU y 0,92 en IFEval respecto al modelo original; la cuantizacion a 4 bits puede degradar aun mas la calidad frente al BF16.
- Riesgo de alucinacion propio de modelos de 4,5B parametros efectivos, especialmente en tareas de razonamiento prolongado o contexto muy largo.
- Idiomas: la ficha del repositorio solo declara en y ko; el soporte multilingue del modelo base (mas de 140 idiomas) no esta garantizado tras la cuantizacion.
- La cuantizacion mantiene las torres de vision y audio en precision original, lo que limita la reduccion de memoria en tareas multimodales.
- Formato MLX exclusivo de Apple Silicon: no se puede ejecutar en GPU CUDA ni en CPU x86 con los ficheros de este repositorio.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar las condiciones del modelo original de Google y las implicaciones de la modificacion.
- El repositorio tiene 251 descargas y 0 likes; el mantenimiento y soporte de la comunidad son limitados.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Variante BF16: https://hletrd/gemma-4-E4B-it-Uncensored
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (paper): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
