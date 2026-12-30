# espetro/gato-tts-gl

## Resumen

gato-tts-gl es un modelo de síntesis de voz (text-to-speech) para gallego desarrollado por el usuario espetro, publicado en Hugging Face el 27 de diciembre de 2026. Se trata de un ajuste fino del modelo KittenML/kitten-tts-2-pico (un TTS en español) adaptado al gallego mediante 5.000 pasos de entrenamiento sobre 16,2 horas de audio del corpus CRPIH_UVigo-GL-Voices. El resultado se distribuye en formato ONNX con un peso de tan solo 5,1 MB, pensado para ejecución en CPU y despliegue en dispositivo.

El modelo resuelve la necesidad de voz sintética en gallego, una lengua con escasos recursos TTS open source disponibles, ofreciendo dos voces (`female` y `male`) a 24 kHz. Es relevante ahora porque demuestra que es posible adaptar un TTS base a una lengua minoritaria con un presupuesto de cómputo mínimo, aunque el propio autor lo describe explícitamente como un "checkpoint temprano de referencia para mejorar, no un producto acabado".

La ficha se completa con las especificaciones disponibles en la model card y la información de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX derivado de Kitten TTS 2 Pico) |
| Parametros totales | no disponible (tamano del fichero de pesos: 5,1 MB) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | almacenamiento en 8 bits con empaquetado adicional del resto de pesos |
| Idiomas soportados | gallego (gl) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), con módulo G2P en Python sin dependencias |
| Frecuencia de muestreo | 24 kHz |
| Voces | 2 (`female` y `male`) |
| Modelo base | KittenML/kitten-tts-2-pico |
| Libreria | onnx |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni la del ajuste; únicamente indica que `model.onnx` recibe números de fonema como entrada (no texto) y que el módulo `g2p/` convierte texto en fonemas mediante reglas escritas a mano y sin dependencias. El modelo se almacena en 8 bits con el resto de pesos empaquetado de forma más compacta, lo que explica el tamaño de 5,1 MB.

El ajuste fino se realizó durante 5.000 pasos sobre 16,2 horas del corpus CRPIH_UVigo-GL-Voices (11.979 clips, 3 hablantes, licencia CC BY 4.0), mezcladas con español sintético del modelo base. El ruido de sala se eliminó de las pausas de dos hablantes (Icía e Iago) mediante DPDFNet2, dejando el habla tal como se grabó. Como el entrenamiento difuminó la parte que genera el sonido, los autores volvieron a promediar los pesos con los originales en proporción 70 % Kitten y 30 % del modelo ajustado. Las voces se obtuvieron promediando dos voces en español de Kitten: la femenina toma ritmo y melodía de la media de Sabela e Icía, y la masculina de Iago. El autor advierte de que los autores del modelo base no publican los datos con los que lo entrenaron, por lo que esa parte no puede avalarse.

## Capacidades

- Síntesis de voz en gallego a partir de texto, con conversión texto-fonema mediante reglas propias (`g2p/`).
- Dos voces diferenciadas: `female` y `male`.
- Salida de audio a 24 kHz como muestras NumPy o fichero WAV.
- Ejecución en CPU y en dispositivo (`on-device`) gracias al formato ONNX y a los 5,1 MB de peso.
- Integración simple mediante API Python (`TTS().speak(texto, voice="female")`) y CLI.
- No soporta tool calling, agentes, visión ni audio de entrada.
- No dispone de control de emoción, prosodia fine-grained ni clonación de voz.

## Casos de uso

