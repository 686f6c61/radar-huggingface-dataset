# DreamFoundries/cohere-transcribe-2-coreml

## Resumen

Cohere Transcribe 2 Core ML es una conversión a formato Core ML de los modelos de reconocimiento automático del habla (ASR) Cohere Transcribe 2 (2B) y Cohere Transcribe 2 Nano, ambos desarrollados originalmente por Cohere Labs. El trabajo de conversión lo firma DreamFoundries y empaqueta los pesos en `.mlmodelc` compilados para su ejecución en el Neural Engine de Apple, orientado a iPhone y Mac.

El paquete resuelve la necesidad de desplegar transcripción multilingüe en dispositivos Apple sin depender de servidores externos, aprovechando la NPU del dispositivo. Se distribuyen dos variantes: la de 2B (unos 2,1 GB) y la Nano (unos 515 MB), ambas con licencia Apache 2.0 y orientadas a la pipeline `automatic-speech-recognition`.

La relevancia actual radica en que permite transcripción en tiempo real (factor de tiempo real de 0,014 en Nano y 0,028 en 2B sobre iPhone 17 Pro Max) con modelos de calidad cercana a los originales, sin reentrenamiento, manteniendo las salidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (audio encoder con CTC para alineamiento + decoder autorregresivo con caché KV) |
| Parametros totales | 2B (variante Transcribe 2); no disponible para Nano |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (3000 frames de log-mel de 128 bins); caché KV de 256 tokens |
| Tipos de cuantizacion | Encoder INT8 por canal; decoder FP16 |
| Idiomas soportados | Multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`), más `mel_filters.bin` (float32), `tokenizer.json`, `alignment_tokenizer.json`, `config.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder propio de ASR. El encoder procesa una ventana de 30 segundos de audio a 16 kHz en formato mono, convertida a características log-mel de 128 bins (3000 frames), y produce 375 frames de estados del encoder junto con logits CTC para alineamiento a nivel de palabra. El decoder es autorregresivo, en FP16, con una caché clave/valor explícita de 256 tokens que se pasa de entrada y salida en cada paso. El front-end incluye parámetros de muestreo, FFT, mel y pre-énfasis definidos en `config.json`, además de un banco de filtros mel en `mel_filters.bin`.

La conversión a Core ML no añade fine-tuning: mantiene las salidas del modelo original de Cohere Labs. El encoder se cuantiza a INT8 por canal y se destina al Neural Engine; el decoder se mantiene en FP16 y puede ejecutarse en Neural Engine (recomendado en iPhone) o en CPU (más rápido en Mac M5 Max, según el autor). El tokenizador de texto y el tokenizador CTC de alineamiento se incluyen por separado. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni técnicas de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe a partir de audio de 16 kHz mono.
- Segmentación automática de audio largo en ventanas de hasta 30 s.
- Alineamiento a nivel de palabra mediante logits CTC.
- Prompts de decoder específicos por idioma definidos en `config.json`.
- Verificación de integridad de descarga mediante `manifest.json` (SHA-256 por fichero).
- Ejecución en Neural Engine (`.cpuAndNeuralEngine`) o CPU (`.cpuOnly`) según dispositivo.
- No se documentan capacidades de visión, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripción offline en iPhone: la variante Nano (~510 MB en memoria) permite transcribir notas de voz o reuniones sin conexión con un factor de tiempo real de 0,014, adecuada para apps de productividad que priorizan consumo de memoria.
- Subtitulado en tiempo real en Mac: la variante 2B con decoder en CPU (más rápida en M5 Max según el autor) permite generar subtítulos con latencia baja en aplicaciones de edición o videollamadas.
- Dictado por voz en apps iOS: integración directa mediante Core ML en el Neural Engine, con carga inicial de 20-70 s para compilar el encoder y cargas posteriores de 0,5-5 s.
- Procesamiento por lotes de grabaciones largas: el pipeline trocea automáticamente audio en ventanas de 30 s, útil para transcribir entrevistas o podcasts en dispositivo.
- Búsqueda y alineamiento de transcripciones: los logits CTC permiten alinear palabras con marcas temporales, útil para indexar contenido de audio o generar capítulos.
- Aplicaciones de accesibilidad: transcripción local de conversaciones para personas con discapacidad auditiva, sin enviar audio a la nube.
- Análisis de llamadas o reuniones en entorno empresarial con requisitos de privacidad, al ejecutarse íntegramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible. El autor sí publica métricas de velocidad en iPhone 17 Pro Max con iOS 27.2, encoder en Neural Engine, sobre 27 minutos de grabaciones reales en 77 ventanas de 30 s:

| Modelo | Decoder | Factor tiempo real | Encoder por ventana | Decoder por token | Memoria del modelo |
|---|---|---:|---:|---:|---:|
| Nano | Neural Engine | 0,014 | 53 ms | 5,4 ms | ~510 MB |
| Nano | CPU | 0,019 | 55 ms | 8,5 ms | ~395 MB |
| 2B | Neural Engine | 0,028 | 200 ms | 10,5 ms | ~2,2 GB |
| 2B | CPU | 0,034 | 196 ms | 14,7 ms | ~1,9 GB |

El tiempo "decoder por token" incluye el front-end mel y el alineamiento de palabras. La primera carga compila el encoder para el Neural Engine (20-70 s); las cargas posteriores tardan entre 0,5 y 5 s.

## Requisitos de hardware

- Memoria: ~510 MB (Nano en Neural Engine), ~395 MB (Nano en CPU), ~2,2 GB (2B en Neural Engine), ~1,9 GB (2B en CPU).
- Dispositivos objetivo: iPhone y Mac con Neural Engine; el autor reporta mediciones en iPhone 17 Pro Max (iOS 27.2) y Mac con M5 Max.
- No se documenta compatibilidad con GPU de escritorio (NVIDIA/AMD) ni con CUDA.
- Despliegue: modelos Core ML compilados (`.mlmodelc`) cargados mediante Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: encoder de 53-200 ms por ventana de 30 s; decoder de 5,4-14,7 ms por token según variante y unidad de ejecución.
- Nota térmica: ejecuciones largas calientan el dispositivo, según el autor.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas (por ejemplo, Whisper de OpenAI u otros ASR en Core ML). Se indica "no disponible".

## Limitaciones y advertencias

- El audio de entrada debe ser 16 kHz mono; audio más largo se trocea en ventanas de hasta 30 s, lo que puede afectar a la coherencia entre segmentos.
- En el encoder 2B sobre Neural Engine, algunos primeros frames CTC pueden salir como NaN; el autor recomienda tratarlos como silencio para el alineamiento.
- La conversión no añade fine-tuning: hereda sesgos y errores del modelo base de Cohere Labs.
- Riesgo de alucinación en segmentos de silencio o ruido, no cuantificado en la información disponible.
- Idiomas concretos soportados no disponibles; solo se indica "multilingual".
- Licencia Apache 2.0 permite uso comercial, pero se recomienda fijar un commit del repositorio en lugar de `main` y verificar descargas con `manifest.json`.
- El rendimiento depende del dispositivo: el decoder es más rápido en Neural Engine en iPhone, pero en Mac M5 Max el autor reporta mayor velocidad en CPU; conviene medir en el dispositivo objetivo.
- No se documentan benchmarks de calidad (WER) ni comparativas con otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DreamFoundries/cohere-transcribe-2-coreml
- Modelo base Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
