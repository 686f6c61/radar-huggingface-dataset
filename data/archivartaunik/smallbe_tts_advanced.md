# archivartaunik/SmallBE_TTS_Advanced

## Resumen

SmallBE TTS Advanced es un sistema de síntesis de voz (text-to-speech) para el idioma bielorruso, desarrollado por el usuario independiente archivartaunik y publicado en Hugging Face bajo el identificador archivartaunik/SmallBE_TTS_Advanced. El modelo convierte texto bielorruso en audio de 24 kHz con dos voces predefinidas (MALE1 y FEMALE1), e integra en un único paquete ONNX la red acústica y el vocoder neuronal, además de un front-end fonético completamente offline (BelG2P + StressML) para la conversión grafema-fonema y la asignación de acentos.

La relevancia del modelo radica en su tamaño extremadamente compacto: 4,54 M de parámetros en la red acústica y 2,22 M en el vocoder, con un repositorio total de unos 0,1 GB y variantes ONNX de 28 MB y 18,8 MB. Esto permite ejecución en CPU, navegador o dispositivos móviles sin conexión, algo poco habitual en TTS neuronales. Está construido sobre la arquitectura tiny-voca-it (licencia Apache-2.0) y se distribuye con licencia CC BY-NC 4.0, lo que restringe el uso comercial.

