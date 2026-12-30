# abishek-aiml/ada-tts-tamil-english

## Resumen

ADA-TTS 28M es un sistema de síntesis de voz (text-to-speech) bilingüe tamil-inglés desarrollado por el usuario abishek-aiml. Se compone de dos redes VITS independientes, una por idioma, con 28 millones de parámetros cada una, orientadas a inferencia en CPU sin necesidad de GPU ni PyTorch. El paquete completo ocupa unos 0,2 GB en el repositorio, con ficheros ONNX de 114 MB por voz.

El modelo resuelve la generación de voz en tamil y en inglés en hardware de consumo, un escenario poco cubierto por los sistemas TTS de gran tamaño. Su relevancia actual reside en que ofrece una alternativa ligera y de código abierto (CC BY 4.0) para aplicaciones en dispositivos, con una velocidad aproximada de seis veces el tiempo real usando cuatro hilos de CPU.

La voz en tamil se entrenó con datos reales del corpus Rasa Tamil de AI4Bharat (15,4 horas iniciales y una segunda fase de 6.299 clips). La voz en inglés se entrenó con 26,7 horas de audio sintético generado por Kokoro-82M (voz af_sarah), por lo que no proviene de una locutora humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (red neuronal generativa de extremo a extremo), una red por idioma, entrenada a nivel de carácter |
| Parametros totales | 28 M por voz (dos voces, una por idioma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo recibe texto, no una ventana de contexto; no se indica límite de longitud de entrada) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se detallan niveles de cuantización) |
| Idiomas soportados | Tamil (ta) e inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX |

Otros datos relevantes: frecuencia de muestreo de 22,05 kHz, ficheros ONNX de 114 MB por voz, tamaño total del repositorio de 0,2 GB, biblioteca declarada `onnx`, tarea `text-to-speech`.

## Arquitectura y entrenamiento

Cada voz es una red VITS de un único hablante, entrenada sobre caracteres en lugar de fonemas y a 22,05 kHz. Ambas parten de la voz VITS LJSpeech de código abierto de Coqui. La voz tamil se entrenó sobre la hablante femenina del corpus Rasa Tamil: primero con 9.246 clips verificados (15,4 horas) y después con 6.299 de ellos, excluyendo conversación casual. La lista de clips está publicada en el dataset `ada-tts-tamil-english-train`.

La voz inglesa se entrenó con 26,7 horas de audio sintetizado por Kokoro-82M (voz af_sarah), leyendo las frases de LJSpeech y 9.000 frases cotidianas de Taskmaster. El modelo selecciona la voz según el sistema de escritura del texto de entrada; los números, importes en rupias, horas y números de teléfono se convierten a palabras. Los checkpoints se eligieron sobre frases de desarrollo separadas y las de test se puntuaron una sola vez al final.

## Capacidades

- Síntesis de voz en tamil y en inglés con una voz femenina por idioma.
- Inferencia en CPU sin GPU ni PyTorch, con ficheros ONNX.
- Velocidad aproximada de seis veces el tiempo real con cuatro hilos de CPU.
- Normalización de texto: números, importes monetarios, horas y teléfonos leídos como palabras.
- Selección automática de voz según el sistema de escritura del texto.
- Mezcla de tamil e inglés dentro de una misma frase: las palabras inglesas las pronuncia la voz tamil (punto débil declarado por el autor).
- Integración mediante el paquete `ada-speech` (CLI `ada-tts` y API Python `Speaker.save` / `Speaker.speak`).
- No dispone de tool calling, razonamiento, visión ni capacidades de agente, al ser un modelo TTS puro.

## Casos de uso

- **Lectura en voz alta en dispositivos sin GPU**: el modelo funciona en portátiles o equipos embebidos con CPU de cuatro hilos, lo que permite integrar narración local sin depender de servicios en la nube.
- **Aplicaciones de accesibilidad en tamil**: lectura de textos, noticias o avisos para personas con discapacidad visual, con una voz que reconoce los números y horas del texto y los pronuncia correctamente.
- **Asistentes por voz para el mercado tamil**: generación de respuestas habladas en sistemas de atención al cliente o kioscos, con la ventaja de un modelo de 114 MB que cabe en imágenes de contenedor pequeñas.
- **Generalización de audio en pipelines de datos**: producción de audio docente o informativo a partir de texto, con la voza inglesa entrenada sobre Kokoro-82M, adecuada para contenidos no críticos en naturalidad.
- **Pruebas de integración en CI**: el instalado mediante `pip install "ada-speech[tts]"` permite generar ficheros WAV de verificación sin hardware especializado.
- **Síntesis de frases mixtas tamil-inglés**: el modelo admite dentro de una frase tamil palabras inglesas, útil para contenidos reales del registro coloquial tamil contemporáneo, aunque el autor advierte de que la precisión en palabras cortas es limitada (57 de 100 frases frente a 75 de Kuyil 5M).
- **Prototipado de interfaces de voz en navegador**: el playground público en Hugging Face Spaces permite probar la voz sin instalar nada.

## Benchmarks y rendimiento

El autor publica resultados basados en tasas de error de reconocedores automáticos (WER/CER), con dos reconocedores por celda: el propio y uno externo (IndicConformer para tamil, wav2vec2 para inglés). Los resultados miden inteligibilidad, no naturalidad.

**Tamil (errores de carácter, %):**

