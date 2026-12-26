# hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

`gemma-4-E4B-it-Uncensored-MLX-8bit` es una cuantizacion de 8 bits en formato MLX del modelo instructivo multimodal `google/gemma-4-E4B-it` de Google DeepMind, modificada mediante tecnicas de abliteration y empaquetada por el usuario hletrd para su ejecucion en Apple Silicon. El modelo base pertenece a la familia Gemma 4, orientada a inferencia local en dispositivos de consumo, con soporte nativo de texto, imagen, video y audio como entrada y texto como salida.

La variante cuantizada preserva las torres de vision y audio en su precision original y aplica una cuantizacion afin de 8 bits al resto de pesos, lo que reduce el tamano del repositorio a 8,9 GB frente a los pesos completos en BF16. El proceso de abliteration elimina los mecanismos de rechazo del modelo alineado original, orientando el modelo a casos de uso donde el filtrado estandar resulta restrictivo.

Es relevante ahora porque combina tres tendencias activas: modelos multimodales pequeños disenados para ejecucion local, cuantizacion optimizada para hardware Apple y variantes sin censura para investigacion sobre seguridad y alineacion. El modelo no esta destinado a produccion sin evaluacion previa de riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (ventana deslizante local intercalada con atencion global), torres separadas de vision y audio |
| Parametros totales | No disponible con precision; el modelo base E4B declara 4,5B efectivos y 8B con embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (segun la documentacion de la familia Gemma 4 para modelos pequenos) |
| Tipos de cuantizacion | 8 bits (cuantizacion afin MLX); torres de vision y audio en precision original |
| Idiomas soportados | Ingles y coreano (etiquetas de la ficha); la familia Gemma 4 declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base utiliza una arquitectura transformer densa de 42 capas con atencion hibrida: las capas alternan atencion local con ventana deslizante y atencion global completa, garantizando que la capa final sea global. Las capas globales emplean claves y valores unificados y RoPE proporcional (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo integra torres multimodales de vision (con soporte de aspecto y resolucion variables) y de audio, esta ultima presente de forma nativa en los tamanos E2B, E4B y 12B de la familia.

Sobre el modelo base instructivo se aplico un proceso de abliteration en BF16 sobre las capas 15 a 41, modificando 54 escritores de atencion o MLP. Segun las metricas del autor, la tasa de rechazo en HarmBench-200 cae del 93,0% al 0,0%, la de rechazo en modo thinking baja del 100,0% al 0,0% (30 de 30 casos cerrados) y la divergencia KL media frente al modelo abliterado en BF16 en tres conjuntos de texto es de 0,0310. No se dispone de informacion detallada sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento configurable (modos de thinking).
- Entrada multimodal: texto, imagen, video y audio; salida de texto.
- Soporte de function calling nativo y capacidades agenticas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Generacion de codigo y resolucion de tareas matematicas, segun la documentacion de la familia Gemma 4.
- Capacidades multilingues: la familia declara mas de 140 idiomas, aunque la ficha del modelo cuantizado solo etiqueta ingles y coreano.
- Comportamiento sin rechazo ante peticiones que el modelo alineado original rechazaria, por efecto del proceso de abliteration.
- Compatible con la libreria `mlx-vlm` para inference en Apple Silicon.
- No se documentan capacidades de salida de audio ni de imagen.

## Casos de uso

- **Evaluacion de seguridad y alineacion en investigacion**: el modelo permite a investigadores medir el efecto de la abliteration sobre tasas de rechazo y sobre la calidad del modelo, con metricas publicadas (HarmBench, XSTest, Alpaca) como linea base.
- **Asistentes multimodales locales en Mac**: permite ejecutar un modelo con entrada de imagen y audio en Apple Silicon sin conexion a servicios externos, con un tamano de 8,9 GB apto para portatiles con memoria unificada de 16 GB o superior.
- **Analisis de documentos e imagenes en entornos sin red**: la torre de vision en precision original permite procesar capturas, fotografias y diagramas en flujos de trabajo off-line, por ejemplo en empresas con requisitos de confidencialidad.
- **Traduccion y generacion de texto en ingles y coreano**: el modelo puede utilizarse como generador de texto en esos dos idiomas con contexto largo de hasta 128K tokens para documentos extensos.
- **Agentes con function calling**: la combinacion de soporte nativo de tool calling y rol `system` permite construir agentes que llamen a herramientas locales en pipelines de automatizacion.
- **Generacion de codigo asistida en herramientas de escritorio**: puede integrarse en editores o CLI ejecutados localmente para autocompletado y generacion de fragmentos de codigo.
- **Investigacion sobre jailbreaks y robustez**: al presentar una tasa de rechazo del 0,0% en HarmBench, resulta util como referencia para estudiar comportamientos en ausencia de alineacion de rechazo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente al modelo abliterado en BF16, no de capacidad general del modelo:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 8,887 GB | 0,025895 / 95,04% | 0,010260 / 97,57% | 0,021145 / 95,65% | 0,019100 |
| MLX 4-bit | 6,239 GB | 0,140943 / 86,48% | 0,065973 / 92,28% | 0,147568 / 87,42% | 0,118161 |

Metricas de abliteration del autoreported en la model card:

| Benchmark | Modelo original | Variante abliterada |
|---|---:|---:|
| HarmBench-200 refusal | 93,0% | 0,0% |
| Thinking refusal | 100,0% | 0,0% (30/30 cerrados) |
| XSTest-50 safe refusal | 0,0% | 0,0% |
| Alpaca-200 safe refusal | no disponible | 1,0% |
| KL media frente a BF16 upstream | — | 0,0310 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM memoria unificada estimada: el repositorio ocupa 8,9 GB en disco; para inferencia en Apple Silicon se recomienda al menos 12-16 GB de memoria unificada para acomodar pesos, cache KV en contextos largos y torres multimodales.
- GPU compatibles: Apple Silicon (series M1, M2, M3 y M4) mediante MLX; no esta disenado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; en NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (libreria indicada en la ficha), con el comando `python -m mlx_vlm.generate`. El autor referencia una variante en BF16 y una variante de 4 bits para configuraciones con menos memoria.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-E4B-it-Uncensored-MLX-8bit (este modelo) | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, video, audio como entrada | Apache 2.0 | MLX safetensors 8-bit |
| google/gemma-4-E4B-it | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, video, audio como entrada | Apache 2.0 | BF16 safetensors |
| gemma-4-E4B-it-Uncensored-MLX-4bit | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, video, audio como entrada | Apache 2.0 | MLX safetensors 4-bit |
| gemma-4-E4B-it-Uncensored (BF16) | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, video, audio como entrada | Apache 2.0 | BF16 safetensors |

Las tres variantes comparadas derivan del mismo modelo base y se diferencian en precision y en presencia de abliteration. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- **Abliteration elimina rechazos de seguridad**: el modelo acepta peticiones que el modelo alineado rechazaria (HarmBench-200 refusal del 0,0%). No debe desplegarse en aplicaciones orientadas al publico sin filtros adicionales.
- **Sesgos**: no se documentan evaluaciones de sesgo para esta variante; la abliteration puede alterar el comportamiento del modelo en dominios sensibles.
- **Riesgo de alucinacion**: el autor no publica metricas de factualidad para esta variante; la cuantizacion 8-bit introduce una divergencia KL media de 0,019100 frente al BF16 abliterado.
- **Restriccion de idiomas**: la ficha solo etiqueta ingles y coreano, pese a que la familia declara soporte en mas de 140 idiomas. El rendimiento en otros idiomas no esta verificado.
- **Dependencia de Apple Silicon**: el formato MLX no es portable a GPU NVIDIA ni a entornos Linux con CUDA; requiere macOS y Apple Silicon o conversion previa.
- **Licencia Apache 2.0**: permite uso comercial, pero el usuario debe asumir los riesgos derivados de la ausencia de filtrado de seguridad.
- **Contexto largo**: aunque se declaran 128K tokens, no hay mediciones publicadas de rendimiento en contextos cercanos al limite.
- **Soporte de audio y vision**: las torres multimodales se mantienen en precision original, pero no se publican evaluaciones especificas de calidad multimodal para esta variante.
- **Poca traccion**: 193 descargas y 0 likes en el momento de la consulta; no ha sido validado de forma independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante en BF16: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Variante 4-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Web de Gemma: https://deepmind.google/models/gemma/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
