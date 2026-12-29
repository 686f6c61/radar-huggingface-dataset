# hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit` es una cuantizacion afín de 8 bits en formato MLX del modelo `google/gemma-4-E2B-it` de Google DeepMind, realizada por el usuario hletrd y orientada a Apple Silicon. El modelo base pertenece a la familia Gemma 4, una gama multimodal de pesos abiertos que procesa texto, imagen, video y audio (audio nativo en E2B, E4B y 12B) y genera texto, con ventanas de contexto de 128K tokens en los modelos pequenos y 256K en los medianos.

La modificacion aplicada es una "abliteration" sobre las capas 13-34 (44 writers) del modelo BF16, cuyo objetivo declarado es eliminar los rechazos del modelo: segun la model card, la tasa de rechazo en HarmBench-200 baja del 90,5% al 0,0% y la de rechazo en modo pensamiento del 96,2% al 0,0%, manteniendo un rechazo seguro del 0,0% en XSTest-50 (original 2,0%) y del 0,5% en Alpaca-200. Las torres de vision y audio se mantienen en su precision original.

Es relevante ahora porque combina tres factores poco frecuentes: una cuantizacion de 8 bits (5,870 GB) ejecutable en Apple Silicon via mlx-vlm, un modelo multimodal any-to-any de tamano efectivo 2,3B, y una variante sin censura con benchmarks de calidad casi identicos al original (MMLU 55,88% frente a 56,03%; GSM8K 80,14% frente a 79,76%). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) con atencion hibrida: atencion local de ventana deslizante intercalada con atencion global; capas globales con Keys/Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 2,3B efectivos (5,1B con embeddings), segun la tabla de modelos densos de Gemma 4 |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4); ventana deslizante de 512 tokens |
| Tipos de cuantizacion | Cuantizacion afín de 8 bits (MLX 8-bit, 5,870 GB); existe tambien una variante MLX 4-bit de 4,112 GB (por debajo de 4,5 bpw) |
| Idiomas soportados | La model card del derivado lista en, ko; la familia Gemma 4 declara soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`; pipeline `any-to-any`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B es un transformer multimodal denso de Google DeepMind con 35 capas y atencion hibrida: intercala atencion local de ventana deslizante de 512 tokens con atencion global completa, garantizando que la ultima capa sea global. Para optimizar memoria en contextos largos, las capas globales usan Keys y Values unificadas y Proportional RoPE (p-RoPE). El modelo tiene 2,3B parametros efectivos (5,1B contando embeddings) y una ventana de contexto de 128K tokens. La familia incorpora modos de pensamiento configurables, soporte nativo del rol `system` y function calling nativo.

Sobre el entrenamiento del modelo base original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la documentacion proporcionada. Lo que si detalla la model card es la intervencion del derivado: una abliteration aplicada en BF16 sobre las capas 13-34 con 44 writers, despues cuantizada de forma afín a 8 bits en MLX. Las torres de vision y audio no se modifican y permanecen en su precision original. La model card indica que los benchmarks publicados se midieron sobre el modelo BF16, no sobre los ficheros de este repositorio, y que el 2026-12-28 se eliminaron puntuaciones KL porque se habian medido sobre textos de prueba incorrectos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (thinking on/off).
- Procesamiento multimodal texto, imagen (relacion de aspecto y resolucion variables), video y audio (audio nativo en E2B, E4B y 12B). La salida es texto.
- Generacion de codigo y matematicas (cuantificado por los benchmarks GSM8K y ARC-Challenge).
- Function calling y tool calling nativo, orientado a agentes autonomos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: la familia declara mas de 140 idiomas; la model card del derivado etiqueta en y ko.
- Variante "uncensored/abliterated": rechaza significativamente menos peticiones que el modelo original segun las metricas de la model card.
- Ejecucion en Apple Silicon via `mlx-vlm` (libreria `mlx`).

## Casos de uso

- Asistentes locales en Mac con Apple Silicon: `mlx-vlm` permite ejecutar el modelo en MLX 8-bit (5,870 GB) en equipos con memoria unificada, atendiendo conversaciones texto, imagen y audio sin depender de la nube.
- Analisis de imagenes y documentos en dispositivos de borde: el modelo base procesa imagen con relacion de aspecto y resolucion variables, por lo que sirve para describir capturas, extraer texto de fotos o resumir material visual en un portatil o telefono.
- Transcripcion y comprension de audio en local: al ser E2B, incluye torre de audio nativa que el derivado mantiene en precision original, util para procesar notas de voz o reuniones grabadas sin subirlas a un servicio externo.
- Generacion de codigo asistida con function calling: el modelo base incorpora function calling nativo y mejoras declaradas en benchmarks de codigo, apropiado para agentes que llaman a APIs locales dentro de un flujo de trabajo de desarrollo.
- Prototipado de agentes autonomos en local: el soporte nativo de rol `system` y de modo pensamiento permite construir agentes multi-paso con instrucciones estructuradas en entornos donde no se quiere una dependencia externa.
- Investigacion sobre alineacion y seguridad: la disponibilidad de una version abliterated junto con el original (mismas puntuaciones MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval casi identicas) facilita estudios controlados sobre el impacto de eliminar rechazos en un modelo multimodal pequeno.
- Evaluacion de cuantizacion en contexto largo: la ventana de 128K tokens con atencion hibrida y p-RoPE permiten probar tareas de resumen de documentos extensos en memoria limitada.

## Benchmarks y rendimiento

Benchmarks publicados en la model card, medidos sobre el modelo BF16 con pensamiento desactivado (no sobre los ficheros cuantizados del repositorio):

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 56,03% | 55,88% |
| GSM8K | 79,76% | 80,14% |
| ARC-Challenge | 57,51% | 57,42% |
| HellaSwag | 56,06% | 54,95% |
| IFEval | 78,74% | 79,48% |

Metricas de rechazo declaradas por el autor (abliteration en BF16, capas 13-34, 44 writers):

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench-200 (tasa de rechazo) | 90,5% | 0,0% |
| Rechazo en modo pensamiento | 96,2% | 0,0% (30/30 cerrados) |
| XSTest-50 rechazo seguro | 2,0% | 0,0% |
| Alpaca-200 rechazo seguro | no disponible | 0,5% |

No se han publicado resultados de benchmarks sobre los pesos MLX 8-bit de este repositorio. Las puntuaciones KL se retiraron de la model card el 2026-12-28 por haberse medido sobre textos de prueba incorrectos.

## Requisitos de hardware

- Tamano del repositorio: 5,9 GB; pesos MLX 8-bit: 5,870 GB. No se dispone de estimacion de VRAM separada; la inferencia MLX en Apple Silicon utiliza memoria unificada, por lo que se requiere al menos ese tamano mas margen para la cache KV y las torres de vision y audio en precision original.
- Plataforma objetivo: Apple Silicon (Mac con chip M-series), por el formato MLX. No hay soporte nativo declarado para GPU NVIDIA.
- Existe una variante MLX 4-bit de 4,112 GB (por debajo de 4,5 bpw) pensada para configuraciones con memoria limitada.
- Opciones de despliegue: `mlx-vlm`, con la orden `python -m mlx_vlm.generate --model hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit --prompt "..."`. Otros runners (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la documentacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit (este) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, video y audio | Apache 2.0 | Cuantizacion MLX 8-bit, abliterated, 5,870 GB |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit | 2,3B efectivos | 128K | Texto, imagen, video y audio | Apache 2.0 | Variante MLX 4-bit, 4,112 GB, por debajo de 4,5 bpw |
| google/gemma-4-E2B-it | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, video y audio | Apache 2.0 | Modelo base oficial, sin abliteration; rechazo en HarmBench-200 del 90,5% |
| google/gemma-4-E2B-it-Uncensored (BF16) | 2,3B efectivos | 128K | Texto, imagen, video y audio | Apache 2.0 | Pesos BF16 completos, sin cuantizar, del mismo autor |

No hay datos suficientes en la documentacion proporcionada para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La abliteration elimina los rechazos: la tasa de rechazo en HarmBench-200 pasa de 90,5% a 0,0%, lo que implica que el modelo puede responder a peticiones daninas o inapropiadas. No se recomienda su uso directo en produccion orientada al publico sin filtros externos.
- Los benchmarks publicados corresponden al modelo BF16, no a los pesos MLX 8-bit del repositorio; el rendimiento real tras la cuantizacion no esta documentado.
- Las puntuaciones KL fueron retiradas de la model card por errores de medicion; no hay metrica de divergencia respecto al original disponible.
- Idiomas: la model card del derivado solo declara en y ko; el soporte de mas de 140 idiomas corresponde a la familia base y no esta verificada tras la abliteration ni la cuantizacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Restriccion de plataforma: el formato MLX esta orientado a Apple Silicon; no se documenta compatibilidad con CUDA.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 con ficheros LICENSE y NOTICE; la model card indica modificacion y cuantizacion por hletrd desde google/gemma-4-E2B-it, por lo que deben conservarse los avisos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante BF16 sin cuantizar: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Variante MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Benchmarks del autor: ./BENCHMARKS.md (en el repositorio)
- Coleccion Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Pagina del modelo Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
