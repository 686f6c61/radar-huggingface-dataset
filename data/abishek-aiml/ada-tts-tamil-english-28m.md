# abishek-aiml/ada-tts-tamil-english-28m

## Resumen
ADA-TTS 28M es un sistema de síntesis de voz (text-to-speech) para tamil e inglés desarrollado por el usuario abishek-aiml. El modelo resuelve la generación de voz en local sobre hardware modesto: dos redes VITS de un solo hablante (una por idioma) de 28 millones de parámetros cada una, exportadas a ONNX en ficheros de 114 MB. Su relevancia radica en que funciona en CPU sin GPU ni PyTorch, con una velocidad aproximada de seis veces tiempo real sobre cuatro hilos de CPU, lo que lo hace viable para dispositivos de borde y aplicaciones sin aceleración dedicada.
La arquitectura, basada en VITS y entrenada a nivel de carácter a 22,05 kHz, deriva de la voz pública VITS LJSpeech de Coqui. La voz tamil se entrenó con el hablante femenino del corpus Rasa Tamil (9.246 clips verificados, 15,4 horas, seguidos de una segunda ronda sobre 6.299 clips no conversacionales), mientras que la voz inglesa se entrenó con 26,7 horas de voz sintética generada por Kokoro-82M (voz af_sarah), no con voz humana.
La versión actual alcanza una precisión comparable a Piper en tamil y a Kitten/Supertonic/Pocket TTS en inglés, quedando por detrás de Kuyil 20M en tamil y de Kokoro-82M en inglés. Es un modelo muy pequeño, con un repo de 0,2 GB, y su punto débil declarado es el habla mixta tamil-inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (red de un solo hablante por idioma), entrenada a nivel de caracter, 22,05 kHz |
| Parametros totales | 28 millones por voz (dos voces, una por idioma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (síntesis de texto a audio, no aplica ventana de contexto) |
| Tipos de cuantizacion | ONNX (fichero de 114 MB por voz); no se indican cuantizaciones adicionales |
| Idiomas soportados | tamil (ta) e inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX |
| Tamano del repo | 0,2 GB |
| Muestreo | 22,05 kHz |
| Tarea (pipeline) | text-to-speech |

## Arquitectura y entrenamiento
El modelo emplea VITS, un codificador-decodificador generativo de extremo a extremo con alineamiento monotónico, entrenado sobre caracteres en lugar de fonemas y con salida a 22,05 kHz. Se trata de dos redes independientes de un solo hablante, una para tamil y otra para inglés, cada una con 28 millones de parámetros y exportada a ONNX (114 MB por fichero). Ambas parten de la voz VITS LJSpeech de Coqui. La voz se selecciona automáticamente según el sistema de escritura del texto de entrada, y los números, importes en rupias, horas y números de teléfono se convierten a palabras.

Los datos de tamil proceden del hablante femenino de Rasa Tamil: primera ronda sobre 9.246 clips verificados (15,4 horas) y segunda ronda sobre los 6.299 de ellos que no son conversación casual; la lista de clips está en el dataset ada-tts-tamil-english-train. Los datos de inglés consisten en 26,7 horas de voz sintética generada por Kokoro-82M (voz af_sarah), entrenada sobre las frases de LJSpeech y 9.000 frases cotidianas procedentes de Taskmaster; la voz inglesa aprendió por tanto de una voz sintética, no de una persona. Los checkpoints se seleccionaron sobre frases de desarrollo separadas y las frases de test se puntuaron una única vez al final.

## Capacidades
- Síntesis de voz en tamil e inglés con una voz femenina por idioma.
- Funcionamiento en CPU sin GPU ni PyTorch (ONNX Runtime).
- Velocidad aproximada de seis veces tiempo real sobre cuatro hilos de CPU.
- Normalización de números, importes en rupias, horas y números de teléfono a palabras habladas.
- Selección automática de voz en función del sistema de escritura del texto.
- Procesamiento de palabras en inglés dentro de una frase tamil (aunque con limitaciones, ver más abajo).
- Despliegue en línea de comandos (`ada-tts`) y mediante Python (`ada.tts.Speaker`).
- No se indican capacidades de clonación de voz, control de emociones, tool calling ni agentes.

## Casos de uso
- Asistentes de voz en dispositivos sin GPU: el modelo funciona en CPU a aproximadamente seis veces tiempo real, por lo que puede integrarse en Raspberry Pi, routers, televisores o sistemas embebidos que necesiten anuncios hablados sin acelerador.
- Aplicaciones de lectura en tamil: para interfaces de lectura de noticias, correos o mensajes en tamil, el modelo ofrece una calidad comparable a Piper según las pruebas del autor, con un fichero ONNX de 114 MB.
- Atención al cliente telefónica básica: puede generar respuestas habladas en tamil o inglés dentro de IVR y flujos de respuesta a voz, aunque su punto débil en habla mixta tamil-inglés obliga a evitar diálogos con préstamos frecuentes.
- Sistemas de accesibilidad: lectura en voz alta de texto en pantalla en equipos antiguos o de bajo coste, aprovechando que no requiere PyTorch ni GPU.
- Generación de avisos y locuciones en inglés: el modelo es adecuado para avisos estándar (estaciones, tiendas, aeropuertos) con frases sin mezcla de idiomas, por su bajo consumo y licencia permisiva.
- Prototipado rápido de TTS en investigación: las dos voces ONNX y el pipeline `ada-speech` permiten iterar en local sin infraestructura de inferencia, también como punto de partida para ajustar voces VITS.
- Contenido educativo en tamil: lectura de ejercicios, enunciados o cuentos en tamil generados dinámicamente, siempre que no haya mezcla intensiva de inglés en el texto.

## Benchmarks y rendimiento
Las métricas del autor miden la inteligibilidad (porcentaje de errores de carácter o de palabra según dos reconocedores de voz: IndicConformer para tamil y wav2vec2 para inglés), no la naturalidad. Se muestran dos cifras por celda: el primer número corresponde al reconocedor propio del autor y el segundo a uno externo. Diferencias significativas se basan en intervalos de confianza del 95% sobre las mismas frases.

Tamil (errores de carácter %, formato: reconocedor propio / reconocedor externo):

| Voz | Tamano | Frases Rasa reservadas | Frases FLORES |
|---|---|---|---|
| ADA-TTS 28M | 114 MB | 5,8 / 2,9 | 9,4 / 8,2 |
| Kuyil 5M | 16 MB | 3,5 / 2,8 | 8,6 / 7,7 |
| Kuyil 20M | 87 MB | 3,3 / 2,4 | 8,4 / 7,7 |
| Piper Rasa, masculina | 63 MB | 6,1 / 3,2 | 10,0 / 8,4 |
| Piper Rasa, femenina | 63 MB | 7,6 / 3,4 | 9,7 / 8,3 |
| Grabaciones reales | — | 5,8 / 2,7 | no grabado |

Inglés (errores de palabra %, los números cuentan como correctos):

| Voz | Tamano | Frases LJSpeech reservadas | Frases FLORES |
|---|---|---|---|
| ADA-TTS 28M | 114 MB | 4,8 / 3,2 | 8,6 / 13,5 |
| Kokoro 82M (su profesor) | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Piper, lessac | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Resumen de las comparaciones del autor: en tamil, ADA-TTS 28M es más claro que Piper femenina en 2 de 4 comprobaciones y que Piper masculina en 1 de 4, con Kuyil 5M y Kuyil 20M significativamente más claros (3 de 4 y 4 de 4 respectivamente). En inglés, supera a Piper en 2 de 4 comprobaciones, mientras que Kitten, Supertonic y Pocket TTS lo superan en 2 de 4, y Kokoro lo supera en 4 de 4. Los resultados por frase están en el dataset ada-tts-tamil-english-bench.

## Requisitos de hardware
- VRAM estimada: 0 MB; el modelo se ejecuta en CPU con ONNX Runtime y ficheros de 114 MB por voz.
- GPU recomendadas: no se requiere ninguna; no se publican datos de ejecución en GPU.
- Idoneidad en GPU de consumo: no aplica, al ser un modelo diseñado para CPU; no se indica cuantización adicional.
- Opciones de despliegue: ONNX Runtime a través del paquete `ada-speech` (pip install -U "ada-speech[tts]"), descarga con `hf download` y ejecución mediante CLI `ada-tts` o API Python `ada.tts.Speaker`. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplicables a TTS).
- Latencia y throughput: aproximadamente 6 veces más rápido que tiempo real sobre 4 hilos de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Arquitectura | Licencia | Resultados ingleses (LJSpeech / FLORES) | Resultados tamil (Rasa / FLORES) |
|---|---|---|---|---|---|---|
| ADA-TTS 28M | 114 MB/voz | ta, en | VITS ONNX | CC BY 4.0 | 4,8 / 3,2 y 8,6 / 13,5 | 5,8 / 2,9 y 9,4 / 8,2 |
| Piper (Rasa, lessac) | 63 MB | ta, en | VITS | no disponible | 5,8 / 3,6 y 8,4 / 13,8 | 7,6 / 3,4 y 9,7 / 8,3 |
| Kokoro 82M | 327 MB | en (principalmente) | TTS neuronal | no disponible | 4,4 / 2,6 y 6,5 / 11,6 | no disponible |
| Kuyil 5M / 20M | 16 / 87 MB | ta | TTS neuronal | no disponible | no disponible | 3,5 / 2,8 y 8,6 / 7,7 (5M); 3,3 / 2,4 y 8,4 / 7,7 (20M) |

