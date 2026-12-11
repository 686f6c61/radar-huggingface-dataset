# Abdulxodiy/kamol-aka-uzbek-ai-v1

## Resumen

Kamol Aka AI v1 es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Whisper de OpenAI, afinado por el desarrollador Abdulxodiy para el idioma uzbeko y sus variantes dialectales. El modelo se distribuye a traves de Hugging Face con licencia Apache 2.0 y esta pensado para transcripcion de habla espontanea en uzbeko, cubriendo dialectos regionales como los de Taskent, el valle de Fergana, Samarcanda-Bujara, Kashkadaria-Surchandaria, Jorazm y Karakalpakistan.

Con 808,8 millones de parametros, el modelo se situa en el rango de Whisper Medium y se ha entrenado en dos fases: una primera con mas de 35.000 horas del Uzbek Speech Corpus y una segunda con UzbekVoice Multi-Dialect, CommonVoice y una normalizacion estricta de digitos que fuerza la salida de numeros en formato arábigo (0-9) en lugar de palabras. El repositorio ocupa 7,3 GB e incluye pesos en safetensors (FP16) y una variante cuantizada a int8 para Faster-Whisper.

La relevancia del modelo radica en su especializacion: frente a Whisper original, que tiene un soporte limitado y generico del uzbeko, esta version incorpora dialectos regionales y una capa de post-procesado de numeros orientada a aplicaciones de produccion como subtitulado, actas de reunion o transcripcion de call centers. Es, sin embargo, un modelo muy reciente y con escasa traccion publica (0 descargas y 0 likes en el momento de la consulta), por lo que su validacion independiente es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | FP16 (safetensors) e int8 (faster_whisper_int8) |
| Idiomas soportados | uzbeko (uz), incluidos dialectos regionales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Faster-Whisper (int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper, un transformer encoder-decoder disenado para transcripcion de audio a texto que procesa segmentos de 30 segundos y predice tokens de texto condicionados por el audio y por tokens especiales de idioma y tarea. Con 808,8 millones de parametros, corresponde al tamano Medium de la familia Whisper, lo que implica un equilibrio entre precision y coste computacional razonable para despliegue en GPU de gama media.

El entrenamiento se describe en dos fases segun la model card: una primera etapa con mas de 35.000 horas del Uzbek Speech Corpus, orientada al uzbeko literario y al habla general, y una segunda etapa con UzbekVoice Multi-Dialect, CommonVoice y un proceso de normalizacion estricta de digitos. Esta segunda fase busca dos objetivos: ampliar la cobertura a los dialectos regionales y forzar que los numeros se transcriban como cifras arábigas en lugar de palabras. No se especifica en la informacion disponible si hubo RLHF, DPO ni detalles sobre la composicion exacta del dataset, la proporcion de cada fuente o el numero total de tokens de audio.

## Capacidades

- Transcripcion de voz a texto en uzbeko con soporte de dialectos regionales (Taskent, valle de Fergana, Samarcanda-Bujara, Kashkadaria-Surchandaria, Jorazm, Karakalpakistan).
- Normalizacion estricta de digitos: los numeros se emiten como cifras (0-9) en lugar de palabras.
- Procesamiento de habla espontanea y conversacional, segun la model card.
- Compatibilidad con la libreria transformers y con el pipeline automatic-speech-recognition.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Variante cuantizada int8 para Faster-Whisper, orientada a despliegue con menor huella de memoria.
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de emociones ni vision.

## Casos de uso

- Subtitulado automatico de contenido audiovisual en uzbeko: el modelo transcribe audio de video con soporte de dialectos, lo que permite generar subtitulos para television, YouTube o plataformas de streaming dirigidas a publico uzbeko.
- Transcripcion de reuniones y actas: al procesar habla espontanea y convertir numeros a cifras, resulta adecuado para generar actas con importes, fechas y cantidades en formato legible directamente.
- Atencion al cliente y call centers: la transcripcion de llamadas en uzbeko permite alimentar sistemas de analitica de conversaciones, control de calidad o busqueda sobre grabaciones.
- Documentacion clinica dictada: la salida con numeros en cifra facilita el registro de dosis, constantes vitales y codigos en historiales medicos dictados.
- Sistemas de voz para administracion publica: transcripcion de declaraciones, entrevistas o tramites orales en uzbeko y sus variantes dialectales para su posterior procesado.
- Investigacion linguistica y sociolinguistica: el modelo permite transcribir corpus de habla dialectal y comparar variantes regionales del uzbeko a gran escala.
- Integracion en asistentes de voz: al ser compatible con transformers y Faster-Whisper, puede integrarse como modulo ASR en pipelines de asistentes conversacionales en uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,6 GB solo para pesos, con overhead adicional de activaciones y cache; en la practica se recomienda al menos 4 GB de VRAM.
- VRAM estimada en int8 (Faster-Whisper): aproximadamente 0,8-1 GB para pesos, con un consumo total tipico por debajo de 3 GB.
- GPU recomendadas: NVIDIA RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes; cualquier GPU consumer con 4 GB o mas es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 3050 y superiores, especialmente en la variante int8.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), Faster-Whisper con el modelo int8, y servidores compatibles con endpoints de Hugging Face. No se documenta soporte explicito para vLLM, llama.cpp ni Ollama, que no estan orientados a Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kamol Aka AI v1 | 808,9 M | ventanas de 30 s (Whisper) | uzbeko y dialectos | Apache 2.0 | Hugging Face |
| OpenAI Whisper Medium | 769 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Abierto |
| OpenAI Whisper Large-v3 | 1.550 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Abierto |
| Vosk uzbeko (modelos comunitarios) | no disponible | streaming | uzbeko | Apache 2.0 | Abierto |

La comparacion con Whisper Medium es la mas directa por tamano: Kamol Aka AI parte de esa arquitectura y anade especializacion en uzbeko y dialectos, a costa de perder cobertura multilingue. Frente a Whisper Large-v3, este modelo es aproximadamente la mitad de grande, lo que reduce requisitos de hardware pero tambien, previsiblemente, la precision en condiciones dificiles, aunque no hay datos publicados que lo confirmen. No se dispone de comparaciones cuantitativas con otros modelos ASR en uzbeko.

## Limitaciones y advertencias

- Ausencia total de validacion independiente: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados.
- Riesgo de alucinacion en audio ruidoso o con solapamiento de hablantes, comun en modelos Whisper.
- Cobertura limitada al uzbeko; no se debe esperar buen rendimiento en otros idiomas ni en code-switching con ruso o ingles.
- La model card no detalla la composicion exacta del dataset ni el reparto entre fuentes, lo que dificulta evaluar sesgos dialectales o de genero.
- La normalizacion estricta de digitos puede producir errores en contextos donde el numero debe permanecer como palabra (por ejemplo, expresiones idiomaticas).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de produccion.
- No se documentan limitaciones de longitud de audio mas alla de la ventana estandar de Whisper (30 s por segmento), lo que exige segmentacion previa en audios largos.
- El repositorio (7,3 GB) incluye varias variantes de pesos; verificar que se descarga el formato adecuado (safetensors o Faster-Whisper int8).

## Enlaces

- Hugging Face: https://huggingface.co/Abdulxodiy/kamol-aka-uzbek-ai-v1
- Repositorio de Faster-Whisper (formato int8): https://github.com/SYSTRAN/faster-whisper
- Repositorio de Whisper (arquitectura base): https://github.com/openai/whisper
- Documentacion de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
