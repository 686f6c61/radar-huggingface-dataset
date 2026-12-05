# erickvs/whisper-tiny.en-hand-edited

## Resumen

Whisper tiny.en hand-edited es una versión modificada manualmente de `openai/whisper-tiny.en`, el modelo de reconocimiento automático del habla de OpenAI. No ha sido reentrenado: el autor, erickvs, alteró a mano 6.152 de sus 37,8 millones de pesos en dos rondas para corregir un comportamiento problemático del original, que tiende a transcribir palabras cuando no hay voz, como "you" sobre silencio o ruido, o "AHHHH…", "Thank you." y "Ha ha ha" sobre sonidos cotidianos como un bebé llorando, risas o un gato. La versión editada emite un único punto (".") en esos casos, manteniendo una precisión equivalente en habla real.

El modelo conserva la arquitectura transformer encoder-decoder de Whisper tiny y su ventana de contexto de audio de 30 segundos, con 37,76 millones de parámetros y licencia Apache 2.0. Su relevancia radica en que aborda una de las limitaciones más conocidas de Whisper en producción: las alucinaciones sobre audio no vocal, que contaminan transcripciones y complican el filtrado posterior. La edición se realizó con la herramienta WSP Lab, que permite a agentes de IA modificar pesos de forma directa y verificable, y el proceso completo de la ronda 2 se documentó con tiempos, presupuesto de pruebas y una auditoría independiente.

