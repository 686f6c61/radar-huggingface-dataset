# APLUX-Pandora/Cohere-Transcribe-2.0-Nano

## Resumen

Cohere-Transcribe-2.0-Nano es una adaptación de CohereLabs/cohere-transcribe-2.0-nano publicada por APLUX-Pandora orientada a reconocimiento automático del habla (ASR) en dispositivo ("on-device") sobre la NPU Qualcomm Hexagon mediante el runtime propio PNPU (versión 0.13.2). No es un modelo nuevo: es un fine-tuning/adaptación del checkpoint base de CohereLabs, empaquetado en el formato cifrado propietario `.pnpu` y distribuido junto a un SDK de Python y un demo web.

Su interés radica en que permite ejecutar transcripción multilingüe (14 idiomas según la model card) con control de estilo "verbatim" o "clean" sin salir del SoC, lo que reduce latencia y coste de nube frente a soluciones ASR servidas por API. El repositorio ocupa 3,7 GB e incluye pares de ficheros `.pnpu` y `mmproj` cuantizados en Q8_0, compatibles con varios SoC Qualcomm (QCS8550, QCS9075, QCS8625 y QCS8275) mediante una única pareja de artefactos.

Es relevante ahora por la tendencia a llevar modelos de voz pequeños a NPUs de bajo consumo, pero conviene advertir que la información pública no documenta parámetros, contexto, ni resultados de evaluación: la model card se centra en el flujo de instalación y uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de CohereLabs; ASR sobre NPU Hexagon vía PNPU) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (ficheros `.pnpu` cifrados); otros formatos no disponibles |
| Idiomas soportados | 14 idiomas (lista no disponible) |
| Licencia | aplux-pandora-model-adaptations (licencia "other"); ficheros originales de modelo, tokenizer y configuración conservan Apache-2.0 |
| Formato de pesos | `.pnpu` cifrado + `mmproj-*.pnpu` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de encoder/decoder, número de capas, dimensiones, mecanismo de atención) ni los detalles del entrenamiento del modelo base de CohereLabs (tokens, composición del dataset, uso de RLHF/DPO). La model card de APLUX-Pandora solo indica que se trata de una adaptación de `CohereLabs/cohere-transcribe-2.0-nano` ejecutada sobre Qualcomm Hexagon NPU mediante PNPU v0.13.2.

La innovación técnica destacable está en la capa de despliegue, no en el modelo: empaquetado en `.pnpu` cifrado, dependencia de Aidlux LMS como runtime (comprobable con `sudo lms check`), una única pareja de artefactos válida para los cuatro SoC listados, y una API de Python (`pandora_cohere_transcribe.ASRModel`) que expone `transcribe()` con resultado de tipo texto más `finish_reason`. El control de estilo "verbatim/clean" es la principal capacidad diferencial declarada.

## Capacidades

- Reconocimiento automático del habla (ASR) en dispositivo sobre NPU Hexagon.
- Transcripción multilingüe en 14 idiomas (la lista concreta no está disponible).
- Control de estilo de transcripción: modo verbal ("verbatim") y modo limpio ("clean").
- API de Python con `ASRModel.from_pretrained(...)` y método `transcribe()` que devuelve texto y `finish_reason`.
- Demo web incluido en el repositorio de GitHub asociado.
- Compatibilidad con los SoC QCS8550, QCS9075, QCS8625 y QCS8275.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio más allá de ASR ni generación de texto general.

## Casos de uso

- Transcripción local en dispositivos industriales: ejecutar ASR dentro de un terminal con SoC QCS8550/9075 sin enviar audio a la nube, útil en entornos con requisitos de privacidad o conectividad intermitente.
- Actas de reunión en tiempo real: usar el modo "verbatim" para capturar literalmente intervenciones y el modo "clean" para generar resúmenes legibles a partir de la misma grabación.
- Subtitulado de vídeo en local: procesar pistas de audio por lotes con el SDK de Python en el propio dispositivo para generar subtítulos en los 14 idiomas soportados.
- Asistentes de voz embebidos: integrar la API `transcribe()` en aplicaciones de control por voz en vehículos o equipos de campo, aprovechando la ejecución sobre NPU para reducir latencia y consumo.
- Accesibilidad en hardware dedicado: transcripción de conversaciones presenciales en dispositivos de bajo consumo con NPU Qualcomm, con control de estilo para adaptar el formato de salida.
- Pipelines de transcripción verificable: obtener `finish_reason` junto al texto para detectar cortes o finalizaciones anómalas y reintentar el segmento en una cola de proceso por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card de APLUX-Pandora ni los metadatos de Hugging Face incluyen métricas de WER, CER, latencia por segundo de audio o comparativas frente al modelo base de CohereLabs.

## Requisitos de hardware

- VRAM: no aplica directamente; la ejecución es sobre NPU Hexagon de los SoC incluidos, no sobre GPU.
- GPU recomendadas: no disponible; no se documenta soporte GPU.
- Compatibilidad consumer: no está pensado para GPU de consumo, sino para los SoC QCS8550, QCS9075, QCS8625 y QCS8275.
- Requisito de plataforma: dispositivo con Aidlux LMS activo (`sudo lms check` debe devolver true); no requiere instalar un runtime NPU adicional.
- Despliegue: SDK `pandora_cohere_transcribe` con PNPU v0.13.2 y demo web del repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño de descarga: repositorio de 3,7 GB; basta una pareja de artefactos `.pnpu` para todos los SoC soportados.

## Comparativa con modelos similares

| Modelo | Formato / destino | Licencia | Notas |
|---|---|---|---|
| APLUX-Pandora/Cohere-Transcribe-2.0-Nano | `.pnpu` cifrado, NPU Hexagon | aplux-pandora-model-adaptations | Adaptación ASR on-device del base de CohereLabs |
| CohereLabs/cohere-transcribe-2.0-nano | Pesos del modelo base | Apache-2.0 según la model card | Modelo del que deriva; specs no disponibles en el material |
| Otras alternativas ASR (Whisper, Parakeet, etc.) | No disponible | No disponible | No se ha incluido información comparativa en la fuente |

No se dispone de datos de benchmarks ni de comparativas oficiales frente a otras soluciones ASR en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni métricas de calidad por idioma.
- La lista de los 14 idiomas soportados y el nivel de cobertura de cada uno no están disponibles.
- El formato `.pnpu` está cifrado y acoplado a PNPU v0.13.2 y Aidlux LMS; la portabilidad a otras plataformas o runtimes no está documentada.
- La licencia `aplux-pandora-model-adaptations` es de tipo "other": es necesario revisar el texto completo en `LICENSES/Pandora-Model-SDK.en.txt` antes de cualquier uso comercial, especialmente por las cláusulas del acuerdo Pandora.
- Los ficheros originales (modelo base, tokenizer y configuración) mantienen Apache-2.0, pero la adaptación de APLUX no; la aplicación de cada licencia depende del fichero concreto, según indica el propio NOTICE.
- El repositorio tiene 0 descargas y 0 Likes en el momento de la consulta, y el demo grabado está "reservado para una grabación posterior": no hay validación pública de la calidad de la adaptación.
- No hay información sobre longitud de contexto de audio máximo, segmentación de audio o comportamiento con audio ruidoso.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0-Nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo
- Instalación: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo#1-install
- Demo web: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo#3-run-the-web-demo
- API de Python: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo/blob/main/examples/README.md
- Licencia Pandora (SDK): https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0-Nano/blob/main/LICENSES/Pandora-Model-SDK.en.txt
