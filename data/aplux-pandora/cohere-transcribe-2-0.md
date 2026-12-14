# APLUX-Pandora/Cohere-Transcribe-2.0

## Resumen

Cohere-Transcribe-2.0 es un modelo de reconocimiento automático del habla (ASR) adaptado por APLUX-Pandora a partir del modelo base CohereLabs/cohere-transcribe-03-2026. Su particularidad es que está diseñado para ejecutarse en dispositivo (on-device) sobre la NPU Qualcomm Hexagon, mediante el formato propietario AIDEM y un SDK propio, en lugar de sobre GPU convencional. Cubre 14 idiomas y ofrece marcas de tiempo a nivel de palabra de forma nativa, además de control de estilo de transcripción (verbatim frente a clean).

El modelo resuelve el problema de la transcripción de voz con baja latencia y sin dependencia de la nube en hardware embebido basado en SoC Qualcomm (QCS8550, QCS9075, QCS8625 y QCS8275). Es relevante para integradores de dispositivos edge que necesitan ASR local con marcas temporales, algo poco habitual en modelos de este tamaño desplegados sobre NPU.

La información pública disponible es escasa: no se detallan parámetros, contexto de audio, composición del dataset ni resultados de benchmarks. El repositorio ocupa 4,9 GB e incluye pesos compartidos más carpetas específicas por SoC. La licencia es mixta: los ficheros originales conservan Apache-2.0 y las adaptaciones de APLUX se rigen por el acuerdo Pandora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; se ejecuta sobre NPU Qualcomm Hexagon) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (audio; no se especifica duración máxima) |
| Tipos de cuantizacion | no disponible (formato AIDEM específico por SoC; QNN 2.48) |
| Idiomas soportados | 14 idiomas (no se detalla la lista) |
| Licencia | mixta: Apache-2.0 para pesos/config originales; acuerdo Pandora para adaptaciones de APLUX |
| Formato de pesos | AIDEM (cargado por el SDK `pandora_cohere_transcribe`), empaquetado por target de SoC |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-03-2026 en la documentación proporcionada (tipo de encoder/decoder, número de capas, dimensión oculta o mecanismo de atención). Tampoco se detallan los datos de entrenamiento, el número de horas de audio, la composición del corpus ni si hubo ajuste fino supervisado o preferencias.

Lo que sí se documenta es el proceso de adaptación de APLUX-Pandora: el modelo se convierte al formato AIDEM y se compila para la NPU Hexagon mediante Qualcomm QNN 2.48, con artefactos separados por SoC. La inferencia requiere Aidlux LMS en el dispositivo (`sudo lms check` debe devolver true) y no precisa una instalación independiente de QNN. El SDK expone una API Python (`ASRModel.from_pretrained` y `model.transcribe`) que devuelve texto y un `finish_reason`, lo que sugiere gestión de truncamiento o límites de duración en la decodificación.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas.
- Marcas de tiempo a nivel de palabra de forma nativa.
- Control de estilo de transcripción: modo verbatim (incluye muletillas y repeticiones) y modo clean (texto normalizado).
- Ejecución on-device sobre NPU Qualcomm Hexagon, sin conexión a la nube.
- API Python con salida estructurada (texto y motivo de finalización).
- Demo web incluida en el repositorio de GitHub.
- Soporte de despliegue por SoC objetivo: QCS8550, QCS9075, QCS8625 y QCS8275.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado local en dispositivos edge: las marcas de tiempo a nivel de palabra permiten generar subtítulos sincronizados sin enviar audio a un servidor, útil en cámaras, wearables o terminales industriales con SoC Qualcomm.
- Transcripción de reuniones en equipos embebidos: el modo clean produce texto listo para actas, mientras que el modo verbatim sirve para análisis lingüístico o auditoría de lo dicho literalmente.
- Asistentes de voz offline: al ejecutarse sobre la NPU Hexagon, el modelo puede alimentar pipelines de comandos por voz en entornos sin conectividad (vehículos, maquinaria, retail).
- Accesibilidad: generación de subtítulos en tiempo real en quioscos o pantallas informativas desplegadas en hardware QCS, con 14 idiomas cubiertos.
- Análisis de llamadas y atención al cliente en el borde: transcripción con timestamps para indexar y buscar fragmentos concretos sin salir del dispositivo, reduciendo exposición de datos personales.
- Documentación clínica o legal dictada: el modo verbatim ayuda a preservar fidelidad literal, y el procesamiento local facilita el cumplimiento de requisitos de privacidad.
- Investigación en ASR multilingüe sobre NPU: el SDK y los artefactos por SoC permiten medir latencia y precisión en hardware embebido, un entorno poco explorado frente a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre NPU Hexagon, no sobre GPU. El repositorio ocupa 4,9 GB, pero no se indica el consumo de memoria en tiempo de ejecución.
- GPU recomendadas: no disponibles; el despliegue documentado es exclusivamente sobre SoC Qualcomm con NPU Hexagon.
- Cabe en GPU de consumo: no se documenta soporte para GPU NVIDIA/AMD ni para llama.cpp u Ollama.
- SoC soportados: QCS8550, QCS9075, QCS8625 y QCS8275, con carpeta de target específica (`qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`).
- Requisito de software: Aidlux LMS activo en el dispositivo (`sudo lms check` debe devolver true); QNN 2.48 incluido en el paquete.
- Opciones de despliegue: SDK `pandora_cohere_transcribe` (Python) y demo web del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ASR on-device sobre NPU Qualcomm) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información técnica muy escasa: no se publican parámetros, arquitectura, contexto de audio ni composición del dataset, lo que dificulta evaluar su calidad frente a alternativas.
- Dependencia de hardware propietario: solo funciona en SoC Qualcomm soportados con Aidlux LMS; no hay ruta documentada para GPU, CPU genérica ni contenedores estándar.
- Formato AIDEM propietario: los pesos no son safetensors ni GGUF, lo que limita la portabilidad y la inspección con herramientas habituales.
- Licencia mixta y potencialmente restrictiva: los ficheros originales son Apache-2.0, pero las adaptaciones de APLUX se rigen por el acuerdo Pandora, cuyos términos conviene revisar antes de un uso comercial.
- Idiomas: se indican 14, pero no se enumeran; no es posible confirmar cobertura de castellano ni de variantes regionales.
- Riesgo de alucinación y errores de transcripción: inherente a los modelos ASR, especialmente en audio con ruido, acentos o solapamiento de hablantes; no se documentan tasas de error (WER).
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión ni de latencia en los SoC soportados.
- Modelo con cero descargas y cero likes en el momento de la ficha: ecosistema y soporte comunitario inexistentes.
- La demo de grabación está reservada para una publicación posterior, según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0
- Repositorio de demo en GitHub: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-demo
- API Python del SDK: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-demo/blob/main/examples/README.md
- Acuerdo Pandora: https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
