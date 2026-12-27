# espetro/gato-tts-gl

## Resumen

gato-tts-gl es un modelo de síntesis de voz (text-to-speech) en gallego desarrollado por el usuario espetro, obtenido mediante ajuste fino del modelo español Kitten TTS 2 Pico de KittenML. El modelo ocupa 5,1 MB y está diseñado para ejecutarse en CPU en dispositivos locales, lo que lo hace adecuado para aplicaciones on-device sin necesidad de GPU.

Se trata de un checkpoint temprano, descrito por su autor como una referencia sobre la que mejorar y no como un producto terminado. Ofrece dos voces, `female` y `male`, a 24 kHz, y genera audio a partir de fonemas, no de texto directo: el repositorio incluye un módulo `g2p/` con reglas escritas a mano que convierte texto en fonemas sin dependencias externas. El problema que aborda es la escasez de modelos TTS ligeros y ejecutables en local para gallego, un idioma con pocos recursos en el ecosistema open source.

La relevancia actual reside en su tamaño reducido (5,1 MB), su licencia Apache-2.0 y su capacidad de inferencia en CPU con ONNX Runtime, lo que facilita su integración en aplicaciones de escritorio, móviles o sistemas embebidos. La información disponible no detalla la arquitectura interna ni el número de parámetros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: KittenML/kitten-tts-2-pico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8 bits con partes empaquetadas (segun la model card) |
| Idiomas soportados | gallego (gl); entrenado con mezcla de español sintetico del modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (tipo de red, capas, mecanismos de atención). Se sabe que deriva de KittenML/kitten-tts-2-pico, un modelo TTS en español, y que la salida es audio a 24 kHz. El módulo de conversión texto-a-fonemas (`g2p/`) utiliza reglas escritas a mano sin dependencias externas, y `model.onnx` recibe números de fonema en lugar de texto.

El ajuste fino se realizó durante 5.000 pasos sobre 16,2 horas del corpus CRPIH_UVigo-GL-Voices (11.979 clips, 3 hablantes, licencia CC BY 4.0), mezclado con español sintético generado por el modelo base. El ruido de sala en las pausas de dos hablantes (Icía e Iago) se eliminó con DPDFNet2, dejando el habla tal como se grabó. La voz femenina es una media de dos hablantes; la masculina proviene de un único hablante (Iago) con aproximadamente una hora de audio. No se detallan técnicas de RLHF, DPO ni innovaciones como decodificación especulativa.

## Capacidades

- Síntesis de voz en gallego a 24 kHz.
- Dos voces seleccionables: `female` y `male`.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Conversión de texto a fonemas mediante reglas propias (`g2p/`), sin dependencias externas.
- Interfaz de uso simple: función `TTS().speak()` que devuelve muestras numpy a 24 kHz.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada, ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del gallego; el español se usó solo como mezcla durante el entrenamiento.

## Casos de uso

- **Lectura de textos en gallego en aplicaciones de escritorio**: integración del modelo ONNX en un lector de pantalla o asistente local que convierta texto en audio sin conexión, aprovechando su tamaño de 5,1 MB y ejecución en CPU.
- **Aplicaciones móviles o embebidas con TTS en gallego**: despliegue on-device en dispositivos con recursos limitados donde no hay GPU disponible, usando la voz `female` por su mejor calidad medida.
- **Síntesis de avisos y notificaciones habladas**: generación de mensajes de voz cortos en gallego para sistemas de megafonía, accesibilidad o interfaces de voz locales.
- **Generación de audiolibros o contenido educativo en gallego**: conversión por lotes de texto a audio como base inicial, con revisión humana posterior por las limitaciones conocidas (dígitos omitidos, nombres extranjeros mal pronunciados).
- **Prototipos de asistentes de voz en gallego**: uso como componente TTS de referencia en pipelines experimentales de reconocimiento y síntesis de voz, con la advertencia de que es un checkpoint temprano.
- **Investigación en TTS de bajos recursos**: punto de partida reproducible para experimentos de ajuste fino o mejora de voces en gallego, al estar disponible el corpus, la licencia y el procedimiento de entrenamiento.

## Benchmarks y rendimiento

| 100 frases en gallego | Tasa de error de palabra (WER) |
|---|---|
| Grabaciones humanas | 18,2% |
| Este modelo, voz `female` | 19,3% |
| Este modelo, voz `male` | 25,7% |

Datos medidos con el reconocedor Whisper large-v3-turbo sobre 100 frases en gallego excluidas del entrenamiento. Las grabaciones humanas provienen de Sabela e Icía, las dos voces femeninas del entrenamiento, por lo que la comparación directa con la voz masculina no tiene contrapartida humana. Nueve frases contienen un número de teléfono, patrón que también aparece en entrenamiento con otros números. La métrica mide inteligibilidad, no naturalidad; no hay valoraciones subjetivas de oyentes.

## Requisitos de hardware

- Inferencia en CPU; no se especifica VRAM porque el modelo está diseñado para ejecutarse sin GPU.
- Tamaño del modelo: 5,1 MB, lo que permite su despliegue en dispositivos de muy baja memoria.
- Compatible con cualquier equipo con ONNX Runtime y numpy; no requiere GPU dedicada.
- Despliegue mediante `onnxruntime` en Python 3.13, según el ejemplo de la model card.
- Latencia y throughput no disponibles en la información proporcionada.
- No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gato-tts-gl | no disponible (5,1 MB en ONNX) | no disponible | WER 19,3% (female) / 25,7% (male) en gallego | Apache-2.0 | Hugging Face |
| KittenML/kitten-tts-2-pico | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Otros TTS en gallego | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos TTS alternativos en gallego para una comparación rigurosa.

## Limitaciones y advertencias

- Los dígitos se omiten en la síntesis; es necesario escribir los números como palabras.
- Los nombres y palabras extranjeras se pronuncian como si fueran gallegas.
- La voz masculina es claramente más débil que la femenina: dispuso de aproximadamente una hora de audio y a veces intercambia o difumina consonantes.
- Es un checkpoint temprano, no un producto terminado; el propio autor lo describe como referencia para mejorar.
- La métrica de calidad mide inteligibilidad con un reconocedor que comete sus propios errores; no hay evaluación de naturalidad por oyentes.
- Los autores del modelo base no documentan con qué datos se entrenó, por lo que no se puede avalar esa parte.
- Riesgo de sesgos y alucinación no evaluado en la información disponible.
- Licencia Apache-2.0: se debe revisar el archivo `NOTICE` para las fuentes y atribuciones; el corpus de entrenamiento es CC BY 4.0.
- Uso comercial permitido por la licencia Apache-2.0, sujeto a las condiciones de atribución del corpus y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espetro/gato-tts-gl
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
