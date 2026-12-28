# eole-nlp/cohere-transcribe-2.0-nano-eole

## Resumen

Cohere Transcribe 2.0 Nano (EOLE) es una conversión de formato del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs. Esta versión la publica eole-nlp para su uso con el framework EOLE, manteniendo los pesos originales en BF16 sin reentrenamiento, ajuste fino ni cuantización.

El modelo resuelve transcripción de audio multilingüe en 14 idiomas con soporte integrado para marcas de tiempo a nivel de segmento y de palabra, mediante cabezas CTC y de fronteras de palabra incluidas en el propio modelo, sin necesidad de un alineador externo. También permite forzar alineación sobre transcripciones ya corregidas.

Es relevante porque ofrece las mismas capacidades de transcripción, modos de salida y alineación que la variante de 2B parámetros, pero con un checkpoint de 450M parámetros y un tamaño de repositorio de 0,9 GB, lo que facilita el despliegue en entornos con recursos limitados. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2`: encoder FastConformer de 24 capas y decoder Transformer de 4 capas |
| Parametros totales | 450M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16; la model card indica que no se aplicó cuantización en la conversión) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 para EOLE (tamaño de repositorio 0,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `cohere_asr_v2` compuesta por un encoder FastConformer de 24 capas y un decoder Transformer de 4 capas, con un total de 450M parámetros almacenados en BF16. La entrada es audio decodificado a 16 kHz mono. La salida puede ser una transcripción literal (verbatim, por defecto) o limpia (clean), con marcas de tiempo opcionales de segmento y de palabra.

Esta versión de eole-nlp es una conversión de formato para EOLE del modelo original CohereLabs/cohere-transcribe-2.0-nano. Según la model card, la conversión preserva los pesos BF16 originales, incluidas las cabezas de alineación de palabra, y no hubo reentrenamiento, ajuste fino ni cuantización. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la inclusión de cabezas CTC y de fronteras de palabra integradas en el modelo, que permiten alineación forzada sin un alineador externo.

## Capacidades

- Transcripción automática del habla en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino mandarín.
- Dos modos de transcripción: `verbatim` (conserva muletillas y repeticiones) y `clean` (transcripción editada).
- Detección automática de idioma mediante `--language auto` (el modelo no devuelve la etiqueta de idioma detectado).
- Marcas de tiempo de segmento y de palabra mediante `--timestamps both`, con salida en JSONL (campos `text`, `segments`, `words`, `meta`) y tiempos en segundos desde el inicio de la grabación.
- Alineación forzada de transcripciones existentes mediante `align_audio`, que devuelve marcas de tiempo por palabra y un campo `alignment_error`.
- Integración opcional con detección de actividad de voz mediante el checkpoint Silero VAD (`eole-nlp/silero-vad-v6.2-eole`, licencia MIT), con parámetros configurables de umbral, duración mínima de habla, silencio mínimo, relleno y fusión de intervalos.
- Segmentación de grabaciones largas en ventanas de 35 segundos cerca de puntos de baja energía por defecto.
- No se dispone de información sobre soporte de tool calling, agentes, visión u otras modalidades.

## Casos de uso

- Subtitulado de vídeo: el modelo genera marcas de tiempo de segmento y de palabra en formato JSONL, lo que permite construir ficheros de subtítulos (SRT/VTT) a partir de los campos `start` y `end` de cada palabra o segmento.
- Generación de actas de reuniones: con el modo `clean` se obtiene una transcripción editada sin muletillas, y la integración opcional con Silero VAD agrupa las intervenciones separando pausas largas para dividir el acta por turnos de habla.
- Atención al cliente con grabaciones telefónicas: la transcripción verbatim conserva muletillas y repeticiones, útil para auditar conversaciones reales, y la detección automática de idioma permite enrutar llamadas en los 14 idiomas soportados.
- Alineación de transcripciones corregidas: mediante `align_audio` se pueden obtener marcas de tiempo precisas sobre un texto ya revisado por humanos sin regenerar la transcripción, útil para localizar fragmentos en archivos de audio extensos.
- Búsqueda y indexación de archivos de audio: la salida JSONL con marcas de tiempo por palabra permite indexar contenido y saltar al instante exacto donde se menciona un término.
- Procesamiento de audio en entornos con recursos limitados: con 450M parámetros y un repositorio de 0,9 GB, el modelo es adecuado para despliegues en una única GPU de gama media o incluso en CPU para transcripciones por lotes.
- Transcripción de contenido en múltiples idiomas con una sola tubería: un pipeline que procese audio en los 14 idiomas sin cambiar de modelo, usando `--language auto` o especificando el idioma cuando el clip dure menos de cuatro segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una comparación de precisión ligada al uso de `--compute_dtype fp32`, pero no incluye las métricas ni la tabla de resultados en la información proporcionada.

## Requisitos de hardware

- Tamaño del repositorio: 0,9 GB en BF16 para 450M parámetros.
- VRAM estimada: no disponible de forma explícita en la información; por el tamaño del checkpoint (0,9 GB en BF16) el modelo es apto para GPU de consumo, aunque no se han publicado cifras de VRAM pico.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del checkpoint, si bien la información disponible no confirma modelos concretos.
- Opciones de despliegue: framework EOLE (requiere una versión con soporte nativo de Cohere Transcribe 2; la decodificación de audio requiere `eole[audio]` y FFmpeg). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Precisión de cómputo: la model card usa `--compute_dtype fp32` en sus ejemplos y en la comparación citada; esto no modifica los pesos BF16 almacenados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Cohere Transcribe 2.0 Nano (EOLE) | Cohere Transcribe 2.0 (2B, EOLE) | CohereLabs/cohere-transcribe-2.0-nano (original) |
|---|---|---|---|
| Parámetros | 450M | 2B (según la model card) | 450M |
| Idiomas | 14 | 14 | 14 |
| Marcas de tiempo y alineación | Sí (cabezas CTC y de fronteras de palabra) | Sí | Sí |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formato y framework | BF16 para EOLE | EOLE | Original del autor |
| Tamaño de checkpoint | 0,9 GB | no disponible | no disponible |
| Rendimiento en benchmarks | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la búsqueda web realizada.

## Limitaciones y advertencias

- El modelo no devuelve la etiqueta del idioma detectado cuando se usa `--language auto`.
- Para clips de menos de cuatro segundos se recomienda especificar el idioma explícitamente; la detección automática puede ser poco fiable en audio muy corto.
- En chino y japonés, las marcas de tiempo de palabra se refieren a piezas del tokenizador, no a palabras en sentido estricto.
- Los segmentos de la salida son bloques de decodificación, no necesariamente frases.
- La segmentación por defecto divide grabaciones largas en ventanas de 35 segundos cerca de puntos de baja energía; para un agrupado por voz más limpio conviene usar el VAD opcional.
- Un umbral de VAD más bajo puede captar más ruido de fondo.
- No se han publicado datos de benchmarks ni de sesgos; no es posible evaluar su precisión comparada ni sus sesgos conocidos con la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia del modelo original.
- Esta versión es una conversión de formato de terceros (eole-nlp) y no ha sido reentrenada ni validada por Cohere; cualquier diferencia de comportamiento respecto al modelo original debe verificarse.
- La información sobre longitud de contexto y requisitos de hardware es insuficiente para planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eole-nlp/cohere-transcribe-2.0-nano-eole
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante de 2B en EOLE: https://huggingface.co/eole-nlp/cohere-transcribe-2.0-eole
- Checkpoint VAD opcional (Silero VAD v6.2, MIT): https://huggingface.co/eole-nlp/silero-vad-v6.2-eole
- Repositorio EOLE: https://github.com/eole-nlp/eole
- Licencia: https://huggingface.co/eole-nlp/cohere-transcribe-2.0-nano-eole/blob/main/LICENSE
