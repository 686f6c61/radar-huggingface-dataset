# coffeecatai/cohere-transcribe-2-coreml

## Resumen

`coffeecatai/cohere-transcribe-2-coreml` es una conversión a Core ML del codificador de audio (audio encoder) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0. Lo publica el usuario coffeecatai en Hugging Face y su propósito es permitir la ejecución del encoder en dispositivos Apple (iPhone, iPad y Mac con Neural Engine) sin depender de PyTorch ni de frameworks de servidor.

El artefacto contiene únicamente el encoder (48 bloques transformer divididos en seis chunks de ocho bloques) junto con la proyección encoder-to-decoder, compilado con pesos int8 y cómputo en fp16 para iOS 17 / macOS 14 o superior. No incluye el decoder, por lo que no es un modelo de transcripción autónomo: debe combinarse con el decoder del modelo base CohereLabs/cohere-transcribe-2.0 para producir transcripciones completas.

Es relevante porque demuestra una ruta práctica de despliegue on-device de un encoder ASR de gran tamaño (1,8 GB de repo) troceado para caber en la memoria y el Neural Engine de un teléfono, con una pérdida de precisión medida y documentada frente al encoder original en fp32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 48 bloques (audio encoder de Cohere Transcribe 2.0), dividido en 6 chunks de 8 bloques, con proyección encoder-to-decoder |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 35 s de audio de entrada (3500 frames log-mel, 128 bandas); 438 filas válidas en el estado oculto |
| Tipos de cuantización | Pesos int8, cómputo fp16 |
| Idiomas soportados | no disponible en la model card (la evaluación reportada usa clips en inglés `en_us` y alemán `de_de` de FLEURS) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`), ficheros >1 MB comprimidos con zstd (`.zst`) |

## Arquitectura y entrenamiento

La conversión reproduce el encoder de audio de CohereLabs/cohere-transcribe-2.0 como seis modelos Core ML encadenados: `chunk00` recibe el espectrograma log-mel de entrada (`mel` [1, 128, 3500] float32 y `length` [1] int32) y los chunks `chunk01` a `chunk05` reciben el estado oculto del chunk anterior (`hidden` [1, 438, 1280]) junto con `key_mask` y `pad_mask`. El último chunk (`chunk05`) emite además `audio_features` [1, 438, 1024], que es la salida del encoder tras la proyección al espacio del decoder. El número de filas válidas se calcula como `ceil(length / 8)`.

El estado oculto intermedio entre chunks es interno a esta conversión: sus capas lineales toman una entrada escalada para que la acumulación int8 permanezca dentro del rango fp16. Los ficheros de más de 1 MB se distribuyen comprimidos con zstd y deben descomprimirse antes de su uso. No se documentan en la model card datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO: el modelo es una conversión de pesos del modelo base, no un entrenamiento nuevo.

## Capacidades

- Extracción de características de audio (log-mel, 128 bandas, ventanas de hasta 35 s) mediante el encoder de Cohere Transcribe 2.0.
- Producción de `audio_features` [1, 438, 1024] listas para alimentar el decoder del modelo base y obtener transcripciones ASR.
- Ejecución en Neural Engine de Apple (iOS 17 / macOS 14 o superior) con pesos int8 y cómputo fp16.
- Troceado en seis modelos de ~330 MB cada uno para ajustarse a la memoria del Neural Engine de un teléfono.
- No incluye decoder, tokenizer ni pipeline de transcripción completo: esas capacidades dependen del modelo base CohereLabs/cohere-transcribe-2.0.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción on-device en iPhone/iPad: integrar los seis `.mlmodelc` en una app iOS 17+ para extraer características de audio localmente y enviar `audio_features` al decoder, evitando subir audio a la nube por privacidad.
- Dictado y notas de voz en macOS: usar el encoder en el Neural Engine de un Mac (se reportan pruebas en Apple M5) para transcripción en tiempo real de clips de hasta 35 s sin GPU dedicada.
- Subtitulado offline de grabaciones cortas: procesar fragmentos de audio de hasta 35 s en lotes, encadenando el encoder Core ML con el decoder del modelo base para generar subtítulos sin conexión.
- Aplicaciones de accesibilidad: transcripción local de conversaciones para personas con discapacidad auditiva en dispositivos Apple, con latencia baja al ejecutarse en Neural Engine.
- Preprocesado en pipelines móviles de ASR: sustituir el encoder PyTorch por esta versión Core ML en apps existentes que ya usan el decoder de Cohere Transcribe 2.0, reduciendo el tamaño del binario y la dependencia de frameworks de servidor.
- Evaluación y prototipado de ASR multilingüe en Apple Silicon: reproducir la evaluación reportada en FLEURS (inglés y alemán) para validar la pérdida de precisión frente al encoder fp32 antes de desplegar en producción.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (Neural Engine, Apple M5):

| Métrica | Resultado |
|---|---|
| Similitud coseno de salida frente al encoder PyTorch fp32 (media, 100 clips FLEURS) | 0,990 |
| Similitud coseno mínima (100 clips FLEURS) | 0,919 |
| WER FLEURS `en_us` (50 clips) con este encoder | 3,36 % |
| WER FLEURS `en_us` con encoder fp32 en el mismo pipeline | 3,53 % |
| WER FLEURS `de_de` (50 clips) con este encoder | 2,42 % |
| WER FLEURS `de_de` con encoder fp32 en el mismo pipeline | 2,42 % |
| Transcripciones idénticas entre ambos encoders | 98 de 100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 1,8 GB; cada chunk `.mlmodelc` ocupa aproximadamente 330 MB.
- Ejecución prevista en Neural Engine de Apple: iOS 17 / macOS 14 o superior; el autor reporta pruebas en Apple M5.
- No se documenta VRAM ni memoria unificada mínima; el troceado en seis partes está diseñado para que cada programa quepa en el Neural Engine de un teléfono.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CUDA: el formato es Core ML.
- Opciones de despliegue: Core ML en apps iOS/macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coffeecatai/cohere-transcribe-2-coreml | Core ML (int8, fp16) | 1,8 GB (repo) | 35 s por ventana | Apache 2.0 | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base referenciado) |
| Otras conversiones Core ML de encoders ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, rendimiento o contexto con alternativas concretas.

## Limitaciones y advertencias

- El artefacto solo contiene el encoder y la proyección encoder-to-decoder; sin el decoder del modelo base no produce transcripciones.
- Ventana de audio limitada a 35 s por inferencia (3500 frames log-mel); audios más largos requieren segmentación externa.
- Pérdida de precisión frente al encoder fp32: similitud coseno mínima de 0,919 en 100 clips FLEURS, con 2 de 100 transcripciones distintas en la evaluación reportada.
- La cuantización int8 con acumulación en fp16 exige el escalado interno de las capas lineales; modificaciones del grafo pueden degradar la precisión.
- Los ficheros `.zst` deben descomprimirse antes de usar los `.mlmodelc`.
- Compatibilidad restringida a iOS 17 / macOS 14 o superior y a hardware Apple con Neural Engine; no hay soporte documentado para otras plataformas.
- No se documentan sesgos, cobertura de idiomas ni comportamiento fuera de inglés y alemán.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de `LICENSE` y `NOTICE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/coffeecatai/cohere-transcribe-2-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
