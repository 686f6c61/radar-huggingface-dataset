# Fraunhofer-IEM/kale-nano-en

## Resumen

Kale Nano English es un modelo de síntesis de voz (text-to-speech) de cuatro voces fijas en inglés, desarrollado por Fraunhofer-IEM como adaptación del modelo público Kale TTS 1 Nano de Kale Computer. Con solo 7.163.442 parámetros y 28.688.984 bytes de pesos en safetensors, se posiciona como una alternativa extremadamente ligera para generación de voz en CPU y entornos con recursos muy limitados, incluyendo despliegue en navegador mediante exportación ONNX y WebAssembly.

El modelo no es el Kale TTS 1 Nano público en inglés: parte de sus pesos, pero las voces y el audio de entrenamiento son distintos, y sigue la receta de inferencia de la adaptación alemana Kale Nano German del mismo autor. Las cuatro voces (`fresh-en-f03`, `fresh-en-f14`, `fresh-en-m03`, `fresh-en-m08`) son voces ficticias diseñadas a partir de descripciones textuales, no grabaciones ni copias de personas reales, con pronunciación General American.

La relevancia actual del modelo reside en su tamaño mínimo y su licencia Apache-2.0, que permiten integrar TTS en aplicaciones de borde, demostraciones web y pipelines donde un modelo de voz de cientos de millones de parámetros resulta inviable. A cambio, ofrece un roster cerrado de voces, sin clonación zero-shot ni control de emoción o estilo, y una interfaz de inferencia basada en planes de fonemas, no en texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador TTS derivado de Kale TTS 1 Nano (familia Kale, base StyleTTS2/Kokoro); detalles internos no disponibles |
| Parametros totales | 7.163.442 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un plan de fonemas, no texto con ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos safetensors; exportacion ONNX para CPU/WebAssembly) |
| Idiomas soportados | Ingles (pronunciacion General American) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (28.688.984 bytes); exportacion ONNX para demo de navegador |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces | 4 voces fijas: fresh-en-f03, fresh-en-f14, fresh-en-m03, fresh-en-m08 |
| Vocoder | Integrado, sin vocoder preentrenado separado |
| Hops acustico/prosodia | 600/300 muestras |
| Punto medio no sonoro | 25 Hz fijo |
| Filas de tabla de tokens | 178 |
| Semilla de ruido por defecto | 20261120 |

## Arquitectura y entrenamiento

El modelo parte de los pesos públicos de Kale TTS 1 Nano (Kale Computer, Apache-2.0) y aplica una adaptación de 48.000 pasos fijos sobre 31.916 tomas (37,15 horas de audio). La arquitectura subyacente pertenece a la familia Kale, con raíces en StyleTTS2 y Kokoro según los créditos del repositorio, e integra la generación de forma de onda sin vocoder preentrenado separado, a 24 kHz mono. La ABI de inferencia es la de Kale Nano German, no la del wrapper inglés estándar: 178 filas de tokens con la misma tabla, marcadores de acento de tiempo cero, mínimos de duración de fonemas reales, hops de 600/300 muestras y punto medio no sonoro fijo a 25 Hz.

El audio de entrenamiento se renderizó localmente con Qwen3-TTS-12Hz-1.7B-Base a partir de cuatro voces de referencia ficticias diseñadas con Qwen3-TTS VoiceDesign. El texto proviene de 10.000 frases de la colección de frases de Mozilla Common Voice (CC0-1.0, solo texto) y de frases generadas para el proyecto con un modelo de lenguaje de pesos abiertos, normalizadas con nrmlz antes de la síntesis. Para la selección de tomas se emplearon Whisper-large-v3-turbo (MIT), un alineador CTC wav2vec2 y un embedding de hablante ECAPA (Apache-2.0), usados solo para verificación y filtrado. Los objetivos de pitch se calcularon con el extractor JDC de StyleTTS2 (MIT) a partir del fork de semidark, únicamente como targets de entrenamiento. El dataset de audio no está publicado.

## Capacidades

- Síntesis de voz en inglés (General American) a 24 kHz mono con cuatro voces fijas.
- Generación de voz a partir de un plan de fonemas (`atomic_phone_ids`), no de texto libre ni de audio de referencia.
- Salida de forma de onda y duraciones por fonema en CPU.
- Exportación ONNX verificada para ejecución en CPU/WebAssembly en navegador.
- Frontend de texto en la demo de navegador: normalización con nrmlz, reglas Dizione en QuickJS y Phony para producir fonemas, mapeados a ids con la tabla de tokens de la adaptación alemana.
- Sin soporte de clonación zero-shot, audio de referencia, control de emoción o control de estilo.
- Sin tool calling, function calling ni capacidades de agente (no es un modelo de lenguaje).
- Sin capacidades multilingües más allá del inglés.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones de escritorio o móvil: el modelo cabe en 28,7 MB de pesos y puede ejecutarse en CPU, por lo que sirve para locuciones cortas generadas en el dispositivo sin depender de la nube.
- Demos web interactivas de TTS: la exportación ONNX sobre WebAssembly permite sintetizar voz en el navegador sin backend, útil para prototipos y validación de experiencia de usuario.
- Sistemas embebidos y de borde con RAM limitada: con 7,16 millones de parámetros y salida a 24 kHz, es adecuado para dispositivos donde un TTS de mayor tamaño no cabría, siempre que se acepte un roster fijo de cuatro voces.
- Accesibilidad y lectura de contenido: conversión de texto a voz para lectores de pantalla o narración de artículos, con la salvedad de que el frontend de texto puede leer mal nombres, abreviaturas y homógrafos.
- Generación de audio para pruebas y datasets sintéticos: al ser Apache-2.0 y producir habla marcada como generada por IA en los WAV exportados (metadatos RIFF INFO y XMP con `trainedAlgorithmicMedia`), encaja en la creación de material de prueba etiquetado.
- Integración en pipelines de CI/CD para verificación de regresiones de audio: las cuatro referencias nativas fijas (una por voz) y la comprobación de 68 llamadas del export ONNX permiten comparar formas de onda y duraciones de forma determinista con la semilla 20261120.
- Prototipado de asistentes por voz con voces ficticias: al no imitar a personas reales, reduce el riesgo legal en demos públicas, aunque sigue siendo necesario cumplir la cláusula de uso prohibido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha realizado ninguna prueba formal de escucha y que la comparación con un ajuste anterior y con el modelo público inglés de Kale fue informal, por un solo oyente. No hay puntuaciones de naturalidad ni de inteligibilidad.

