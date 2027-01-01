# DictionLabs/tinyasr-da-engine-coreml

## Resumen

TinyASR Danish for Core ML es una conversión no oficial del paquete multilingüe `nl-sv-no-da-is-af` de TinyASR (desarrollado por Telegram) a formato Core ML, publicada por DictionLabs. El objetivo es ejecutar reconocimiento automático de voz (ASR) en danés directamente sobre el Neural Engine de dispositivos Apple (iPhone, iPad y Mac), con un peso total de aproximadamente 87 MB. El modelo base es un sistema ASR de tipo encoder-decoder con CTC/joint (arquitectura de reconocimiento de voz tipo RNN-T), del que no se detallan el número exacto de parámetros ni la longitud de contexto en la información disponible.

La relevancia de esta ficha radica en que demuestra la viabilidad de llevar un modelo ASR multilingüe a inferencia totalmente local en hardware Apple, con un tamaño reducido y licencia Apache-2.0, lo que facilita su integración en aplicaciones de dictado y transcripción sin conexión. La conversión mantiene los pesos del encoder en 8 bits (computación en 16 bits) y el resto de componentes en punto flotante de 32 bits, sin reentrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR encoder-decoder tipo RNN-T (Features, Encoder, Prediction, Joint); no se detalla la arquitectura interna del transformer/RNN subyacente |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de hasta 15 s de audio a 16 kHz; ventana deslizante de ~9 s con 2 s de solapamiento a cada lado para audio más largo |
| Tipos de cuantización | Pesos del encoder en 8 bits (cómputo en 16 bits); resto de modelos en float32; el paquete original de Telegram era de 4 bits |
| Idiomas soportados | Danés (medido y validado en este repositorio); el paquete base incluye neerlandés, sueco, noruego (bokmål y nynorsk), islandés y afrikáans |
| Licencia | Apache-2.0 (modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json` y `check.wav` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de TinyASR de Telegram, compuesta por cuatro submodelos: `Features.mlmodelc` (extracción de características a partir de 15 s de audio a 16 kHz), `Encoder.mlmodelc` (produce una fila por cada 40 ms con pesos en 8 bits para el Neural Engine), y `Prediction.mlmodelc` y `Joint.mlmodelc` (toman los últimos seis tokens y una fila del encoder para predecir el siguiente token, su probabilidad y los frames a saltar). El vocabulario contiene 3.615 tokens, con el token blank en la posición 3615.

Según la model card, los datos de entrenamiento del modelo base proceden principalmente de YODAS v3 (ESPnet), un corpus de audio de YouTube con licencia CC BY 3.0. DictionLabs realizó únicamente la conversión: expandió los pesos de 4 bits, convirtió a Core ML, almacenó el encoder en 8 bits y el resto en float32, sin entrenamiento adicional. No se incluyen el beam search, la detección de voz ni el postprocesado de texto de Telegram. El modelo toma el idioma como parámetro numérico (`language`), siendo el 4 para danés; solo se ha medido el rendimiento en danés.

## Capacidades

- Reconocimiento automático de voz (ASR) en danés sobre audio a 16 kHz mono.
- Procesamiento de audio en ventanas de hasta 15 s; para grabaciones más largas, lectura en ventana deslizante con solapamiento de 2 s.
- Decodificación greedy con un bucle de lectura específico (avance de al menos un frame por blank, hasta cinco tokens por frame).
- Clasificación de audio sin habla: en las pruebas, 92 de 95 clips sin voz no produjeron texto.
- Ejecución local en Neural Engine de dispositivos Apple (requiere iOS 17 o macOS 14).
- Capacidad de autoverificación mediante el clip `check.wav` incluido, que el modelo debe transcribir correctamente tras la carga.
- No incluye detección de actividad de voz (VAD) ni postprocesado de texto del runtime original de Telegram.

## Casos de uso

- Dictado en aplicaciones iOS y macOS: el modelo puede integrarse como motor local de transcripción en apps de notas o correo, ejecutándose en el Neural Engine sin conexión y con un peso de ~87 MB.
- Transcripción de reuniones cortas: para clips de hasta 15 s, la ventana nativa permite transcripción directa; para grabaciones más largas, la ventana deslizante de ~9 s con solapamiento procesa el audio en fragmentos.
- Subtitulado de vídeos en danés: el modelo puede generar transcripciones de audio pregrabado en local, reduciendo la dependencia de servicios en la nube.
- Procesamiento de voz en dispositivos con privacidad estricta: al ejecutarse íntegramente en el dispositivo, es adecuado para aplicaciones sanitarias, legales o empresariales que no pueden enviar audio a servidores externos.
- Verificación de integración en pipelines de desarrollo: el clip `check.wav` permite comprobar que la conversión Core ML funciona correctamente en el dispositivo antes de desplegar.
- Aplicaciones de accesibilidad: transcripción de voz a texto en tiempo real para usuarios con discapacidad auditiva o motriz en entornos Apple.
- Filtrado de audio sin habla: el modelo puede combinarse con lógica de umbral para descartar grabaciones de silencio, ruido o ambiente antes de enviarlas a un sistema posterior.

## Benchmarks y rendimiento

| Prueba | Esta conversión (Core ML, Neural Engine) | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips (palabras erróneas, %) | 14,9 | 14,9 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos (%) | 17,6 | 40,2 |
| Clips sin habla (95 clips): sin texto generado | 92 de 95 | no disponible |

Las métricas se midieron con decodificación greedy y el bucle de lectura descrito en la model card. El runtime de Telegram procesaba cada grabación completa de una sola vez y sin VAD; esta conversión usa ventanas. No se han publicado más resultados de benchmarks (como WER por conjunto de test detallado, MMLU o similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (modelo de ~87 MB; en Apple Silicon comparte memoria unificada; el encoder corre en Neural Engine).
- GPU recomendadas: Neural Engine de Apple Silicon (Mac, iPhone, iPad); no se especifican GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: solo hardware Apple con Neural Engine; requiere iOS 17 o macOS 14.
- Opciones de despliegue: Core ML (`.mlmodelc`) en aplicaciones nativas Apple; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Las pruebas se realizaron únicamente en el Neural Engine de un Mac; no se probó en iPhone ni con dictado real.
- Tamaño del repositorio: 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (audio) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (TinyASR danés Core ML) | no disponible (~87 MB en disco) | 15 s por ventana | Apache-2.0 | Hugging Face |
| TelegramMessenger/TinyASR (paquete original) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Whisper (OpenAI, tamaño small/tiny) | no disponible en esta información | no disponible | no disponible en esta información | no disponible en esta información |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas (WER, parámetros exactos, latencia). La única comparación directa disponible es con el runtime de Telegram sobre el mismo paquete, cuyos resultados se muestran en la sección de benchmarks.

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha verificado en iPhone ni con dictado real.
- Los resultados de error (14,9 % en FLEURS, 17,6 % en grabaciones largas) corresponden a habla leída; la conversación libre producirá más errores.
- En 53 grabaciones de más de 11 s se detectaron 6 fragmentos de 8 o más letras ausentes, principalmente en las junturas entre ventanas de lectura.
- El modelo base está entrenado para danés y otros idiomas del paquete, pero este repositorio solo ha medido danés; el rendimiento en los demás idiomas no está verificado.
- No incluye detección de voz (VAD) ni postprocesado de texto; el usuario debe implementar la lógica de unión de ventanas cuidadosamente.
- No es una versión oficial de Telegram; Telegram no ha revisado ni respaldado esta conversión.
- La transcripción de clips sin habla no es perfecta: 3 de 95 clips produjeron algunas palabras.
- Requiere iOS 17 o macOS 14; no funciona en versiones anteriores ni en plataformas no Apple.
- Los datos de entrenamiento originales (YODAS v3) tienen licencia CC BY 3.0, por lo que pueden existir obligaciones de atribución asociadas al uso del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-da-engine-coreml
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