El modelo forma parte de un ecosistema más amplio (extensión de Chrome, aplicación Android y demo en Spaces) y se posiciona como una solución práctica para aplicaciones de accesibilidad y lectura en bielorruso. Su pipeline es text-to-speech y su librería de referencia es onnxruntime, lo que facilita el despliegue ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca-it (red acústica + vocoder neuronal integrado en ONNX); variante DSP source-filter alternativa |
| Parametros totales | 6,77 M (4,54 M red acústica + 2,22 M vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_tokens = 512 símbolos; max_frames = 3000 (≈ 32 s por frase) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y checkpoints PyTorch sin cuantización declarada) |
| Idiomas soportados | bielorruso (be) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial); arquitectura tiny-voca-it bajo Apache-2.0 |
| Formato de pesos | ONNX (tiny-voca-be-vocoder.onnx ~28,0 MB; tiny-voca-be-dsp.onnx ~18,8 MB) y PyTorch (best_inference.pt ~18,2 MB; vocoder.pt ~8,9 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca-it, un diseño compacto de TTS neuronal que combina una red acústica y un vocoder. La red acústica cuenta con 4.543.051 parámetros y fue entrenada hasta el paso 42.000 con EMA de 0,999. El vocoder neuronal tiene 2.224.578 parámetros y se entrenó hasta el paso 60.000 mediante destilación a partir de charactr/vocos-mel-24khz. La salida es audio crudo a 24.000 Hz con hop de 256 muestras, y el modelo predice además las duraciones de cada token en frames.

El front-end fonético es totalmente offline: BelG2P 1.1.0-SNAPSHOT (compilado a TeaVM/JS) realiza la conversión texto-IPA, con diccionarios de acentos GrammarDB, normalización de números y un modelo neuronal de acentuación StressML (models/stress-ml.onnx). El alfabeto consta de 106 símbolos (fonemas IPA, puntuación y tokens especiales). La entrada ONNX incluye tensores de tokens, acento (0 sin acento, 1 principal, 2 secundario), índice de voz, velocidad, pitch_shift y pitch_range; las salidas son audio y duraciones. Existe una variante DSP con vocoder source-filter más ligera (18,8 MB) para entornos con menos recursos.

## Capacidades

- Síntesis de voz en bielorruso a 24 kHz con dos voces: MALE1 (índice 0) y FEMALE1 (índice 1).
- Conversión grafema-fonema (G2P) offline mediante BelG2P, con normalización de números y acentuación neuronal (StressML).
- Control de velocidad del habla (speed), desplazamiento de tono (pitch_shift, ±0,058 ≈ ±1 semitono) y rango de entonación (pitch_range).
- Procesamiento de frases de hasta 512 tokens (≈ 32 s); el texto largo se divide automáticamente en frases.
- Predicción de duraciones por token, útil para alineamiento y control temporal.
- Ejecución 100% offline en Python (onnxruntime), Node.js v22+ y navegador (onnxruntime-web WASM).
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente TTS.

## Casos de uso

- Lectura por voz de contenido web en bielorruso: la extensión de Chrome oficial demuestra el uso del modelo para leer páginas en tiempo real, aprovechando su tamaño reducido y su ejecución offline.
- Aplicaciones móviles de accesibilidad: la app Android publicada integra el modelo para convertir texto en voz en dispositivos de gama baja, sin depender de la nube.
- Sistemas de navegación y anuncios por voz embebidos: el modelo cabe en 28 MB y puede ejecutarse en CPU, lo que permite integrarlo en dispositivos empotrados con recursos limitados.
- Audiolibros y locuciones de contenido breve: con frases de hasta 32 s y control de velocidad y tono, es adecuado para generar narraciones de párrafos o artículos.
- Aprendizaje de idiomas: la salida IPA y el control de acento permiten crear ejercicios de pronunciación y comparación de fonemas bielorrusos.
- Investigación en TTS de bajos recursos: sirve como referencia reproducible para experimentos con arquitecturas compactas y vocoders destilados en lenguas minoritarias.
- Integración en pipelines de accesibilidad para administraciones públicas: al ser offline, evita el envío de texto a servicios externos, lo que ayuda al cumplimiento de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo es lo bastante pequeño para ejecutarse en CPU. En GPU, la huella es inferior a 1 GB incluso con overhead de runtime.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada pueden ejecutar la inferencia, aunque el diseño está orientado a CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU y navegador (WASM).
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (navegador), Node.js v22+ mediante speak_local.mjs, y checkpoints PyTorch con best_inference.pt y vocoder.pt.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmallBE TTS Advanced | 6,77 M | 512 tokens; audio 24 kHz, frases de ~32 s | bielorruso | CC BY-NC 4.0 | Hugging Face, Chrome, Android |
| tiny-voca-it (arquitectura base) | no disponible | no disponible | italiano (por el nombre del proyecto) | Apache-2.0 | GitHub |
| charactr/vocos-mel-24khz (vocoder de referencia) | no disponible | mel 24 kHz | multilingüe (vocoder) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial de los pesos; para uso comercial sería necesario contactar con el autor o sustituir el modelo.
- Solo soporta bielorruso; no es multilingüe y no acepta texto en otros idiomas.
- Dos voces fijas (MALE1 y FEMALE1); no hay clonación de voz ni voces adicionales.
- Límite de 512 tokens y ~32 s por frase; textos largos requieren segmentación automática, lo que puede afectar a la prosodia entre frases.
- Riesgo de errores de pronunciación en palabras fuera del diccionario o con acentuación ambigua; el componente StressML es una red pequeña y puede fallar en casos atípicos.
- Posible alucinación acústica o artefactos en el audio en entradas ruidosas o mal normalizadas.
- No se han publicado evaluaciones formales (MOS, WER) en la información disponible, por lo que la calidad subjetiva no está cuantificada.
- La arquitectura base tiny-voca-it es Apache-2.0, pero los pesos derivados quedan bajo CC BY-NC 4.0; conviene revisar ambas licencias antes de redistribuir.
- El repositorio tiene pocas descargas (55) y ningún like, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/archivartaunik/SmallBE_TTS_Advanced
- Demo interactiva (Space): https://huggingface.co/spaces/archivartaunik/Small_BE_TTS
- Extensión de Chrome: https://chromewebstore.google.com/detail/smallbe-tts-%E2%80%94-%D0%B1%D0%B5%D0%BB%D0%B0%D1%80%D1%83%D1%81%D0%BA%D1%96-t/hoemhmelfhgilciomnnfbejnlkooaoac
- Aplicación Android: https://play.google.com/store/apps/details?id=by.smallbetts
- Versión anterior: https://huggingface.co/archivartaunik/SmallBE_TTS
- Arquitectura tiny-voca-it: https://github.com/carbogninalberto/tiny-voca-it
- Vocoder de referencia: https://huggingface.co/charactr/vocos-mel-24khz
- Apoyo al proyecto: https://buymeacoffee.com/tuteishygpt
