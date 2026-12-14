# FluidInference/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es la conversión a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs y portado por FluidInference para su uso en FluidAudio, una librería de audio para el ecosistema Apple. El modelo resuelve la transcripción de voz a texto multilingüe (14 idiomas) con soporte de detección de idioma, transcripción literal o limpia, y marcas temporales a nivel de palabra, todo ello ejecutable de forma local en dispositivos con Neural Engine, GPU o CPU de Apple.

La arquitectura combina un encoder FastConformer de 48 capas con un decoder autorregresivo de 8 capas con atención agrupada (GQA) y caché KV estático de 256 posiciones. El modelo procesa ventanas de audio de hasta 35 segundos y está empaquetado en FP16 exclusivamente, con un total de aproximadamente 4,6 GB de pesos distribuidos en varios componentes (encoder, decoder, cabezas de alineamiento y tokenizadores).

Su relevancia actual radica en que permite inferencia ASR de calidad en hardware de consumo Apple sin conexión a la nube, con licencia Apache-2.0 y pesos derivados sin cambios del modelo original salvo la precisión. Es el hermano de tamaño completo del modelo Nano de 450M, y comparte nombres de fichero con otros checkpoints de la familia para que un mismo host pueda cargar los tres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer de 48 capas + decoder autorregresivo de 8 capas con GQA; cabezas de alineamiento CTC y de frontera de palabra |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s (3500 frames mel a 10 ms de hop); caché KV estático de 256 posiciones en el decoder |
| Tipos de cuantizacion | Solo FP16 (encoder, decoder); FP32 para las cabezas de alineamiento. No se ofrece INT8 (ver limitaciones) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` / `.mlpackage`), vocab.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un sistema encoder-decoder para ASR. El encoder es un FastConformer de 48 capas que recibe log-mel de 128 bins (ventana de 25 ms, hop de 10 ms, preénfasis 0,97, normalización por media/varianza sobre los frames válidos) y produce estados ocultos proyectados al ancho del decoder (1024 dimensiones, 438 frames válidos). El decoder es autorregresivo, de 8 capas, con atención agrupada (GQA) y una caché KV estática de 256 posiciones, y consume el token actual para predecir el siguiente. El vocabulario es SentencePiece de 16.384 entradas con fallback de bytes.

El sistema incluye componentes adicionales para marcas temporales: un encoder variante (`cohere_encoder_v2`) que expone los estados de los bloques 8 y 24, una cabeza de alineamiento (`cohere_alignment_head`) con logits CTC de 14.965 clases a 80 ms y logits de frontera de palabra a 10 ms, y un tokenizador de alineamiento BPE sobre texto casefolded. El host aplica log-softmax, alineamiento forzado (tipo `torchaudio.functional.forced_align`) y un programa dinámico de fronteras de palabra (ventana de 48 frames, penalización 0,05, mínimo 6 frames). También se incluye un módulo de cross-attention K/V (`cohere_cross_kv`) que se ejecuta una vez por ventana para acelerar el decoder.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada. Los pesos son los de Cohere sin cambios salvo la precisión, según indica la model card.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática de idioma.
- Transcripción literal (verbatim) o limpia (clean), según configuración.
- Marcas temporales a nivel de palabra mediante CTC y cabeza de frontera de palabra (resolución de 80 ms y 10 ms respectivamente).
- Procesamiento de ventanas de audio de hasta 35 segundos.
- Ejecución local en dispositivos Apple con Neural Engine, GPU o CPU.
- Integración con FluidAudio mediante `CoherePipeline` con `model: .transcribe2`.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa ventanas de 35 s con marcas temporales por palabra, lo que permite generar actas con marcas de tiempo sin enviar audio a la nube, adecuado para aplicaciones de productividad en macOS e iOS.
- Subtitulado automático multilingüe: las marcas temporales a nivel de palabra (resolución de 80 ms y fronteras a 10 ms) permiten alinear subtítulos con precisión en 14 idiomas, útil para herramientas de edición de vídeo en el ecosistema Apple.
- Dictado por voz en aplicaciones iOS/macOS: la licencia Apache-2.0 y el empaquetado Core ML permiten integrar el modelo en apps de terceros con inferencia en el dispositivo, sin costes de API ni dependencia de conectividad.
- Transcripción de llamadas de atención al cliente: la detección de idioma y el soporte de 14 lenguas permiten enrutar y documentar conversaciones multilingües en local, cumpliendo requisitos de privacidad.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en dispositivos Apple, aprovechando la ejecución en Neural Engine para baja latencia.
- Archivado y búsqueda de audio: transcripción por lotes de archivos de audio con marcas temporales para indexar y buscar contenido hablado en bibliotecas locales.
- Investigación en ASR: el contrato detallado de entrada/salida y la disponibilidad de pesos FP16 permiten reproducir y comparar resultados con el modelo original de Cohere.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 4,6 GB; el encoder FP16 pesa 3,7 GB, el decoder 289 MB (269 MB en la variante v5), la cabeza de alineamiento 81 MB y el cross-KV 34 MB.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para Neural Engine, GPU y CPU de Apple (iOS 17 / macOS 14 como mínimo).
- Cabe en hardware de consumo Apple: sí, en dispositivos con Neural Engine o GPU integrada que soporten Core ML en iOS 17 / macOS 14. Se reporta un problema en Neural Engine de M2 Pro con macOS 15.6 para las variantes antiguas (ver limitaciones).
- Opciones de despliegue: Core ML mediante FluidAudio (`CoherePipeline`, `model: .transcribe2`) o carga directa de los `.mlmodelc` con el contrato descrito. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La variante v5 del decoder se describe como "más rápida por paso" que la v4, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (este) | no disponible | 35 s | 14 | Apache-2.0 | Core ML |
| Cohere Transcribe 2.0 Nano Core ML | 450M | no disponible | no disponible | Apache-2.0 (presumible) | Core ML |
| Cohere Transcribe 03-2026 Core ML | no disponible | no disponible | no disponible | no disponible | Core ML |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se distribuyen pesos en FP16 (y FP32 para las cabezas de alineamiento); no hay cuantización INT8, lo que limita la reducción de tamaño y puede afectar al rendimiento en dispositivos con poca memoria.
- Problema conocido en Neural Engine: las variantes `cohere_encoder`, `cohere_encoder_v2` y `cohere_decoder_cache_external_v3` usan la operación `pow` en FP16 para el cuadrado de RMSNorm, que en algunos Neural Engines (reportado en M2 Pro con macOS 15.6) devuelve 1.0 para entradas pequeñas y produce decodificación incorrecta. FluidAudio carga por defecto las variantes v3/v4 con `mul`, pero los clientes que fijen las versiones antiguas pueden verse afectados.
- El modelo procesa ventanas de 35 segundos; audios más largos requieren segmentación por parte del host.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de robustez en la documentación proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero los pesos derivan de Cohere Transcribe 2.0; conviene verificar los términos del modelo base.
- El soporte de marcas temporales requiere ejecutar componentes adicionales (encoder v2, cabeza de alineamiento, tokenizador de alineamiento) y un postprocesado específico en el host, lo que añade complejidad de integración.
- No se mencionan capacidades de tool calling, agentes ni otras modalidades distintas del audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Nano Core ML: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo Cohere Transcribe 03-2026 Core ML: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Issues de FluidAudio referenciados: #1237, #1242
