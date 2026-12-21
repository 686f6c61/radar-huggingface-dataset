# chung223/SenseVoiceSmall-zh-TW-CodeSwitch

## Resumen

SenseVoiceSmall-zh-TW-CodeSwitch es un ajuste fino de SenseVoiceSmall, el modelo de reconocimiento automático del habla (ASR) no autorregresivo de FunASR/FunAudioLLM (laboratorio Tongyi de Alibaba). Lo publica el usuario chung223 y está especializado en mandarín de Taiwán con alternancia de código chino-inglés (code-switching), es decir, frases donde se intercalan términos en inglés como "commit", "iPad" o "Google Drive" dentro de una oración en chino.

El problema que resuelve es concreto: el SenseVoiceSmall original tiende a degradar la transcripción de palabras en inglés cuando aparecen embebidas en habla china. Este ajuste se entrenó con unas 46 horas de audio etiquetado (Common Voice zh-TW, ASCEND, subconjuntos de YODAS y unos 3000 enunciados sintéticos de BreezyVoice) y reduce la tasa de error en pruebas de lectura con code-switching de un 7,7 % a un 4,9 %, y en Common Voice zh-TW de un 8,03 % a un 5,58 %.

Se distribuye en tres formatos: PyTorch/FunASR (semiprecisión), sherpa-onnx int8 y Core ML int8, lo que permite desplegarlo en Windows, Linux, Android, iPhone y Mac. Está pensado para dictado cercano al micrófono, no para reuniones en campo lejano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva tipo SenseVoice (encoder SAN-M con atención lineal y decoder CTC), según el modelo base FunAudioLLM/SenseVoiceSmall |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio; el preprocesador Core ML se evalúa en tramos de 1 a 20 segundos) |
| Tipos de cuantizacion | FP16 (PyTorch), int8 (sherpa-onnx), int8 (Core ML) |
| Idiomas soportados | zh (mandarín de Taiwán) y en (inglés embebido); el modelo base cubre además ja, ko y yue, pero este ajuste solo se entrenó y evaluó en zh y en |
| Licencia | funasr-model-license (FunASR Model Open Source License v1.1) |
| Formato de pesos | PyTorch (model.pt + config.yaml), ONNX (sherpa-onnx/model.int8.onnx), Core ML (coreml/) |
| Tamano del repositorio | 0.9 GB |
| Pipeline | automatic-speech-recognition |
| Librería | funasr |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SenseVoiceSmall: un encoder SAN-M (Self-Attention with Memory) que sustituye la atención cuadrática por atención lineal, seguido de una cabeza CTC para decodificación no autorregresiva. Esta combinación permite inferencia de baja latencia sin bucle autoregresivo, adecuada para dictado en tiempo real. El vocabulario usa un tokenizador BPE multilingüe (`chn_jpn_yue_eng_ko_spectok.bpe.model`) del modelo base.

El ajuste fino se realizó sobre el modelo completo durante aproximadamente 46 horas de audio, con dos pasadas sobre los datos: Common Voice zh-TW (CC0), ASCEND (CC BY-SA 4.0, unas 8,8 horas de conversación espontánea chino-inglés), un subconjunto de YODAS filtrado con Breeze-ASR-25 para retener solo segmentos con code-switching, y unos 3000 enunciados sintéticos generados con BreezyVoice. No se emplearon grabaciones privadas. El entrenamiento se limitó al modo sin conversión de números (`use_itn=False`), lo que condiciona el uso en producción.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán con términos en inglés intercalados (code-switching).
- Transcripción no autorregresiva de baja latencia, apta para dictado en tiempo real.
- Salida en caracteres simplificados y sin puntuación, igual que el modelo base; la conversión a tradicional se hace con OpenCC (`s2twp`) y la puntuación debe añadirse por separado.
- Despliegue multiplataforma mediante tres formatos: FunASR/PyTorch para Python y reentrenamiento, sherpa-onnx int8 para Windows, Linux y Android, y Core ML int8 para iPhone y Mac.
- Compatible con el reemplazo directo del modelo oficial `sherpa-onnx-sense-voice-zh-en-ja-ko-yue` int8 en pipelines sherpa-onnx.
- Preprocesador Core ML corregido para tramos de 1 a 20 segundos, con resultados equivalentes a FunASR en CPU de Mac.
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado de desarrollo de software en Taiwán: el modelo transcribe frases como "等一下 commit 之前先跑一次 test" con una tasa de error del 4,9 % en el conjunto de lectura A, lo que lo hace adecuado para entrada de voz en editores e IDEs.
- Asistentes de voz en apps móviles iOS y Android: el formato Core ML int8 y el ONNX int8 permiten ejecución local en dispositivo sin conexión, con latencia baja gracias a la decodificación CTC no autorregresiva.
- Subtitulado de contenido técnico en YouTube con code-switching: el conjunto YODAS de prueba baja del 40,7 % al 24,8 % de error, útil para vídeos donde se mezclan términos técnicos en inglés.
- Transcripción de notas de voz personales cercanas al micrófono: el modelo está optimizado para dictado close-talk, escenario donde supera al original en Common Voice zh-TW (5,58 % frente a 8,03 %).
- Integración en pipelines sherpa-onnx existentes: al ser un reemplazo directo del modelo int8 oficial, se puede sustituir sin cambiar el código de integración, solo la ruta de los archivos.
- Procesamiento por lotes de audios cortos (1 a 20 segundos) en Mac con Core ML: el preprocesador corregido garantiza consistencia con FunASR en CPU, útil para transcripción offline de grabaciones de voz.
- Base para nuevos ajustes finos en FunASR: al distribuirse en PyTorch con config.yaml, am.mvn y tokenizador, sirve como punto de partida para adaptar el modelo a otros acentos o dominios.