Verificaciones de software reportadas:

| Comprobacion | Resultado |
|---|---|
| Exportacion segura de tensores | 337 de 337 tensores exactos |
| Casos de referencia nativos | 4 de 4 (uno por voz) coinciden muestra a muestra con el codigo de entrenamiento |
| Export ONNX frente a referencia | 68 llamadas (17 enunciados de 16 frases reservadas, 4 voces): duraciones y numero de muestras exactos; forma de onda dentro del 0,3 % del pico (limite 2 %) |
| Frontend de navegador frente a entrenamiento | 200 de 200 frases reservadas con simbolos de fonema, acento e ids de token identicos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 28,7 MB de pesos en safetensors, la huella de memoria es mínima y la inferencia de referencia se ejecuta en CPU.
- GPU recomendadas: no disponibles; el modelo está pensado para CPU y WebAssembly. Cualquier GPU consumer moderna (por ejemplo, RTX 4090) sería sobredimensionada para este tamaño.
- Cabe en cualquier GPU consumer y en CPU; el comportamiento con RAM mínima no está establecido según la model card.
- Opciones de despliegue: paquete de referencia `designed-voices-tts[kale]` desde el repositorio de GitHub en la revisión `24bc402df7fdb29adb07e27e4f707edd523788dc`, con `designed_tts.release.load_release(model_directory)` y `model.synthesize(atomic_phone_ids, voice)`; exportación ONNX para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. No se ha establecido el comportamiento en streaming, en Safari ni en teléfonos físicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kale Nano English (este modelo) | 7.163.442 | Plan de fonemas | Ingles | Apache-2.0 | 4 voces fijas, 24 kHz, sin clonacion |
| Kale TTS 1 Nano (KaleComputer) | No disponible | No disponible | No disponible | Apache-2.0 | Modelo base público del que parten los pesos; voces distintas |
| Kale Nano German (Fraunhofer-IEM) | No disponible | Plan de fonemas | Aleman | No disponible | Misma receta y ABI de inferencia, en alemán |
| Kokoro | No disponible | No disponible | No disponible | No disponible | Créditos en THIRD_PARTY_NOTICES; familia técnica relacionada |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Solo inglés, con pronunciación General American; no hay soporte multilingüe.
- Sin clonación zero-shot ni inferencia a partir de audio de referencia; el roster de cuatro voces es fijo.
- Sin control de emoción ni de estilo.
- El frontend de texto puede leer mal nombres, abreviaturas, palabras raras y homógrafos; una lectura incorrecta se pronuncia tal como se planifica.
- No se ha realizado ninguna prueba formal de escucha; la naturalidad e inteligibilidad no están cuantificadas y las voces suenan sintéticas según el autor.
- El dataset de entrenamiento no está publicado, lo que limita la reproducibilidad completa.
- Nadie ha escuchado los grafos exportados; el comportamiento en teléfonos físicos, Safari, streaming y RAM mínima no está establecido.
- El tamaño de los pesos excluye los activos de frontend y runtime.
- Uso prohibido: imitar la voz o identidad de personas reales, presentar el habla generada como grabación de una persona real, engañar (llamadas fraudulentas, noticias falsas, desinformación) o producir contenido ilícito, acosador, difamatorio o discriminatorio.
- Los WAV exportados por la demo llevan metadatos que los marcan como habla generada por IA (comentario RIFF INFO y entrada XMP con `trainedAlgorithmicMedia`); conviene preservarlos.
- Licencia Apache-2.0 para los pesos derivados, con obligaciones de atribución recogidas en ATTRIBUTION.md y THIRD_PARTY_NOTICES.md (Kale, Kokoro, StyleTTS2/kikiri, Paradee, Maya-1/SNAC, Qwen y créditos de entrada de texto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fraunhofer-IEM/kale-nano-en
- Modelo base: https://huggingface.co/KaleComputer/kale-tts-1-nano
- Adaptación alemana: https://huggingface.co/Fraunhofer-IEM/kale-nano-de
- Repositorio de inferencia de referencia: https://github.com/fraunhofer-iem/designed-voices-tts
- Revisión verificada del repositorio: https://github.com/fraunhofer-iem/designed-voices-tts/archive/24bc402df7fdb29adb07e27e4f707edd523788dc.tar.gz
- Fork de StyleTTS2 usado para el extractor JDC: https://github.com/semidark/StyleTTS2 (commit `b1956da84bf4a6ccc88f2440078024f1c4bfec7d`)
- StyleTTS2 original (archivos Utils/JDC): https://github.com/yl4579/StyleTTS2
