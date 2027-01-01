# DictionLabs/tinyasr-ja-engine-coreml

## Resumen

DictionLabs/tinyasr-ja-engine-coreml es una conversión a Core ML del paquete japonés (`ja`) de TinyASR de Telegram, un modelo de reconocimiento automático del habla de tamaño reducido pensado para ejecutarse en iPhone, iPad y Mac. El modelo está orientado a ASR en japonés y se distribuye como un paquete de aproximadamente 89 MB con pesos en 4 bits, que la conversión ha expandido y reorganizado en cuatro componentes `mlmodelc`: extracción de características, codificador, predicción y joint.

La conversión distribuye el codificador en 8 bits (cómputo en 16 bits) y los otros tres modelos en coma flotante de 32 bits, sin entrenamiento adicional. No incluye la búsqueda por haz (beam search), la detección de voz ni el postprocesado de texto del runtime de Telegram. Es relevante porque permite ejecutar reconocimiento de voz en japonés de forma local en dispositivos Apple con el Neural Engine, con una ventana de hasta 15 segundos por inferencia, y porque la propia model card publica métricas concretas de error en letras (WER, 8,9 % en FLEURS) y un clip de verificación (`check.wav`) para validar el cómputo en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR de Telegram, ASR tipo streaming (componentes Features, Encoder, Prediction y Joint); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 15 s de audio por ventana (16 kHz); grabaciones largas por ventanas de ~9 s con solape de 2 s por lado |
| Tipos de cuantizacion | pesos de 4 bits en el origen (paquete `models/ja.tzf.gz`); encoder convertido a 8 bits con cómputo en 16 bits; resto de modelos en 32 bits |
| Idiomas soportados | japonés (`ja`, código 0 en el campo `language`); solo japonés medido en este repositorio |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`: Features, Encoder, Prediction, Joint) |

## Arquitectura y entrenamiento

El modelo subyacente es `TelegramMessenger/TinyASR` (revisión `0b8ad96c02`), un sistema de reconocimiento automático del habla diseñado como una cadena de componentes: extracción de características (`Features.mlmodelc`, 15 s de audio a 16 kHz como entrada), codificador (`Encoder.mlmodelc`, que emite una fila por cada 40 ms y se ejecuta en el Neural Engine), y un módulo conjunto de predicción y joint que genera el siguiente token, su probabilidad y los frames a saltar. El vocabulario tiene 4.127 tokens, con el token en blanco en el índice 4127, y el codificador recibe el idioma como número (`Japanese = 0`).

No se realizó entrenamiento durante la conversión: los pesos de 4 bits se expandieron y se convirtieron a Core ML. En cuanto a datos, la model card indica que, según Telegram, el entrenamiento se basó principalmente en YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (atribución CC BY 3.0 por fuente). No se detalla el número de tokens, el esquema de optimización (RLHF/DPO) ni técnicas de entrenamiento adicionales. La decodificación de este paquete es greedy y aplica la regla de que un token en blanco avanza al menos un frame y hasta cinco tokens pueden permanecer en el mismo frame; tampoco no se incluye la detección de voz ni la búsqueda por haz.

## Capacidades

- Reconocimiento de voz en japonés en escritura habitual, hiragana y katakana.
- Transcripción de audio de 16 kHz mono con ventanas de hasta 15 s.
- Transcripción de grabaciones largas mediante un bucle de lectura por ventanas (~9 s de audio nuevo, corte en silencio, 2 s de solape por lado) y combinación de tokens coincidentes entre ventanas.
- Decodificación greedy con salida de token, probabilidad y frames a saltar.
- Incluye un clip de verificación (`check.wav`, 9,6 s) para comprobar que el dispositivo ejecuta el modelo correctamente.
- No soporta tool calling, agentes ni capacidades multilingües: el codificador exige el código de idioma y solo se midió japonés.
- No incluye búsqueda por haz, detección de voz ni terminación de texto.

## Casos de uso

- Dictado local en iOS y macOS: la app integra los cuatro modelos `mlmodelc` y transcribe hasta 15 s de voz por inferencia en el Neural Engine, sin enviar audio a servidores; requiere iOS 17 o macOS 14.
- Transcripción de grabaciones largas: dividir el audio en ventanas de unos 9 s con corte en zonas silenciosas y 2 s de solape, y unir los tokens coincidentes en tiempo para recomponer la transcripción, tal como describe la model card.
- Verificación de cómputo en producción: ejecutar `check.wav` al cargar la app y comparar con la frase esperada para detectar conversiones o dispositivos mal configurados.
- Subtitulado en diferido de contenido en japonés: procesar audio de YouTube o podcasts (el dominio de YODAS v3) por ventanas y revisar manualmente los errores, teniendo en cuenta el WER del 9,8 % medido en grabaciones de 90 s o más.
- Aplicaciones accesibles para personas sordas o con discapacidad auditiva en dispositivos Apple: transcripción en local sin conexión, con la salvedad de que debe añadirse una comprobación de voz previa por los falsos positivos en audio sin habla.
- Investigación y evaluación comparativa de ASR en japonés sobre Apple Silicon: permite reproducir las métricas de FLEURS test (100 clips, 8,9 % de error en letras) en hardware local sin acceso a GPU dedicada.

## Benchmarks y rendimiento

Las métricas publicadas son errores en letras (%) con decodificación greedy, medidas en el Neural Engine de un Mac:

| Prueba | Esta conversión (Core ML) | Runtime de Telegram, mismo paquete, greedy |
|---|---|---|
| FLEURS test, 100 clips | 8,9 | 7,3 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 9,8 | 18,4 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible. Como nota de comportamiento, en 95 clips sin habla (silencio, ruido, calle, café, metro) el modelo no generó texto en 39 de ellos y produjo unas pocas palabras en los 56 restantes.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB (~89 MB); cabe holgadamente en dispositivos Apple con Neural Engine.
- Hardware medido: Neural Engine de un Mac. No se ha probado en iPhone ni con dictado real.
- No se especifican VRAM ni requisitos de GPU dedicada; el despliegue previsto es Core ML en iOS 17 o macOS 14.
- Opciones de despliegue: Core ML (`mlmodelc`) en Apple Silicon y dispositivos Apple; no se indican vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un paquete Core ML.
- Latencia y throughput: no disponibles por separado, aparte de la ventana máxima de 15 s por inferencia y el cómputo en el Neural Engine.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-ja-engine-coreml | ASR japonés, Core ML | ~89 MB | 15 s por ventana | Apache-2.0 | Humble Face-ONLY Hugging Face, 0 descargas |
| TelegramMessenger/TinyASR (`ja`) | ASR japonés, runtime de Telegram | paquete de 4 bits (`models/ja.tzf.gz`) | no disponible | Apache-2.0 | Hugging Face, oficial |
| Whisper de OpenAI (u otras variantes) | ASR multilingüe | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

La diferencia principal frente al paquete original de Telegram es el formato de ejecución (Core ML frente al runtime propio) y la métrica en grabaciones largas, donde esta conversión obtiene 9,8 % frente al 18,4 % al leer la grabación de una sola pieza sin detección de voz. En clips cortos, la conversión es algo peor (8,9 % frente a 7,3 %).

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha verificado en iPhone ni con dictado real.
- Los resultados corresponden a habla leída; en conversación libre el número de errores será mayor.
- En 80 grabaciones de más de 11 s se han detectado 7 tramos de 8 o más letras consecutivas ausentes, sobre todo en las uniones entre ventanas.
- El modelo genera frases cortas en audio sin habla (56 de 95 clips, con frecuencia «はい。»): es necesario colocar una detección de voz por delante.
- No incluye búsqueda por haz, detección de voz ni terminación de texto del runtime original.
- No es una publicación oficial de Telegram: Telegram no lo ha revisado ni respaldado.
- Requiere iOS 17 o macOS 14.
- El clip `check.wav` tiene licencia CC BY 4.0, distinta de la Apache-2.0 de los pesos.
- El japonés se escribe sin espacios: la unión de ventanas debe hacerse por tokens iguales casi simultáneos, no por cortes de palabras.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-ja-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Dataset de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
