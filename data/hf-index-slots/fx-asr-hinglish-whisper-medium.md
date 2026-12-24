# hf-index-slots/fx-asr-hinglish-whisper-medium

## Resumen

fx-asr-hinglish-whisper-medium es un ajuste fino de openai/whisper-medium (769 M de parametros) realizado por el usuario hf-index-slots para reconocimiento automatico del habla en conversaciones de atencion al cliente con alternancia de codigos hindi-ingles (hinglish) sobre audio telefonico de 8 kHz. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y hereda sus 769 M de parametros completos, con pesos publicados en formato safetensors.

El ajuste se ha orientado a un dominio muy concreto: turnos de llamada de soporte con transcripciones de estilo propio (hindi en devanagari, ingles en alfabeto latino, numeros como digitos y sin puntuacion). Para robustecer el modelo frente a condiciones reales de telefonia movil se aplico aumento de datos con ruido entre 1 y 11 dB de SNR, codec GSM, ancho de banda estrecho, perdidas de tramas, ruido de fondo tipo babble y clipping. La decodificacion queda fijada en generation_config.json con idioma hindi, tarea de transcripcion y sin timestamps.

Es relevante porque los modelos ASR multilingues genericos tienen un rendimiento desigual en habla code-switched y en audio de baja calidad telefonica; este checkpoint ofrece una alternativa ligera (menos de 800 M de parametros) y con licencia MIT para desplegar transcripcion de llamadas en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto recien publicado y sin validacion externa conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 763.857.920 (~769 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | hi, en (hinglish code-switched) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Modelo base | openai/whisper-medium |
| Datos de entrenamiento | 3,8 h de turnos de llamada con transcripciones de estilo propio |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de openai/whisper-medium, un encoder-decoder transformer con 769 M de parametros disenado originalmente para transcripcion multilingue. No se introducen cambios arquitectonicos: la innovacion reside en los datos y en la configuracion de decodificacion. El entrenamiento empleo 3,8 h de turnos de llamadas de soporte con transcripciones normalizadas (hindi en devanagari, ingles en alfabeto latino, numeros en digitos, sin puntuacion).

El aumento de datos cubre degradaciones tipicas de telefonia movil: relaciones senal-ruido de 1 a 11 dB, codificacion GSM, ancho de banda estrecho, perdida de tramas, ruido de fondo babble y saturacion (clipping). La decodificacion esta fijada en generation_config.json con language `hi`, task `transcribe` y sin timestamps, de modo que el uso mediante el pipeline de transformers aplica estos valores por defecto. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, ni datos sobre el proceso de muestreo del dataset.

## Capacidades

- Transcripcion de audio de habla hindi-ingles code-switched (hinglish) en llamadas telefonicas.
- Salida con convenciones de transcripcion definidas: hindi en devanagari, ingles en alfabeto latino, numeros como digitos y sin puntuacion.
- Robustez declarada frente a ruido de fondo (1-11 dB SNR), codec GSM, ancho de banda estrecho, perdidas de tramas y clipping.
- Decodificacion configurada para idioma hindi y tarea de transcripcion sin timestamps.
- Compatible con el pipeline automatic-speech-recognition de Hugging Face Transformers.
- No se documenta soporte de tool calling, agentes, vision, audio aparte de la transcripcion ni modo de razonamiento extendido.
- No se documenta puntuacion automatica ni diarizacion de hablantes.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en India: el modelo convierte grabaciones de 8 kHz con codec GSM en texto legible, gracias al entrenamiento especifico sobre turnos de soporte y al aumento de datos con degradaciones telefonicas.
- Generacion de transcripciones para compliance y auditoria: la salida normalizada (numeros como digitos, hindi en devanagari, ingles en latin) facilita la revision humana y el almacenamiento estructurado de conversaciones.
- Analisis de calidad de llamadas: las transcripciones alimentan pipelines de busqueda de palabras clave, deteccion de quejas y metricas de resolucion de incidencias en centros de contacto.
- Subtitulado y accesibilidad de grabaciones de soporte: el modelo permite producir texto a partir de audio con ruido de fondo tipico de llamadas moviles, algo que modelos ASR genericos suelen degradar.
- Preprocesado para sistemas de NLP downstream: las transcripciones sirven como entrada a clasificadores de intencion, resumen de conversaciones o sistemas de tickets, reduciendo el coste de transcripcion manual.
- Prototipado de asistentes de voz en hinglish: por su tamano (769 M de parametros) y licencia MIT, es adecuado para pruebas de concepto y despliegue en infraestructura modesta.
- Evaluacion comparativa interna: puede usarse como referencia para medir el impacto de ajustes finos adicionales en audio telefonico de baja calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, CER ni comparaciones con otros modelos sobre datasets publicos o privados.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Como referencia general de Whisper-medium, la inferencia en fp16 suele situarse en torno a 1,5-2 GB de VRAM, aunque el autor no lo especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; por tamano de parametros, un checkpoint de 769 M suele caber en GPU de consumo, pero no hay datos del autor.
- Opciones de despliegue: el autor documenta el uso mediante el pipeline `automatic-speech-recognition` de Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo tipo encoder-decoder y no haber pesos GGUF publicados, esas rutas no estan confirmadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fx-asr-hinglish-whisper-medium | ~769 M | no disponible (ventana de 30 s de Whisper) | hi, en | MIT | Hugging Face, safetensors |
| openai/whisper-medium | ~769 M | no disponible (ventana de 30 s de Whisper) | multilingue | MIT | Hugging Face, safetensors |
| openai/whisper-small | ~244 M | no disponible (ventana de 30 s de Whisper) | multilingue | MIT | Hugging Face, safetensors |

La comparativa con otros ajustes finos especificos para hinglish no esta disponible, ya que la informacion de la busqueda no identifica alternativas en la misma tarea.

## Limitaciones y advertencias

- Entrenado con solo 3,8 h de audio, un volumen muy bajo, lo que aumenta el riesgo de sobreajuste al dominio y a la convencion de transcripcion del autor.
- La decodificacion queda fijada en generation_config.json con idioma `hi`; el uso con otros idiomas o tareas puede degradarse.
- La salida se genera sin puntuacion y con numeros como digitos por diseno; no cabe esperar transcripciones con formato libre.
- Sesgos conocidos: no disponible; no se documenta evaluacion de sesgos demograficos, acentos o dialectos.
- Riesgo de alucinacion de texto en secciones de audio silencioso o ruido extremo, comportamiento comun en modelos base Whisper, no medido en la documentacion.
- No se documentan resultados de benchmarks ni validacion externa; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Licencia MIT, sin restricciones documentadas para uso comercial; no obstante, el uso en produccion requiere evaluacion propia sobre el audio objetivo.
- No hay pesos cuantizados (GGUF, ONNX) publicados en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fx-asr-hinglish-whisper-medium
- Modelo base: https://huggingface.co/openai/whisper-medium
