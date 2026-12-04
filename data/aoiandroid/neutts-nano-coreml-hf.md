# aoiandroid/neutts-nano-coreml-hf

## Resumen

NeuTTS Nano Core ML es una exportación del modelo de síntesis de voz NeuTTS Nano (inglés) de Neuphonic, convertido al formato Core ML de Apple para permitir inferencia completamente en dispositivo en iOS y macOS sin necesidad de conexión a un servidor. El repositorio, mantenido por el usuario aoiandroid, no contiene pesos entrenados desde cero, sino los bundles `.mlpackage` resultantes de la conversión del backbone autorregresivo y del decodificador de códec NeuCodec, junto con el tokenizador asociado.

El modelo resuelve el problema de desplegar TTS neuronal de baja latencia en el ecosistema Apple, aprovechando las unidades de cómputo CPU y GPU mediante el framework Core ML (MLModel). La arquitectura subyacente es un modelo de lenguaje causal que genera tokens de habla en un vocabulario unificado, seguido de un decodificador de códec que convierte esos tokens en forma de onda PCM a 24 kHz.

Es relevante para desarrolladores que necesitan TTS on-device en aplicaciones nativas de Apple con requisitos de privacidad y latencia estrictos, aunque con limitaciones importantes: contexto fijo de 256 tokens, ventana de audio de unos 4 segundos por pasada y ausencia de caché KV en el export, lo que penaliza la latencia en secuencias largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (backbone) + decodificador de códec neuronal (NeuCodec) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima fija del backbone) |
| Tipos de cuantización | no disponible (export en Core ML; sin detalle de precisión más allá de int32 en entradas y float32 en salida de audio) |
| Idiomas soportados | inglés (en) |
| Licencia | other (NeuTTS Open License v1.0 y términos upstream de Neuphonic) |
| Formato de pesos | `.mlpackage` (Core ML), tokenizer.json estilo Hugging Face |

## Arquitectura y entrenamiento

El modelo es una exportación Core ML de dos componentes encadenados. El backbone `NeuTTSNano_seq256` es un modelo de lenguaje causal sin caché KV, trazado con una longitud máxima de secuencia fija de 256 tokens; recibe `input_ids` como `MLMultiArray` de forma `[1, seq_len]` en int32 y devuelve los logits de la última posición con forma compatible con `(1, 1, 194_256)`. Los identificadores de token de habla ocupan el rango 129.000–194.255 del vocabulario unificado y deben restarse 129.000 para obtener índices base cero antes de construir el tensor de códigos.

El segundo componente, `NeuCodecDecoder`, es el decodificador de códec: recibe exactamente 200 tokens de habla (forma `[1, 1, 200]`, int32) y emite 96.000 muestras float32 de PCM mono a 24 kHz, equivalentes a unos 4 segundos de audio. Las secuencias más cortas se rellenan con ceros en el lado de tokens y el decodificador sigue emitiendo el búfer completo de 96.000 muestras. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos detalles corresponden al modelo upstream de Neuphonic y no se detallan en esta exportación.

## Capacidades

- Síntesis de voz a partir de texto en inglés, con salida de audio PCM mono a 24 kHz.
- Generación autorregresiva con decodificación greedy (sin muestreo por temperatura en la ruta enviada de referencia).
- Inferencia completamente on-device mediante Core ML, sin llamadas a servidor.
- Integración con el decodificador NeuCodec para reconstrucción de forma de onda.
- Normalización de texto ligera en el cliente de referencia (minúsculas y espacios); el modelo upstream suele emplear fonemización con espeak-ng, por lo que la paridad de calidad depende del pipeline de texto del cliente.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo especializado exclusivamente en TTS.

## Casos de uso

