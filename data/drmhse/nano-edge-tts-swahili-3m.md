# drmhse/nano-edge-tts-swahili-3M

## Resumen

nano-edge-tts-swahili-3M es un modelo de síntesis de voz (text-to-speech) para suajili desarrollado por el usuario drmhse en Hugging Face. Con solo 3,25 millones de parámetros, el modelo está disenado para funcionar en una única hebra de CPU a aproximadamente 180 veces la velocidad de tiempo real, sin necesidad de GPU. Se distribuye como grafos ONNX (sin requerir PyTorch) y también como pesos de PyTorch, con un tamano de descarga de 20 MB en ONNX y 15 MB en PyTorch.

El modelo resuelve el problema de la síntesis de voz en suajili de bajo coste computacional, ofreciendo dos voces (f6 femenina y m8 masculina) con salida mono a 24 kHz. La versión 2.0 se entrenó con grabaciones de estudio de lectores suajili y se compara favorablemente con facebook/mms-tts-swh, el modelo TTS abierto más utilizado para suajili. Su relevancia actual radica en que permite desplegar TTS de calidad en dispositivos de borde, móviles o entornos sin GPU, con una licencia CC-BY-SA-4.0 que permite uso comercial con atribución, a diferencia de la licencia CC-BY-NC-4.0 de MMS-TTS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de texto (2,52M parámetros) que predice espectro, sonoridad, tono, volumen y timing a 80 fps; renderizador (0,73M) que convierte esos fotogramas en audio mediante tren de pulsos y fuente de ruido |
| Parámetros totales | 3,25M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en ONNX y PyTorch sin cuantización explícita documentada) |
| Idiomas soportados | Suajili (sw) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (20 MB) y PyTorch safetensors (15 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en dos etapas: una red de texto de 2,52M parámetros que predice fotogramas de espectro, sonoridad, tono, volumen y timing a 80 fotogramas por segundo, y un renderizador de 0,73M parámetros que transforma esos fotogramas en audio mediante la conformación de un tren de pulsos y una fuente de ruido. Ninguna red se ejecuta a la frecuencia de muestreo del audio, lo que explica su eficiencia computacional. Los grafos ONNX no contienen muestreo aleatorio; el script `onnx_tts.py` suministra el ruido y muestra la secuencia completa de llamadas, lo que facilita el portado a cualquier runtime ONNX (móvil, web, C++).

La versión 2.0 se entrenó con grabaciones de estudio de lectores suajili y reproduce las voces de los hablantes 6 y 8 de WaxalNLP (dataset google/WaxalNLP). El modelo incluye un frontend de normalización de texto (`sw_frontend.py`) que convierte números, dinero, porcentajes, unidades, horas (en formato de hora suajili), títulos, abreviaturas, acrónimos y palabras en inglés a texto listo para síntesis. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en suajili con dos voces: f6 (femenina) y m8 (masculina).
- Salida de audio mono a 24 kHz en formato float32.
- Normalización de texto integrada: números, dinero, porcentajes, unidades, horas en formato suajili, títulos, abreviaturas, acrónimos y palabras en inglés.
- Ejecución en CPU sin GPU: 180 veces más rápido que tiempo real en una hebra de CPU.
- Compatibilidad con ONNX Runtime y PyTorch.
- Portabilidad a cualquier runtime ONNX (móvil, web, C++).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- **Atención al cliente automatizada en suajili**: el modelo puede generar respuestas de voz para sistemas de atención telefónica o chatbots de voz en suajili, con latencia de 31 ms por frase de 6 segundos, lo que permite interacciones en tiempo real sin GPU.
- **Lectura de noticias y contenido en suajili**: integrado en pipelines de generación de audio para portales de noticias o aplicaciones de lectura, gracias a su normalización de texto que convierte horas, cifras y unidades a formato hablado en suajili.
- **Accesibilidad para personas con discapacidad visual**: el modelo puede leer en voz alta contenido en suajili en dispositivos de bajo coste (móviles, Raspberry Pi) sin necesidad de GPU, con 0,34 GB de memoria pico.
- **Sistemas de navegación y anuncios públicos**: generación de avisos de voz en tiempo real para transporte público o aeropuertos en países de habla suajili, aprovechando su velocidad de 180× tiempo real en CPU.
- **Integración en aplicaciones móviles offline**: al distribuirse como ONNX de 20 MB y no requerir PyTorch, puede embeberse en aplicaciones Android o iOS para TTS offline en suajili.
- **Generación de audiolibros y material educativo**: el modelo puede narrar textos largos en suajili con dos voces distintas, aunque las pausas dependen únicamente de la puntuación.
- **Prototipado rápido de interfaces de voz**: para desarrolladores que necesitan un TTS en suajili sin infraestructura GPU, con carga en 0,2 s y 0,34 GB de memoria pico.

## Benchmarks y rendimiento

| Métrica | nano-edge-tts-swahili-3M | facebook/mms-tts-swh |
|---|---|---|
| Licencia | CC-BY-SA-4.0 (uso comercial con atribución) | CC-BY-NC-4.0 (no comercial) |
| Descarga | 20 MB (ONNX) | 145 MB |
| Memoria pico | 0,34 GB | 2,24 GB |
| Tiempo de carga | 0,2 s | 5,7 s |
| Latencia, frase de 6 s | 31 ms | 627 ms |
| Velocidad, 1 hebra CPU | 180× tiempo real | 8× tiempo real |
| Voces | 2 (femenina, masculina) | 1 |
| Inteligibilidad, FLEURS (WER / CER) | f6 7,1 % / 1,4 % · m8 8,4 % / 1,7 % | 15,7 % / 3,3 % |
| Inteligibilidad, Common Voice (WER / CER) | f6 9,9 % / 2,0 % · m8 11,0 % / 2,1 % | 17,8 % / 3,5 % |
| Naturalidad, UTMOS (FLEURS) | f6 3,24 · m8 3,55 | 2,59 |
| Normalización de texto | números, dinero, horas, unidades, acrónimos, palabras en inglés | ninguna |

Notas de los benchmarks: la inteligibilidad se midió haciendo que cada sistema leyera las 406 frases de test de FLEURS en suajili sin dígitos y 500 frases aleatorias de Common Voice 17 sin dígitos; MMS-1b-all transcribió el resultado. Las grabaciones humanas obtienen 13,5 % / 3,1 % (FLEURS) y 22,6 % / 7,0 % (Common Voice) en la misma medida. UTMOS está entrenado con voz en inglés y es solo una medida relativa. Velocidad, latencia y memoria se midieron en una hebra de CPU de un portátil Apple Silicon, con ONNX Runtime para este modelo y transformers para MMS-TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; memoria pico de 0,34 GB en CPU.
- GPU recomendadas: no aplica (el modelo está disenado para CPU).
- Cabe en cualquier CPU moderna, incluidos dispositivos de borde y móviles.
- Opciones de despliegue: ONNX Runtime (recomendado), PyTorch.
- Latencia y throughput: 31 ms por frase de 6 segundos en una hebra de CPU de Apple Silicon; 180× tiempo real; tiempo de carga de 0,2 s.
- Tamano de descarga: 20 MB (ONNX) o 15 MB (PyTorch).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nano-edge-tts-swahili-3M | 3,25M | No disponible | 7,1 % (f6) / 8,4 % (m8) | CC-BY-SA-4.0 | Hugging Face (ONNX y PyTorch) |
| facebook/mms-tts-swh | No disponible | No disponible | 15,7 % | CC-BY-NC-4.0 | Hugging Face |
| Kokoro-82M (origen de v1.1) | 82M | No disponible | No disponible | No disponible | No disponible |

El modelo supera a facebook/mms-tts-swh en inteligibilidad (WER de 7,1-8,4 % frente a 15,7 % en FLEURS), naturalidad (UTMOS de 3,24-3,55 frente a 2,59), velocidad (180× frente a 8× tiempo real), memoria (0,34 GB frente a 2,24 GB) y licencia (comercial con atribución frente a no comercial). La versión 1.1 del modelo se destiló de Kokoro-82M, pero no se dispone de datos de benchmarks de esa versión.

## Limitaciones y advertencias

- Solo dispone de dos voces adultas de lectura; no hay control de emoción ni de estilo de habla.
- Las pausas provienen únicamente de la puntuación: una frase larga sin comas se lee de un solo aliento.
- Las palabras en inglés fuera del diccionario incluido se leen con las reglas de ortografía del suajili.
- Las voces f6 y m8 corresponden a los hablantes 6 y 8 de WaxalNLP tal como el modelo los reproduce; no están avaladas por los hablantes ni por los proveedores del dataset.
- La licencia CC-BY-SA-4.0 permite uso comercial con atribución, pero exige compartir las obras derivadas bajo la misma licencia.
- UTMOS está entrenado con voz en inglés y es solo una medida relativa de naturalidad.
- No se dispone de información sobre sesgos conocidos ni sobre riesgo de alucinación (es un modelo TTS, no generativo de texto).
- No se dispone de información sobre la longitud máxima de texto de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M
- Modelo de comparación: https://huggingface.co/facebook/mms-tts-swh
- Dataset: google/WaxalNLP (referenciado en la model card)
- Muestras de audio: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/f6_habari.wav, https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/m8_habari.wav, https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/f6_nyumbani.wav, https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/m8_nyumbani.wav, https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/f6_habari_fupi.wav, https://huggingface.co/drmhse/nano-edge-tts-swahili-3M/resolve/main/samples/m8_habari_fupi.wav
