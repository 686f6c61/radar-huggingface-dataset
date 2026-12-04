# APLUX-Pandora/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado originalmente por el equipo Qwen de Alibaba y adaptado por APLUX-Pandora para su ejecucion en NPU de Qualcomm. El modelo base, de 0,6 mil millones de parametros, se ha reconvertido al formato AIDEM y empaquetado junto con un SDK propietario que permite la inferencia en dispositivos con SoC de la serie QCS (QCS8550, QCS9075, QCS8625 y QCS8275), es decir, en hardware de borde sin necesidad de GPU dedicada.

La propuesta de valor de esta adaptacion es el despliegue en dispositivo (on-device): transcripcion de voz multilingue con deteccion automatica de idioma directamente en el SoC, sin enviar audio a la nube. El repositorio incluye binarios especificos por plataforma dentro de la carpeta `targets/` y una API de Python (`pandora_qwen3_asr`) que abstrae la carga del modelo y la transcripcion. El modelo reconoce, segun la model card, ingles, chino, japones y frances en la demostracion publicada.

Es relevante para desarrolladores que necesiten ASR de baja latencia en dispositivos empotrados (kioscos, wearables, electrodomesticos, automocion) con requisitos de privacidad, ya que evita la dependencia de servicios en la nube. No obstante, la licencia es una licencia propia de APLUX-Pandora para las adaptaciones, lo que limita su uso comercial sin revisar los terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR de tipo transformer para ASR; la adaptacion usa formato AIDEM para NPU Qualcomm) |
| Parametros totales | 0,6 mil millones (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato AIDEM precompilado por target de SoC) |
| Idiomas soportados | ingles, chino, japones y frances (segun la demo; la model card no ofrece lista oficial completa) |
| Licencia | `aplux-pandora-model-adaptations` (las partes originales conservan Apache-2.0) |
| Formato de pesos | AIDEM (cargado por el SDK `pandora_qwen3_asr`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3-ASR-0.6B en la informacion proporcionada. Por el nombre y el pipeline (`automatic-speech-recognition`) se trata de un modelo de reconocimiento de voz de la familia Qwen3, presumiblemente con un encoder de audio y un decoder de texto, pero no se confirman detalles de capas, atencion ni tokenizador.

Respecto al entrenamiento, la model card no documenta el numero de horas de audio, la composicion del dataset ni si hubo etapas de ajuste fino supervisado o preferencias. La adaptacion de APLUX-Pandora consiste en la conversion del modelo al formato AIDEM y la compilacion para los SoC Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275, con binarios QNN (version `qnn248`). El SDK requiere Aidlux LMS en el dispositivo (`sudo lms check` debe devolver `true`) y no necesita una instalacion QNN separada.

## Capacidades

- Reconocimiento automatico del habla multilingue con deteccion automatica de idioma entre ingles, chino, japones y frances (segun la demo publicada).
- Transcripcion de audio de entrada mediante la API `ASRModel.transcribe()`, que devuelve el texto y un `finish_reason`.
- Ejecucion en dispositivo sobre NPU Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275), sin GPU dedicada.
- Integracion con el SDK de Python `pandora_qwen3_asr` y con una demo web incluida en el repositorio GitHub.
- No se documentan capacidades de traduccion, diarizacion, marcas de tiempo, tool calling ni agentes.

## Casos de uso

