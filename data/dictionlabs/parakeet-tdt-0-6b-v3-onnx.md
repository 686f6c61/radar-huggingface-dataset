# DictionLabs/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 (ONNX, int8) es un espejo no modificado del modelo de reconocimiento automático del habla (ASR) multilingüe de NVIDIA, convertido a formato ONNX por Ivan Stupakov para la librería onnx-asr y replicado bajo el espacio de nombres de DictionLabs. El modelo base es un NeMo Conformer-TDT de aproximadamente 0,6 mil millones de parámetros que transcribe audio en 25 idiomas europeos, entre ellos el castellano.

La relevancia de este repositorio concreto es de índole operativa: DictionLabs mantiene una copia byte a byte de los ficheros int8 que utiliza su imagen Docker `dictionlabs/parakeet`, de modo que un cambio o eliminación del repositorio original no altera lo que ejecutan los usuarios autoalojados. No hay reentrenamiento, reconversión ni recuantización: cada fichero coincide con su hash SHA-256 con las revisiones concretas de `istupakov/parakeet-tdt-0.6b-v3-onnx`.

El interés técnico está en que ofrece inferencia ASR de calidad de producción en CPU y GPU de gama media sin depender de PyTorch ni de NeMo, con un tamaño de repositorio de 1,3 GB y licencia CC-BY-4.0 que permite uso comercial con atribución. El 29 de diciembre de 2026 se sustituyeron los ficheros int8 del encoder y del decoder por una exportación más reciente que corrige un fallo de omisión de tramos de voz claros presente en la exportación anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la información) |
| Tipos de cuantizacion | int8 (encoder y decoder_joint); los ficheros fp32 existen solo en el repositorio upstream |
| Idiomas soportados | en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk (25) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo Conformer-TDT de NVIDIA: un encoder Conformer (convoluciones más autoatatencion) acoplado a un decoder-joint de tipo transducer con predicción conjunta de tokens y duración (TDT, Token-and-Duration Transducer). La cabeza TDT predice simultáneamente el token emitido y el número de tramos temporales que consume, lo que reduce el número de pasos de decodificación frente a un transducer clásico y evita la decodificación con modelo de lenguaje externo.

Este repositorio no contiene información sobre el corpus de entrenamiento, el número de tokens o horas de audio, ni sobre el uso de RLHF o DPO: es un espejo de inferencia. Tampoco se ha retrenado, convertido ni recuantizado nada: los pesos son los del modelo NVIDIA original, exportados a ONNX por Ivan Stupakov para onnx-asr y copiados byte a byte por DictionLabs. La pieza `nemo128.onnx` actúa como extractor de características mel que precede al encoder en el pipeline de onnx-asr.

## Capacidades

- Reconocimiento automático del habla (transcripción) en 25 idiomas europeos, incluido castellano.
- Transcripción con marcas de tiempo y alineación temporal derivadas de la decodificación TDT (según la naturaleza del decoder transducer; detalles concretos de la API de onnx-asr no disponibles en la información).
- Inferencia en CPU mediante onnx-asr sin dependencias de PyTorch ni NeMo.
- Ejecución también en GPU vía los runtime de ONNX (no especificado en la información).
- No es un modelo de texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Multilingüe sin identificador explícito de idioma en la API mostrada; el reconocimiento es automático.

## Casos de uso