- Lectura de noticias y contenidos en gallego: dado su tamaño de 5,1 MB y su ejecución en CPU, encaja en un sistema que transforme artículos de prensa en audio sin GPU.
- Accesibilidad web para personas con discapacidad visual: la API Python y el formato ONNX permiten generar locuciones de secciones o formularios en tiempo real en un servidor modesto.
- Dispositivos embebidos y aplicaciones móviles: el peso reducido y la ausencia de dependencias del módulo G2P (solo ONNX Runtime y NumPy) facilitan su despliegue offline en Raspberry Pi o móviles.
- Herramientas educativas de aprendizaje de gallego: la disponibilidad de dos voces permite generar ejercicios de pronunciación y dictados para alumnos.
- Locución de avisos y navegación vocal en aplicaciones de transporte o turísticas, siempre que los textos se normalicen previamente (números escritos en palabras, nombres extranjeros adaptados).
- Generación de audiolibros y pódcast de bajo coste en una lengua minoritaria, aceptando sus limitaciones actuales de calidad natural.
- Prototipado de interfaces conversacionales en gallego y base de partida para investigaciones sobre TTS en lengua gallega.

## Benchmarks y rendimiento

La model card publica una evaluación basada en la tasa de error de palabra (WER) transcribiendo la salida con Whisper large-v3-turbo sobre 100 frases en gallego. Cuanto más bajo, mejor; el propio autor advierte de que el reconocedor también comete errores, por lo que conviene comparar con la fila humana.

| WER sobre 100 frases en gallego | Valor |
|---|---|
| Grabaciones humanas | 18,2 % |
| Modelo, voz `female` | 19,0 % |
| Modelo, voz `male` | 23,4 % |

El autor aclara que las grabaciones humanas corresponden a Sabela e Icía (frases excluidas del entrenamiento) y que no hay correspondiente humano de la voz masculina. Nueve frases contenían un número de teléfono, patrón que también aparece en entrenamiento con otros números. Esta métrica mide inteligibilidad de palabras, no naturalidad de la voz; no hay valoraciones por oyentes.

## Requisitos de hardware

- VRAM estimada: 0 MB en GPU; el modelo (5,1 MB) está diseñado para ejecutarse en CPU.
- GPU recomendada: no necesaria; el autor indica explícitamente que "runs on CPU".
- Cabe en cualquier CPU, incluidas máquinas modestas y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (`uv run --python 3.13 --with onnxruntime --with numpy tts.py ...`), o carga directa de `model.onnx` en cualquier runtime ONNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gato-tts-gl | 5,1 MB | Gallego | ONNX | Apache-2.0 | WER 19,0 % (female) / 23,4 % (male) segun Whisper large-v3-turbo |
| KittenML/kitten-tts-2-pico | no disponible | Español (base) | no disponible | Apache-2.0 (segun metadatos del modelo en HF) | Modelo base del ajuste; arquitectura y contexto no detallados en esta informacion |
| Otros TTS open source para lenguas romances | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para una comparacion rigurosa |

## Limitaciones y advertencias

- Es un "checkpoint temprano", segun el autor, y no un producto acabado.
- Los dígitos se omiten en la síntesis; es imprescindible escribir los números como palabras.
- Los nombres y palabras extranjeras se leen como si fueran gallegas.
- La voz masculina es claramente más débil: solo disponía de aproximadamente una hora de habla para entrenar y a veces intercambia o difumina consonantes (WER 23,4 % frente a 19,0 % de la femenina).
- No hay valoración subjetiva de naturalidad por parte de oyentes.
- El modelo base no documenta sus datos de entrenamiento, así que esa parte del origen de los pesos no puede verificarse.
- La primera versión del repositorio sonaba mucho más robótica y sigue accesible en el historial.
- Riesgo de sesgo: las voces se derivan de solo tres hablantes del corpus CRPIH_UVigo-GL-Voices, por lo que la variabilidad dialectal y de registro está muy acotada.
- Licencia Apache-2.0: permite uso comercial, pero el archivo NOTICE debe consultarse para atribuir las fuentes del corpus (CC BY 4.0).

## Enlaces

- Hugging Face: https://huggingface.co/espetro/gato-tts-gl
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
- Muestras de audio (voz femenina): https://huggingface.co/espetro/gato-tts-gl/resolve/main/samples/female-1.wav
- Muestras de audio (voz masculina): https://huggingface.co/espetro/gato-tts-gl/resolve/main/samples/male-1.wav
- Corpus CRPIH_UVigo-GL-Voices: no se proporciona URL directa en la informacion disponible
- Repositorio, paper o demo adicionales: no disponible