- Lectura por voz en aplicaciones iOS/macOS: el modelo permite sintetizar texto en el propio dispositivo mediante MLModel, sin exposición de datos a servidores, adecuado para apps de accesibilidad o lectura de contenidos.
- Asistentes de voz offline: integrado en un cliente nativo, permite respuestas habladas en inglés con baja dependencia de red, útil en entornos con conectividad limitada.
- Traducción con salida de voz: el cliente de referencia TranslateBlue usa este layout para convertir texto traducido en audio; el modelo encaja por su naturaleza on-device y su integración con Core ML.
- Avisos y notificaciones habladas: para mensajes cortos (por debajo de la ventana de ~4 segundos por pasada del decodificador), el modelo ofrece una ruta sencilla de generación de voz sin infraestructura.
- Prototipado de TTS en el ecosistema Apple: sirve para evaluar la calidad de NeuTTS Nano en dispositivos Apple antes de comprometerse con el stack Python original.
- Aplicaciones de privacidad estricta: escenarios donde el audio no puede salir del dispositivo, como lectura de documentos personales o mensajes privados, se benefician de la inferencia local con Core ML.
- Demos y pruebas de concepto de síntesis neuronal: el repositorio permite cargar los bundles y validar el contrato de entrada/salida (formas, tipos y rangos de tokens) en un pipeline Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el despliegue es en dispositivo Apple (memoria unificada), no en GPU discretas con VRAM dedicada.
- GPU recomendadas: no aplica en el sentido habitual; el export está pensado para las unidades CPU y GPU de Apple vía Core ML. El cliente de referencia compila el backbone con unidades CPU + GPU y el códec solo con CPU (ruta intensiva en ISTFT).
- ¿Cabe en GPU de consumo? El modelo está orientado a hardware Apple (iPhone, iPad, Mac), no a GPUs NVIDIA de consumo.
- Opciones de despliegue: Core ML (MLModel) en iOS y macOS; no es un sustituto GGUF u ONNX del stack Python original `neutts`.
- Latencia y throughput: no se proporcionan cifras concretas. La model card advierte que, al no incluir caché KV, el cliente reejecuta el prefijo completo en cada paso, por lo que la latencia crece con la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| NeuTTS Nano Core ML (este) | TTS + códec, export Core ML | 256 tokens | inglés | other (NeuTTS Open License v1.0) | `.mlpackage` | Hugging Face |
| NeuTTS Nano (upstream, neuphonic/neutts-nano) | TTS + códec, stack Python | no disponible en esta ficha | inglés (checkpoint Nano) | other (NeuTTS Open License v1.0) | no disponible en esta ficha | Hugging Face |
| NeuCodec (neuphonic/neucodec) | Decodificador de códec | no disponible | no disponible | other | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos upstream en la información proporcionada, por lo que la comparación se limita a tipo, formato y licencia.

## Limitaciones y advertencias

- Ventana de audio fija: el decodificador acepta exactamente 200 tokens y emite ~4 segundos de audio por pasada; textos más largos deben trocearse y las secuencias cortas se rellenan con ceros.
- Contexto limitado: el backbone tiene un máximo de 256 tokens que comparten texto y tokens generados, lo que puede truncar entradas largas.
- Sin caché KV: la reejecución del prefijo completo en cada paso incrementa la latencia con la longitud de secuencia.
- Solo inglés: es el checkpoint Nano en inglés, no la colección multilingüe de NeuTTS Nano.
- Dependencia del pipeline de texto: la calidad depende de que el cliente replique la fonemización (espeak-ng en upstream); la normalización ligera del cliente de referencia puede degradar la naturalidad.
- Restricciones de licencia: el uso está sujeto a la NeuTTS Open License v1.0 y a los términos upstream de Neuphonic; la redistribución de artefactos convertidos exige mantener la atribución y cumplir la licencia.
- Riesgo de alucinación y artefactos: como todo modelo generativo de voz, puede producir pronunciaciones erróneas o artefactos acústicos; no se documentan sesgos específicos.
- Formato específico: no es sustituible por GGUF u ONNX; requiere runtime Core ML y no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Madurez: repositorio con muy pocas descargas (12) y sin likes, lo que sugiere escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aoiandroid/neutts-nano-coreml-hf
- Modelo base NeuTTS Nano: https://huggingface.co/neuphonic/neutts-nano
- Códec NeuCodec: https://huggingface.co/neuphonic/neucodec
- Sitio de Neuphonic: https://neuphonic.com/
