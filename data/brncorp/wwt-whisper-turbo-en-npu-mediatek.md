# BrnCorp/wwt-whisper-turbo-en-npu-mediatek

## Resumen

wwt-whisper-turbo-en-npu-mediatek es un paquete de reconocimiento automatico del habla (ASR) en ingles derivado de openai/whisper-large-v3-turbo, convertido por BrnCorp.ie para su uso en el dispositivo mediante LiteRT y sherpa-onnx. No es un modelo entrenado desde cero: conserva los pesos del modelo base de OpenAI (en fp16 o int8) y anade el formato y los artefactos necesarios para ejecutarse en la NPU de MediaTek en telefonos Android.

Su proposito es servir como motor de transcripcion offline dentro de la aplicacion "What was that?", orientada a transcribir llamadas y reuniones sin enviar audio a la nube. La relevancia actual reside en que demuestra que un modelo Whisper grande (familia large-v3-turbo) puede ejecutarse en hardware movil de gama alta con aceleracion NPU, alcanzando 4x tiempo real y un 5,0 % de WER en FLEURS en ingles en condiciones limpias.

El repositorio pesa 1,8 GB y distribuye un unico archivo comprimido (`wwt-whisper-turbo-en-npu.zip`, 1,76 GB) que la app descarga y verifica por sha256. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a LiteRT / sherpa-onnx |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo tiene ~809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se indica en la ficha) |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT / sherpa-onnx empaquetado en `wwt-whisper-turbo-en-npu.zip` (1,76 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper encoder-decoder de OpenAI, en su variante large-v3-turbo, que reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia. La conversion realizada por BrnCorp.ie no implica reentrenamiento: los pesos son los del modelo base, almacenados en fp16 o int8, y adaptados al runtime LiteRT y a sherpa-onnx para ejecutarse en la NPU de MediaTek. La compilacion del grafo para la NPU se realiza en el propio telefono en el primer uso.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio, ni sobre fases de ajuste fino o alineacion (RLHF/DPO), mas alla de lo heredado del modelo base de OpenAI. La model card advierte de que la salida puede aparecer en minusculas y sin puntuacion en los casos en que el modelo base fue entrenado con texto normalizado.

## Capacidades

- Reconocimiento automatico del habla en ingles, orientado a transcripcion de llamadas y reuniones.
- Ejecucion completamente offline en el dispositivo, sin envio de audio a servidores externos.
- Aceleracion por NPU de MediaTek mediante LiteRT y sherpa-onnx.
- Verificacion de integridad del paquete mediante sha256 antes de su uso en la app.
- Salida de texto posiblemente normalizada (minusculas, sin puntuacion) segun el comportamiento del modelo base.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripcion de llamadas telefonicas offline: la app captura el audio de la llamada y lo transcribe en el propio telefono con el modelo, evitando enviar conversaciones privadas a la nube; el rendimiento medido de 4x tiempo real permite transcribir en diferido poco despues de la llamada.
- Actas de reuniones en movil: grabaciones de reuniones en ingles se procesan localmente, con un WER medido del 5,0 % en audio limpio y 7,8 % en banda telefonica, adecuado para generar notas o resumenes posteriores.
- Notas de voz y dictado en Android: integracion en apps de productividad que convierten dictado en texto sin conexion, util en entornos sin cobertura o con requisitos de privacidad.
- Accesibilidad para personas con dificultades auditivas: subtitulado casi en tiempo real de conversaciones presenciales o llamadas en ingles en dispositivos Dimensity de gama alta.
- Analisis de grabaciones en campo: periodistas o investigadores que graban entrevistas en ingles y necesitan transcripciones sin depender de conectividad ni de servicios en la nube.
- Automatizacion de flujos internos en empresa: pipelines que reciben audios en ingles (por ejemplo, buzones de voz) y generan transcripciones locales en dispositivos corporativos con requisitos de cumplimiento estrictos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| FLEURS en (20 clips), audio limpio | 5,0 % WER |
| FLEURS en (20 clips), banda telefonica | 7,8 % WER |
| Velocidad | 4x tiempo real |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- NPU de MediaTek: chips Dimensity 9300, 9400 o 9500.
- Memoria: 12 GB de RAM o mas en el dispositivo.
- Almacenamiento: paquete de 1,76 GB (`wwt-whisper-turbo-en-npu.zip`).
- Compilacion en el dispositivo en el primer uso mediante LiteRT.
- No se documenta soporte para GPU de escritorio (A100, H100, RTX 4090) ni para consumer GPU; el paquete esta orientado exclusivamente a Android con NPU MediaTek.
- Opciones de despliegue: LiteRT y sherpa-onnx en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 4x tiempo real en los dispositivos compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-whisper-turbo-en-npu-mediatek | no disponible (base ~809 M) | ventanas de audio Whisper (no detallado) | 5,0 % WER FLEURS en limpio; 7,8 % banda telefonica; 4x RT | MIT | Hugging Face, solo Android NPU MediaTek |
| openai/whisper-large-v3-turbo | ~809 M (no confirmado en la ficha) | ventanas de 30 s | no disponible en la informacion proporcionada | MIT | Hugging Face, multiplataforma |
| whisper-large-v3 | no disponible | ventanas de 30 s | no disponible en la informacion proporcionada | MIT | Hugging Face, multiplataforma |
| whisper-small | no disponible | ventanas de 30 s | no disponible en la informacion proporcionada | MIT | Hugging Face, multiplataforma |

La comparativa se limita a variantes de la familia Whisper; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues en este paquete.
- La salida puede aparecer en minusculas y sin puntuacion, lo que puede requerir postprocesado para actas o documentos formales.
- Requiere hardware especifico: NPU MediaTek Dimensity 9300/9400/9500 y 12 GB de RAM o mas; no funciona en otros dispositivos Android ni en escritorio.
- Los benchmarks se basan en solo 20 clips de FLEURS en ingles, una muestra pequena que limita la fiabilidad de las cifras de WER.
- Riesgo de alucinacion inherente a los modelos Whisper en audio con ruido, silencios prolongados o acentos no representados en el entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda mantener la atribucion a OpenAI y a BrnCorp.ie segun indica la model card.
- El paquete no incluye reentrenamiento ni ajuste fino; cualquier mejora de precision depende del modelo base.
- La compilacion en el dispositivo en el primer uso puede introducir latencia inicial y requiere espacio adicional temporal.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-en-npu-mediatek
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Aplicacion "What was that?" de BrnCorp.ie: no disponible (no se proporciona URL en la informacion)
- Paper de Whisper: no disponible en la informacion proporcionada
- Repositorio LiteRT: no disponible en la informacion proporcionada
- Repositorio sherpa-onnx: no disponible en la informacion proporcionada