| Voz | Tamaño | Frases Rasa en test | Frases FLORES |
|---|---|---|---|
| ADA-TTS 28M | 114 MB | 5,8 / 2,9 | 9,4 / 8,2 |
| Kuyil 5M | 16 MB | 3,5 / 2,8 | 8,6 / 7,7 |
| Kuyil 20M | 87 MB | 3,3 / 2,4 | 8,4 / 7,7 |
| Piper Rasa, male | 63 MB | 6,1 / 3,2 | 10,0 / 8,4 |
| Piper Rasa, female | 63 MB | 7,6 / 3,4 | 9,7 / 8,3 |
| Grabaciones reales | — | 5,8 / 2,7 | no disponible |

**Inglés (errores de palabra, %):**

| Voz | Tamaño | Frases LJSpeech en test | Frases FLORES |
|---|---|---|---|
| ADA-TTS 28M | 114 MB | 4,8 / 3,2 | 8,6 / 13,5 |
| Kokoro 82M (su profesor) | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Piper, lessac | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Conclusiones del autor: en tamil, ADA-TTS 28M es más claro que Piper female (2 de 4 comprobaciones) y que Piper male (1 de 4), sin diferencias claras con las grabaciones reales; Kuyil 5M y Kuyil 20M resultan más claros. En inglés, supera a Piper en 2 de 4 comprobaciones, queda por detrás de Kokoro-82M en 4 de 4 y Kitten, Supertonic y Pocket TTS son más claros en 2 de 4. Para inglés aislado existe ADA-TTS 4.5M (21 MB), más claro en FLORES. El conjunto completo de frases y puntuaciones está en `abishek-aiml/ada-tts-tamil-english-bench`.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para funcionar en CPU sin GPU, con 4 hilos de CPU a unas 6 veces el tiempo real.
- VRAM: no se requiere GPU. Consumo de memoria no publicado; el modelo pesa 114 MB por voz (0,2 GB de repositorio).
- GPU recomendadas: no aplica obligatoriamente; cualquier GPU puede ejecutar ONNX Runtime, pero no se proporcionan cifras de rendimiento en GPU.
- Cabe en cualquier ordenador de consumo, incluidos portátiles sin GPU dedicada y plataformas embebidas de capacidad media.
- Despliegue: ONNX Runtime (durante el paquete `ada-speech`), CLI `ada-tts`, API Python; no se mencionan vLLM, llama.cpp ni TGI (no son aplicables a un modelo TTS).
- Latencia y throughput: ~6x tiempo real con 4 hilos de CPU. No se publican cifras de latencia absoluta ni throughput por segundo.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-TTS 28M | 114 MB por voz | tamil, inglés | No aplica | CC BY 4.0 | Hugging Face, PyPI |
| Kuyil 5M / 20M | 16 MB / 87 MB | tamil | No aplica | No disponible | No disponible en la información |
| Piper Rasa | 63 MB | tamil | No aplica | No disponible | No disponible en la información |
| Kokoro 82M | 327 MB | inglés | No aplica | No disponible | No disponible en la información |
| Piper (lessac) | 63 MB | inglés | No aplica | No disponible | No disponible en la información |

La comparación se limita a los datos de tamaño e inteligibilidad recogidos en la model card. Los detalles de licencia, distribución y arquitectura exacta de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- **Mezcla tamil-inglés**: el autor lo declara como punto débil. En 57 de 100 frases cotidianas cortas se reconocieron todas las palabras inglesas comprobadas; Kuyil 5M alcanzó 75. Palabras cortas como "charge", "late" o "file" se distorsionan.
- **Voz inglesa sintética**: se entrenó sobre audio generado por Kokoro-82M, no sobre una locutora humana; esto puede afectar a la naturalidad y a la cobertura de estilos.
- **Una sola voz por idioma** y un único ritmo de habla ("one even speaking" según la tarjeta): no hay control de prosodia, emoción ni hablante.
- **Naturalidad no medida**: los benchmarks evalúan inteligibilidad mediante ASR, no calidad perceptual; no hay MOS reportado.
- **Sesgo de test en tamil**: las voces Piper y la tamil de ADA proceden de la misma colección Rasa que las frases de test, por lo que la columna FLORES es la más fiable según el autor.
- **Alucinación y errores**: como todo TTS, puede omitir o deformar palabras en entradas largas o con caracteres inusuales; no se ofrecen datos específicos sobre manejo de texto fuera del dialecto estándar.
- **Licencia**: CC BY 4.0 permite uso comercial con atribución; es necesario acreditar al autor y mantener la licencia en redistribuciones.
- **Entorno de inferencia**: el formato ONNX requiere ONNX Runtime; no hay soporte directo en llama.cpp, vLLM ni Ollama.
- **Descargas y tracción**: 60 descargas y 0 likes a 30-12-2026; comunidad muy pequeña y validación externa escasa.

## Enlaces

- Hugging Face: https://huggingface.co/abishek-aiml/ada-tts-tamil-english
- Playground: https://huggingface.co/spaces/abishek-aiml/ada-playground
- Paquete PyPI: https://pypi.org/project/ada-speech/
- Perfil del autor: https://huggingface.co/abishek-aiml
- Licencia: https://creativecommons.org/licenses/by/4.0/
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-tts-tamil-english-train
- Dataset de benchmarks: https://huggingface.co/datasets/abishek-aiml/ada-tts-tamil-english-bench
- Dataset base Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo inglés ligero ADA-TTS 4.5M: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
- Repositorio de referencia (Coqui VITS LJSpeech): no disponible en la información proporcionada
