# gpuprog/trafit-whisper-kahy

## Resumen

`gpuprog/trafit-whisper-kahy` es una variante de reconocimiento automático del habla (ASR) del modelo Whisper de OpenAI, publicada por el usuario `gpuprog` el 26 de diciembre de 2026. El nombre del repositorio indica una adaptación orientada a dos idiomas: georgiano (`ka`) y armenio (`hy`), y está distribuida en formato TensorFlow Lite (`tflite`), lo que la orienta a inferencia en dispositivos de recursos limitados en lugar de servidores GPU.

El repositorio ocupa 1,7 GB, pero su model card es mínima: solo declara licencia Apache 2.0 y los dos idiomas, sin especificar arquitectura, número de parámetros, contexto ni detalles de entrenamiento. Se trata, por tanto, de una publicación sin documentación técnica y sin estadísticas de uso (0 descargas, 0 likes), por lo que cualquier evaluador debe tratarla como un artefacto no verificado.

Su relevancia actual es limitada: el interés principal es cubrir la brecha de modelos ASR para dos idiomas de bajos recursos y tipologías no latinas que Whisper cubre de forma desigual. No obstante, la ausencia de ficha técnica, benchmarks y pipeline declarado hace imprescindible validar el artefacto antes de considerarlo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere familia Whisper; no confirmado en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los artefactos se publican como TFLite; no se detalla el esquema) |
| Idiomas soportados | Georgiano (`ka`), armenio (`hy`) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite |

## Arquitectura y entrenamiento

La información publicada no describe la arquitectura. El identificador del repositorio remite a la familia Whisper, un transformer encoder-decoder diseñado para transcripción y traducción de voz, pero la model card no confirma ni desmiente esa base, no detalla el número de capas, cabezas ni dimensiones ocultas, y no menciona si se ha aplicado destilación, poda o recorte del vocabulario para reducir el tamaño.

Tampoco hay datos sobre el entrenamiento: ni volumen de audio o tokens, ni composición del dataset, ni si se ha empleado fine-tuning supervisado sobre georgiano y armenio, ni si hubo ajuste con RLHF o DPO. No se documenta ninguna innovación técnica. Solo se indica la titularidad del copyright (AwareYou LTD, 2026) y la licencia Apache 2.0 con ficheros `LICENSE` y `NOTICE`.

## Capacidades

- Reconocimiento automático del habla en georgiano y armenio, según los idiomas declarados en la model card.
- Inferencia en formato TFLite, pensada para ejecución en dispositivos o entornos con limitaciones de cómputo.
- Cualquier capacidad adicional (traducción, detección de idioma, marcas de tiempo a nivel de palabra o segmento) no está documentada y no puede asumirse.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a los dos idiomas declarados (`ka`, `hy`); no se indica cobertura de otros idiomas.

## Casos de uso

- Transcripción de llamadas de atención al cliente en georgiano y armenio: el modelo permitiría convertir audio de centros de contacto a texto para su posterior análisis o archivado, siempre que la calidad del artefacto se valide con grabaciones reales.
- Subtitulado de vídeo local en dispositivos: al estar en TFLite, podría integrarse en aplicaciones de escritorio o móviles para generar subtítulos sin enviar audio a la nube, reduciendo costes de infraestructura y exposición de datos.
- Actas y notas de reuniones: transcripción de reuniones internas en regiones del Cáucaso Sur para alimentar sistemas de búsqueda o resumen sobre el texto resultante.
- Archivado de contenido audiovisual: digitalización de material histórico o de radiodifusión en georgiano y armenio para construir corpus consultables.
- Accesibilidad: reconocimiento de voz para aplicaciones de dictado o lectores de pantalla destinados a usuarios de estos dos idiomas, donde la oferta de ASR de calidad es escasa.
- Prototipado de pipelines ASR en entornos embebidos: uso del TFLite como base para experimentar con transcripción en Raspberry Pi o dispositivos similares antes de escalar a un modelo de mayor tamaño.
- Investigación lingüística: generación automática de transcripciones preliminares de corpus orales en lenguas de bajos recursos, siempre revisadas manualmente por las limitaciones y la falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye WER, CER ni evaluaciones comparativas frente a Whisper estándar u otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, dado que no se especifican parámetros ni cuantización. El repositorio ocupa 1,7 GB, lo que sugiere pesos compactos compatibles con memoria modesta, pero es solo una inferencia por tamaño de fichero.
- GPU recomendadas: no disponibles. Por el formato TFLite, el despliegue típico sería en CPU, GPU móvil, DSP o aceleradores específicos (NNAPI, TFLite delegates).
- Compatibilidad con GPU de consumo: no confirmada; el formato TFLite no está orientado a GPUs de datacenter como A100 o H100 sin conversión previa.
- Opciones de despliegue: TensorFlow Lite Runtime, LiteRT y, potencialmente, conversión a otros formatos mediante herramientas de traducción de modelos. No se indica compatibilidad con vLLM, Ollama, llama.cpp ni TGI, runtime no habituales para TFLite.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `gpuprog/trafit-whisper-kahy` | No disponible | No disponible | `ka`, `hy` | Apache 2.0 | TFLite | Sin benchmarks ni model card técnica |
| Whisper (OpenAI) | No disponible en esta ficha | No disponible | Multilingüe | No disponible en esta ficha | Diversos (incl. TFLite en conversiones comunitarias) | Modelo de referencia de la familia; cobertura variable en georgiano y armenio |
| Otras variantes Whisper en TFLite | No disponible | No disponible | Variable | Variable | TFLite | Existen conversiones comunitarias, pero no se dispone de datos verificados en la información proporcionada |

No se dispone de cifras verificadas para comparar rendimiento, calidad de transcripción o latencia con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad de transcripción (WER/CER) en georgiano ni en armenio.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset, sesgos ni proceso de evaluación.
- Cobertura restringida a dos idiomas; no se ha documentado comportamiento en otros idiomas ni en audio con ruido, acentos o cambios de hablante.
- Sesgos conocidos: no disponibles en la información suministrada. Dado el desconocimiento del dataset, no puede descartarse sesgo en vocabulario, género o variantes dialectales.
- Riesgo de alucinación: los modelos ASR de tipo Whisper pueden generar texto plausible en silencios o audio ininteligible; sin evaluación, este riesgo es desconocido.
- Licencia Apache 2.0 con copyright de AwareYou LTD (2026): permite uso comercial con atribución y cumplimiento de los términos, pero debe revisarse el fichero `NOTICE` por si incluye condiciones adicionales.
- Estado de madurez dudoso: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face, lo que indica un artefacto no validado por la comunidad.
- Fecha de creación muy reciente (26 de diciembre de 2026) con actualización al día siguiente: posible inestabilidad de los archivos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gpuprog/trafit-whisper-kahy
- Ficheros `LICENSE` y `NOTICE`: incluidos en el repositorio anterior (no se dispone de URL directa).
- No se han encontrado paper, blog, demostración ni repositorio adicional en la información proporcionada.
