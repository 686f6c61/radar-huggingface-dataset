# humintlabs/plinth-transcribe-nano-mlx-4bit

## Resumen

Plinth Transcribe Nano MLX 4-bit es una conversión cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs. La conversión la publica Humint Labs bajo el identificador `humintlabs/plinth-transcribe-nano-mlx-4bit` y está pensada específicamente para ejecutarse en hardware Apple Silicon mediante el framework MLX. El modelo base es un sistema de transcripción de audio a texto con soporte para marcas temporales a nivel de palabra.

Se trata de una cuantización afina de 4 bits con tamaño de grupo 64, realizada con la herramienta mlx-audio 0.6.10 sobre los pesos originales. El modelo declara 0,45 mil millones de parámetros y un repositorio de 0,4 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en dispositivo. Soporta 14 idiomas, entre ellos español, inglés, alemán, francés, chino, japonés y árabe, y se distribuye con licencia Apache 2.0.

Su relevancia actual radica en que permite transcripción local en Mac sin depender de servicios en la nube, manteniendo las capacidades del modelo original (transcripción limpia, marcas temporales por palabra) con una huella de memoria reducida por la cuantización. No se ha reentrenado ni ajustado el modelo; únicamente se han modificado los pesos por cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0 Nano; familia `cohere_asr_v2`) |
| Parametros totales | 0,45B (según la model card de la conversión) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afina, tamaño de grupo 64 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `cohere_asr_v2` y su pipeline de reconocimiento automático del habla. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de ASR y no de un modelo generativo de propósito general. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí está documentado es el proceso de conversión: los pesos originales se cuantizaron a 4 bits con esquema afino y grupo de 64 mediante mlx-audio 0.6.10, partiendo del commit `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8` del repositorio upstream. Se omitió el fichero de escalas de calibración fp8 (`fp8_scales.safetensors`, que no contiene parámetros del modelo), se conservaron tokenizer y processor originales y se añadieron índice de pesos, NOTICE y LICENSE. El modelo no fue ajustado finamente.

## Capacidades

- Transcripción de audio a texto (speech-to-text) sobre hardware Apple Silicon mediante MLX.
- Generación de marcas temporales a nivel de palabra (`word_timestamps=True`).
- Modo de transcripción configurable (`transcript_mode="clean"` en el ejemplo de uso).
- Soporte multilingüe para 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Selección explícita de idioma en la llamada de generación (`language="en"`).
- Ejecución en dispositivo, sin necesidad de servicios externos.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo permite convertir grabaciones de reuniones en texto directamente en un Mac, sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado con marcas temporales: gracias a `word_timestamps=True`, se pueden generar subtítulos sincronizados a nivel de palabra para vídeos o pódcasts.
- Dictado y notas de voz: integración en aplicaciones de productividad para convertir notas de voz en texto editable en el propio dispositivo.
- Anonimización de entrevistas: transcripción previa al procesado de datos sensibles en investigación cualitativa, manteniendo el audio dentro del equipo local.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de una biblioteca de audio para indexar y permitir búsqueda por texto.
- Prototipado rápido en MLX: al ser una conversión 4-bit ligera (0,4 GB), sirve para validar pipelines de ASR en Apple Silicon antes de escalar al modelo original.
- Aplicaciones multilingües de atención al cliente: transcripción de llamadas en varios de los 14 idiomas soportados para su posterior análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluación del modelo original (upstream) y advierte de que la cuantización puede alterar salidas individuales respecto a los pesos originales, con variación según idioma, acento y condiciones de grabación.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 0,4 GB y el modelo declara 0,45B parámetros en 4 bits, por lo que la huella de memoria es reducida; no se proporciona una cifra oficial de VRAM.
- Hardware objetivo: Apple Silicon (MLX). No se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en equipos Apple Silicon de gama consumer (Mac con memoria unificada), dado el tamaño del repositorio; no se especifican modelos concretos de chip.
- Despliegue: librería `mlx` y `mlx_audio.stt` (carga con `load(...)` y `generate(...)`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Plinth Transcribe Nano MLX 4-bit | 0,45B | no disponible | 14 | Apache 2.0 | safetensors (MLX 4-bit) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | 14 | Apache 2.0 | safetensors |
| Otras alternativas de ASR ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La cuantización a 4 bits puede modificar salidas individuales respecto a los pesos originales; los resultados varían según idioma, acento y condiciones de grabación.
- Solo se ha validado para ejecución con MLX en Apple Silicon; no hay garantía de funcionamiento en otros backends.
- No se documentan sesgos conocidos, pero al ser un modelo de ASR multilingüe puede presentar disparidades de precisión entre idiomas y acentos.
- Riesgo de errores de transcripción (sustituciones, omisiones) inherente a los sistemas ASR; no se aportan métricas de tasa de error.
- La licencia Apache 2.0 permite uso comercial, pero los nombres y marcas de Cohere no están cubiertos por dicha licencia.
- Se omitió el fichero de escalas fp8 del upstream; no se indica si esto afecta a la calibración en algún escenario.
- No se documentan límites de longitud de audio ni de contexto; conviene consultar la model card del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/humintlabs/plinth-transcribe-nano-mlx-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Contacto del conversor: plinth@humintlabs.com.au
