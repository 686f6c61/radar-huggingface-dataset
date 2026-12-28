# eole-nlp/cohere-transcribe-2.0-eole

## Resumen

`eole-nlp/cohere-transcribe-2.0-eole` es la conversion al formato del framework EOLE del modelo Cohere Transcribe 2.0, un sistema de reconocimiento automatico del habla (ASR) de 2.000 millones de parametros desarrollado originalmente por Cohere y Cohere Labs. La conversion preserva los pesos BF16 originales, incluidas las cabezas de alineamiento de palabras, sin reentrenamiento, ajuste fino ni cuantizacion.

El modelo combina un codificador FastConformer de 48 capas con un decodificador Transformer de 8 capas, y produce transcripciones verbatim o limpias con marcas de tiempo opcionales a nivel de segmento y de palabra. Su rasgo diferencial es la alineacion forzada integrada mediante cabezas CTC y de limites de palabra, que elimina la necesidad de un alineador externo como WhisperX o Montreal Forced Aligner.

Es relevante ahora porque ofrece una alternativa Apache 2.0, multilingue (14 idiomas) y de tamano medio (2B) para pipelines de transcripcion y subtitulado, con pesos abiertos y una implementacion de inferencia reproducible en EOLE. La ficha se publica en un repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversion reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer de 48 capas + decodificador Transformer de 8 capas (arquitectura EOLE `cohere_asr_v2`) |
| Parametros totales | 2B (aproximadamente 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de segmentacion de 35 segundos por defecto en EOLE) |
| Tipos de cuantizacion | No disponible (pesos almacenados en BF16; la inferencia admite `--compute_dtype fp32`) |
| Idiomas soportados | 14: arabe (ar), chino mandarin (zh), neerlandes (nl), ingles (en), frances (fr), aleman (de), griego (el), italiano (it), japones (ja), coreano (ko), polaco (pl), portugues (pt), espanol (es), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.00.safetensors`), BF16 |
| Entrada | Audio decodificado a 16 kHz mono |
| Salida | Transcripcion verbatim o limpia; marcas de tiempo de segmento y palabra opcionales (JSONL) |
| Libreria | eole |
| Tamano del repositorio | 4,3 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0 |

## Arquitectura y entrenamiento

La arquitectura es un sistema encoder-decoder clasico de ASR: un codificador FastConformer de 48 capas procesa el audio a 16 kHz mono y un decodificador Transformer de 8 capas genera el texto. Sobre esa base se anaden cabezas CTC y de limites de palabra que permiten la alineacion forzada integrada, de modo que el modelo puede tanto transcribir como estimar cuando se pronuncio cada palabra de una transcripcion dada sin recurrir a un alineador externo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a EOLE no implico reentrenamiento, ajuste fino ni cuantizacion: se remapearon los tensores al formato `model.00.safetensors`, se genero un `config.json` de EOLE y se conservaron los tokenizadores originales de transcripcion y alineamiento. El conversor verifico que los 1.825 tensores convertidos coincidian con sus valores de origen. EOLE segmenta las grabaciones largas cerca de puntos de baja energia en ventanas de 35 segundos y puede agrupar voz detectada mediante el checkpoint opcional Silero VAD v6.2 (licencia MIT).

## Capacidades

- Transcripcion de audio a texto en 14 idiomas, con modo `verbatim` (conserva muletillas y repeticiones) o `clean` (transcripcion editada).
- Deteccion automatica de idioma si se omite `--language` o se usa `--language auto`; el modelo no devuelve etiqueta de idioma.
- Marcas de tiempo de segmento y de palabra en JSONL (`--timestamps both`), con tiempos en segundos desde el inicio de la grabacion.
- Alineacion forzada de una transcripcion existente mediante `align_audio`, que estima cuando se pronunciaron las palabras suministradas sin verificar su correccion.
- Segmentacion de grabaciones largas en ventanas de 35 segundos y opcion de VAD (Silero VAD v6.2) para agrupar voz antes de transcribir.
- Procesamiento por lotes: un archivo de audio por linea en `audio.txt`, una transcripcion por archivo en el mismo orden.
- No dispone de diarizacion de hablantes ni de transcripcion en streaming nativa.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo especifico de ASR.

## Casos de uso

- Subtitulado y transcripcion de video en produccion: el modelo genera JSONL con `text`, `segments` y `words`, lo que permite construir ficheros SRT o VTT con marcas de tiempo por palabra en 14 idiomas sin alineador externo.
- Actas y notas de reuniones: con ventanas de 35 segundos y VAD opcional, puede transcribir grabaciones largas saltando silencios y agrupar segmentos de voz; el modo `clean` produce texto editado apto para actas.
- Correccion de transcripciones existentes: `align_audio` permite tomar una transcripcion ya corregida por un humano y recuperar los tiempos de cada palabra, util en flujos de post-edicion de subtitulos.
- Atencion al cliente y analitica de llamadas: la transcripcion multilingue con marcas de tiempo facilita busqueda, indexacion y analisis de conversaciones grabadas en centros de contacto.
- Generacion de datos para entrenamiento de modelos de voz: transcripciones verbatim con tiempos de palabra sirven para construir datasets etiquetados de ASR, TTS o alineamiento.
- Accesibilidad y documentacion: conversion de audio a texto en bibliotecas o servicios publicos con soporte para espanol, frances, aleman, arabe, chino, japones y otros diez idiomas.
- Pipelines de investigacion en EOLE: al ser una conversion nativa, se integra con `eole predict` y con el motor de inferencia Python para experimentos reproducibles con pesos BF16 verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una comparacion de paridad frente a las salidas de prueba publicadas por Cohere para dos grabaciones en ingles (decodificacion greedy, computo FP32, batch size 1 y sin VAD), con columnas de coincidencias exactas de transcripcion y de texto, inicio y fin de palabra, pero los valores numericos de esa tabla no aparecen en la informacion proporcionada. Tampoco se indica que Cohere haya evaluado la temporizacion de palabras solo en ingles, frances y neerlandes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2B parametros en BF16 (aproximadamente 4 GB de pesos, coherente con un repositorio de 4,3 GB), se puede estimar un consumo base de unos 4-6 GB mas el margen de activaciones y audio; el ejemplo de la model card usa `--compute_dtype fp32`, lo que aumenta el consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPU de consumo con 8-12 GB o mas, y en GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con al menos 8 GB de VRAM en BF16, aunque no se confirma en la documentacion.
- Opciones de despliegue: EOLE (`eole predict`, `InferenceEnginePY`), con `eole[audio]` y FFmpeg para decodificar audio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo base CohereLabs/cohere-transcribe-2.0 es la alternativa directa (mismo modelo, formato original); el checkpoint Silero VAD v6.2 de eole-nlp es un complemento opcional, no un comparable. No se indican otros modelos ASR comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo no identifica hablantes (sin diarizacion) ni ofrece transcripcion en streaming nativa.
- La deteccion automatica de idioma no devuelve etiqueta de idioma; para clips de menos de cuatro segundos se recomienda especificar el idioma.
- La alineacion forzada estima cuando se pronunciaron las palabras suministradas, pero no verifica que la transcripcion sea correcta.
- Cohere solo evaluo la temporizacion de palabras en ingles, frances y neerlandes; el rendimiento en los otros once idiomas no esta confirmado.
- En chino y japones, las marcas de tiempo de palabra se refieren a piezas del tokenizador, no a palabras linguisticas.
- Los segmentos son fragmentos de decodificacion, no frases.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo ASR, conviene validar transcripciones en dominios ruidosos o con acentos no representados.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; los pesos convertidos mantienen la licencia del modelo original.
- La conversion no fue reentrenada ni cuantizada; requiere una version de EOLE con soporte nativo de Cohere Transcribe 2 y conservar `alignment_tokenizer/tokenizer.json` en su subdirectorio para la temporizacion de palabras.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: es una conversion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eole-nlp/cohere-transcribe-2.0-eole
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision del checkpoint original usada en la conversion: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Salidas de prueba de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/blob/e7a14c47621a0b2f905fe22e42f601ac0e218201/tests/samples.json
- Repositorio EOLE: https://github.com/eole-nlp/eole
- Checkpoint Silero VAD v6.2 para EOLE: https://huggingface.co/eole-nlp/silero-vad-v6.2-eole
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
