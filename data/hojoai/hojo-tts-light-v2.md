# HojoAI/Hojo-TTS-Light-V2

## Resumen

Hojo-TTS-Light V2 es un modelo de síntesis de voz (text-to-speech) desarrollado por HojoAI, orientado a clonación de voz zero-shot y a la generación de audio en streaming. El modelo sintetiza habla en la voz de un hablante de referencia sin necesidad de fine-tuning por hablante: se le proporciona un audio de referencia, su transcripción y el texto objetivo, y genera la locución correspondiente. Su rasgo más distintivo es la baja latencia de primer audio, con una media de 11,9 ms, lo que lo hace apto para agentes de voz interactivos.

Arquitectónicamente combina un modelo de lenguaje causal basado en Qwen3 podado, una cabeza de difusión con flow-matching (Diffusion Transformer) y una cabeza de parada (stop head), con un codificador separado para la condición de hablante y un códec acústico congelado estilo DAC que convierte entre forma de onda y latentes VAE continuos. El recuento total es de 157M de parámetros: 86,5M para el modelo de lenguaje y 70,5M para la cabeza de difusión.

El modelo trabaja a 24 kHz de frecuencia de muestreo y genera latentes acústicos de 64 dimensiones a 12,5 Hz, lo que permite emitir el audio por tramas mientras la síntesis continúa. Está pensado para investigación y prototipado en inglés y mandarín, y se publica bajo licencia Apache 2.0. Su relevancia actual radica en combinar clonación zero-shot, streaming de baja latencia y un tamaño reducido en un mismo checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (Qwen3 podado) + Diffusion Transformer con flow-matching + stop head; códec acústico congelado estilo DAC |
| Parámetros totales | 157M (86,5M LM + 70,5M cabeza de difusión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés y mandarín (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo | 24 kHz |
| Latentes acústicos | 64 dimensiones a 12,5 Hz |
| Condicionamiento | Audio de referencia, transcripción de referencia y texto objetivo |
| Tamaño del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo se compone de cuatro bloques principales: un modelo de lenguaje causal basado en Qwen3 podado que procesa la secuencia de texto condicionada por el hablante, una cabeza de difusión con flow-matching implementada como Diffusion Transformer que genera los latentes acústicos, una stop head que decide cuándo detener la síntesis, y un codificador separado que extrae la condición de hablante a partir del audio de referencia. Un códec acústico congelado estilo DAC convierte entre la forma de onda y los latentes VAE continuos de 64 dimensiones a 12,5 Hz, lo que posibilita la generación trama a trama y, por tanto, el streaming.

El entrenamiento del códec acústico empleó LEMAS, HiFiTTS-2, LibriTTS-R y FLEURS-R, mientras que el modelo TTS se entrenó con Emilia, MLS y LibriTTS-R. El proceso fue de preentrenamiento, seguido de supervised fine-tuning y, finalmente, una optimización con Stop-Aware RL orientada a corregir tres fallos típicos: palabras o caracteres sobrantes, texto final omitido y paradas tardías. También se documenta un experimento de destilación en el que un estudiante de un solo paso se aproxima al profesor de 10 pasos.

## Capacidades

- Síntesis de voz en inglés y mandarín a 24 kHz.
- Clonación de voz zero-shot a partir de audio de referencia y su transcripción, sin fine-tuning por hablante.
- Generación en streaming: emite latentes acústicos trama a trama, de modo que la reproducción puede comenzar mientras la síntesis continúa.
- Baja latencia de primer audio (11,9 ms de media) y RTF de 0,032.
- Control de parada mediante stop head entrenada con RL para evitar texto sobrante u omitido.
- Destilación a un estudiante de un solo paso para reducir coste de inferencia.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá del audio de referencia.

## Casos de uso

- Agentes de voz interactivos: la latencia de primer audio de 11,9 ms y el RTF de 0,032 permiten respuestas habladas casi inmediatas en asistentes conversacionales, evitando pausas perceptibles al usuario.
- Narración con voces autorizadas: dado un audio de referencia y su transcripción, el modelo reproduce la identidad del hablante en textos largos, útil para audiolibros o contenido formativo con locutores con derechos cedidos.
- Prototipado de interfaces de voz: al ser un checkpoint de 157M parámetros y repo de 2,4 GB, se puede integrar en entornos de desarrollo para validar experiencias de voz antes de escalar a modelos mayores.
- Localización de contenido en inglés y mandarín: permite generar la misma locución en ambos idiomas manteniendo la voz de referencia, adecuado para doblaje y materiales bilingües.
- Sistemas de atención telefónica automatizada: la síntesis en streaming encaja en flujos de IVR donde se requiere empezar a hablar antes de completar la frase.
- Investigación en clonación de voz: sirve como base reproducible para estudiar flow-matching, destilación a un paso y técnicas de RL aplicadas al control de parada en TTS.

## Benchmarks y rendimiento

| Configuración | Test set | WER ↓ | CER ↓ | SIM ↑ |
|---|---|---|---|---|
| V2 | LibriSpeech-PC | 1,96% | – | 0,724 |
| V2 (profesor 10 pasos) | Seed-EN | 1,85% | – | 0,711 |
| V2 (profesor 10 pasos) | Seed-ZH | – | 1,19% | 0,754 |
| V2 | Seed-Hard | – | 14,67% | 0,722 |
| Estudiante 1 paso | Seed-EN | 1,86% | – | 0,688 |
| Estudiante 1 paso | Seed-ZH | – | 1,13% | 0,725 |

| Métrica de despliegue | Media | P50 | P95 |
|---|---|---|---|
| Latencia de primer audio | 11,9 ms | 11,8 ms | 12,3 ms |
| RTF | 0,032 | – | – |

Según el informe técnico, V2 obtuvo la tasa de error más baja en los cuatro conjuntos de prueba entre los sistemas de clonación comparados, y quedó segundo en similitud de hablante en los cuatro, por detrás de CuteTTS. La similitud se mide como coseno entre embeddings ECAPA-TDNN basados en WavLM. En el experimento de destilación, el estudiante de un paso mantuvo el WER en inglés, mejoró el CER en mandarín y redujo la similitud de hablante en ambos idiomas; el profesor usó CFG de 1,0 y los estudiantes CFG de 2,0.

## Requisitos de hardware

- Al tratarse de un modelo de 157M parámetros, la inferencia es viable en CPU y en GPUs de consumo; el repo completo ocupa 2,4 GB.
- No se especifican cifras de VRAM en la información disponible; con pesos en safetensors en precisión nativa el modelo cabe holgadamente en GPUs de 8 GB o menos.
- GPUs recomendadas: no disponible de forma explícita; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente, y A100/H100 quedan sobredimensionadas para este checkpoint.
- Despliegue: existen pesos en ONNX, lo que facilita inferencia con ONNX Runtime; el código de inferencia está en el repositorio de GitHub del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia de primer audio de 11,9 ms (P50 11,8 ms, P95 12,3 ms) y RTF de 0,032 medidos de extremo a extremo; el rendimiento real depende de hardware, runtime y entradas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | Streaming | Licencia |
|---|---|---|---|---|---|
| Hojo-TTS-Light V2 | 157M | EN, ZH | Sí | Sí (12 ms primer audio) | Apache 2.0 |
| CuteTTS | No disponible | No disponible | Sí (mayor SIM según el informe) | No disponible | No disponible |
| Sistemas comparados en Tabla 3 del informe | No disponible | No disponible | Sí | No disponible | No disponible |

El informe técnico cita a CuteTTS como referencia con mayor similitud de hablante, pero no se dispone de sus especificaciones completas en la información proporcionada. No se dispone de otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- La evaluación publicada cubre únicamente inglés y mandarín; el rendimiento en otros idiomas no está documentado.
- Las frases muy largas y los cambios bruscos de prosodia pueden resultar problemáticos.
- El códec acústico limita el detalle que el modelo puede reconstruir, lo que puede afectar a la fidelidad tímbrica.
- Riesgo de alucinación en la locución: el Stop-Aware RL mitiga palabras sobrantes y texto omitido, pero no los elimina por completo; el CER del 14,67% en Seed-Hard indica degradación en condiciones difíciles.
- La clonación de voz exige permiso explícito del hablante de referencia; el uso indebido puede vulnerar derechos de imagen y voz.
- Debe divulgarse que el audio es sintético cuando un oyente pueda confundirlo con una grabación real.
- La licencia Apache 2.0 permite uso comercial, pero no exime de las obligaciones legales sobre consentimiento y deepfakes en la jurisdicción de uso.
- No se documentan sesgos específicos ni contexto máximo soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HojoAI/Hojo-TTS-Light-V2
- Código de inferencia en GitHub: https://github.com/HojoAI/Hojo-TTS-Light
- Informe técnico: *Hojo-TTS-Light V2 Technical Report* (URL pública no disponible en la información proporcionada)
- Demo de audio oficial: no disponible
