# ahmadawais/hamnawa-ears-urdu-v4-coreml

## Resumen

Hamnawa ears v4 Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) Hamnawa ears v4, un fine-tuning de Whisper large-v3-turbo especializado en urdu de Pakistán con code-switching urdu-inglés. Lo desarrolla Ahmad Awais y se distribuye con licencia CC BY-SA 4.0. El modelo original parte de Hami23/hamnawa-ears-urdu-v4 y esta conversión permite ejecutarlo de forma nativa en Apple Silicon sin salir del dispositivo.

El problema que resuelve es concreto: los modelos Whisper estándar confunden el urdu y el inglés mezclados en una misma frase, escriben el urdu como inglés roto, traducen en lugar de transcribir o entran en bucles de repetición. Los modelos solo-inglés como Parakeet no pueden escribir urdu en absoluto. Hamnawa fue entrenado sobre ese tipo de habla y esta conversión Core ML mantiene la precisión del modelo PyTorch original con un rendimiento de aproximadamente 4x tiempo real en un M1 Max.

La relevancia actual está en el despliegue local: 612 MB de memoria pico, pesos mapeados desde disco, encoder de 808 ms por ventana de 30 s en GPU y decoder de 16 ms por token en Neural Engine. Es una pieza de infraestructura para aplicaciones de transcripción privada en macOS 13+ e iOS 16+, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) large-v3-turbo, convertido a Core ML |
| Parametros totales | no disponible (repo de 1,6 GB en fp16; el modelo base es large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (3000 frames log-mel); contexto de texto no disponible |
| Tipos de cuantizacion | fp16 (encoder y decoder) |
| Idiomas soportados | urdu (ur), inglés (en), con code-switching urdu-inglés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML (.mlmodelc), vocab.json del tokenizer original |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con atención estándar. La conversión a Core ML separa el modelo en dos artefactos: `AudioEncoder.mlmodelc` (fp16, entrada `[1, 128, 1, 3000]` log-mel, salida `[1, 1280, 1, 1500]`, 1,27 GB) y `TextDecoder.mlmodelc` (fp16, con caché clave/valor, un token por llamada, 344 MB). El vocabulario del tokenizer original se mantiene sin cambios en `vocab.json` (1 MB).

El modelo base Hami23/hamnawa-ears-urdu-v4 es un fine-tuning de Whisper large-v3-turbo sobre habla urdu paquistaní con mezcla de inglés. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica destacable es la conversión Core ML con reparto de cómputo: encoder en `.cpuAndGPU` y decoder en `.cpuAndNeuralEngine`, con decodificación greedy token a token y caché KV para evitar recomputación.

## Capacidades

- Transcripción de voz a texto en urdu, con escritura en alfabeto urdu.
- Transcripción de inglés con acento paquistaní, en letras latinas.
- Code-switching urdu-inglés dentro de la misma frase, manteniendo cada idioma en su script correspondiente.
- Supresión de sonidos no verbales: toses y risas no generan texto.
- Ejecución completamente local en Apple Silicon, sin envío de audio a servidores.
- Inferencia por ventanas de 30 s con segmentación en pausas para audio largo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.
- No tiene modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y charlas bilingües urdu-inglés: el modelo procesa audio segmentado en pausas de 10 a 15 s y mantiene cada idioma en su script, lo que evita la traducción no deseada típica de Whisper estándar. Una charla de 44 minutos se transcribe en unos 10,8 minutos.
- Subtitulado de contenido audiovisual paquistaní: genera subtítulos en urdu e inglés mezclados sin salir del Mac, adecuado para creadores que publican en ambos idiomas.
- Aplicaciones de notas de voz en macOS e iOS: con 612 MB de memoria pico y pesos mapeados desde disco, cabe en un portátil y permite dictado privado sin conexión.
- Herramientas de accesibilidad para hablantes de urdu: transcripción en tiempo casi real (4x tiempo real) integrada en apps nativas mediante Core ML.
- Análisis de entrevistas y material de investigación de campo: la privacidad es total porque el audio no abandona el dispositivo, relevante para datos sensibles.
- Transcripción de pódcasts y archivos de audio con acento paquistaní: el WER de 14,8% en inglés paquistaní iguala a modelos solo-inglés como Parakeet TDT 0.6B (15,0%).
- Pipelines de documentación bilingüe: conversión de grabaciones internas a texto en urdu e inglés para actas y búsqueda posterior.

## Benchmarks y rendimiento

Evaluación sobre 300 clips del split corto del benchmark UrduSpeech (140 mixtos urdu-inglés, 90 inglés con acento paquistaní, 70 urdu puro). Word error rate, menor es mejor. Datos de la model card, ejecución propia de diciembre de 2026, en dominio porque UrduSpeech estaba en los datos de entrenamiento de Hamnawa.

| Modelo | Mixto | Inglés paquistaní | Urdu puro | Atascado repitiendo |
|---|---|---|---|---|
| Esta conversión Core ML | 17,3% | 14,8% | 10,8% | 0 |
| Original en PyTorch | 17,2% | 14,9% | 11,0% | 0 |
| whisper-large-v3-turbo estándar, idioma automático | 91,6% | 16,4% | 39,4% | 3 |
| Parakeet TDT 0.6B (inglés) | 83,3% | 15,0% | 100% | 0 |

Rendimiento medido en MacBook Pro M1 Max, 64 GB, macOS 27:

| Etapa | Unidades de cómputo | Tiempo |
|---|---|---|
| Encoder | `.cpuAndGPU` | 808 ms por ventana de 30 s |
| Encoder | `.cpuAndNeuralEngine` | 1925 ms (no más rápido que CPU) |
| Decoder | `.cpuAndNeuralEngine` | 16 ms por token (GPU 17 ms, CPU 25 ms) |

Rendimiento extremo a extremo: aproximadamente 4x tiempo real con segmentos de 10 a 15 s cortados en pausas. Memoria pico de 612 MB.

## Requisitos de hardware

- Memoria pico de 612 MB con pesos mapeados desde disco; el repositorio ocupa 1,6 GB.
- Diseñado para Apple Silicon: macOS 13+ o iOS 16+.
- GPU integrada de Apple Silicon para el encoder (`.cpuAndGPU`); Neural Engine para el decoder (`.cpuAndNeuralEngine`).
- No hay soporte documentado para GPU NVIDIA, CUDA, vLLM, llama.cpp, Ollama ni TGI; el formato es exclusivamente Core ML.
- La primera carga compila el modelo para el Mac concreto y tarda más; las cargas posteriores son rápidas.
- Latencia: encoder 808 ms por ventana de 30 s en M1 Max; decoder 16 ms por token. El decoder consume aproximadamente la mitad del tiempo total porque el urdu requiere más tokens por palabra que el inglés.
- Despliegue mediante Core ML directamente en Swift o a través de herramientas que consuman `.mlmodelc`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER mixto urdu-inglés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamnawa ears v4 Core ML | no disponible (large-v3-turbo) | ur, en | 17,3% | CC BY-SA 4.0 | Hugging Face, Core ML |
| Hamnawa ears v4 original (PyTorch) | no disponible (large-v3-turbo) | ur, en | 17,2% | no disponible | Hugging Face |
| whisper-large-v3-turbo estándar | no disponible | multilingüe | 91,6% | MIT (Whisper) | Hugging Face, múltiples runtimes |
| Parakeet TDT 0.6B | 0,6 B | en | 83,3% | no disponible | Hugging Face, NeMo |

La comparativa muestra que la ventaja de Hamnawa no está en el tamaño sino en el entrenamiento específico para code-switching urdu-inglés: reduce el WER mixto de 91,6% a 17,3% frente a Whisper estándar y de 83,3% a 17,3% frente a Parakeet. Frente al original en PyTorch, la conversión Core ML mantiene la precisión (diferencias de 0,1-0,2 puntos) y añade despliegue nativo en Apple Silicon.

## Limitaciones y advertencias

- Los benchmarks son en dominio: UrduSpeech formaba parte de los datos de entrenamiento de Hamnawa (otras frases y hablantes), por lo que el rendimiento fuera de dominio puede ser peor.
- Solo cubre urdu e inglés; no es un modelo multilingüe general.
- Es un modelo ASR puro: no hace razonamiento, tool calling ni generación de texto libre.
- El encoder no se acelera en Neural Engine (1925 ms frente a 808 ms en GPU); la configuración óptima requiere repartir encoder y decoder entre GPU y Neural Engine.
- El log-mel debe replicar exactamente el `WhisperFeatureExtractor` de Hugging Face; una desviación mínima degrada la precisión, y la model card recomienda verificarlo contra Python.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y atribuir al autor; conviene revisar las implicaciones para uso comercial.
- El modelo base no documenta composición del dataset ni sesgos conocidos; no hay información sobre sesgos de género, dialecto o acento dentro del urdu.
- Riesgo de alucinación y bucles de repetición inherente a Whisper, aunque en la evaluación reportada no se produjeron atascos (0 casos).
- Dependencia de hardware Apple: no hay ruta documentada para CUDA ni para servidores Linux con GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadawais/hamnawa-ears-urdu-v4-coreml
- Modelo base: https://huggingface.co/Hami23/hamnawa-ears-urdu-v4
- Documentación y repositorio: https://github.com/ahmadawais/hamnawa-ears-urdu-v4-coreml
- Dataset UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
