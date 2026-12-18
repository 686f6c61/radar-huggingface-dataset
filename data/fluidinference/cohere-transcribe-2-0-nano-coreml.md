# FluidInference/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de 450 millones de parámetros publicado por Cohere Labs el 7 de diciembre de 2026 bajo licencia Apache 2.0. Esta ficha corresponde a la conversión a Core ML realizada por FluidInference para su uso en FluidAudio, un runtime de audio para el ecosistema Apple (iOS 17 / macOS 14 en adelante). El modelo base es `CohereLabs/cohere-transcribe-2.0-nano` y la conversión mantiene los pesos de Cohere sin cambios salvo por la precisión numérica.

La arquitectura combina un encoder FastConformer con un decoder autorregresivo de 4 capas con atención de grupo de consultas (GQA) y una caché KV estática de 256 posiciones. El modelo procesa ventanas de audio de 35 segundos y soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), con detección automática de idioma y transcripción literal o limpia. La conversión incluye cabezas adicionales de alineamiento temporal a nivel de palabra (CTC a 80 ms y detección de límites a 10 ms).

Su relevancia radica en que permite ejecutar ASR multilingüe de calidad en dispositivos Apple sin conexión a la nube, con variantes cuantizadas a INT8 que reducen el peso total del encoder a 345 MB y el decoder a 72-160 MB, aptas para iPhone, iPad y Mac con Neural Engine o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (24 bloques, 1024 dim de salida proyectada) + decoder autorregresivo de 4 capas con GQA y KV cache estatica de 256 slots |
| Parametros totales | 450M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s (3500 frames mel a 10 ms de hop); KV cache de 256 posiciones en el decoder |
| Tipos de cuantizacion | INT8 per-channel (encoder q8, decoder v5 int8), FP16 (encoder y decoder f16), FP32 (cabezas de alineamiento) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc y .mlpackage), vocab.json, tokenizer.json; repo de 1.5 GB |

## Arquitectura y entrenamiento

El encoder es un FastConformer con 24 bloques que produce estados ocultos de 1024 dimensiones (proyectados a la anchura del decoder), con una salida de `[1, 438, 1024]` en FP16 para una ventana completa de 35 s. La reducción temporal aplica tres veces la fórmula `floor((n-1)/2)+1` sobre `feature_length`. El decoder es un transformer autorregresivo de 4 capas con GQA, caché KV estática de 256 posiciones y atención cruzada sobre los estados del encoder; las versiones v5 del decoder precalculan las K/V de atención cruzada por ventana (`cohere_cross_kv`, 17 MB) para reducir el coste por paso de decodificación.

La entrada es un log-mel de 128 bins con ventana de 25 ms, hop de 10 ms, preénfasis de 0.97 y normalización por característica sobre los frames válidos, en formato mel-major y con padding a 35 s. El vocabulario de decodificación es SentencePiece con 16.384 piezas y fallback de bytes como `<0xNN>`. Para timestamps a nivel de palabra se añaden dos cabezas en FP32: una CTC sobre 14.965 clases a 80 ms (blank en el id 14.964) y una de límites de palabra a 10 ms. El alignment tokenizer es BPE sobre texto con casefolding.