La ficha se basa en la model card y en los datos de Hugging Face; no hay información sobre datos de entrenamiento adicionales ni benchmarks estándar más allá de los resultados propios del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parámetros totales | 37.760.256 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (Whisper) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantizaciones estándar de transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-tiny.en`, un transformer encoder-decoder con 37,76 millones de parámetros diseñado para transcripción de audio en inglés con ventanas de 30 segundos. No hubo reentrenamiento: la modificación consistió en la edición manual de 6.152 pesos en dos rondas, guiada por un arnés de pruebas específico y ejecutada con la herramienta WSP Lab, que permite a agentes de IA editar pesos de forma directa y verificable. La ronda 2 se completó en 4 horas y 21 minutos en un portátil Apple M5 Max, sin entrenamiento, con un presupuesto de 30 de 60 ejecuciones de prueba y una auditoría independiente posterior.

La innovación técnica no reside en la arquitectura, sino en el método: edición de pesos orientada a suprimir la generación de texto sobre audio no vocal, con verificación sobre conjuntos de datos retenidos que los editores nunca vieron (ESC-50 fold 5, ruido generado con semilla y LibriSpeech test-clean). El proceso incluyó una comprobación pre-registrada que se incumplió por un margen estrecho: el intervalo superior de WER en habla con sonidos fuertes de fondo bajo búsqueda de 5 haces llegó a +0,27 puntos frente a un límite de +0,25, debido a una frase de 11 palabras bajo un aspirador a 0 dB.

## Capacidades

- Reconocimiento automático del habla en inglés con transcripción de audio de hasta 30 segundos por ventana.
- Supresión de alucinaciones sobre silencio, ruido generado y sonidos cotidianos: emite un punto en lugar de palabras.
- Transcripción de habla real con precisión equivalente a la del modelo original (WER de 6,369% con greedy y 5,506% con 5 haces en LibriSpeech test-clean).
- Funcionamiento con decodificación greedy (`model.generate()`) y con búsqueda de 5 haces (`pipeline()` por defecto).
- Integración con la librería transformers y pipeline `automatic-speech-recognition`.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción ni capacidades multilingües (solo inglés).

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo evita insertar palabras espurias durante pausas y silencios, lo que reduce la necesidad de post-procesado para limpiar transcripciones en entornos de oficina.
- Subtitulado automático de vídeos: al no generar texto sobre música, risas o ruidos de fondo, produce subtítulos más limpios y requiere menos revisión manual en contenido con pausas frecuentes.
- Atención al cliente con grabaciones telefónicas: la supresión de alucinaciones sobre ruido de línea y silencios mejora la calidad de las transcripciones para análisis de calidad y cumplimiento.
- Procesamiento de audio ambiental y vigilancia: al no escribir palabras sobre sonidos cotidianos (cristales, alertas, animales), facilita la clasificación de eventos no vocales sin falsos positivos textuales.
- Investigación en edición de pesos: sirve como caso de estudio reproducible de modificación directa de pesos con verificación sobre conjuntos retenidos y auditoría independiente.
- Prototipado y despliegue en dispositivos con recursos limitados: sus 37,76 millones de parámetros y su tamaño de repo de 0,4 GB permiten inferencia en CPU y GPU de gama baja para pruebas de concepto.
- Filtrado de audio no vocal en pipelines de datos: al emitir un punto sobre silencio y ruido, se puede usar como etapa de detección de segmentos sin habla antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Datos de la model card sobre datos retenidos (ESC-50 fold 5, ruido generado con semilla y LibriSpeech test-clean, 820 enunciados):

| Decodificación | Modelo | Grabaciones reales con palabras | Ruido generado con palabras | WER LibriSpeech |
|---|---|---|---|---|
| Greedy | Esta versión | 3,75% | 0,0% | 6,369% |
| Greedy | Ronda 1 | 21,0% | 0,0% | 6,375% |
| Greedy | Original | 96,5% | 89,7% | 6,375% |
| 5 haces | Esta versión | 3,75% | 0,0% | 5,506% |
| 5 haces | Ronda 1 | 20,25% | 0,0% | 5,500% |
| 5 haces | Original | 86,25% | 23,0% | 5,531% |

En la tabla de la model card también se reportan resultados sobre sonidos no probados durante la edición (música, alertas y nuevos tipos de ruido): 0,7% con palabras en esta versión frente a 97,3% del original y 2,9% de la ronda 1. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 37,76 millones de parámetros; en la práctica, menos de 2 GB incluyendo activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo cabe holgadamente en GPUs de gama baja y en Apple Silicon.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), y por compatibilidad con safetensors, conversión a GGUF para llama.cpp/Ollama si se dispone de la herramienta adecuada; no se documentan integraciones específicas con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor reporta que la edición y las pruebas se ejecutaron en un Apple M5 Max compartiendo GPU, sin cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Comportamiento sobre audio no vocal |
|---|---|---|---|---|---|
| whisper-tiny.en-hand-edited | 37,76 M | 30 s de audio | Inglés | Apache 2.0 | 3,75% de grabaciones reales con palabras; 0,0% en ruido generado |
| openai/whisper-tiny.en | 37,76 M | 30 s de audio | Inglés | Apache 2.0 | 96,5% de grabaciones reales con palabras; 89,7% en ruido generado |
| openai/whisper-base.en | 74 M | 30 s de audio | Inglés | Apache 2.0 | No disponible en la información proporcionada |
| openai/whisper-small.en | 244 M | 30 s de audio | Inglés | Apache 2.0 | No disponible en la información proporcionada |

La comparativa se limita al modelo base y a las variantes de mayor tamaño de la familia Whisper, para las que no se dispone de datos de alucinación en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no es multilingüe.
- Ventana de audio de 30 segundos por inferencia, lo que requiere segmentación para audios largos.
- Una comprobación pre-registrada se incumplió por un margen estrecho: el WER en habla con sonidos fuertes de fondo bajo 5 haces superó el límite en +0,02 puntos, debido a una frase de 11 palabras bajo un aspirador a 0 dB que el original distorsiona y esta versión repite en bucle.
- El 3,75% de las grabaciones reales de ESC-50 todavía generan palabras (5 gatos, 3 estornudos, entre otros), por lo que no elimina por completo las alucinaciones sobre sonidos no vocales.
- Riesgo de alucinación en habla real: el WER de 6,369% con greedy y 5,506% con 5 haces en LibriSpeech test-clean implica errores de transcripción en condiciones de habla normales.
- La edición se realizó con agentes de IA y una herramienta propietaria (WSP Lab), lo que limita la reproducibilidad completa del proceso sin acceso a dicha herramienta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es una modificación no oficial de OpenAI y no cuenta con el respaldo de dicha entidad.
- No se documentan sesgos específicos más allá de los inherentes al corpus de entrenamiento original de Whisper, no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erickvs/whisper-tiny.en-hand-edited
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- WSP Lab (lista de espera): https://wsp-lab.ai/?utm_source=huggingface&utm_medium=model-card&utm_campaign=whisper-tiny
- Vídeo explicativo: https://huggingface.co/erickvs/whisper-tiny.en-hand-edited/resolve/main/videos/explainer.mp4
- Dataset ESC-50: https://github.com/karolpiczak/ESC-50