- Transcripción de reuniones y entrevistas autoalojada: el modelo se carga con onnx-asr (`onnx_asr.load_model("nemo-parakeet-tdt-0.6b-v3")`) y procesa ficheros WAV sin salida a servicios externos, lo que encaja en despliegues con requisitos de privacidad.
- Subtitulado automático de vídeo en varios idiomas: los 25 idiomas declarados cubren la mayoría de mercados europeos y la inferencia ONNX int8 permite ejecutarlo en el mismo servidor que el pipeline de codificación.
- Servidor ASR en contenedor: la imagen `dictionlabs/parakeet` ya empaqueta estos pesos con el servidor `achetronic/parakeet` v0.10.0, de modo que el caso de uso inmediato es sustituir un servicio de transcripción gestionado por uno self-hosted con los mismos ficheros.
- Dictado y accesibilidad en aplicaciones de escritorio o móviles: al ser ONNX int8 y pesar 1,3 GB el repositorio completo, es viable en equipos sin GPU dedicada mediante onnxruntime CPU.
- Pipelines de análisis de llamadas en centros de contacto: transcripción por lotes de grabaciones en castellano y otras lenguas europeas, con la ventaja de que la licencia CC-BY-4.0 permite uso comercial con atribución.
- Archivado y cumplimiento de identidad de modelos: al fijar hashes SHA-256 por fichero y revisiones upstream concretas, el repositorio sirve para reproducir exactamente el modelo desplegado en auditorías, algo que un repositorio upstream mutable no garantiza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,3 GB, y el conjunto int8 (encoder y decoder) es la parte mayoritaria, por lo que la huella en memoria es del orden de 1 GB para los pesos más el estado del runtime y los buffers de activación.
- GPU recomendadas: no especificadas en la información; al ser un modelo de 0,6B en ONNX int8, cualquier GPU con soporte de onnxruntime (por ejemplo, tarjetas NVIDIA con CUDA o integradas con DirectML) es candidata, pero no hay cifras oficiales.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos y el int8, aunque no hay confirmación en la documentación disponible.
- Opciones de despliegue: onnx-asr (librería oficial de carga, `pip install onnx-asr[cpu,hub]`), servidor `achetronic/parakeet` v0.10.0 dentro de la imagen Docker `dictionlabs/parakeet` (etiqueta `2026-12-29-int8` en adelante), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/parakeet-tdt-0.6b-v3-onnx (este) | ~0,6B | 25 | ONNX int8 | CC-BY-4.0 | Hugging Face, espejo de solo int8 |
| istupakov/parakeet-tdt-0.6b-v3-onnx (upstream de la conversión) | ~0,6B | 25 | ONNX int8 y fp32 | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 (original) | ~0,6B | 25 | NeMo/PyTorch | CC-BY-4.0 | Hugging Face |

No se dispone en la información de datos de rendimiento (WER, latencia) que permitan comparar cualitativamente estos tres artefactos entre sí ni frente a otras familias ASR (por ejemplo, Whisper). Cualquier comparación de precisión requeriría medir WER sobre el mismo corpus.

## Limitaciones y advertencias

- Es un espejo: no introduce mejoras propias y depende de que el upstream no cambie; la ventaja es justamente que fija una versión, pero el mantenimiento recae en terceros.
- El repositorio solo incluye los ficheros int8; quien necesite fp32 debe acudir a `istupakov/parakeet-tdt-0.6b-v3-onnx`.
- La exportación int8 anterior presentaba un fallo documentado: podía omitir tramos completos de voz clara. Hay que asegurarse de usar la revisión desde el 29 de diciembre de 2026 o posterior; la revisión defectuosa sigue accesible en el historial (`9b3286ec`).
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución a NVIDIA y a los autores de la conversión (Ivan Stupakov).
- Riesgo de alucinación propio de ASR: en audio ruidoso o con acentos fuera de dominio puede emitir texto plausible no pronunciado; no hay datos publicados de WER en este repositorio.
- Cobertura idiomática limitada a 25 idiomas europeos; no hay soporte declarado para otras lenguas.
- No es un modelo de lenguaje: no debe emplearse para tareas de generación, razonamiento o agentes.
- No hay información sobre sesgos ni sobre el dominio de entrenamiento del modelo original en la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/parakeet-tdt-0.6b-v3-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión ONNX upstream: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Servidor achetronic/parakeet: https://github.com/achetronic/parakeet
- Proyecto Diction: https://github.com/DictionLabs/Diction
- Imagen Docker: https://hub.docker.com/r/dictionlabs/parakeet
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
