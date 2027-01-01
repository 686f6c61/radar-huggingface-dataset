# COSTRCorporation/cohere-transcribe-2.0-gguf

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs que convierte audio en texto. Esta ficha documenta la réplica publicada por COSTR Corporation en formato GGUF, una copia byte a byte de la cuantización Q8_0 elaborada por handy-computer a partir del modelo base CohereLabs/cohere-transcribe-2.0. El repositorio contiene un único archivo `cohere-transcribe-2.0-Q8_0.gguf` (2,4 GB) con un SHA-256 verificado, pensado para que el software de COSTR obtenga siempre exactamente el mismo artefacto.

El modelo cuenta con 2.147.302.279 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de dicha licencia. Su relevancia práctica radica en que la conversión a GGUF reduce la precisión numérica y facilita la ejecución local con motores como llama.cpp u Ollama, algo poco habitual en modelos ASR de dos mil millones de parámetros.

La información pública disponible es escasa: el repositorio es una réplica y remite a la model card original de handy-computer para la descripción completa. No se han publicado detalles sobre arquitectura interna, idiomas soportados ni resultados de benchmarks en los datos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla; estructura interna no documentada) |
| Parámetros totales | 2.147.302.279 |
| Parámetros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (archivo `cohere-transcribe-2.0-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, encoder de audio o tokenizador). Los únicos datos estructurales confirmados son el número total de parámetros (2.147.302.279) y que la tarea declarada en el pipeline del Hub es `automatic-speech-recognition`.

Tampoco se han publicado datos sobre el volumen de entrenamiento, la composición del corpus de audio, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones técnicas concretas. La conversión a GGUF en precisión Q8_0 la realizó handy-computer, y COSTR Corporation publicó una copia sin modificaciones con SHA-256 `5541edf296d1c2eac72aa299d653ad750dc1161c8986e1a3df560c3f1507d9ca`.

## Capacidades

- Transcripción de voz a texto (pipeline `automatic-speech-recognition`).
- Ejecución local mediante el formato GGUF en motores compatibles.
- Cuantización Q8_0 como compromiso entre tamaño (repo de 2,4 GB) y fidelidad numérica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento o capacidades especiales (visión, audio adicional): no disponible.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio en texto de forma local, lo que permite desplegarlo en entornos con requisitos de privacidad sin enviar grabaciones a servicios externos.
- Subtitulado de vídeo y podcast: la conversión a GGUF facilita integrar la transcripción en pipelines de postproducción ejecutados en máquinas de desarrollo convencionales.
- Generación de actas y notas de voz: un flujo típico sería capturar audio, transcribirlo con este modelo y pasar el texto a un LLM posterior para resumir; el formato GGUF permite compartir el mismo runtime.
- Dictado en aplicaciones de escritorio: el tamaño de 2,4 GB y la licencia Apache 2.0 hacen viable distribuir el modelo dentro de una aplicación de escritorio o de un plugin de editor de texto.
- Búsqueda sobre archivos de audio: transcribir grabaciones históricas para indexarlas y hacerlas consultables por texto en sistemas de búsqueda internos.
- Investigación en ASR: al ser una réplica con SHA-256 fijado, sirve como artefacto reproducible para comparar resultados de transcripción entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 2,4 GB en disco; en ejecución hay que sumar el overhead del runtime y las memorias intermedias del encoder de audio, no cuantificadas en la información disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: el tamaño del archivo (2,4 GB) es compatible con GPUs de consumo con 8 GB o más de VRAM, siempre que el runtime y las capas de audio no añadan un consumo adicional significativo, dato que no se ha publicado.
- Opciones de despliegue: llama.cpp y Ollama (compatibles con GGUF); vLLM y TGI: no disponible para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (ASR de tamaño comparable): no constan parámetros, contexto, benchmarks ni disponibilidad de otros modelos en los datos proporcionados.

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-gguf (COSTR) | 2.147.302.279 | no disponible | Apache 2.0 | GGUF (Q8_0) | Réplica sin modificar |
| handy-computer/cohere-transcribe-2.0-gguf | no disponible | no disponible | Apache 2.0 | GGUF | Origen de la conversión |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | no disponible | Modelo base |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación en transcripción: inherente a los modelos ASR; no hay evaluación publicada para este artefacto.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados en el repositorio; conviene consultar la model card original antes de desplegar en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el repositorio de COSTR no añade restricciones, pero tampoco está avalado por Cohere Labs ni por handy-computer.
- Repositorio sin descargas ni likes en el momento de la consulta: la trazabilidad depende únicamente del SHA-256 publicado, que debe verificarse antes de su uso.
- Copia sin modificar: cualquier mejora o corrección debe buscarse en handy-computer o en CohereLabs, no en este repositorio.
- Cuantización Q8_0: implica una pérdida de precisión numérica respecto al modelo original, cuyo impacto en la calidad de transcripción no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/COSTRCorporation/cohere-transcribe-2.0-gguf
- Origen de la conversión GGUF: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Organización Cohere Labs: https://huggingface.co/CohereLabs
- Perfil de handy-computer: https://huggingface.co/handy-computer
