# darkem0/whisperturbo-fp-ct2-int8-float16

## Resumen

WhisperTurbo-FP V48-MB es un modelo de reconocimiento automático del habla (ASR) para turco, desarrollado por el usuario darkem0 y derivado del checkpoint base `darkem0/whisperturbo-fp`. Esta ficha corresponde concretamente a la variante exportada a CTranslate2 con pesos cuantizados a INT8 y cómputo en FP16, pensada para despliegues en GPU o entornos compatibles con ese runtime.

El modelo se publica como página de formato: no duplica los binarios, sino que apunta a los archivos descargables alojados en el repositorio principal (`formats/ct2-int8-float16`). La arquitectura subyacente es Whisper (transformer encoder-decoder para ASR) y el idioma declarado es únicamente turco. La licencia es Apache 2.0, lo que permite uso comercial con atribución.

Su relevancia radica en que ofrece una ruta de despliegue optimizada (CTranslate2 INT8/FP16) para un modelo ASR afinado en turco, un idioma con menor cobertura que el inglés en los modelos Whisper genéricos. No obstante, la información pública disponible es muy limitada: no se detallan parámetros, contexto, datos de entrenamiento ni resultados de WER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | no disponible (la etiqueta "V48-MB" sugiere un tamaño concreto, pero no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (pesos) + FP16 (computo) en formato CTranslate2 |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (ct2-int8-float16); checkpoint principal en el repositorio base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI, un transformer encoder-decoder entrenado para transcripción de audio a texto. Esta variante concreta es una exportación a CTranslate2 con cuantización INT8 de los pesos y cómputo en FP16, orientada a inferencia eficiente en GPU y runtimes compatibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de afinado (fine-tuning) desde el checkpoint base ni si se aplicaron técnicas como RLHF o DPO. La model card indica que el checkpoint principal y la evidencia de benchmarks residen en el repositorio `darkem0/whisperturbo-fp`, pero esos datos no se incluyen en la información proporcionada. Tampoco se documentan innovaciones técnicas específicas más allá de la exportación cuantizada.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en turco.
- Inferencia optimizada mediante CTranslate2 con cuantización INT8 y cómputo FP16.
- Exportación móvil incluida en el paquete (encoder, decoder con KV-cache fusionado, tokenizer y metadatos).
- No se documenta soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.
- Capacidad multilingüe: limitada al turco según la etiqueta de idioma.

## Casos de uso

- Transcripción de audio en turco para aplicaciones de subtitulado: el modelo convierte grabaciones en texto con un runtime CTranslate2 eficiente, adecuado para pipelines de generación de subtítulos.
- Atención al cliente por voz en turco: integración en sistemas de call center para transcribir llamadas y alimentar análisis posteriores.
- Indexación y búsqueda de contenido hablado: transcripción de podcasts o vídeos en turco para habilitar búsqueda textual sobre el audio.
- Despliegue en dispositivos con recursos limitados: la exportación móvil y la cuantización INT8 permiten ejecutar ASR en entornos con menos memoria.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en turco.
- Procesamiento por lotes de archivos de audio: uso con CTranslate2 para transcribir grandes volúmenes de grabaciones en servidores GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la evidencia de benchmarks está en el repositorio principal (`darkem0/whisperturbo-fp`), pero no se incluyen cifras de WER ni de otros indicadores. El "smoke test" de una muestra liberada no constituye un resultado de WER ni un benchmark de móvil, según indica el propio autor.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser una variante INT8/FP16 de un modelo Whisper de tamaño no especificado, el consumo depende del tamaño real del checkpoint.
- GPU recomendadas: no disponible; la variante está orientada a GPU o runtimes compatibles con CTranslate2.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: CTranslate2 (runtime principal); exportación móvil incluida en el paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhisperTurbo-FP V48-MB (ct2-int8-float16) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper original (OpenAI) | según variante (tiny a large) | no disponible | benchmarks públicos | MIT | Hugging Face / OpenAI |
| Otros modelos ASR en turco | no disponible | no disponible | no disponible | variable | variable |

La comparación cuantitativa no es posible con la información disponible, ya que faltan parámetros y resultados de WER del modelo evaluado.

## Limitaciones y advertencias

- Solo soporta turco; no es un modelo multilingüe.
- No hay datos públicos de WER ni de rendimiento, por lo que la calidad real es desconocida.
- La página es un puntero a archivos alojados en el repositorio base; requiere descargar desde `darkem0/whisperturbo-fp`.
- El "smoke test" de una muestra no valida el rendimiento en producción.
- Riesgo de alucinación propio de los modelos Whisper en audio ruidoso o silencioso (caveat general de la arquitectura, no documentado específicamente para este modelo).
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene verificar los términos del repositorio base.
- No se documentan sesgos ni limitaciones específicas del fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp-ct2-int8-float16
- Repositorio base: https://huggingface.co/darkem0/whisperturbo-fp
- Archivos del formato: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/ct2-int8-float16
