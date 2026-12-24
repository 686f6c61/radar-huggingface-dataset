# mikasa0231/Irodori-TTS-v4.1-Small-MF-ONNX

## Resumen
Irodori-TTS-v4.1-Small-MF-ONNX es la exportación a formato ONNX del modelo de síntesis de voz Irodori-TTS-v4.1-Small-MF, desarrollado originalmente por Aratako y convertido por el usuario mikasa0231. Se trata de un sistema text-to-speech para japonés que combina un codificador de texto basado en ModernBERT, un modelo de difusión DiT con MeanFlow y un códec neuronal de audio (DACVAE) que trabaja a 48 kHz.

El modelo está pensado para ser consumido desde el runtime Irodori-TTS-csharp (servidor `irodori-tts-server`), que selecciona automáticamente el conjunto de grafos adecuado según el hardware: variantes fp32 para WebGPU o CPU moderna, y variantes int8/fp16 para reducir huella en CPU con AVX-VNNI o AVX2. El repositorio completo ocupa 4,12 GB y la descarga mínima por configuración va de 2,23 GB (CPU AVX-VNNI) a 3,35 GB (WebGPU o CPU AVX2).

Su relevancia radica en ofrecer una ruta de inferencia local y portable para TTS japonés de calidad razonable (CER del 7,3-7,6 % frente a ASR en las pruebas del autor) sin depender de PyTorch, con cuantización int8 selectiva en el bloque DiT y en el decodificador del códec y validación numérica publicada frente al modelo original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: codificador de texto ModernBERT + proyeccion, DiT (12 capas, 20 cabezas, dimension de cabeza 64) con MeanFlow, y codec neuronal DACVAE (encoder/decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (grafos base), fp16 (decodificador DACVAE para WebGPU), int8 (pesos por canal de salida en DiT; convoluciones en int8 con pesos fp16 en el decodificador) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT y Apache 2.0 (campo `license: other`, `license_name: mit-and-apache-2.0`) |
| Formato de pesos | ONNX (grafos) y safetensors (`text_embedding.safetensors`, `dacvae_decoder_weights.safetensors`) |

## Arquitectura y entrenamiento
El pipeline se compone de varios grafos ONNX independientes. El codificador de texto es un ModernBERT cuyas embebidos de palabra (768 dimensiones) se extraen a `text_embedding.safetensors` y se proyectan a `text_dim` de 512. El codificador de hablante toma latentes DACVAE de 32 dimensiones agrupados en parches de 4 fotogramas (128 dimensiones) para producir características de hablante. Un modelo de duración predice el número de fotogramas (cada fotograma equivale a 1920 muestras, es decir, 40 ms a 48 kHz). El bloque DiT genera latentes mediante MeanFlow con 4 pasos por defecto y CFG; se divide en una pasada de contexto (`dit_context`, que calcula K/V una vez por petición) y una pasada por paso (`dit_step_kv`). El codec DACVAE convierte latentes en forma de onda a 48 kHz mediante un decodificador con convoluciones transpuestas reescritas en forma polifásica para compatibilidad con WebGPU.

La exportación respeta la semántica matemática del modelo PyTorch original salvo por las cuantizaciones indicadas. El decodificador int8 en CPU no usa ONNX Runtime, sino el decodificador nativo de Irodori-TTS-csharp (`IrodoriTts.Codec.Int8Decoder`, AVX2/AVX-VNNI), que calcula convoluciones en int8 con escalas por fotograma. El autor publicó una validación detallada frente a PyTorch en CPU fp32: la salida ONNX fp32 coincide con SNR mediano de 61 dB y CER del 7,3 %; el DiT int8 reduce el SNR a 6,6 dB (variación de toma, no degradación de inteligibilidad, CER 6,9 %); el decodificador int8 mantiene ~32 dB; y la configuración WebGPU por defecto logra ~40,5 dB. No se especifica en la model card la composición del dataset de entrenamiento ni si se aplicó RLHF o DPO —todo ello no disponible—.

## Capacidades
- Síntesis de voz (text-to-speech) en japonés a 48 kHz con soporte de clonación de voz por audio de referencia.
- Generación condicionada por referencia de hablante y, opcionalmente, por descripción (caption) sin audio de referencia.
- Control de duración mediante el submódulo de predicción de longitud.
- Muestreo con MeanFlow en 4 pasos y CFG configurable, lo que reduce coste de inferencia frente a difusión estándar.
- Ejecución en ONNX Runtime sobre CPU (incluidas instrucciones AVX2 y AVX-VNNI/AVX512-VNNI) y sobre GPU mediante WebGPU.
- Integración nativa en el servidor C# `irodori-tts-server`, que descarga solo los grafos necesarios según hardware.
- No dispone de tool calling, capacidades agénticas, visión ni audio de entrada más allá de la referencia de hablante para clonación.

## Casos de uso
- Locución sintética para vídeo y pódcast japoneses: clonando una voz de referencia, el modelo genera tomas de 40 ms por fotograma a 48 kHz con duración controlada; útil para narraciones de contenido educativo o corporativo en japonés sin locutor humano.
- Asistentes de voz locales en escritorio: al ejecutarse en ONNX Runtime sobre CPU o WebGPU (descarga de 2,23-3,35 GB), permite TTS integrado en aplicaciones de escritorio sin servicios en la nube ni GPU dedicada.
- Prototipado en aplicaciones C# / .NET: mediante `irodori-tts-server` con el parámetro `--onnx-dir`, se añade salida de voz japonesa a aplicaciones empresariales .NET sin salir del ecosistema.
- Sistemas de accesibilidad y lectura en voz alta: con un CER medido del ~7 % en pruebas con ASR, sirve para lectura de noticias, mensajes o artículos en japonés donde se prioriza naturalidad sobre inteligibilidad perfecta.
- Generación de audiolibros por lotes en servidor CPU: usando la variante int8 del DiT y el decodificador int8 (2,23 GB de descarga), se pueden procesar múltiples capítulos por lotes con huella reducida y sin GPU.
- Investigación en TTS en japonés: la validación numérica publicada (SNR, log-mel, CER) frente a PyTorch permite usar la exportación como línea base reproducible en experimentos de cuantización, comparación de códecs o estudios de MeanFlow con pocos pasos.
- Generación de voces para videojuegos y contenidos interactivos: la clonación por referencia y el control de duración permiten ajustar diálogos a sincronización fija de escenas en japonés.

## Benchmarks y rendimiento
| Configuracion | DiT | Decodificador | Diferencia de duracion (fotogramas) | SNR (mediana / minimo) | Diferencia log-mel (banda principal / banda completa) | CER | Casos con mas errores que PyTorch |
|---|---|---|---|---|---|---|---|
| PyTorch (referencia) | fp32 | fp32 | — | — | — | 7,4 % | — |
| PyTorch, otra semilla (referencia) | fp32 | fp32 | — | −2,9 / −7,1 dB | 18,5 / 14,7 dB | 8,3 % | 11 / 32 |
| ONNX fp32 (CPU) | fp32 | fp32 | ≤ 0,1 | 61,2 / 32,9 dB | 0,02 / 0,01 dB | 7,3 % | 0 / 32 |
| ONNX, solo DiT int8 | int8 | fp32 | ≤ 0,1 | 6,6 / −0,2 dB | 2,37 / 1,58 dB | 6,9 % | 3 / 32 |
| ONNX, solo decodificador int8 | fp32 | int8 | ≤ 0,1 | 31,9 / 25,6 dB | 0,31 / 0,63 dB | 7,6 % | 2 / 32 |
| ONNX, solo decodificador fp16 (en CPU) | fp32 | fp16 | ≤ 0,1 | 58,0 / 32,9 dB | 0,02 / 0,02 dB | 7,3 % | 0 / 32 |
| CPU por defecto (AVX-VNNI) | int8 | int8 | ≤ 0,1 | 6,6 / −0,2 dB | 2,40 / 1,88 dB | 6,9 % | 4 / 32 |
| WebGPU por defecto | fp32 | fp16 | ≤ 0,1 | 40,5 / 32,8 dB | 0,14 / 5,35 dB | 7,5 % | 2 / 32 |

Las pruebas se realizaron el 2026-12-16 sobre el commit `7d88048` con 16 frases × 2 semillas, con y sin referencia de hablante y con y sin caption, usando MeanFlow en 4 pasos y CFG por defecto. El hardware de referencia fue un Intel Core i7-13700H para CPU y una RTX 4050 Laptop para WebGPU, con ONNX Runtime 1.30. La métrica CER se midió contra `TKU410410103/hubert-large-japanese-asr` sobre 868 caracteres, normalizando las variantes ortográficas de partículas. No hay resultados de benchmarks estándar (MMLU, HumanEval, etc.), al ser un modelo de TTS.

## Requisitos de hardware
- Descarga mínima por configuración: 2,23 GB en CPU con AVX-VNNI/AVX512-VNNI (DiT int8 + decodificador int8); 3,35 GB en WebGPU (DiT fp32 + decodificador fp16) o en CPU solo AVX2; 4,12 GB el repositorio completo.
- Reparto de memoria: los grafos comunes (encoder, duración, tokenizador) suman 1,73 GB; el DiT fp32 ocupa 1,50 GB y el int8 377 MB; el decodificador va de 131 MB (int8/fp16) a 262 MB (fp32).
- GPU: se ha validado en RTX 4050 Laptop con backend WebGPU; no hay datos publicados para A100, H100 u otras GPUs, por lo que cualquier afirmación al respecto queda fuera de lo documentado.
- CPU: probado en Core i7-13700H; el camino int8 requiere AVX-VNNI o AVX512-VNNI, y el decodificador int8 requiere AVX2.
- Despliegue: ONNX Runtime 1.30 con backend CPU o WebGPU, orquestado por el servidor C# `irodori-tts-server` (bandera `--onnx-dir`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de TTS de esta forma).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Tipo | Idiomas | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small-MF-ONNX (este) | TTS con DiT MeanFlow + DACVAE | japonés | no disponible | ONNX + safetensors | MIT y Apache 2.0 | Hugging Face, 4,1 GB repo |
| Aratako/Irodori-TTS-v4.1-Small-MF | TTS original en PyTorch | japonés | no disponible | PyTorch | no disponible en esta ficha | Hugging Face |
| Otros modelos TTS en japonés | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros (por ejemplo, familias TTS de código abierto como Bark, XTTS o estilos similares) no se puede completar con los datos disponibles; se recomienda consultar el repositorio base `Aratako/Irodori-TTS-v4.1-Small-MF` como referencia directa de la versión sin cuantizar.

## Limitaciones y advertencias
- Idioma único: solo japonés. No se garantiza comportamiento correcto con texto en otros idiomas.
- La cuantización int8 del DiT introduce variabilidad de toma (SNR de 6,6 dB frente a PyTorch); no es un problema de inteligibilidad según el CER de 6,9 %, pero sí de reproducibilidad bit a bit.
- La licencia está marcada como `other` con nombre `mit-and-apache-2.0` y enlace a `LICENSES/README.md`; conviene revisar ese archivo antes de uso comercial, ya que puede haber condiciones específicas por componente (texto/encoder/DiT/códec).
- Riesgo de alucinación y artefactos propios de TTS: el CER del ~7 % medido con ASR puede reflejar tanto errores del sintetizador como del sistema de reconocimiento; en nombres propios, cifras y extranjerismos el error puede ser mayor.
- La exportación sustituye operaciones (weight norm preaplicado, convoluciones transpuestas polifásicas, máscaras booleanas convertidas a suma) y saca el embedding de ModernBERT fuera del grafo; el comportamiento exacto de la API depende del runtime, no de un `AutoModel` estándar.
- El decodificador int8 en CPU solo funciona dentro de Irodori-TTS-csharp; no es un grafo ONNX y no se puede usar con ONNX Runtime puro.
- Dependencia de un runtime concreto (Irodori-TTS-csharp, commit `0036ec1` para la exportación): cambios futuros en el servidor pueden requerir regenerar los grafos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuo más allá de las dos actualizaciones registradas (14 y 16 de diciembre de 2026).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mikasa0231/Irodori-TTS-v4.1-Small-MF-ONNX
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Licencias: https://huggingface.co/mikasa0231/Irodori-TTS-v4.1-Small-MF-ONNX/blob/main/LICENSES/README.md
- Runtime C#: https://github.com/nmori/irodori-TTS-csharp
- Modelo ASR usado en la validación: https://huggingface.co/TKU410410103/hubert-large-japanese-asr
