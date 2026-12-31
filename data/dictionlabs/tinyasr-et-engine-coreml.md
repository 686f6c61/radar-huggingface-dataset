# DictionLabs/tinyasr-et-engine-coreml

## Resumen
DictionLabs/tinyasr-et-engine-coreml es una conversión a Core ML del paquete `hu-fi-et` de TinyASR, el sistema de reconocimiento automático de voz de código abierto de Telegram, orientado a la transcripción de estonio en dispositivos Apple (iPhone, iPad y Mac). El repositorio no contiene pesos entrenados por DictionLabs: parte de `TelegramMessenger/TinyASR` (commit `0b8ad96c02`), expande los pesos de 4 bits y los reempaqueta en componentes `.mlmodelc` ejecutables con el Neural Engine y la CPU del dispositivo, con un tamaño total de 85 MB.

El interés práctico está en que permite ejecutar ASR de estonio completamente en local, sin red, sobre hardware Apple de consumo, con una ventana máxima de 15 segundos por fragmento y una tasa de error de palabras (WER) medida de entre el 12 % y el 17,4 % en conjuntos estándar (FLEURS test y Common Voice 17 test). Incluye además un clip de verificación (`check.wav`) para comprobar tras la carga que el dispositivo calcula correctamente.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 31 de diciembre de 2026, y no cuenta con respaldo oficial de Telegram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; pipeline de tres etapas: extractor de características (`Features.mlmodelc`), encoder (`Encoder.mlmodelc`, una fila de salida cada 40 ms) y módulos de predicción y joint (`Prediction.mlmodelc`, `Joint.mlmodelc`) con decodificación tipo Transducer |
| Parametros totales | No disponible (repo de 0,1 GB; paquete de 85 MB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s (16 kHz); para grabaciones largas, aproximadamente 9 s de audio nuevo por ventana con 2 s de solapamiento a ambos lados |
| Tipos de cuantizacion | Pesos del encoder en 8 bits con cómputo en 16 bits; los otros tres modelos en coma flotante de 32 bits; los pesos de origen venían de un paquete de 4 bits expandido |
| Idiomas soportados | Estonio (`et`, código de idioma `2` en el encoder). El paquete original cubre húngaro, finés y estonio; solo se midió estonio en este repositorio |
| Licencia | Apache-2.0 para los ficheros del modelo; `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`, `vocab.json`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de TinyASR de Telegram, un sistema de reconocimiento de voz de tipo transducer (conencoder, predicción y joint) optimizado para ejecución en dispositivo. En esta conversión, el modelo original en 4 bits se expande y se recompila a Core ML: el encoder se almacena en 8 bits y se computa en 16 bits, ejecutándose en el Neural Engine, mientras que `Features`, `Prediction` y `Joint` operan en coma flotante de 32 bits en la CPU. El vocabulario tiene 3.103 tokens, con el token *blank* en la posición 3103. No se ha realizado ningún entrenamiento adicional en este repositorio, solo conversión de formato.

Según declara Telegram, el entrenamiento se hizo principalmente con YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons. No se dispone de datos sobre el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La conversión también omite la búsqueda por haz (*beam search*), la detección de voz y el postprocesado de texto que sí incluye el runtime original de Telegram. La decodificación implementada es un bucle voraz con reglas propias: un *blank* avanza al menos un fotograma, hasta cinco tokens pueden permanecer en el mismo fotograma y un último token que se prolonga más allá del final cuenta.

## Capacidades
- Reconocimiento automático de voz en estonio sobre audio de 16 kHz, en ventanas de hasta 15 s.
- Transcripción en dispositivo con Core ML: ejecución en Neural Engine (encoder) y CPU (resto de componentes).
- Decodificación transducer voraz con reglas explícitas de avance de fotogramas.
- Selección de idioma mediante la entrada numérica `language` del encoder (estonio = 2).
- Verificación de integridad del cálculo mediante el clip `check.wav` (7,1 s, texto de referencia incluido).
- Detección implícita de silencio: no generó texto en 93 de 95 clips sin voz (silencio, ruido, calle, voces de cafetería, metro).
- No incluye tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio generativo, modo *thinking* ni otras modalidades distintas de ASR.

## Casos de uso
- Dictado y notas de voz en apps de iOS y macOS: el modelo cabe en 85 MB y se ejecuta en el Neural Engine, por lo que puede integrarse en una app nativa que transcriba grabaciones de hasta 15 s sin enviar audio a la nube, con la ventaja de privacidad y de funcionamiento sin conexión.
- Subtitulado local de vídeos y reuniones en estonio: grabaciones largas se procesan por ventanas de unos 9 s con 2 s de solapamiento a cada lado, cortando en puntos silenciosos, y concatenando con cuidado el texto de ventanas adyacentes para evitar pérdidas en las juntas.
- Transcripción de audios de investigación en ciencias sociales en estonio: un investigador con un Mac puede procesar entrevistas de forma local, con una WER medida del 12 % en lectura (FLEURS) y del 16 % en Common Voice, suficiente para análisis exploratorio y etiquetado asistido.
- Preprocesado de corpus para entrenamiento de modelos de lenguaje o de ASR en estonio: conversión masiva de audio a texto en un Mac, aprovechando que el modelo no requiere GPU dedicada.
- Accesibilidad en aplicaciones Apple: transcripción en directo de voz a texto para usuarios con discapacidad auditiva o para mejorar la accesibilidad de contenido hablado, siempre respetando el límite de 15 s por fragmento y la necesidad de iOS 17 o macOS 14.
- Verificación de integración en pipelines de desarrollo: el clip `check.wav` y su texto de referencia permiten montar un test de humo en CI o en la primera ejecución de la app para comprobar que el dispositivo computa correctamente los modelos tras descargarlos.
- Filtrado de audio sin voz: la tasa de 93 de 95 clips sin texto generado permite descartar silencios y ruido ambiente antes de pasar audios a un modelo de mayor tamaño o a un servicio en la nube.

## Benchmarks y rendimiento
Datos medidos por el autor en el Neural Engine de un Mac, con decodificación voraz y tasa de palabras erróneas en porcentaje:

| Conjunto de evaluación | Esta build (Core ML) | Runtime de Telegram, mismo paquete, voraz |
|---|---|---|
| FLEURS test, 100 clips | 12,3 % | 10,8 % |
| Common Voice 17 test, 100 clips | 16,0 % | 16,0 % |
| Common Voice, 12 grabaciones de un hablante, clips unidos (~90 s) | 17,4 % | 50,7 % |
| FLEURS, 10 grabaciones de ~90 s, clips unidos | 12,0 % | 19,2 % |
| Clips sin voz (95 clips: silencio, ruido, calle, cafetería, metro) | Sin texto en 93 de 95 | No disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: dispositivos Apple con soporte de Core ML, en concreto iPhone, iPad y Mac con iOS 17 o macOS 14 como mínimo.
- VRAM: no disponible; el paquete completo ocupa 85 MB en disco (0,1 GB para el repositorio), por lo que la huella de memoria es muy reducida y cabe en la memoria unificada de cualquier dispositivo compatible.
- GPU recomendadas: Neural Engine del Mac o de los chips Apple Silicon; no se requiere GPU dedicada ni se ha validado en otros aceleradores.
- Cabe en hardware de consumo: sí, por tamaño, en dispositivos Apple compatibles; no se ha probado en iPhone ni en dictado real, solo en un Mac.
- Opciones de despliegue: integración nativa mediante Core ML (`.mlmodelc`); no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros runtimes.
- Latencia y throughput: no disponibles. El encoder produce una fila cada 40 ms de audio y la ventana máxima es de 15 s, pero no se publican cifras de velocidad.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-et-engine-coreml | No disponible (paquete de 85 MB) | Hasta 15 s por ventana; solapamiento de 2 s en audios largos | WER 12,3 % FLEURS, 16,0 % Common Voice 17 (Mac, voraz) | Apache-2.0 (modelo), CC BY 4.0 (`check.wav`) | Hugging Face, 0 descargas, 0 likes |
| TelegramMessenger/TinyASR (paquete `hu-fi-et`, runtime original) | No disponible (mismo paquete de 4 bits) | Mismo límite de ventana | WER 10,8 % FLEURS, 16,0 % Common Voice 17; 50,7 % en audios largos unidos de un hablante | Apache-2.0 | Hugging Face, referencia oficial de Telegram |
| Otros modelos ASR en estonio (Whisper, wav2vec2, etc.) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al runtime original de Telegram con el mismo paquete `hu-fi-et`: la build Core ML pierde 1,5 puntos de WER en FLEURS (12,3 % frente a 10,8 %), empata en Common Voice 17 (16,0 %) y mejora notablemente en audio largo concatenado (17,4 % frente a 50,7 % y 12,0 % frente a 19,2 %).

## Limitaciones y advertencias
- Solo se ha probado en un Mac; no hay validación en iPhone, iPad ni en dictado real.
- Los resultados son para habla leída; en conversación libre se esperan más errores.
- En grabaciones de más de 11 s se omiten palabras en las juntas entre ventanas, hasta media frase: 9 casos en 72 grabaciones.
- Requiere iOS 17 o macOS 14 como mínimo.
- Limitación de longitud: el modelo procesa hasta 15 s por ventana; audios más largos exigen un bucle de corte con solapamiento de 2 s y unión cuidadosa del texto, ya que una ventana que empieza a mitad de frase puede no escribir nada hasta la siguiente.
- Solo se midió estonio, aunque el paquete subyacente cubre húngaro, finés y estonio; el resto de idiomas no está verificado en este repositorio.
- No es una publicación oficial de Telegram y Telegram no ha revisado ni respaldado esta conversión.
- La conversión omite la búsqueda por haz, la detección de voz y el postprocesado de texto del runtime original, lo que afecta a la calidad respecto al original.
- El texto generado no debe considerarse exacto sin revisión humana en contextos legales, médicos o administrativos.
- Licencia Apache-2.0 para los ficheros del modelo, con atribución requerida a Telegram por el modelo base y a ESPnet/YODAS v3 y Google/FLEURS por los datos; `check.wav` tiene licencia CC BY 4.0 independiente.
- Riesgo de alucinación: en 2 de 95 clips sin voz el modelo generó unas pocas palabras, por lo que puede producir texto espurio en ruido.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-et-engine-coreml
- Modelo base (TinyASR de Telegram): https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento declarado (YODAS v3, ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Clip de verificación (FLEURS, Google): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
