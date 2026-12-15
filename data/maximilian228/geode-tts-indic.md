# Maximilian228/Geode-TTS-Indic

## Resumen

Geode-TTS-Indic es un paquete de siete modelos de síntesis de voz (text-to-speech) para idiomas índicos —bengalí, guyaratí, canarés, maratí, panyabí, tamil y telugu— publicado por el usuario Maximilian228 y utilizado por la aplicación Geode. No es un modelo entrenado desde cero, sino una conversión de los modelos "indic-tiny-tts" de Sulabh Katiyar a los formatos ONNX que consume el runtime Matcha de sherpa-onnx (versión 2.0.1 o superior), de modo que puedan ejecutarse en dispositivo sin código nativo adicional.

Cada idioma incluye un modelo acústico de 36 MB en fp32 con dos voces (femenina y masculina, seleccionables mediante el parámetro `sid`), más un vocoder Vocos compartido de 24 kHz (54 MB en fp32, con una copia opcional int8 de 15 MB). El tamaño total del repositorio es de aproximadamente 0,3 GB. El modelo acústico integra en un único grafo el codificador de texto, el predictor de duraciones y un decodificador de flow-matching de 4 pasos, lo que lo hace adecuado para despliegue en móvil y dispositivos con recursos limitados.

La relevancia actual radica en que cubre siete idiomas de la India con un pipeline ligero, offline y sin dependencia de G2P ni eSpeak, bajo licencia CC-BY-4.0, y con métricas de error de caracteres (CER) en pruebas de ida y vuelta comparables a las grabaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (codificador de texto + predictor de duraciones + decodificador flow-matching de 4 pasos) con vocoder Vocos de 24 kHz |
| Parametros totales | No disponible (modelo acustico de 36 MB en fp32; vocoder de 54 MB en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; la entrada es texto a nivel de caracter) |
| Tipos de cuantizacion | fp32 (por defecto) e int8 opcional para el vocoder (`vocos.int8.onnx`, 15 MB) |
| Idiomas soportados | bn (bengalí), gu (guyaratí), kn (canarés), mr (maratí), pa (panyabí), ta (tamil), te (telugu) |
| Licencia | CC-BY-4.0 (modelos acusticos); vocoder MIT |
| Formato de pesos | ONNX (compatible con sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo acústico sigue la arquitectura Matcha-TTS: un codificador de texto, un predictor de duraciones y un decodificador de flow-matching con 4 pasos de Euler. En la conversión, el bucle de Euler se desenrolla y se pliegan en el grafo el vector de hablante, el identificador de idioma y el de estilo, de modo que el archivo `model.onnx` expone las entradas de sherpa-onnx `x, x_length, noise_scale, length_scale, sid`. El vocoder es Vocos de 24 kHz (`charactr/vocos-mel-24khz`, MIT), con las salidas renombradas a `mag, x, y` para sherpa-onnx.

Los pesos no se reentrenaron ni modificaron: la conversión consistió únicamente en trazar los pesos PyTorch originales al formato Matcha de sherpa-onnx y renombrar las salidas del grafo Vocos. Los modelos fuente fueron entrenados por Sulabh Katiyar sobre el conjunto de datos Rasa de AI4Bharat (CC-BY-4.0), descrito en el artículo *Rasa: Building Expressive Speech Synthesis Systems for Indian Languages in Low-resource Settings* (INTERSPEECH 2024). No se dispone de información sobre el número de tokens, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas índicos: bengalí, guyaratí, canarés, maratí, panyabí, tamil y telugu.
- Dos voces por idioma: femenina (`sid` 0) y masculina (`sid` 1).
- Funcionamiento completamente offline y en dispositivo mediante el runtime Matcha de sherpa-onnx.
- Entrada de texto a nivel de carácter (`GenerationConfig.tokens`), con normalización previa (Unicode NFC y expansión de números en el idioma) mediante `indic_tiny_tts/textnorm` (MIT); no requiere G2P ni eSpeak.
- Vocoder compartido entre los siete idiomas, con opción int8 para reducir el tamaño a 15 MB.
- No dispone de tool calling, razonamiento multi-paso, visión ni otras capacidades fuera de la síntesis de voz.

## Casos de uso

- Lectura en voz alta de respuestas en asistentes conversacionales: la aplicación Geode integra este paquete como una de sus voces para leer respuestas en voz alta de forma offline; el modelo es adecuado por su tamaño reducido (36 MB por idioma) y su ejecución en el propio dispositivo.
- Accesibilidad en dispositivos móviles de gama baja: al ejecutarse con sherpa-onnx sin código nativo adicional y con un vocoder int8 de 15 MB, permite añadir lectura de texto a aplicaciones Android con poca memoria disponible.
- Audiolibros y noticias en idiomas índicos: la entrada por caracteres con normalización de números en el idioma permite convertir texto de noticias o artículos en audio sin infraestructura de G2P.
- Avisos y notificaciones por voz en aplicaciones regionales: siete idiomas cubiertos con voces masculina y femenina permiten localizar mensajes de voz para usuarios de distintas regiones de la India.
- Sistemas de información pública offline: al no requerir conexión ni servicios en la nube, es adecuado para terminales o aplicaciones que deben funcionar sin red en zonas con conectividad limitada.
- Pruebas y prototipos de TTS en investigación: los archivos ONNX y los tokens por carácter facilitan la integración en pipelines de evaluación con sherpa-onnx 2.0.1 y la comparación con grabaciones reales mediante ASR (por ejemplo, IndicConformer-600M).

## Benchmarks y rendimiento

La model card proporciona una prueba de ida y vuelta sobre 30 frases de FLEURS con el ASR IndicConformer-600M, comparando el CER del modelo convertido con el de las grabaciones reales:

| Idioma | CER modelo convertido | CER grabaciones reales |
|---|---|---|
| bn (bengalí) | 3,1 | 3,5 |
| gu (guyaratí) | 6,3 | 6,3 |
| kn (canarés) | 3,1 | 4,3 |
| mr (maratí) | 3,1 | 3,8 |
| pa (panyabí) | 4,8 | 5,1 |
| ta (tamil) | 8,5 | 11,9 |
| te (telugu) | 5,9 | 6,4 |

La copia int8 del vocoder presenta un CER equivalente en la prueba de ida y vuelta, pero una naturalidad ligeramente inferior (UTMOS aproximado de -0,15 respecto a fp32). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los archivos (36 MB el modelo acústico y 54 MB el vocoder fp32, o 15 MB en int8), la huella de memoria es muy reducida y apta para ejecución en CPU.
- GPU recomendadas: no se especifican; el diseño está orientado a ejecución en dispositivo (móvil) con sherpa-onnx, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, con cualquier GPU de consumo, e incluso en CPU; el tamaño total del repositorio es de 0,3 GB.
- Opciones de despliegue: sherpa-onnx 2.0.1 o superior con el runtime Matcha; los archivos son ONNX (`model.onnx`, `tokens.txt`, `vocos.onnx` o `vocos.int8.onnx`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idiomas | Tamano | Formato | Licencia |
|---|---|---|---|---|
| Geode-TTS-Indic | 7 idiomas índicos | 36 MB acústico + 54 MB vocoder (15 MB int8) | ONNX (sherpa-onnx Matcha) | CC-BY-4.0 / MIT |
| indic-tiny-tts (fuente, Sulabh Katiyar) | mismos 7 idiomas | no disponible | PyTorch | CC-BY-4.0 |
| Vocos mel 24 kHz (vocoder) | agnóstico de idioma | 54 MB fp32 | ONNX / PyTorch | MIT |

No se dispone de datos comparativos de rendimiento frente a otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado análisis de sesgos; al tratarse de modelos entrenados sobre el dataset Rasa, pueden reflejar los sesgos de hablantes y estilos presentes en ese corpus.
- Riesgo de alucinación en el sentido de errores de pronunciación o prosodia: el CER de ida y vuelta en tamil (8,5) y guyaratí (6,3) es notablemente superior al de bengalí o canarés (3,1), lo que indica mayor tasa de error en esos idiomas.
- La entrada debe pasar por el normalizador del paquete fuente (`indic_tiny_tts/textnorm`) para expandir números y aplicar Unicode NFC; sin él, la calidad puede degradarse.
- La copia int8 del vocoder reduce la naturalidad (UTMOS aproximado de -0,15) aunque mantenga el CER; no es la opción por defecto.
- Restricciones de licencia: los modelos acústicos son CC-BY-4.0, por lo que el uso comercial requiere atribución a Sulabh Katiyar y al dataset Rasa de AI4Bharat; el vocoder es MIT. Cada carpeta incluye el `LICENSE.md` del modelo fuente.
- No hay pesos reentrenados: la calidad depende íntegramente de los modelos fuente de indic-tiny-tts.
- Solo cubre siete idiomas índicos; no soporta otros idiomas ni capacidades fuera de TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-TTS-Indic
- Aplicación Geode: https://geode.tifu.xyz
- Google Play (Geode): https://play.google.com/store/apps/details?id=xyz.tifu.geode
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo fuente bengalí: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali
- Modelo fuente guyaratí: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-gujarati
- Modelo fuente canarés: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada
- Modelo fuente maratí: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi
- Modelo fuente panyabí: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-punjabi
- Modelo fuente tamil: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-tamil
- Modelo fuente telugu: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-telugu
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