## Benchmarks y rendimiento

Tasa de error (caracteres para chino, palabras para inglés; conversión previa a simplificado; menor es mejor):

| Prueba | SenseVoiceSmall original | Este modelo |
|---|---|---|
| Lectura A (45 frases con code-switching, 1 hablante) | 7,7 % (34/44 palabras en inglés correctas) | 4,9 % (37/44) |
| Lectura B (100 frases, 1 hablante, grabación real) | 6,0 % (72/92 palabras en inglés correctas) | 3,3 % (84/92) |
| Common Voice zh-TW (1000 frases) | 8,03 % | 5,58 % |
| ASCEND test set | 13,58 % | 10,90 % |
| YODAS code-switching (YouTube) | 40,7 % | 24,8 % |
| Reunión en campo lejano multihablante (48 frases internas) | 34,9 % | 49,3 % (solo emite ~60 % de los caracteres) |

Advertencia del autor: las pruebas de lectura A y B provienen de un único hablante taiwanés; los conjuntos de ASCEND y YODAS comparten fuente con los datos de entrenamiento; en Common Voice se excluyeron los hablantes usados en entrenamiento. En reuniones en campo lejano el modelo empeora claramente respecto al original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB y el modelo base SenseVoiceSmall es de tamaño pequeño, apto para CPU.
- GPU recomendadas: no se especifican; el ejemplo oficial de FunASR usa `device="cpu"`.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; el formato int8 de sherpa-onnx y Core ML está pensado para ejecución en dispositivo.
- Opciones de despliegue: FunASR (PyTorch), sherpa-onnx (int8), Core ML (int8) para iPhone y Mac; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura no autorregresiva con atención lineal está orientada a baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en zh-TW / code-switching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall (original) | No disponible | No disponible | 7,7 % / 8,03 % / 40,7 % (lectura A / Common Voice / YODAS) | FunASR Model License v1.1 | Hugging Face |
| SenseVoiceSmall-zh-TW-CodeSwitch (este) | No disponible | No disponible | 4,9 % / 5,58 % / 24,8 % | FunASR Model License v1.1 | Hugging Face |
| Breeze-ASR-25 (MediaTek Research) | No disponible | No disponible | Usado como filtro de calidad en el entrenamiento; sin cifras comparativas en la información disponible | No disponible en la información proporcionada | Hugging Face |

No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- En grabaciones de reuniones en campo lejano y con varios hablantes el modelo pierde palabras: la tasa de error sube del 34,9 % al 49,3 % y solo emite alrededor del 60 % de los caracteres. El autor recomienda usar el modelo original para ese escenario.
- Solo se entrenó y evaluó en chino (`zh`) y en modo sin conversión de números (`use_itn=False`); activar la conversión de números provoca la pérdida de muchas palabras en inglés.
- Los idiomas del modelo base (cantonés, japonés, coreano) no se evaluaron y pueden rendir peor que el original.
- Palabras inglesas poco frecuentes siguen transcribiéndose mal: el autor cita sprint, TestFlight, Docker, widget y refactor.
- La evaluación se hizo con muy pocos hablantes; el comportamiento con otros acentos o micrófonos no está medido de forma completa.
- La salida es en caracteres simplificados y sin puntuación; requiere posprocesado (OpenCC `s2twp` y puntuación) para obtener texto en tradicional con signos.
- Licencia FunASR Model Open Source License v1.1: obliga a atribuir el origen y conservar el nombre SenseVoiceSmall al usar, modificar o distribuir el modelo; revisar los términos antes de uso comercial.
- Los datos de entrenamiento tienen licencias propias (ASCEND CC BY-SA 4.0, YODAS CC BY 3.0, Common Voice CC0) cuyos términos deben respetarse.
- El modelo no está respaldado ni publicado por Alibaba, MediaTek ni los autores de los conjuntos de datos.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información proporcionada; al ser un ASR no generativo, el riesgo se manifiesta como sustituciones y omisiones de palabras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chung223/SenseVoiceSmall-zh-TW-CodeSwitch
- Modelo base SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia FunASR Model Open Source License v1.1: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Paper FunAudioLLM (arXiv:2407.04051): https://arxiv.org/abs/2407.04051
- Dataset Common Voice zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- Dataset ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Dataset YODAS code-switching: https://huggingface.co/datasets/georgechang8/code_switch_yodas_zh
- Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- BreezyVoice: https://huggingface.co/MediaTek-Research/BreezyVoice
- FluidInference/sensevoice-small-coreml: https://huggingface.co/FluidInference/sensevoice-small-coreml
- Common Voice (Mozilla): https://commonvoice.mozilla.org/
