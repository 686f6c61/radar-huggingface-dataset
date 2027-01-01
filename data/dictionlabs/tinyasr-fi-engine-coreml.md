# DictionLabs/tinyasr-fi-engine-coreml

## Resumen

TinyASR Finnish for Core ML es una conversión a Core ML del paquete multilingüe `hu-fi-et` (húngaro, finés y estonio) de TinyASR, el modelo de reconocimiento automático del habla desarrollado por Telegram. La conversión la ha realizado DictionLabs, un tercero que no tiene relación oficial con Telegram, y está orientada a la inferencia local en dispositivos Apple (iPhone, iPad y Mac) mediante Core ML y el Neural Engine.

El modelo resuelve la transcripción de voz en finés en entornos sin conexión y con recursos limitados: el repositorio ocupa 0,1 GB y el paquete original en 4 bits pesa 85 MB. Está pensado para aplicaciones que necesitan dictado o transcripción de audio de hasta 15 segundos por ventana, con procesamiento por segmentos para grabaciones más largas.

Es relevante porque demuestra la viabilidad de ejecutar ASR (reconocimiento automático del habla) directamente en el Neural Engine de un Mac con una precisión cercana a la del runtime original de Telegram en clips cortos (9,7 % de palabras erróneas frente a 9,5 % en FLEURS), y porque ofrece un ejemplo reproducible de conversión de pesos y validación mediante un clip de comprobación incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento del habla de TinyASR (encoder + predictor + joint, estructura tipo RNN-T) convertido a Core ML |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 segundos por inferencia; las grabaciones más largas se segmentan en ventanas de unos 9 segundos con 2 segundos de solape a ambos lados |
| Tipos de cuantizacion | Pesos del encoder en 8 bits (cómputo en 16 bits); los otros tres modelos en float de 32 bits; origen en paquete de 4 bits |
| Idiomas soportados | Finés (código de idioma 1 en el encoder); el paquete original incluye además húngaro y estonio |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`); el paquete original de Telegram es `.tzf.gz` |

## Arquitectura y entrenamiento

El modelo es una conversión del paquete `hu-fi-et` de TinyASR, publicado por Telegram bajo Apache-2.0. La arquitectura corresponde a un modelo de reconocimiento del habla autoregresivo con encoder, predictor y joint (esquema típico de RNN-T): el encoder transforma características acústicas en una fila cada 40 ms, el predictor toma los últimos seis tokens y el joint combina ambos para predecir el siguiente token, su probabilidad y los fotogramas a saltar. Según Telegram, los datos de entrenamiento provienen principalmente de YODAS v3 (corpus de audio de YouTube con licencias Creative Commons, bajo CC BY 3.0).

La conversión realizada por DictionLabs no incluye entrenamiento: se expandieron los pesos de 4 bits, se convirtió el modelo a Core ML y se almacenaron los pesos del encoder en 8 bits con cómputo en 16 bits, mientras que los tres modelos restantes se dejaron en float de 32 bits. No se han incluido la búsqueda por haz, la detección de voz ni el posprocesado de texto del runtime original de Telegram. El repositorio incorpora un clip sintético de validación (`check.wav`, 9,3 s, 16 kHz mono PCM de 16 bits, procedente de FLEURS, frase 1734 del conjunto de test en finés) para verificar que el dispositivo ejecuta el modelo correctamente.

## Capacidades

- Transcripción de voz a texto en finés para audio de hasta 15 segundos por ventana.
- Segmentación automática de grabaciones largas mediante cortes en zonas silenciosas con solape de 2 segundos.
- Ejecución íntegra en el dispositivo (iPhone, iPad, Mac) con Core ML, sin envío de audio a servidores externos.
- Ejecución del encoder en el Neural Engine y de los modelos de predicción y joint en la CPU/GPU de Apple.
- Selección de idioma mediante un parámetro numérico del encoder (finés = 1); el paquete original contempla húngaro y estonio, aunque solo el finés se ha medido en este repositorio.
- Salida con tokens y probabilidades, más el número de fotogramas a saltar, apta para lectura voraz (greedy) o para reimplementar búsqueda por haz.
- Compresión de la salida por bucle de lectura: un token en blanco avanza al menos un fotograma y un máximo de cinco tokens pueden permanecer en el mismo fotograma.
- Vocabulario de 3.103 tokens, con el token en blanco en la posición 3.103.

## Casos de uso

- Dictado local en aplicaciones de notas para macOS e iOS: el modelo transcribe fragmentos de hasta 15 segundos íntegramente en el dispositivo, sin conexión y sin exponer audio a terceros, gracias al tamaño reducido del paquete (85 MB original, 0,1 GB en el repositorio).
- Transcripción de reuniones o entrevistas largas: el proceso de ventanas de 9 segundos con solape y corte en silencios permite procesar grabaciones de minutos en local; en el conjunto de prueba con 10 grabaciones de 90 s o más, la precisión resultante (11,5 % de palabras erróneas) es mucho mejor que la del runtime de Telegram sin detección de voz (86,6 %).
- Aplicaciones accesibles para personas con discapacidad auditiva en macOS: el paquete puede integrarse en apps de subtitulado en tiempo real para finés, aprovechando el Neural Engine para liberar la CPU.
- Automatización de tareas en dispositivos Apple sin conectividad: transcripción de notas de voz o mensajes en entornos sin red (aeronaves, zonas rurales, entornos sanitarios con restricciones de datos) mediante Core ML.
- Validación de modelos ASR en pipelines de desarrollo: el clip `check.wav` y su transcripción de referencia permiten comprobar que un dispositivo Apple ejecuta el modelo de forma correcta tras cargarlo.
- Prototipos de asistentes de voz para finés: la salida por tokens y probabilidades del joint facilita la integración con decodificadores propios (búsqueda por haz o reescoring) en aplicaciones de investigación.
- Evaluación comparativa de conversiones a Core ML: el repositorio sirve como referencia de un flujo completo de expansión de pesos de 4 bits y conversión sin reentrenamiento, replicable para otros modelos TinyASR.

## Benchmarks y rendimiento

Resultados medidos en el Neural Engine de un Mac, con lectura voraz (greedy), en porcentaje de palabras erróneas:

| Prueba | Esta conversión (Core ML) | Runtime de Telegram, mismo paquete |
|---|---|---|
| FLEURS test, 100 clips | 9,7 | 9,5 |
| FLEURS, 10 grabaciones de 90 s o más, unión de clips | 11,5 | 86,6 |

El runtime de Telegram leía cada grabación de una sola vez y sin detección de voz; esta conversión segmenta las grabaciones largas por ventanas, lo que explica la gran diferencia en el segundo caso.

En detección de silencio y ruido: el modelo no produjo texto en 92 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro); los otros 3 produjeron unas pocas palabras.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- Ejecución: Core ML, requiere iOS 17 o macOS 14 o superiores.
- Memoria: el repositorio ocupa 0,1 GB; el paquete original en 4 bits pesa 85 MB, por lo que la huella de memoria es muy reducida y no se ha publicado una cifra de VRAM ni de memoria unificada concreta.
- Dispositivos: el encoder está diseñado para ejecutarse en el Neural Engine de chips Apple (Mac con Apple Silicon). Solo se ha probado en un Mac; no se ha probado en iPhone.
- GPU recomendadas: no se ha publicado ningún requisito de GPU dedicada; el modelo depende del Neural Engine o del entorno de ejecución Core ML del dispositivo Apple.
- Despliegue: exclusivamente mediante Core ML (archivos `.mlmodelc`); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Finnish Core ML (este) | No disponible | 15 s por inferencia | 9,7 % WER en FLEURS (100 clips, Neural Engine) | Apache-2.0 | Hugging Face, 0 descargas |
| TinyASR `hu-fi-et` original (Telegram) | No disponible | No disponible | 9,5 % WER en FLEURS (100 clips), 86,6 % en grabaciones largas sin detección de voz | Apache-2.0 | Hugging Face (TelegramMessenger/TinyASR) |
| Otros modelos ASR en finés (p.ej. Whisper u otros) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

La única comparación directa documentada es frente al runtime original de Telegram sobre el mismo paquete: corrige el comportamiento en grabaciones largas a costa de un pequeño empeoramiento en clips cortos (9,7 % frente a 9,5 %). No hay datos en la información proporcionada para comparar con otros modelos ASR en finés.

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha probado en iPhone ni con dictado real, por lo que el comportamiento en otros dispositivos Apple es desconocido.
- Los resultados corresponden a habla leída; la conversación espontánea producirá más errores.
- En 76 grabaciones de más de 11 segundos se han perdido 14 fragmentos de 8 o más letras consecutivas, principalmente en las uniones entre ventanas de lectura.
- Las ventanas que empiezan dentro de una frase pueden no generar texto hasta la siguiente, por lo que la unión de ventanas debe gestionarse con cuidado (conservar el texto que la ventana anterior escuchó después del corte).
- No incluye búsqueda por haz, detección de voz ni posprocesado de texto del runtime de Telegram; hay que implementarlos por separado si se necesitan.
- La conversión la ha realizado DictionLabs, no Telegram: no es una publicación oficial ni está avalada por Telegram.
- Limitación de idioma: solo finés (código 1) está medido; aunque el paquete original incluye húngaro y estonio, no se ha validado su comportamiento en esta conversión.
- Dependencia de versión: requiere iOS 17 o macOS 14 o superiores.
- El clip `check.wav` tiene licencia CC BY 4.0, distinta de la Apache-2.0 del modelo, y debe atribuirse si se redistribuye.
- El modelo base se entrenó con YODAS v3 (CC BY 3.0), por lo que las obligaciones de atribución de esa fuente deben tenerse en cuenta en usos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-fi-engine-coreml
- Modelo base TinyASR de Telegram: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Clip de validaciónFLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
