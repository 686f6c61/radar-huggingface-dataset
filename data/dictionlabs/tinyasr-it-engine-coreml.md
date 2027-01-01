# DictionLabs/tinyasr-it-engine-coreml

## Resumen

TinyASR Italian for Core ML es una conversión a Core ML de la variante italiana del paquete `en-es-it-pt` de TinyASR, el modelo de reconocimiento automático del habla desarrollado por Telegram. Lo publica DictionLabs como conversión propia, sin entrenamiento adicional, y ocupa 73 MB en el repositorio, pensado para descarga reducida en iPhone, iPad y Mac. El modelo resuelve transcripción de voz en italiano en dispositivo con ventanas de hasta 15 segundos de audio a 16 kHz.

La relevancia es práctica: permite integrar ASR italiano local en aplicaciones Apple usando el Neural Engine, con pesos del encoder en 8 bits (cómputo en 16 bits) y los tres componentes restantes en coma flotante de 32 bits. No es una versión oficial de Telegram y no incluye su búsqueda por haces, detección de voz ni finalización de texto. El modelo base es TelegramMessenger/TinyASR y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo tipo ASR (encoder-decoder/pruned transducer de TinyASR) convertido a Core ML; componentes Features, Encoder, Prediction y Joint |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de audio de hasta 15 s a 16 kHz (procesa en ventanas; ~9 s nuevos por salto en grabaciones largas) |
| Tipos de cuantizacion | Encoder en pesos de 8 bits con cómputo en 16 bits; Features, Prediction y Joint en float32; expansión previa de pesos de 4 bits del paquete original |
| Idiomas soportados | Italiano (`it`); tokens de otros idiomas eliminados salvo inglés, que todavía puede escribir |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`); `vocab.json` con 2.079 tokens (blank = 2079); `check.wav` de ejemplo |

## Arquitectura y entrenamiento

El modelo es una conversión del paquete `en-es-it-pt` de TinyASR (Telegram), concretamente su parte italiana. La conversión expande los pesos de 4 bits originales, separa el vocabulario italiano y elimina los tokens de los demás idiomas, aunque conserva la capacidad de escribir inglés. Después se convierte a Core ML con el encoder en pesos de 8 bits y cómputo de 16 bits, y el resto de modelos en float32. No se realiza entrenamiento en esta conversión.

Los datos de entrenamiento originales, según declara Telegram, proceden principalmente de YODAS v3 (corpus de audio de YouTube con licencias Creative Commons de ESPnet, bajo CC BY 3.0). El pipeline usa un encoder de audio que produce una fila cada 40 ms y un módulo de predicción conjunta (Prediction + Joint) que genera el siguiente token, su probabilidad y el número de frames a saltar. La decodificación es greedy; no se incluyen la búsqueda por haces ni la detección de voz del runtime de Telegram.

## Capacidades

- Reconocimiento de voz a texto en italiano para clips de hasta 15 segundos a 16 kHz mono.
- Procesamiento en windows para grabaciones largas: aproximadamente 9 segundos de audio nuevo por ventana, con cortes en zonas silenciosas y 2 segundos de solapamiento a ambos lados.
- Generación de texto en inglés además de italiano, por conservación de esos tokens.
- Detección implícita de ausencia de voz mediante salida vacía (93 de 95 clips sin habla no produjeron texto en las pruebas del autor).
- Ejecución en Neural Engine en Mac; requiere iOS 17 o macOS 14.
- No soporta tool calling, agentes, visión ni audio como salida; es únicamente ASR.

## Casos de uso

- Dictado en aplicaciones Apple en dispositivo: integración en apps de notas o mensajería en iPhone, iPad o Mac para transcribir frases cortas de hasta 15 segundos sin enviar audio a servicios en la nube, gracias al tamaño reducido de 73 MB.
- Subtitulado de clips cortos en italiano: procesar fragmentos de audio de hasta 15 s en macOS mediante Core ML y neural Engine, útil en herramientas offline de edición.
- Transcripción de grabaciones largas con ventanas solapadas: usar el esquema de ventanas del autor (9 s de audio nuevo por salto, 2 s de solapamiento y cortes en silencios) para entrevistas o reuniones en italiano.
- Aplicaciones de accesibilidad en dispositivo: reconocimiento de comandos de voz en italiano sin conexión y con requerimientos mínimos de descarga.
- Verificación de integración en dispositivo: el archivo `check.wav` (7,1 s) permite comprobar tras la carga que el dispositivo ejecuta el modelo correctamente.
- Filtrado de audio sin habla: la baja tasa de falsos positivos en clips sin voz (93 de 95 sin texto) permite usarlo como etapa previa para descartar segmentos o activar la transcripción.
- Prototipado en Mac de pipelines ASR en italiano antes de portar a otros runtimes, usando la conversión de referencia y las métricas medidas en FLEURS.

## Benchmarks y rendimiento

Datos medidos por el autor en el Neural Engine de un Mac (porcentaje de palabras erróneas, decodificación greedy):

| Prueba | Esta build (Core ML) | Runtime de Telegram, mismo paquete, greedy | Parakeet Ultra, ~630 MB |
|---|---|---|---|
| FLEURS test, 100 clips | 5,3 | 5,5 | 2,7 |
| FLEURS, 10 grabaciones de ~90 s unidas | 4,6 | 6,4 | 2,3 |

Además, en 93 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) no se produjo texto; en los otros 2 aparecieron unas pocas palabras. El runtime de Telegram se ejecutó en una sola pieza y sin detección de voz; esta build procesa en ventanas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible explícitamente; el repositorio ocupa 0,1 GB y el modelo 73 MB.
- Hardware objetivo: Neural Engine de Apple, con pruebas únicamente en Mac. No se ha probado en iPhone ni con dictado real.
- Cabe en dispositivos Apple: iPhone, iPad y Mac con iOS 17 o macOS 14 como mínimo.
- Despliegue: Core ML (`mlmodelc`); no se mencionan soporte vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Las evaluaciones reportan solo tasa de error en FLEURS.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto/ventana | Rendimiento FLEURS (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Italian Core ML (esta build) | 73 MB | 15 s por ventana | 5,3 % test; 4,6 % en 90 s | Apache-2.0 (clip CC BY 4.0) | Hugging Face |
| TinyASR runtime de Telegram (mismo paquete) | no disponible (paquete 4 bits) | no especificado; leyó grabaciones en una pieza | 5,5 % test; 6,4 % en 90 s | Apache-2.0 | Hugging Face |
| Parakeet Ultra | ~630 MB | no disponible | 2,7 % test; 2,3 % en 90 s | no disponible | no disponible en la información |

## Limitaciones y advertencias

- Solo se ha probado en Mac; no se ha validado en iPhone ni con dictado real.
- Las métricas corresponden a habla leída; conversación libre producirá más errores.
- Requiere iOS 17 o macOS 14.
- No es una versión oficial de Telegram y Telegram no la ha revisado ni respaldado.
- La decodificación es greedy y no incluye búsqueda por haces, detección de voz ni finalización de texto del runtime original; las ventanas pueden empezar dentro de una frase y no emitir texto hasta la siguiente, por lo que hay que conservar el texto previo tras el corte.
- Puede producir alucinaciones en clips sin habla: en 2 de 95 aparecieron unas pocas palabras.
- Los tokens de idiomas distintos del italiano se eliminaron; solo se conserva inglés.
- La licencia de los pesos es Apache-2.0; los datos de entrenamiento de origen (YODAS v3, CC BY 3.0) y el clip de ejemplo (FLEURS, CC BY 4.0) tienen condiciones de atribución separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-it-engine-coreml
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Copia referenciada DictionLabs/TinyASR: https://huggingface.co/DictionLabs/TinyASR
- Dataset YODAS v3 (ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS (Google): https://huggingface.co/datasets/google/fleurs
- Licencia Creative Commons BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia Creative Commons BY 4.0: https://creativecommons.org/licenses/by/4.0/