La conversión a Core ML introduce dos reexportaciones relevantes: `cohere_encoder_v3` y `cohere_decoder_cache_external_v4` sustituyen la operación `pow` por `mul` en el cuadrado del RMSNorm, porque en algunos Neural Engines (reportado en un M2 Pro con macOS 15.6) `pow` en FP16 devuelve 1.0 para entradas pequeñas y produce decodificación basura en ANE, mientras GPU y CPU funcionan correctamente. FluidAudio carga las versiones v3/v4 por defecto. No se dispone de datos sobre el corpus de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas, con detección automática de idioma.
- Transcripción en dos modos: literal (verbatim) o limpia (clean).
- Segmentación en ventanas de hasta 35 s por pasada.
- Timestamps a nivel de palabra mediante cabeza CTC a 80 ms y detección de límites de palabra a 10 ms.
- Salida de logits por frame para postprocesado (log-softmax en el host sobre los primeros `ceil(feature_length/8)` frames).
- Ejecución local en dispositivos Apple con Core ML, incluyendo Neural Engine, GPU y CPU.
- Integración con FluidAudio mediante `CoherePipeline` con `model: .transcribe2Nano`.
- Compatibilidad de nombres de fichero con `cohere-transcribe-03-2026-coreml` para que un mismo host cargue ambos checkpoints.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción offline en apps iOS y macOS: integrar el modelo en una aplicación de notas de voz que transcriba grabaciones de hasta 35 s por ventana sin enviar audio a servidores, gracias a los 345 MB del encoder INT8 y los 72-160 MB del decoder.
- Subtitulado de vídeo con marcas temporales: usar `cohere_encoder_v2` junto con `cohere_alignment_head` para obtener timestamps por palabra a 80 ms y límites a 10 ms, suficientes para generar subtítulos SRT sincronizados.
- Dictado multilingüe en teclados y asistentes: el soporte de 14 idiomas con detección automática permite cambiar de idioma sin configuración manual en aplicaciones de productividad.
- Reuniones y transcripción de llamadas: procesar audio en ventanas de 35 s con KV cache de 256 posiciones y modo clean para generar actas legibles en español, inglés, francés o alemán.
- Atención al cliente con ASR en el dispositivo: transcribir llamadas o mensajes de voz localmente para cumplir requisitos de privacidad, usando la variante INT8 en iPhone o Mac.
- Búsqueda y indexación de archivos de audio: transcribir una biblioteca de grabaciones con el decoder v5 y `cohere_cross_kv` para reducir el coste por paso y alimentar un índice de texto buscable.
- Pipeline de accesibilidad en tiempo real: ejecutar el modelo en Neural Engine con `cohere_encoder_v3` y `cohere_decoder_cache_external_v4` para evitar el fallo de `pow` en FP16 y mantener latencia baja en dispositivos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: encoder INT8 345 MB + decoder v5 INT8 72 MB + cross KV 17 MB + cabezas de alineamiento 51 MB ≈ 485 MB en la configuración mínima. En FP16: encoder 685 MB + decoder 160 MB + cross KV 17 MB + cabezas 51 MB ≈ 913 MB.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para Apple Silicon (M1 en adelante) y dispositivos iOS 17 / macOS 14 o superiores.
- Cabe en hardware de consumo: sí, en iPhone, iPad y Mac con Apple Silicon; el encoder INT8 de 345 MB y el decoder INT8 de 72 MB son aptos para memoria unificada de 8 GB o menos.
- Opciones de despliegue: Core ML (`.mlmodelc` / `.mlpackage`) a través de FluidAudio (`CoherePipeline` con `model: .transcribe2Nano`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponible. La model card indica que la variante v5 con `cohere_cross_kv` es más rápida por paso que v4, pero no aporta cifras.
- Nota de compatibilidad: en Neural Engine usar `cohere_encoder_v3` y `cohere_decoder_cache_external_v4` (operación `mul` en lugar de `pow`); las versiones antiguas pueden decodificar basura en ANE en algunos dispositivos (reportado en M2 Pro, macOS 15.6).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML) | 450M | 35 s | 14 | Apache 2.0 | Core ML | Hugging Face, FluidAudio |
| Cohere Transcribe 2.0 Nano (original) | 450M | 35 s | 14 | Apache 2.0 | no disponible | Hugging Face (CohereLabs) |
| cohere-transcribe-03-2026-coreml | no disponible | no disponible | no disponible | no disponible | Core ML | Hugging Face (FluidInference) |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Ventana máxima de 35 s por pasada: audios más largos requieren segmentación y ensamblado en el host.
- El decoder tiene una KV cache estática de 256 posiciones, lo que limita la longitud de transcripción por ventana.
- En algunos Neural Engines, las versiones antiguas con `pow` en FP16 producen decodificación incorrecta; es obligatorio usar `cohere_encoder_v3` y `cohere_decoder_cache_external_v4` en ANE.
- Las cabezas de alineamiento deben ejecutarse en FP32 porque los logits CTC exceden el rango de FP16.
- Riesgo de alucinación en segmentos con silencio, ruido o audio no verbal: no se documentan mecanismos de detección de habla en la model card.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos originales son de Cohere Labs y la conversión es de FluidInference; conviene conservar avisos de atribución.
- El modelo es exclusivamente ASR: no soporta traducción, diarización de hablantes ni razonamiento; para traducción habría que encadenar un modelo de texto.
- La documentación de la model card está truncada en la sección de contrato del decoder y del procesador de alineamiento, por lo que algunos detalles de integración no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Conversión previa compatible: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
