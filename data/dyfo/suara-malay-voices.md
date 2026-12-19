# dyfo/suara-malay-voices

## Resumen

Suara Malay voices es un paquete de exportaciones ONNX de los modelos VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) en malayo desarrollados originalmente por Mesolitica y Malaysia-AI. El repositorio, publicado por el usuario dyfo, agrupa tanto el modelo multispeaker `mesolitica/VITS-multispeaker-clean` como seis modelos dedicados de un solo hablante (Yasmin, Osman, Orkid, Tuah, Bunga y Jebat), todos convertidos a ONNX para ejecutarse en navegador dentro del proyecto Suara (tts.space.fast), una web gratuita de síntesis de voz en malayo e inglés.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de TTS neuronal en el cliente: los pesos se almacenan en float16 y se convierten a float32 dentro del grafo, reduciendo el tamaño a la mitad (de 121 MB a 61 MB en el modelo compartido, y de 145 MB a 58 MB en los modelos individuales) con una fidelidad de 44,8 dB de relación señal-ruido frente al original. El modelo compartido soporta nueve voces mediante un identificador de hablante (`sid`), y la salida es audio a 22.050 Hz.

No se trata de un modelo nuevo entrenado por el autor del repositorio, sino de una reempaquetado de formato: todo el crédito de las voces corresponde a Mesolitica y Malaysia-AI, y se aplican los términos de la licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, exportado a ONNX opset 15) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por secuencia de simbolos) |
| Tipos de cuantizacion | pesos en float16 convertidos a float32 dentro del grafo |
| Idiomas soportados | malayo (ms) |
| Licencia | other (mesolitica-vits-multispeaker-clean) |
| Formato de pesos | ONNX (opset 15) |

## Arquitectura y entrenamiento

El modelo subyacente es VITS, una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta. La exportación a ONNX elimina la normalización de pesos (weight norm) y almacena los pesos en float16, reconvirtiéndolos a float32 dentro del grafo para mantener la compatibilidad numérica. El modelo compartido recibe un identificador de hablante (`sid`) que selecciona entre nueve voces; los seis modelos individuales no reciben `sid` y cada uno genera una única voz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el repositorio es únicamente una exportación de formato y no documenta el entrenamiento original. La innovación técnica destacable es la reducción de tamaño mediante almacenamiento float16 con conversión interna, que permite ejecutar el modelo en navegador con una fidelidad de 44,8 dB de relación señal-ruido en el modelo compartido y de 29 a 45 dB en los modelos individuales.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a 22.050 Hz.
- Soporte de múltiples hablantes en el modelo compartido mediante el parámetro `sid` (nueve voces: Yasmin, Osman, Orkid, Tuah, Bunga, Jebat, Haqkiem, Lelaki y Perempuan).
- Seis modelos dedicados de un solo hablante con mayor naturalidad que las mismas voces en el modelo compartido.
- Control de velocidad mediante el parámetro `length scale` (1 / speed).
- Control de ruido mediante los parámetros `noise scale` y `noise scale w` (Suara usa 0,333, 1,0 y 0,333).
- Ejecución en navegador gracias al formato ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del malayo.
- No incluye dígitos en el vocabulario de símbolos: los números deben escribirse en palabras antes de la síntesis.

## Casos de uso

- Síntesis de voz en aplicaciones web: el modelo puede ejecutarse directamente en el navegador mediante ONNX Runtime Web, permitiendo leer texto en malayo sin enviar datos a un servidor y sin coste de infraestructura.
- Lectura de contenido para accesibilidad: integrado en lectores de pantalla o extensiones de navegador para convertir artículos y documentos en malayo a audio con voces naturales.
- Generación de audiolibros y pódcasts: los seis modelos individuales ofrecen voces más naturales, adecuadas para narración de contenido largo donde la consistencia de una sola voz es preferible.
- Atención al cliente automatizada: el modelo compartido permite alternar entre nueve voces para respuestas de IVR o asistentes virtuales en malayo, con control de velocidad para adaptarse a distintos contextos.
- Prototipado de interfaces conversacionales: los desarrolladores pueden probar distintas voces y velocidades sin depender de APIs externas, acelerando la iteración en el diseño de experiencias de voz.
- Educación y aprendizaje de idiomas: generación de audio en malayo para materiales didácticos, con la posibilidad de elegir voces masculinas o femeninas según el público objetivo.
- Localización de contenido multimedia: doblaje de vídeos o presentaciones al malayo mediante la síntesis de guiones, aprovechando la ejecución local para evitar costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la fidelidad de la exportación frente al original: 44,8 dB de relación señal-ruido en el modelo compartido y entre 29 y 45 dB en los modelos individuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo compartido ocupa 61 MB en disco y los individuales 58 MB cada uno, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; al ser un modelo de 61 MB en ONNX, es viable en CPU y en GPUs de gama baja.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suara Malay voices (este) | VITS ONNX | 61 MB (compartido) / 58 MB (individual) | no aplica | other (mesolitica-vits-multispeaker-clean) | Hugging Face |
| mesolitica/VITS-multispeaker-clean | VITS PyTorch | 121 MB | no aplica | mesolitica-vits-multispeaker-clean | Hugging Face |
| mesolitica/VITS-yasmin (y similares) | VITS PyTorch | 145 MB | no aplica | mesolitica-vits-multispeaker-clean | Hugging Face |

La comparativa se limita a los modelos base de los que deriva esta exportación, ya que no se dispone de información sobre otros modelos TTS en malayo en la documentación proporcionada. La diferencia principal es el formato (ONNX float16 frente a PyTorch float32) y el tamaño resultante, con una fidelidad de 44,8 dB en el modelo compartido.

## Limitaciones y advertencias

- El vocabulario de símbolos no incluye dígitos: los números deben convertirse a palabras antes de la síntesis.
- Solo soporta malayo; no hay capacidades multilingües documentadas.
- La licencia es "other" con nombre `mesolitica-vits-multispeaker-clean`; es necesario revisar los términos originales en el enlace de licencia antes de uso comercial.
- El repositorio es una exportación de formato, no un modelo entrenado por el autor; los términos de los modelos originales se aplican.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque al ser un modelo TTS no genera texto libre.
- La calidad de las voces individuales varía (29 a 45 dB de relación señal-ruido frente al export float32), por lo que conviene evaluar cada voz antes de usarla en producción.
- No se proporcionan datos de latencia ni throughput, lo que impide estimar el rendimiento en tiempo real sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dyfo/suara-malay-voices
- Modelo base multispeaker: https://huggingface.co/mesolitica/VITS-multispeaker-clean
- Modelos individuales: https://huggingface.co/mesolitica/VITS-yasmin, https://huggingface.co/mesolitica/VITS-osman, https://huggingface.co/mesolitica/VITS-orkid, https://huggingface.co/mesolitica/VITS-tuah, https://huggingface.co/mesolitica/VITS-bunga, https://huggingface.co/mesolitica/VITS-jebat
- Proyecto Suara: https://tts.space.fast
- Repositorio malaya-speech: https://github.com/malaysia-ai/malaya-speech
- Enlace de licencia: https://huggingface.co/mesolitica/VITS-multispeaker-clean
