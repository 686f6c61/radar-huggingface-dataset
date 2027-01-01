# DictionLabs/tinyasr-tg-engine-coreml

## Resumen

TinyASR Tajik for Core ML es una conversión a Core ML del paquete de reconocimiento automático del habla (ASR) para tayiko (`tg`) de TinyASR, el modelo desarrollado por Telegram. La conversión la ha realizado DictionLabs, un tercero independiente, y no es una publicación oficial de Telegram. El artefacto pesa 81 MB y está pensado para ejecutar dictado y transcripción en iPhone, iPad y Mac aprovechando el Neural Engine y la CPU.

El modelo es una arquitectura de reconocimiento de voz de tipo encoder-decoder con módulos de predicción y joint (esquema típico de los modelos basados en CTC/transducer), derivada del checkpoint `TelegramMessenger/TinyASR` en su variante cuantizada a 4 bits. La conversión expande los pesos de 4 bits, almacena el encoder en 8 bits con cómputo en 16 bits y el resto de módulos en coma flotante de 32 bits, sin ningún entrenamiento adicional. El vocabulario tiene 2.079 tokens y el modelo procesa ventanas de hasta 15 segundos de audio a 16 kHz.

Su relevancia es práctica: permite ejecutar ASR en tayiko de forma local y sin conexión en dispositivos Apple, con un error de palabra medido del 12,9 % en el conjunto de test de FLEURS. No obstante, la validación se ha hecho únicamente en un Mac y no en iPhone, por lo que conviene tratarlo como un artefacto experimental hasta que se pruebe en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con módulos de predicción y joint (esquema transducer), derivada de TinyASR de Telegram; pesos del encoder en 8 bits (cómputo en 16 bits), resto en float32 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo ASR); ventana de audio de hasta 15 s a 16 kHz |
| Tipos de cuantizacion | Pesos originales en 4 bits (pack `tg.tzf.gz`); en esta conversión: encoder en 8 bits, resto en 32 bits |
| Idiomas soportados | Tayiko (`tg`) |
| Licencia | Apache-2.0 (los ficheros del modelo); `check.wav` es CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`: `Features`, `Encoder`, `Prediction`, `Joint`) |
| Tamano del repositorio | 0,1 GB (81 MB) |
| Vocabulario | 2.079 tokens (el token blank es 2079) |
| Requisitos de SO | iOS 17 o macOS 14 |
| Modelo base | `TelegramMessenger/TinyASR` (commit `0b8ad96c02`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de TinyASR de Telegram: un encoder que convierte características de audio a una representación por frames (una fila cada 40 ms), junto con módulos de predicción y joint que generan el siguiente token, su probabilidad y los frames a saltar. La conversión a Core ML mantiene cuatro submodelos (`Features`, `Encoder`, `Prediction`, `Joint`) y no incluye la búsqueda por haz (beam search), la detección de voz ni el postprocesado de texto de Telegram.

Los datos de entrenamiento, según indica Telegram, proceden principalmente de YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (atribución CC BY 3.0). No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino o refuerzo. La conversión realizada por DictionLabs no implica entrenamiento: únicamente expande los pesos de 4 bits y los transforma al formato Core ML.

## Capacidades

- Reconocimiento automático del habla en tayiko (`tg`) a partir de audio de 16 kHz mono.
- Procesamiento de ventanas de hasta 15 segundos; para grabaciones más largas se encadenan ventanas con solapamiento (unos 9 s de audio nuevo por ventana, con 2 s de margen a ambos lados).
- Decodificación greedy en el bucle de lectura, con reglas para avanzar frames y tolerar tokens repetidos.
- Ejecución local en dispositivos Apple mediante Core ML (Neural Engine y CPU).
- Detección de silencio: no produce texto en clips sin voz (95 de 95 clips sin habla en las pruebas).
- Fichero `check.wav` de 9,4 s para verificar que el dispositivo ejecuta correctamente el modelo tras la carga.
- No incluye detección de voz, beam search ni postprocesado de texto de Telegram.
- No soporta otros idiomas fuera del tayiko.

## Casos de uso

- Dictado local en iOS y macOS: integrar el modelo en una app de notas o mensajes para transcribir voz a texto en tayiko sin conexión, usando `Features.mlmodelc` y `Encoder.mlmodelc` en el Neural Engine.
- Transcripción de grabaciones cortas: procesar notas de voz de hasta 15 s directamente en el dispositivo, sin enviar audio a la nube.
- Verificación de integración en una app: cargar `check.wav` al iniciar y comprobar que la salida coincide con el texto esperado para detectar problemas de despliegue o de versión del sistema.
- Chunking de audio largo en pipelines propias: usar las reglas de ventana descritas (solapamiento de 2 s y corte en silencios) para transcribir entrevistas o podcasts en tayiko en bloques sucesivos.
- Investigación sobre ASR de bajos recursos: emplear el modelo como línea base para experimentos de conversión a Core ML o para comparar con otros modelos de tayiko.
- Prototipos de accesibilidad: añadir subtítulos en tayiko a contenido de audio en apps de Mac o iPad, aceptando la tasa de error medida del 12,9 %.
- Filtrado de audio sin habla: aprovechar que el modelo devuelve texto vacío en clips de silencio o ruido para descartar grabaciones irrelevantes antes de procesarlas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor de la conversión, sobre el Neural Engine de un Mac, con decodificación greedy y tasa de palabras erróneas (%):

| Conjunto | Esta conversión | Runtime de Telegram, mismo pack, greedy |
|---|---|---|
| FLEURS test, 100 clips | 12,9 | 12,5 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 12,4 | 11,9 |
| Clips sin voz (95 clips: silencio, ruido, calle, café, metro) | Sin texto en 95 de 95 | No disponible |

Nota: el runtime de Telegram procesa cada grabación de una sola vez y sin su detección de voz; esta conversión procesa las grabaciones largas por ventanas.

## Requisitos de hardware

- Diseñado para ejecutarse en Apple Silicon mediante Core ML; el encoder está pensado para el Neural Engine y el resto de módulos para la CPU.
- Requiere iOS 17 o macOS 14 como mínimo.
- El paquete ocupa 81 MB, por lo que cabe con holgura en cualquier iPhone, iPad o Mac compatible con Core ML.
- No se ha probado en iPhone; las mediciones disponibles son solo en Mac.
- No se dispone de datos de latencia ni throughput por segundo de audio.
- No se indican opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI); el formato Core ML solo es utilizable en el ecosistema Apple.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-tg-engine-coreml (este) | Tayiko | Core ML | 81 MB | Apache-2.0 | Hugging Face, no oficial |
| TelegramMessenger/TinyASR (pack `tg`) | Tayiko | TzF (runtime propio) | Cuantizado 4 bits | Apache-2.0 | Hugging Face, oficial |
| Otros modelos ASR para tayiko | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con el modelo base de Telegram: misma arquitectura y mismos pesos de origen, pero formato distinto, con una diferencia de error de palabra de 0,4-0,5 puntos porcentuales a favor del runtime oficial en los conjuntos medidos.

## Limitaciones y advertencias

- Solo se ha probado en Mac; no hay validación en iPhone ni con dictado real.
- Las métricas corresponden a habla leída; en conversación espontánea el número de errores será mayor.
- En 80 grabaciones de más de 11 s se han detectado 14 fragmentos de 8 o más letras consecutivas faltantes, sobre todo en las uniones entre ventanas de lectura.
- Las ventanas que empiezan a mitad de frase pueden no producir texto hasta la siguiente, por lo que el encadenado debe hacerse con cuidado.
- No incluye detección de voz, beam search ni postprocesado de texto de Telegram; implementarlos por separado puede alterar los resultados.
- Es una conversión no oficial: Telegram no ha revisado ni respaldado este artefacto.
- El modelo base está entrenado principalmente con audio de YouTube (YODAS v3) con licencias CC BY 3.0; conviene revisar las obligaciones de atribución si se redistribuye.
- `check.wav` procede de FLEURS y está bajo CC BY 4.0, distinta de la licencia Apache-2.0 del resto de ficheros.
- Riesgo de alucinación y sesgos del modelo base no cuantificados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-tg-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
