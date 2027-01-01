# DictionLabs/tinyasr-vi-engine-coreml

## Resumen
TinyASR Vietnamese for Core ML es una conversión a Core ML del paquete `vi` (vietnamita) del modelo de reconocimiento automático de voz TinyASR desarrollado por Telegram. El modelo está pensado para ejecutarse en iPhone, iPad y Mac, aprovechando la Neural Engine de Apple para transcripción local de audio en vietnamita. El artefacto ocupa 81 MB y se distribuye en formato Core ML (`.mlmodelc`), no en safetensors ni GGUF.

La conversión la realiza DictionLabs y no es una publicación oficial de Telegram, que no ha revisado ni respaldado el build. El modelo se deriva de `TelegramMessenger/TinyASR`, commit `0b8ad96c02`, sobre el paquete 4-bit `models/vi.tzf.gz`. Incluye una muestra de verificación (`check.wav`) extraída de FLEURS vietnamita para que las aplicaciones comprueben que el dispositivo calcula correctamente el modelo tras la carga.

Su relevancia radica en ofrecer ASR en vietnamita ejecutable íntegramente en el dispositivo con un footprint reducido (81 MB), sin dependencia de servicios en la nube, a costa de limitaciones importantes: ventana máxima de 15 s por inferencia, ausencia de beam search, detección de voz y puntuación, y pruebas realizadas únicamente en un Mac.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el componente Encoder produce una fila cada 40 ms; hay modelos `Prediction` y `Joint` para la decodificación; el tipo exacto no se especifica en la información proporcionada) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplicable; ventana máxima de entrada de 15 s de audio a 16 kHz |
| Tipos de cuantización | Pesos de Encoder en 8 bits con cómputo en 16 bits; `Prediction` y `Joint` en float de 32 bits; el paquete original de Telegram era 4 bits |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache-2.0 (los archivos del modelo); `check.wav` en CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`: `Features`, `Encoder`, `Prediction`, `Joint`) |

Otros datos: vocabulario de 2.079 tokens con blank en el índice 2079; tamaño del repositorio 0,1 GB; muestra de audio `check.wav` de 9,7 s a 16 kHz mono PCM de 16 bits.

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base TinyASR. El modelo convertido se descompone en cuatro componentes Core ML: `Features.mlmodelc` transforma hasta 15 s de audio de 16 kHz y su longitud en características para el procesador; `Encoder.mlmodelc`, con pesos en 8 bits y pensado para la Neural Engine, convierte esas características en una fila cada 40 ms; `Prediction.mlmodelc` y `Joint.mlmodelc` reciben los últimos seis tokens y una fila para emitir el siguiente token, su probabilidad y los frames a saltar.

La conversión desde el paquete original de Telegram consistió en expandir pesos de 4 bits, convertir a Core ML, almacenar el encoder en 8 bits con cómputo en 16 bits y el resto en float de 32 bits. No hubo entrenamiento. No se incluyen las piezas de beam search, detección de voz ni acabado de texto de Telegram. Según Telegram, los datos de entrenamiento proceden principalmente de YODAS v3 de ESPnet (audio de YouTube con licencias Creative Commons). No se informa de RLHF, DPO ni fase de ajuste adicional.

El bucle de lectura descrito por el autor: un blank avanza al menos un frame; hasta cinco tokens pueden permanecer en un frame y luego avanza uno; el último token que se extiende más allá del final cuenta como emitido.

## Capacidades
- Reconocimiento automático de voz en vietnamita sobre audio de hasta 15 s por ventana a 16 kHz.
- Salida de tokens con probabilidades y frames a saltar, de modo que el consumidor debe implementar el bucle de decodificación codicioso.
- Incluye muestra de verificación (`check.wav`) con transcripción de referencia para validar la ejecución en dispositivo: «Thương long là loài ăn thịt đỉnh cao trong thời kỳ tồn tại của nó, vì thế nó không sợ gì cả, ngoại trừ những con thương long khác.»
- Ejecución local en Apple Silicon (Neural Engine y CPU), sin red.
- No incluye beam search, detección de voz (VAD), puntuación ni normalización de texto.
- No se documenta soporte de tool calling, funciones de agente, visión, audio-a-traducción ni capacidades multilingües más allá del vietnamita.

## Casos de uso
- Dictado en aplicaciones iOS y macOS: el modelo puede insertarse en un flujo de entrada de voz en vietnamita con chunks de hasta 15 s, cortando en silencios y concatenando ventanas; el footprint de 81 MB lo hace viable en apps distribuidas.
- Transcripción deslocalizada de notas de voz: conversión local sin enviar audio a servidores, útil por privacidad y por funcionamiento sin conectividad.
- Procesado de grabaciones largas por ventanas: para audios de 90 s o más se procesa con aproximadamente 9 s de audio nuevo por ventana, cortado en un punto tranquilo y con 2 s de solape a cada lado, uniendo los textos con cuidado en los límites.
- Subtitulado aproximado de clips cortos: dado que no hay puntuación ni acabado de texto, encaja en usos donde la legibilidad básica del texto bruto es suficiente y el postprocesado lo añade la propia aplicación.
- Integración en asistentes de voz locales: acepta audio de 16 kHz mono y emite tokens; sirve como primer estadio de un pipeline que después aplique un modelo de lenguaje para corrección.
- Validación de builds distribuidos: el `check.wav` permite comprobar en el dispositivo tras la primera ejecución que la salida coincide con la transcripción esperada, útil en pruebas de integración de la app.
- Marcado rápido de segmentos con voz frente a segmentos silenciosos por heurística, ya que el modelo no incluye VAD; no obstante, en ausencia de voz emitió texto en 3 de 95 clips de prueba, por lo que no es un detector fiable.

## Benchmarks y rendimiento
Resultados medidos por el autor en la Neural Engine de un Mac, con decodificación codiciosa y porcentaje de palabras erróneas:

| Prueba | Este build | Runtime de Telegram, mismo paquete, codicioso |
|---|---|---|
| FLEURS test, 100 clips | 7,2 % | 6,6 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 6,5 % | 6,6 % |

Notas del autor sobre la medición: el runtime de Telegram leyó cada grabación de una sola pieza y sin su detección de voz, mientras que este build procesa las grabaciones largas por ventanas. En 92 de 95 clips sin habla (silencio, ruido, calle, voces de café, metro) no se produjo texto; en los otros 3 se emitieron unas pocas palabras. No hay otros benchmarks publicados en la información proporcionada (no se informa WER por otros conjuntos ni resultados de latencia o throughput).

## Requisitos de hardware
- Plataformas: requiere iOS 17 o macOS 14 para las APIs de Core ML empleadas.
- Ejecución en dispositivo Apple (Neural Engine y CPU). El autor solo lo ha probado en un Mac; no en iPhone.
- No se dispone de cifras de VRAM ni de memoria unificada estimada; el paquete pesa 81 MB y los pesos están en 8/16 y 32 bits.
- No es aplicable a GPU NVIDIA (A100, H100, RTX 4090) ni a runtimes como vLLM, llama.cpp, Ollama o TGI: el formato es Core ML.
- Latencia y throughput: no disponibles. El encoder emite una fila cada 40 ms de audio, pero no se han publicado tiempos reales de inferencia.
- Recomendación práctica del autor: ventana de 15 s máximo; para audios largos, ventanas de aproximadamente 9 s de audio nuevo con 2 s de contexto a cada lado; unir textos teniendo en cuenta que una ventana que empieza a mitad de frase puede no escribir nada hasta la siguiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idioma | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| DictionLabs/tinyasr-vi-engine-coreml | No disponible | 15 s de audio por ventana | Vietnamita | Core ML | Apache-2.0 (audio CC BY 4.0) | 7,2 % WER en FLEURS test (100 clips), 6,5 % en grabaciones largas |
| TelegramMessenger/TinyASR (`vi.tzf.gz`) | No disponible | No disponible | Vietnamita | Paquete 4-bit propio de Telegram | Apache-2.0 | 6,6 % WER en FLEURS test (100 clips), 6,6 % en grabaciones largas, con runtime de Telegram y sin VAD |
| Otros modelos ASR en vietnamita | No disponible en la información proporcionada | No disponible | Vietnamita | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo base de Telegram, del que este build es una conversión: el WER es prácticamente equivalente (diferencia de 0,6 puntos en clips cortos y mejor 0,1 puntos en audios largos por ventanas), pero se añade la dependencia del formato Core ML y se pierden beam search, VAD y acabado de texto.

## Limitaciones y advertencias
- Solo probado en un Mac: no se ha validado en iPhone, ni con dictado real en producción.
- Las métricas son para habla leída; la conversación espontánea producirá más errores.
- Requiere iOS 17 o macOS 14.
- Ventana máxima de 15 s: las grabaciones largas exigen segmentación propia y una estrategia de unión de textos; una ventana que empiece a mitad de frase puede no emitir nada hasta la siguiente, por lo que conviene conservar lo que la ventana anterior oyó tras el corte.
- Sin beam search ni acabado de texto: la salida no lleva puntuación ni normalización, y el bucle de decodificación codicioso debe implementarlo el consumidor (reglas de avance de frames y tokens indicadas por el autor).
- Sin detección de voz: en 3 de 95 clips sin habla emitió unas pocas palabras, por lo que puede generar texto espurio en silencio o ruido.
- El modelo no es oficial de Telegram y Telegram no lo ha revisado ni respaldado.
- Licencias: el modelo es Apache-2.0; el audio de verificación `check.wav` es CC BY 4.0 (FLEURS, Google) y los datos de entrenamiento declarados por Telegram (YODAS v3, ESPnet) están bajo CC BY 3.0, con atribución por fuente en la ficha del dataset; conviene revisar obligaciones de atribución antes de un uso comercial.
- Repositorio sin descargas ni «likes» en el momento de la consulta; madurez del proyecto no verificable.

## Enlaces
- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-vi-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3, ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Dataset de la muestra (FLEURS, Google): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://creativecommons.org/licenses/by/3.0/ (YODAS) y https://creativecommons.org/licenses/by/4.0/ (FLEURS); fichero `LICENSE` en el repositorio del modelo
