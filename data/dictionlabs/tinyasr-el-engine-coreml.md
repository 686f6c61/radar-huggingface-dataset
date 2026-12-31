# DictionLabs/tinyasr-el-engine-coreml

## Resumen

TinyASR Greek for Core ML es una conversión a Core ML del paquete `el` (griego) de TinyASR, el modelo de reconocimiento automático del habla de Telegram. Lo publica DictionLabs como build propio, no oficial, y está pensado para ejecutar transcripción de voz en griego directamente en el Neural Engine de iPhone, iPad y Mac. El repositorio ocupa 0,1 GB y los pesos empaquetados pesan 77 MB.

El modelo resuelve un caso muy concreto: ASR de baja latencia y tamaño reducido en dispositivos Apple, sin depender de servicios en la nube. Al estar compilado en formato Core ML con pesos de 8 bits en el codificador, puede aprovechar la aceleración hardware de los chips de la serie A y M. El contexto de audio está limitado a ventanas de 15 segundos, ampliables mediante un esquema de solapamiento descrito en la model card.

Su relevancia actual es acotada: es una build experimental con 0 descargas y 0 likes, medida solo en un Mac, con tasas de error de palabras (WER) del 11 al 15 % en pruebas de habla leída. Es útil como referencia técnica para quien necesite ASR griego on-device, pero no está validada en iPhone ni en dictado real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TinyASR de Telegram; estructura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | Ventana de audio de hasta 15 s por inferencia; ventanas solapadas de unos 9 s de audio nuevo con 2 s de margen a ambos lados para grabaciones más largas |
| Tipos de cuantizacion | Pesos del encoder en 8 bits (cómputo en 16 bits); los otros tres modelos en float de 32 bits; paquete original de 4 bits expandido durante la conversión |
| Idiomas soportados | Griego (`el`) |
| Licencia | Apache-2.0 para los pesos; `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`): `Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible. El repositorio se compone de cuatro submodelos Core ML: `Features`, que convierte 15 s de audio a 16 kHz con su longitud en características; `Encoder`, que mapea características a una fila cada 40 ms y se ejecuta en el Neural Engine; y `Prediction` y `Joint`, que reciben los últimos seis tokens y una fila para devolver el siguiente token, su probabilidad y los frames a saltar. El vocabulario tiene 1 055 tokens, con el token en blanco en el índice 1055.

La conversión no incluye entrenamiento. Respecto al paquete original de TinyASR, se expandieron los pesos de 4 bits, se compiló a Core ML y se redujo el encoder a 8 bits. Se omiten la búsqueda por haz (beam search), la detección de voz y el postprocesado de texto de Telegram. Los datos de entrenamiento provienen, según declara Telegram, principalmente de YODAS v3 de ESPnet (audio de YouTube con licencias Creative Commons). Se desconoce si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en griego para clips de hasta 15 s por ventana.
- Procesamiento de grabaciones largas mediante ventanas solapadas (unos 9 s de audio nuevo y 2 s de contexto a cada lado, cortando en zonas silenciosas).
- Lectura voraz (greedy) de tokens con una heurística de frames: un blanco avanza al menos un frame, hasta cinco tokens pueden permanecer en un frame y un último token que excede el final cuenta.
- Detección implícita de silencio: en 93 de 95 clips sin habla (silencio, ruido, calle, cafetería, metro) no emitió texto; en los 2 restantes produjo unas pocas palabras.
- Clip de verificación `check.wav` (7,2 s) para comprobar que el dispositivo calcula correctamente el modelo tras la carga.
- Salida en texto sin puntuación final fiable: solo el 23 % de los clips de FLEURS terminan con punto.
- Capacidades de *tool calling*, agentes, visión, audio libre o razonamiento multi-paso: no disponibles.

## Casos de uso

- Dictado local en Mac: la build permite transcribir notas de voz en griego sin salir del dispositivo, aprovechando el Neural Engine y el tamaño de 77 MB.
- Verificación de entorno de ejecución: el clip `check.wav` sirve en tests de integración para validar que un dispositivo Apple ejecuta Core ML de forma numéricamente correcta antes de producir.
- Subtitulado auxiliar de clips cortos en griego: clips de menos de 15 s pueden procesarse en una sola inferencia con un WER medido del 11-14 % en habla leída.
- Prototipado de apps de accesibilidad para personas sordas en Mac, con transcripción en memoria y sin red.
- Transcripción en entornos con restricciones de conectividad o privacidad (aulas, consultas, campo), siempre que las grabaciones se segmenten en clips cortos o se aplique el solapamiento descrito.
- Aplicaciones de notas de voz para iOS y macOS en fase de laboratorio: la build no está probada en iPhone ni con dictado real, por lo que sirve como banco de pruebas antes de una validación formal.
- Investigación en ASR on-device: sirve como punto de partida para comparar el rendimiento del Neural Engine frente al runtime de Telegram en el mismo paquete.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre el Neural Engine de un Mac, con lectura voraz y porcentaje de palabras erróneas (WER):

| Prueba | Esta build | Runtime de Telegram (mismo paquete) |
|---|---|---|
| FLEURS test, 100 clips | 13,9 % | 12,2 % |
| Common Voice 17 test, 100 clips | 11,2 % | 11,2 % |
| Common Voice, 12 grabaciones de un hablante cada una, ~90 s | 11,7 % | 11,6 % |
| FLEURS, 10 grabaciones de ~90 s | 14,7 % | 16,7 % |
| Clips sin habla: 93 de 95 sin texto | — | — |

## Requisitos de hardware

- Ejecución orientada a Apple Neural Engine: requiere iOS 17 o macOS 14 como mínimo.
- VRAM o memoria unificada: no disponible de forma explícita; los pesos empaquetados ocupan 77 MB y el repositorio completo 0,1 GB, por lo que cabe en cualquier dispositivo Apple con Neural Engine.
- GPU recomendadas: no aplica; la inferencia usa el Neural Engine y la CPU/GPU según el submodelo (Encoder en Neural Engine; el resto en el procesador).
- Compatibilidad con GPU de consumo: limitada al ecosistema Apple (chips serie A y M). No hay pesos GGUF ni safetensors para ejecutar con vLLM, llama.cpp u Ollama.
- Opciones de despliegue: Core ML en macOS 14+ e iOS 17+, con el runtime de Core ML y la API de compilación de modelos en la app.
- Latencia y throughput: no disponibles; la model card no publica tiempos por clip ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Idiomas | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| TinyASR Greek for Core ML (esta build) | Griego | 15 s por ventana, solapamiento para más | Apache-2.0 | Repositorio de 0,1 GB, 0 descargas | Core ML |
| TinyASR (`TelegramMessenger/TinyASR`) | Paquete `el` (griego) y otros paquetes | Mismo modelo base | Apache-2.0 | Repositorio del autor original | Paquete propio de Telegram (TZF gz, 4 bits) |
| Alternativas open source para ASR griego (p. ej. Whisper de OpenAI, Wav2Vec2 griego) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparación detallada con Whisper o modelos Wav2Vec2 no puede realizarse con datos de esta búsqueda; faltan métricas comparables.

## Limitaciones y advertencias

- Solo probado en Mac; no se ha validado en iPhone ni con dictado real.
- Los errores medidos corresponden a habla leída; la conversación espontánea dará más errores.
- En grabaciones de más de 11 s puede omitir palabras en los puntos de unión entre ventanas (hasta media frase cuando una ventana permanece en silencio más tiempo del que ambas oyen): se observaron 30 casos de este tipo en 66 grabaciones.
- No termina casi nunca el texto con punto: 23 de 100 clips de FLEURS (frente a 13 en el runtime de Telegram).
- No incluye beam search, detección de voz ni postprocesado de texto de Telegram; quien necesite puntuación o detección de voz deberá añadirlos.
- Requiere iOS 17 o macOS 14 como mínimo; no funciona en versiones anteriores.
- Es una conversión no oficial de DictionLabs; Telegram no la ha revisado ni endosado.
- Licencia Apache-2.0 en los pesos, CC BY 4.0 en `check.wav`; los datos de entrenamiento declaran CC BY 3.0, por lo que hay que revisar la atribución si se redistribuye.
- Riesgo de alucinación en clips sin habla bajo: 2 de 95 clips produjeron unas pocas palabras.
- Sesgos conocidos: no disponibles.
- Soporte exclusivo de griego; no hay capacidades multilingües.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DictionLabs/tinyasr-el-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/espnet/yodas3
- Licencia de YODAS v3: https://creativecommons.org/licenses/by/3.0/
- Dataset de `check.wav`: https://huggingface.co/datasets/google/fleurs
- Licencia del clip: https://creativecommons.org/licenses/by/4.0/
