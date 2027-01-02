# avericaai/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 en formato GGUF es una conversión cuantizada del modelo de reconocimiento automático de voz (ASR) CohereLabs/cohere-transcribe-2.0, publicada por el usuario avericaai en Hugging Face. Se trata de un modelo encoder-decoder de aproximadamente 151 millones de parámetros en pesos completos según los metadatos del Hub (la model card del autor de la conversión menciona "2B-parameter", lo que supone una discrepancia entre ambas fuentes), orientado a transcripción de voz a texto en 14 idiomas con dos modos de salida: transcripción literal (verbatim) y transcripción limpia (clean).

La relevancia de esta publicación radica en que permite ejecutar el modelo en local mediante llama.cpp y llama-server, aprovechando el endpoint compatible con la API `/v1/audio/transcriptions` de OpenAI, lo que facilita su integración en pipelines existentes sin depender de servicios en la nube. El repo ocupa 6,6 GB e incluye un archivo mmproj necesario para procesar la entrada de audio.

La conversión está marcada como generada automáticamente con la herramienta ggml-org/convert, no cuenta con descargas ni likes en el momento de la consulta y requiere una build de llama.cpp que incluya el PR 34034, por lo que debe considerarse material experimental hasta que el soporte se estabilice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (familia transformer, según model card del autor de la conversión) |
| Parametros totales | 151.024.640 (metadatos del Hub); la model card menciona 2B, dato discrepante |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no especificados) |
| Idiomas soportados | 14 idiomas (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF + archivo mmproj para entrada de audio |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder típica de sistemas de reconocimiento automático de voz: el encoder procesa la señal de audio (a través del proyector multimodal incluido en el archivo mmproj) y el decoder genera la transcripción textual. La model card de esta conversión indica explícitamente que se trata de un modelo encoder-decoder y que las cabezas de alineamiento y CTC no se han convertido, por lo que no se soportan timestamps a nivel de palabra ni alineamiento forzado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo original CohereLabs/cohere-transcribe-2.0, ya que la información proporcionada solo cubre la ficha de la conversión GGUF. La conversión ha sido generada automáticamente con la herramienta ggml-org/convert y requiere una versión de llama.cpp que incluya el PR 34034.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) mediante el pipeline `automatic-speech-recognition`.
- Transcripción en dos modos: literal (verbatim) y limpia (clean).
- Detección automática de idioma o selección explícita del idioma mediante el campo `language` (vacío para autodetección).
- Cobertura de 14 idiomas (lista concreta no disponible).
- Exposición mediante el endpoint `/v1/audio/transcriptions` de llama-server, compatible con la API de OpenAI.
- Ejecución local con llama.cpp y la aplicación Llama (`llama serve -hf ggml-org/cohere-transcribe-2.0-GGUF`).
- No soporta timestamps a nivel de palabra ni alineamiento forzado (cabezas de alineamiento y CTC no convertidas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede procesar audio en 14 idiomas y generar transcripciones limpias o literales según se necesite, ejecutándose en local con llama-server mediante el endpoint `/v1/audio/transcriptions`.
- Subtitulado y post-producción de vídeo: la generación de texto plano por segmentos permite alimentar un pipeline de subtítulos; al no soportar timestamps a nivel de palabra, habría que segmentar el audio previamente por bloques.
- Atención al cliente con grabaciones: transcripción de llamadas almacenadas para análisis de calidad y búsqueda posterior, aprovechando la ejecución local para cumplir requisitos de privacidad de datos.
- Dictado y notas de voz: integración en aplicaciones de escritorio o móviles con backend llama.cpp para convertir notas de voz en texto sin enviar audio a la nube.
- Investigación lingüística y corpus de habla: generación de transcripciones en lote de grabaciones en los 14 idiomas soportados, con modo verbatim para preservar fielmente el habla original.
- Accesibilidad: transcripción en tiempo casi real de contenido audiovisual para personas con discapacidad auditiva, desplegando el modelo en una GPU de consumo con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 151 millones de parámetros en pesos completos (metadatos del Hub), la inferencia en cuantizaciones GGUF típicas (Q4-Q8) debería ocupar del orden de cientos de MB a ~1 GB, aunque la model card menciona 2B parámetros, lo que elevaría el requisito a varios GB según cuantización; el repo completo ocupa 6,6 GB.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con suficiente VRAM para el archivo mmproj y los pesos cuantizados (RTX 3060/4090, A100, H100) sería candidata.
- GPU de consumo: previsiblemente compatible con GPUs de consumo de gama media y alta, dado el tamaño reducido; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y llama-server (endpoint `/v1/audio/transcriptions`), aplicación Llama (`llama serve`). Requiere build de llama.cpp con el PR 34034; también aparece el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| avericaai/cohere-transcribe-2.0-GGUF | 151M (Hub) / 2B (model card) | No disponible | 14 | Apache-2.0 | GGUF + mmproj | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | 14 | Apache-2.0 (según repo derivado) | Pesos originales | Hugging Face |
| Whisper (variantes pequeñas) | No disponible en la información | No disponible | Multilingüe | MIT/Apache-2.0 | GGUF, safetensors | Hugging Face, llama.cpp |

La comparativa con Whisper se incluye a modo de referencia de categoría, pero no se dispone de datos detallados de benchmarks ni de la ficha del modelo original en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamaño: los metadatos del Hub indican 151.024.640 parámetros totales, mientras que la model card del autor de la conversión habla de "2B-parameter"; conviene verificar el tamaño real antes de planificar despliegues.
- Conversión automática: el modelo ha sido generado con ggml-org/convert, sin validaciones adicionales documentadas; la calidad de la cuantización no está verificada.
- Dependencia de versión: requiere una build de llama.cpp que incluya el PR 34034, lo que limita la portabilidad a versiones recientes.
- Sin timestamps ni alineamiento forzado: las cabezas de alineamiento y CTC no se han convertido, por lo que no se pueden obtener marcas temporales a nivel de palabra.
- Necesidad del archivo mmproj: sin él no es posible procesar la entrada de audio.
- Idiomas: se mencionan 14 idiomas, pero no se lista cuáles; no se puede garantizar cobertura de idiomas concretos sin consultar la ficha del modelo original.
- Licencia Apache-2.0: permite uso comercial, pero debe revisarse la ficha del modelo base CohereLabs/cohere-transcribe-2.0 para confirmar condiciones.
- Riesgo de alucinación y errores de transcripción propio de modelos ASR, especialmente en audio ruidoso o con acentos no representados en el entrenamiento; no hay datos de evaluación publicados para esta conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/avericaai/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicación Llama: https://llama.app
- Herramienta de conversión: https://github.com/ggml-org/convert
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/34034