- Transcripcion en kioscos interactivos: el modelo se ejecuta en el propio SoC QCS del kiosco y transcribe las consultas del usuario en ingles, chino, japones o frances sin enviar audio a la nube, lo que simplifica el cumplimiento de privacidad.
- Subtitulado en dispositivos de borde para senalizacion digital o pantallas informativas: al correr sobre NPU Qualcomm, se puede integrar en reproductores multimedia empotrados que generen subtitulos en tiempo real.
- Asistentes de voz en electrodomesticos o robots de servicio: el bajo numero de parametros (0,6B) y la ejecucion en NPU permiten incorporar comandos de voz multilingues en hardware con presupuesto termico y energetico limitado.
- Automocion y transporte: transcripcion de ordenes del conductor o del pasajero en cabina, con procesamiento local para evitar latencia de red y dependencia de conectividad.
- Wearables y dispositivos medicos portatiles: dictado de notas o registro de sintomas en local, manteniendo el audio en el dispositivo por requisitos regulatorios.
- Telefonia y atencion al cliente en el borde: transcripcion previa en pasarelas locales antes de enrutar o analizar la llamada, reduciendo coste de ancho de banda y exposicion de datos.
- Investigacion en ASR embebido: el repositorio y el SDK sirven como referencia para comparar latencia y precision de un modelo de 0,6B compilado para NPU Qualcomm frente a alternativas en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en NPU integrada del SoC Qualcomm, no en GPU con memoria dedicada.
- GPU recomendadas: no aplica; la adaptacion esta pensada para NPU Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275.
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090, A100, H100 ni similares; los pesos en formato AIDEM no son cargables por llama.cpp, vLLM ni Ollama.
- Opciones de despliegue: SDK propietario `pandora_qwen3_asr` sobre Aidlux LMS, con demo web incluida en el repositorio GitHub. No se soportan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La unica referencia es la demo de 32 segundos en QCS8625, que no constituye una medida formal de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas ASR | Licencia | Despliegue |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-ASR-0.6B | 0,6B | no disponible | EN, ZH, JA, FR (demo) | `aplux-pandora-model-adaptations` | NPU Qualcomm (AIDEM) |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6B | no disponible | no disponible en esta ficha | Apache-2.0 (segun NOTICE) | GPU/CPU estandar |
| Whisper small (OpenAI) | 244M | 30 s de audio | multilingue amplio | MIT | CPU/GPU, llama.cpp, faster-whisper |
| Whisper base (OpenAI) | 74M | 30 s de audio | multilingue amplio | MIT | CPU/GPU, llama.cpp, faster-whisper |

La comparativa con Whisper se incluye por categoria (ASR de menos de 1B de parametros), pero no se dispone de datos de benchmarks que permitan comparar precision entre ellos en esta ficha. La principal diferencia practica es el soporte nativo de NPU Qualcomm y la licencia propia de la adaptacion.

## Limitaciones y advertencias

- La lista de idiomas no esta formalmente documentada; solo se confirman cuatro idiomas en la demo (ingles, chino, japones y frances). Otros idiomas pueden no estar soportados.
- No se han publicado benchmarks ni metricas de tasa de error (WER) en la informacion disponible, por lo que no es posible evaluar su precision frente a alternativas.
- El modelo esta atado al ecosistema Qualcomm: requiere un SoC de la serie QCS listada y el runtime Aidlux LMS. No es portable a GPU de consumo ni a servidores estandar sin una conversion adicional no documentada.
- Los pesos se distribuyen en formato AIDEM precompilado por plataforma; no hay safetensors ni GGUF, lo que impide inspeccionar, cuantizar o reentrenar el modelo con herramientas habituales.
- La licencia `aplux-pandora-model-adaptations` se aplica a las contribuciones de APLUX; el uso comercial requiere revisar el acuerdo en `LICENSES/Pandora-Model-SDK.en.txt`. Las partes originales conservan Apache-2.0 segun el NOTICE, pero la delimitacion exacta entre ambas no esta detallada en la model card.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, robustez ante ruido o alucinaciones en transcripcion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion (2026-11-27) y el tamano del repo (3,0 GB) deben considerarse al planificar el almacenamiento en el dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-asr-0.6b-demo
- API de Python del SDK: https://github.com/APLUX-Pandora/qwen3-asr-0.6b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-asr-0.6b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-0.6B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 del modelo original: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-0.6B/blob/main/LICENSES/Apache-2.0.txt
- Video de demostracion: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-0.6B/resolve/main/media/bb3fc867af34a481a42ee2f706653ad79d6b3efa044ae92d1b3bed274244f87c.mp4