## Limitaciones y advertencias
- El habla mixta tamil-inglés es un punto débil declarado: en 57 de 100 frases cortas cotidianas todos los términos ingleses comprobados se reconocieron, frente a 75 de Kuyil 5M; palabras cortas como "charge", "late" o "file" se difuminan.
- Solo hay una voz femenina por idioma y no se documenta control de estilo o prosodia; la model card queda cortada en la sección de límites, por lo que pueden faltar advertencias adicionales.
- La voz inglesa se entrenó con datos sintéticos de Kokoro-82M, no con voz humana, lo que puede heredar limitaciones y artefactos del modelo profesor.
- El autor advierte de que los resultados de tamil con Piper y Rasa no son totalmente justos porque sus voces aprendieron del mismo corpus; la columna FLORES es la más fiable.
- Riesgo de artefactos en palabras raras o números atípicos; no se documenta evaluación de naturalidad (MOS) ni de sesgos.
- Licencia CC BY 4.0: permite uso comercial con atribución; no se especifican restricciones adicionales.
- La salida a 22,05 kHz puede ser insuficiente para aplicaciones de audio de alta fidelidad (música, doblaje profesional).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/abishek-aiml/ada-tts-tamil-english-28m
- Demo en Space: https://huggingface.co/spaces/abishek-aiml/ada-playground
- Paquete PyPI: https://pypi.org/project/ada-speech/
- Dataset de evaluación: https://huggingface.co/datasets/abishek-aiml/ada-tts-tamil-english-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-tts-tamil-english-train
- Dataset base Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Versión inglesa 4.5M: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
