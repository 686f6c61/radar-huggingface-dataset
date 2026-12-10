# 1337nvva/folio-voice-model

## Resumen

Folio voice model es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz, publicado por el usuario 1337nvva. No se trata de un modelo entrenado desde cero, sino de un reempaquetado del modelo MOSS-TTS-Nano-100M de OpenMOSS, junto con el tokenizador de audio MOSS-Audio-Tokenizer-Nano del mismo equipo, adaptado para ejecutarse en dispositivos móviles mediante ONNX Runtime. Es el componente que da soporte a la función "Your Own Voice" de Folio, una aplicación lectora para Android.

La relevancia del modelo radica en su enfoque de despliegue: el autor ha cuantizado a 8 bits los pesos matriciales del modelo de lenguaje (con MatMulNBits y bloques de 32), ha almacenado las embeddings y los pesos más grandes del códec de audio en coma flotante de 16 bits, y ha consolidado todos los pesos en un único fichero llamado `moss.weights`. El repositorio ocupa unos 0,2 GB, lo que lo hace viable en hardware de telefonía.

El modelo hereda la licencia Apache-2.0 del modelo base y se distribuye con los ficheros `NOTICE.txt` y `LICENSE-MOSS-Apache-2.0.txt`. La model card advierte explícitamente de que solo debe clonarse una voz con el consentimiento del hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje para TTS con tokenizador de audio (basado en MOSS-TTS-Nano y MOSS-Audio-Tokenizer-Nano) |
| Parametros totales | 100M (según el nombre del modelo base MOSS-TTS-Nano-100M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MatMulNBits de 8 bits (bloque 32) en pesos matriciales del LM; FP16 en embeddings y pesos grandes del códec de audio |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (consolidados en un único fichero `moss.weights`) |

## Arquitectura y entrenamiento

El modelo es un reempaquetado del MOSS-TTS-Nano-100M de OpenMOSS, que combina un modelo de lenguaje de aproximadamente 100 millones de parámetros con el tokenizador de audio MOSS-Audio-Tokenizer-Nano. La arquitectura subyacente corresponde a la del modelo original de OpenMOSS; no se dispone de detalles adicionales sobre la composición del transformer ni sobre el esquema exacto de generación en la información proporcionada.

El autor no ha reentrenado el modelo: las modificaciones descritas se limitan a la conversión y cuantización para despliegue en Android. Los pesos matriciales del modelo de lenguaje se han cuantizado a 8 bits con MatMulNBits en bloques de 32, mientras que las embeddings y los pesos de mayor tamaño del códec de audio se conservan en FP16. Todos los pesos se han unificado en un solo fichero para simplificar la descarga y carga por parte de la aplicación Folio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base utilizó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Clonación de voz a partir de una muestra de referencia del hablante.
- Ejecución en dispositivos móviles mediante ONNX Runtime, con pesos cuantizados y consolidados en un único fichero.
- Integración con la aplicación Folio para Android como motor de lectura en voz alta con voz personalizada.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling o function calling: no disponible (no es una capacidad esperada en un modelo TTS).
- Capacidades de agente o razonamiento multi-paso: no aplicable.

## Casos de uso

- Lectura en voz alta personalizada en Android: Folio descarga el modelo y lo ejecuta en el propio dispositivo para narrar libros con la voz clonada del usuario, sin enviar audio a servidores externos.
- Audiolibros con voz propia: un usuario puede clonar su voz y generar narraciones de textos largos de forma local, manteniendo la privacidad del dato biométrico.
- Accesibilidad para personas con dificultades de lectura o visión reducida: el modelo permite convertir texto en voz con un timbre familiar y consistente en un teléfono de gama media.
- Prototipado de asistentes de voz en móvil: desarrolladores pueden integrar el modelo ONNX en aplicaciones Android mediante ONNX Runtime sin depender de APIs en la nube.
- Investigación en TTS eficiente: sirve como referencia de cuantización y empaquetado de un modelo TTS de 100M para despliegue en el borde.
- Aplicaciones de lectura infantil o educativa: narración de cuentos con una voz concreta y consentida, ejecutada offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la huella de memoria en ejecución será del orden de cientos de megabytes.
- GPU recomendadas: no aplica para el caso de uso principal (móvil); en escritorio puede ejecutarse en CPU mediante ONNX Runtime.
- ¿Cabe en GPU de consumo? Sí, por tamaño (100M parámetros cuantizados) cabría en cualquier GPU de consumo, aunque el objetivo del reempaquetado es la ejecución en CPU de teléfonos Android.
- Opciones de despliegue: ONNX Runtime (principal), integración en la aplicación Folio para Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Folio voice model | 100M | No disponible | ONNX (8 bits / FP16) | Apache-2.0 | TTS con clonación para móvil |
| OpenMOSS-Team/MOSS-TTS-Nano | 100M | No disponible | No disponible | Apache-2.0 | TTS base sin reempaquetar |
| MOSS-Audio-Tokenizer-Nano | No disponible | No disponible | No disponible | Apache-2.0 | Tokenizador de audio |

La comparativa se limita al ecosistema MOSS, ya que no se dispone de datos de rendimiento que permitan contrastar con otros modelos TTS de tamaño similar.

## Limitaciones y advertencias

- Riesgo ético y legal en la clonación de voz: la model card exige consentimiento explícito del hablante; el uso sin consentimiento puede vulnerar derechos de imagen y voz.
- Alucinación y artefactos de audio: al ser un modelo TTS, puede producir pronunciaciones incorrectas, entonación anómala o artefactos, especialmente con textos fuera de dominio.
- Idiomas soportados no documentados: no se especifica qué lenguas cubre, lo que limita su uso en producción multilingüe sin validación previa.
- Cuantización agresiva: la conversión a 8 bits de los pesos matriciales puede degradar la calidad de la voz frente al modelo base en FP32/FP16.
- Sin benchmarks publicados: no hay métricas objetivas (MOS, WER, similitud de hablante) que permitan evaluar su calidad frente a alternativas.
- Repositorio sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.
- Dependencia de la aplicación Folio: el empaquetado está pensado para ese lector Android; su reutilización fuera de ese contexto requiere trabajo de integración adicional.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar los avisos de licencia y NOTICE del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1337nvva/folio-voice-model
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano
- Repositorio de la aplicación Folio: https://github.com/1w1nter/folio
