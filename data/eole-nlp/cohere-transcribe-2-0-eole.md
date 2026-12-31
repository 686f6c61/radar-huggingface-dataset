# eole-nlp/cohere-transcribe-2.0-eole

## Resumen
eole-nlp/cohere-transcribe-2.0-eole es una conversión de formato del modelo Cohere Transcribe 2.0 (CohereLabs/cohere-transcribe-2.0), desarrollado por Cohere y Cohere Labs, para su uso con la librería EOLE. Es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder que acepta audio decodificado a 16 kHz mono y produce transcripciones verbatim o limpias en 14 idiomas, con marcas de tiempo opcionales a nivel de segmento y de palabra.

Su relevancia está en que incorpora cabeceras CTC integradas para alineación forzada, de modo que no necesita un alineador externo. La conversión a EOLE preserva los pesos BF16 originales, incluidas las cabeceras de alineación de palabras, sin reentrenamiento, ajuste fino ni cuantización. El modelo completo tiene 2B parámetros y su lanzamiento facilita la integración en pipelines de ASR gestionados con EOLE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2: encoder FastConformer de 48 capas y decoder Transformer de 8 capas |
| Parámetros totales | 2B |
| Parámetros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible (ventanas de segmentación de 35 segundos en EOLE) |
| Tipos de cuantización | no disponible (los pesos entregados son BF16; la precisión de cómputo se selecciona con `--compute_dtype fp32` o similar) |
| Idiomas soportados | 14: árabe (ar), chino mandarín (zh), neerlandés (nl), inglés (en), francés (fr), alemán (de), griego (el), italiano (it), japonés (ja), coreano (ko), polaco (pl), portugués (pt), español (es) y vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 (formato nativo EOLE) |

## Arquitectura y entrenamiento
El modelo original, Cohere Transcribe 2.0, emplea un encoder FastConformer de 48 capas y un decoder Transformer de 8 capas con arquitectura `cohere_asr_v2`. La entrada es audio decodificado a 16 kHz mono y la salida puede adoptar dos modos: transcripción verbatim (conserva muletillas y repeticiones) o transcripción limpia.

Incluye cabeceras CTC y de fronteras de palabra integradas que permiten la alineación forzada sin alineador externo. Esta versión de EOLE es exclusivamente una conversión de formato de los pesos BF16 originales, sin reentrenamiento, ajuste fino ni cuantización. Los datos de entrenamiento, la composición del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades
- Transcripción automática de voz en 14 idiomas con detección automática de idioma (opcional mediante `--language auto`).
- Dos modos de salida: transcripción verbatim (por defecto) y transcripción limpia (con puntuación y edición).
- Marcas de tiempo opcionales a nivel de segmento y de palabra, exportables en formato JSONL.
- Alineación forzada de transcripciones existentes mediante `align_audio`, sin generar texto nuevo.
- Detección de actividad de voz opcional con el checkpoint separado Silero VAD v6.2 en formato EOLE.
- Procesamiento por lotes de archivos de audio, manteniendo el orden de las entradas.
- Segmentación automática de grabaciones largas cerca de puntos de baja energía en ventanas de 35 segundos.
- No dispone de identificación de hablantes ni de transcripción en streaming nativa.

## Casos de uso
- Generación de subtítulos y transcripciones con marcas de tiempo: el modelo puede emitir JSONL con `text`, `segments`, `words` y `meta`, aprovechando las cabeceras de alineación de palabras para construir subtítulos sincronizados en inglés, francés, alemán o español sin alineador externo.
- Transcripción de reuniones y llamadas en plazo de alta precisión: usando el modo verbatim o clean según necesidad y la segmentación automática en ventanas de 35 segundos, permite procesar grabaciones de varias horas por lotes con EOLE.
- Pipeline de ASR en 14 idiomas con detección automática de idioma: útil para plataformas de contenidos multilingües donde no siempre se conoce el idioma del clip, especificando manualmente el idioma en clips inferiores a cuatro segundos.
- Ajuste fino de subtítulos o transcripciones corregidas: la función `align_audio` reasigna marcas de tiempo a un texto editado por el editor sin necesidad de volver a transcribir, evitando errores de generación adicionales.
- Limpieza de audio con detección de voz: integrando el Silero VAD v6.2 en modo `segment`, se eliminan silencios y ruido antes de transcribir, reduciendo falsos positivos en grabaciones largas con pausas.
- Investigación en ASR y evaluación de alineación: los pesos BF16 sin cuantizar y las cabeceras CTC permiten estudiar el comportamiento de modelos FastConformer a 2B e investigar la calidad de la alineación palabra-a-audio en diferentes idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 4,3 GB en BF16, lo que exige aproximadamente 4,3 GB de VRAM solo para cargar los pesos.
- Para inferencia con margen de memoria y búferes de audio se recomienda al menos 8 GB de VRAM.
- Cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080; también en GPUs profesionales del tipo A100, H100, L40S o L4.
- Opciones de despliegue: librería EOLE (comando `eole predict`, API `InferenceEnginePY`), con dependencias `eole[audio]` y FFmpeg. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- La latencia y el throughput no están disponibles en la información proporcionada. Se permite seleccionar `--compute_dtype fp32` para el cómputo sin alterar los pesos almacenados en BF16.
- Es posible combinar con Silero VAD v6.2 en EOL para el preprocesado de audio.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-eole | 2B | no disponible | 14 | Apache 2.0 | Hugging Face (EOLE) |
| CohereLabs/cohere-transcribe-2.0 (original) | 2B | no disponible | 14 | Apache 2.0 | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No ofrece marcas de tiempo en clips muy cortos si no se especifica el idioma; para clips inferiores a cuatro segundos es recomendable indicar `--language`.
- El modelo no devuelve la etiqueta del idioma detectado al usar detección automática.
- No identifica hablantes (diarización) ni soporta transcripción en streaming nativa.
- La alineación forzada estima cuándo se pronunciaron las palabras; no verifica la corrección del texto aportado.
- Cohere solo ha evaluado la calidad de las marcas de tiempo en inglés, francés y neerlandés; en el resto de idiomas la alineación puede ser menos fiable.
- En chino y japonés las marcas de tiempo de palabra corresponden a piezas del tokenizador, no a palabras lingüísticas.
- Los segmentos generados son unidades de decodificación, no oraciones, lo que puede requerir postprocesado si se necesitan divisiones por frase.
- Riesgo de alucinación en audio muy ruidoso, con música de fondo o con habla superpuesta; no se han documentado sesgos concretos.
- La licencia Apache 2.0 permite uso comercial, pero se deben mantener los avisos de licencia y atribución correspondientes.
- Es una conversión de terceros (eole-nlp) del modelo original de Cohere; los pesos BF16 no han sido reentrenados, pero la integración en producción depende del soporte de EOLE para la arquitectura `cohere_asr_v2`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eole-nlp/cohere-transcribe-2.0-eole
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio EOLE: https://github.com/eole-nlp/eole
- Silero VAD v6.2 para EOLE: https://huggingface.co/eole-nlp/silero-vad-v6.2-eole
- Licencia Apache 2.0: licencia incluida en el repositorio del modelo
- Otros enlaces de la búsqueda web no relacionados con el modelo: https://eole.avh.asso.fr/, https://fr.wikipedia.org/wiki/%C3%89ole, https://www.rer-eole.fr/, https://www.eole-france.fr/
