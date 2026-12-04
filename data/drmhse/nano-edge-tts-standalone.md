# drmhse/nano-edge-tts-standalone

## Resumen

nano-edge-tts-standalone es un modelo de síntesis de voz (text-to-speech) de tan solo 3,27 millones de parámetros, destilado a partir de Kokoro-82M por el autor independiente drmhse. Resuelve un problema muy concreto: obtener una calidad de voz cercana a Kokoro sin arrastrar su pila de software (misaki, spaCy, espeak-ng) ni ejecutar sus redes neuronales en tiempo de inferencia. El resultado es un modelo autónomo que convierte fonemas en audio con dos inversas de STFT y sin ninguna red operando a frecuencia de audio.

La arquitectura se descompone en un lado de texto (1,52 M de parámetros) que predice características, duraciones, tono y energía a partir de fonemas, etiquetas gramaticales y vector de voz, más un mapeador (0,96 M, 80 tramas/s) y un renderizador (0,79 M, 160 tramas/s) que fijan ganancias por frecuencia sobre un tren de pulsos y ruido blanco. De Kokoro solo conserva datos: el vocabulario de fonemas, las 28 voces inglesas y el front-end de texto.

Es relevante ahora por su eficiencia extrema: factor de tiempo real de 0,0050 en un solo hilo de CPU con PyTorch (28 veces más rápido que Kokoro) y 0,0045 con ONNX Runtime, con 13 MB de pesos en disco y un pico de memoria de 0,60 GB con el front-end incluido. La licencia Apache 2.0 y la reproducibilidad completa de la cadena de entrenamiento lo hacen apto para despliegue en dispositivos de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de destilación con lado de texto (features, duraciones, pitch, energía), mapeador y renderizador de ganancias espectrales sobre tren de pulsos y ruido blanco; síntesis aditiva con dos inversas de STFT |
| Parámetros totales | 3,27 M (lado de texto 1,52 M, mapeador 0,96 M, renderizador 0,79 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, procesa fonemas por frase) |
| Tipos de cuantización | No disponible (pesos de 13 MB; se distribuyen grafos ONNX además de PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El modelo es el resultado de una cadena de destilación de conocimiento desde Kokoro-82M. La versión 1 de nano-edge-tts sustituyó el decodificador de Kokoro manteniendo su lado de texto de 28,5 M de parámetros; esta versión 2 reemplaza también el lado de texto. Todo lo aprendido es nuevo: el lado de texto convierte fonemas, etiquetas de parte de la oración de sus palabras y el vector de voz en características, duraciones, tono y energía; el mapeador y el renderizador fijan ganancias por frecuencia sobre un tren de pulsos y ruido blanco, y dos inversas de STFT generan el audio. Ninguna red se ejecuta a frecuencia de audio, lo que explica el coste computacional tan bajo.

El entrenamiento se documenta de forma reproducible: el repositorio incluye cada checkpoint de la cadena con sus argumentos y registros (`chain/`), el código exacto (`code/`) y un script que va de libros públicos a estos pesos. La versión 2.2 afinó el decodificador con su post-filtro activado durante el entrenamiento, lo que corrigió el brillo excesivo en la banda de 4-8 kHz (nivel dentro de ±0,5 dB respecto a Kokoro en diez voces medidas) y redujo el grano a 160 Hz. La versión 2.3 añade `tts.stream()`, que entrega el audio por bloques mientras el resto se renderiza, y garantiza que la misma semilla produce el mismo audio en todos los dispositivos. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de "libros públicos".

## Capacidades

- Síntesis de voz en inglés a partir de texto, con 28 voces predefinidas heredadas de Kokoro.
- Generación de audio por bloques en streaming: el primer bloque de una frase de 4 s en unos 12 ms en un hilo de CPU y unos 20 ms en GPU CUDA.
- Síntesis por lotes (batched synthesis) y envoltorio para `transformers`.
- Ejecución en CPU, GPU CUDA y GPU de Apple (`device='mps'`, restaurado en 2.3).
- Reproducibilidad determinista: la misma semilla produce el mismo audio en todos los dispositivos.
- Control de prosodia mediante predicción explícita de duraciones, tono y energía.
- No soporta tool calling, agentes ni razonamiento multi-step; es un modelo puramente TTS.
- Sin capacidades de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo convierte texto en voz con 13 MB de pesos y 0,60 GB de pico de memoria, por lo que puede ejecutarse íntegramente en el dispositivo del usuario sin conexión.
- Asistentes de voz en dispositivos de borde: con un factor de tiempo real de 0,0045 en ONNX Runtime sobre un hilo de CPU, cabe en Raspberry Pi o móviles y permite respuestas habladas casi instantáneas.
- Audiolibros y pódcast generados por lotes: la síntesis por lotes y las 28 voces permiten narrar textos largos con voces consistentes y un coste de cómputo mínimo en servidores modestos.
- Sistemas de navegación y avisos por voz en tiempo real: el streaming entrega el primer bloque en unos 12 ms, adecuado para anuncios que deben sonar sin latencia perceptible.
- Pruebas automatizadas de pipelines de audio: la reproducibilidad determinista por semilla facilita tests de regresión de audio en CI/CD.
- Prototipado e investigación en TTS: la cadena de entrenamiento completa y el paper permiten reproducir y modificar el modelo desde cero con libros públicos.
- Integración en aplicaciones web o de escritorio sin dependencias pesadas: al no requerir misaki, spaCy ni espeak-ng, simplifica el empaquetado y reduce el tamaño del binario.

## Benchmarks y rendimiento

| Métrica | Kokoro-82M | nano-edge-tts v2.0 | nano-edge-tts v2.3 (este) |
|---|---|---|---|
| Parámetros aprendidos | 81,8 M | 3,27 M | 3,27 M |
| Pesos en disco | 327 MB | 13 MB | 13 MB |
| Factor de tiempo real, 1 hilo CPU, PyTorch | 0,1415 | 0,0048 (29× más rápido) | 0,0050 (28× más rápido) |
| Factor de tiempo real, 1 hilo CPU, ONNX Runtime | No disponible | No disponible | 0,0045 (31× más rápido) |
| Pico de memoria con front-end, PyTorch | 1,78 GB | 0,60 GB | 0,71 GB |
| Pico de memoria con front-end, ONNX Runtime | No disponible | No disponible | 0,60 GB |
| Errores de palabra Whisper small.en, 60 frases no vistas | 36 | 39 | 35 |
| Palabras objetivo difíciles pronunciadas, dos reconocedores, 27 voces | 81,8 % | 59,3 % | 78,9 % |
| Open TTS Leaderboard, inglés: error de palabra / UTMOS | 0,66 % / 4,51 | 0,77 % / 4,441 | 0,69 % / 4,465 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el pico de memoria con front-end es de 0,60 GB (ONNX Runtime) o 0,71 GB (PyTorch).
- GPU recomendadas: cualquier GPU CUDA moderna funciona; en GPU CUDA el primer bloque de una frase de 4 s tarda unos 20 ms. También compatible con GPU de Apple vía MPS.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; los 13 MB de pesos permiten ejecución en microcontroladores con suficiente RAM.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, envoltorio para `transformers`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS).
- Latencia y throughput: factor de tiempo real de 0,0050 (PyTorch) y 0,0045 (ONNX Runtime) en un hilo de CPU; una frase de 4 s se completa en unos 23 ms en CPU y unos 20 ms en GPU CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nano-edge-tts-standalone v2.3 | 3,27 M | No disponible | RFT 0,0050 CPU; UTMOS 4,465; WER 0,69 % | Apache 2.0 | Hugging Face |
| Kokoro-82M | 81,8 M | No disponible | RFT 0,1415 CPU; UTMOS 4,51; WER 0,66 % | Apache 2.0 | Hugging Face |
| nano-edge-tts v1 | 30,2 M | No disponible | RFT 0,0048 CPU; UTMOS 4,441; WER 0,77 % | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la propia cadena de destilación, ya que la información proporcionada no incluye datos de otros sistemas TTS comparables.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El error de palabra en el Open TTS Leaderboard (0,69 %) es ligeramente superior al de Kokoro (0,66 %), y la calidad subjetiva (UTMOS 4,465) también queda por debajo (4,51).
- La pronunciación de palabras difíciles alcanza el 78,9 %, frente al 81,8 % de Kokoro; puede fallar en términos raros, siglas o nombres propios.
- Riesgo de alucinación acústica y de errores de prosodia en frases muy largas o con puntuación atípica; no se documentan sesgos específicos más allá de los heredados de las voces de Kokoro.
- El front-end de texto está empaquetado pero no se detalla su cobertura lingüística más allá del inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de los evaluados.
- El modelo depende de las 28 voces heredadas de Kokoro; no se documenta la posibilidad de clonar voces nuevas.

## Enlaces

- [Hugging Face: drmhse/nano-edge-tts-standalone](https://huggingface.co/drmhse/nano-edge-tts-standalone)
- [Paper: Distilling Kokoro-82M into a 3.3M-Parameter Text-to-Speech Model](https://huggingface.co/drmhse/nano-edge-tts-standalone/blob/main/paper/paper.pdf)
- [Modelo base: hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- [nano-edge-tts v1](https://huggingface.co/drmhse/nano-edge-tts)
- [Open TTS Leaderboard](https://huggingface.co/spaces/hf-audio/open_tts_leaderboard)
- [Etiqueta v2.2](https://huggingface.co/drmhse/nano-edge-tts-standalone/tree/v2.2)
- [Etiqueta v2.1](https://huggingface.co/drmhse/nano-edge-tts-standalone/tree/v2.1)
- [Etiqueta v2.0](https://huggingface.co/drmhse/nano-edge-tts-standalone/tree/v2.0)
