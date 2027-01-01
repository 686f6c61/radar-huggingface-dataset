# DictionLabs/tinyasr-sq-engine-coreml

## Resumen
TinyASR Albanian for Core ML es una conversión comunitaria del modelo de reconocimiento automático del habla TinyASR de Telegram (paquete `ro-sq`, que cubre rumano y albanés) a Core ML, empaquetada por DictionLabs para su ejecución en dispositivos Apple (iPhone, iPad y Mac). El repositorio ocupa 0,1 GB y el paquete de pesos resultante pesa 81 MB, pensado para dictado y transcripción local en el dispositivo sin conexión a la nube.

El modelo resuelve la transcripción de voz en albanés mediante una arquitectura de encoders/decoders tipo ASR dividida en cuatro modelos Core ML: `Features`, `Encoder`, `Prediction` y `Joint`. El encoder almacena los pesos en 8 bits con cómputo en 16 bits y se ejecuta en la Neural Engine, mientras que el resto de componentes usan punto flotante de 32 bits. El vocabulario contiene 2.079 tokens y la ventana de entrada es de 15 segundos a 16 kHz.

Esta ficha documenta la conversión de terceros, no un lanzamiento oficial de Telegram: los pesos proceden de `TelegramMessenger/TinyASR` (commit `0b8ad96c02`, paquete 4-bit `models/ro-sq.tzf.gz`) y no han sido validados ni respaldados por Telegram. Se ha medido únicamente en un Mac, con resultados de algo menos de 14 % de palabras erróneas en Common Voice 17 albanés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR Core ML con cuatro modelos: Features, Encoder, Prediction y Joint (transductor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 15 s a 16 kHz; lecturas largas por segmentos de ~9 s con 2 s de solape |
| Tipos de cuantizacion | Encoder en 8 bits (cómputo en 16 bits); resto de modelos en 32 bits; parte de pesos 4-bit expandidos |
| Idiomas soportados | Albanés (`sq`); el paquete también admite rumano según el autor, aunque solo se ha medido albanés |
| Licencia | Apache 2.0 (modelo); `check.wav` CC0 1.0; datos de entrenamiento CC BY 3.0 |
| Formato de pesos | Core ML (`.mlmodelc`), vocabulario en JSON |

## Arquitectura y entrenamiento
La conversión descompone el modelo TinyASR en cuatro piezas Core ML: `Features.mlmodelc` procesa 15 s de audio a 16 kHz y su longitud para obtener características; `Encoder.mlmodelc` convierte esas características en una fila cada 40 ms con pesos de 8 bits y cómputo de 16 bits; y `Prediction.mlmodelc` junto con `Joint.mlmodelc` reciben los últimos seis tokens y una fila para predecir el siguiente token, su probabilidad y los frames a saltar. El vocabulario `vocab.json` tiene 2.079 tokens, con el blank en la posición 2079.

No se ha realizado ningún entrenamiento adicional en esta conversión: se expandieron los pesos originales de 4 bits, se convirtieron a Core ML y se redistribuyeron los tipos numéricos. El modelo base se entrenó principalmente con YODAS v3 (audio de YouTube con licencia Creative Commons, corpus de ESPnet), según la model card original de Telegram. La decodificación por búsqueda de haz, la detección de voz y el postprocesado de texto de Telegram no están incluidos en este repositorio.

## Capacidades
- Reconocimiento automático del habla en albanés a partir de audio mono a 16 kHz.
- Procesamiento local en dispositivo mediante Core ML para iPhone, iPad y Mac (requiere iOS 17 o macOS 14).
- Ventana de entrada de 15 s y lectura de grabaciones más largas en segmentos de ~9 s con solape de 2 s.
- Código de lectura voraz de salida: hasta cinco tokens por frame, con avance por blank y reglas de unión entre ventanas.
- Clip de verificación (`check.wav`, 8,6 s) para validar que el dispositivo ejecuta correctamente el modelo tras la carga.
- Detección de silencio y ruido parcial: no genera texto para 88 de 95 clips sin habla.
- No admite tool calling, razonamiento, agentes, visión ni otras modalidades fuera de audio a texto.

## Casos de uso
- Dictado local en dispositivos Apple: el modelo se ejecuta en la Neural Engine sin salida a la nube, adecuado para aplicaciones de notas o mensajería que requieran privacidad y funcionamiento offline.
- Transcripción de reuniones o notas de voz de menos de 15 s en albanés, con posibilidad de concatenar segmentos de ~9 s con 2 s de solape.
- Aplicaciones educativas o de accesibilidad para hablantes de albanés con necesidad de transcripción en tiempo real aproximado en iPhone/iPad.
- Procesado de grabaciones pregrabadas en Mac: transcripción por lotes de clips cortos con verificación previa mediante `check.wav`.
- Integración en asistentes de voz con detección de silencio: el modelo evita transcripciones espurias en 88 de 95 clips sin habla, reduciendo falsos positivos.
- Evaluación técnica y benchmarking de TinyASR en sí mismo: el repositorio incluye métricas reproducibles sobre Common Voice 17 en albanés para comparar la conversión con el runtime oficial.

## Benchmarks y rendimiento
Resultados medidos en Neural Engine de Mac, porcentaje de palabras erróneas (WER), decodificación voraz:

| Prueba | Esta conversión | Runtime de Telegram, mismo paquete |
|---|---|---|
| Common Voice 17 test, 100 clips | 13,5 % | 13,8 % |
| Common Voice 17, 10 grabaciones de 45 s o más, clips unidos | 15,8 % | 18,1 % |

Nota: el runtime de Telegram leyó cada grabación entera, sin detección de voz, mientras que esta conversión segmenta las grabaciones largas en ventanas.

## Requisitos de hardware
- VRAM/RAM: no aplica de forma directa; ejecución local en dispositivo Apple con Core ML.
- Paquete de pesos de 81 MB en disco (repositorio de 0,1 GB).
- GPU/motor: Neural Engine de Apple (probado solo en Mac; no probado en iPhone).
- Cabe en cualquier dispositivo Apple compatible con iOS 17 o macOS 14, incluyendo Mac con chip Apple Silicon.
- Opciones de despliegue: Core ML en apps nativas; no está preparado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información suministrada.

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la información disponible; la única referencia directa es el runtime original de Telegram con el mismo paquete, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias
- Conversión no oficial: Telegram no ha revisado ni respaldado esta versión. Para producción conviene evaluar el modelo base `TelegramMessenger/TinyASR`.
- Solo probado en Mac; no validado en iPhone ni con dictado real.
- Las cifras corresponden a habla leída; la conversación espontánea producirá más errores.
- El paquete sirve rumano y albanés, pero solo se ha medido el albanés.
- Requiere iOS 17 o macOS 14 para ejecutarse.
- No incluye detección de voz, búsqueda de haz ni postprocesado de texto; la segmentación de grabaciones largas es responsabilidad de la aplicación.
- La unión de ventanas puede perder texto al inicio de un segmento; hay que empalmar con cuidado lo que el segmento anterior captó tras el corte.
- La licencia Apache 2.0 cubre los ficheros del modelo; los datos de entrenamiento originales (YODAS v3) tienen atribución CC BY 3.0, y `check.wav` es CC0.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-sq-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
- Common Voice 17: https://commonvoice.mozilla.org
