# mmimazin/cohere-transcribe-2.0-nano-ios

## Resumen

Cohere Transcribe 2.0 Nano iOS es un port no oficial del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano de Cohere Labs, exportado para el motor cohere-metal y optimizado para ejecutarse integramente en la GPU de un iPhone o de un Mac con Apple Silicon. El modelo original es un sistema ASR multilingue que cubre 14 idiomas mas deteccion automatica, y este port lo empaqueta en un formato binario propio (weights.bin en fp16, index.json y vocab.json) que las kernels Metal del motor pueden consumir directamente sin dependencias de red una vez descargado.

El repositorio ofrece tres variantes de tamano: los pesos completos en la raiz (913 MB, ~1.042 MB de memoria GPU), una version de 8 bits (485 MB, ~589 MB) pensada como opcion por defecto para iPhone, y una version compacta (210 MB, ~254 MB) para presupuestos de memoria o descarga muy ajustados. Las tres mantienen una precision muy similar en LibriSpeech (1,82% / 3,45% WER en la raiz, 1,82% / 3,47% en 8 bits, 1,84% / 3,56% en compacta).

La relevancia actual de este modelo radica en que demuestra que un ASR de calidad competitiva puede ejecutarse en dispositivo con latencias de decenas de milisegundos y sin conexion, algo critico para aplicaciones de privacidad, accesibilidad y asistentes de voz offline. Es un port no afiliado a Cohere, mantenido por el usuario mmimazin, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0 Nano; exportado para kernels Metal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | ventanas de audio de hasta 30 s por llamada |
| Tipos de cuantizacion | fp16 (raiz), encoder q8 + decoder q4 (8bit), encoder q3 + decoder q4 (compact-200mb) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) + auto-deteccion |
| Licencia | apache-2.0 |
| Formato de pesos | weights.bin (fp16, algunos tensores en fp32) + index.json + vocab.json; formato de exportacion 2 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano en la documentacion proporcionada; el repositorio unicamente describe el proceso de exportacion y cuantizacion. El modelo original se distribuye a traves de Cohere Labs, y este port no reentrena ni poda los pesos: la raiz convierte los pesos a fp16 y los reordena para las kernels Metal, mientras que las carpetas 8bit y compact-200mb aplican cuantizacion post-entrenamiento con las herramientas del motor cohere-metal (commit e7611be).

La variante compacta se calibro sobre 160 clips de LibriSpeech dev-clean (CC BY 4.0). El export en formato 2 incluye prompts de decoder para cada idioma y para auto-deteccion, indexados como `<lang>.<mode>` (por ejemplo `fr.clean`, `auto.verbatim`), con las claves `clean` y `verbatim` sin prefijo reservadas para ingles por compatibilidad con motores de formato 1. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica de idioma ademas de seleccion manual por codigo de idioma.
- Dos modos de decodificacion: `clean` y `verbatim`, con prompts especificos por idioma.
- Marcas de tiempo a nivel de palabra en la variante raiz y en la de 8 bits; la variante compacta no las soporta todavia.
- Procesamiento de audio de hasta 30 segundos por llamada, con entrada de muestras Float32 mono a 16 kHz.
- Ejecucion completamente offline una vez descargados los pesos, sin llamadas de red.
- Inferencia en GPU Metal 4 con tensor ops, tanto en iOS como en macOS.

## Casos de uso

- Transcripcion offline en aplicaciones iOS: una app de notas de voz puede transcribir grabaciones de hasta 30 s por pasada en el propio dispositivo, sin enviar audio a servidores, lo que simplifica el cumplimiento de RGPD y reduce costes de infraestructura.
- Subtitulado en tiempo real de reuniones o clases: con latencias de unos 100 ms para clips de 3 a 5 s en un iPhone 14 Pro Max, el modelo puede alimentar un pipeline de subtitulos en vivo con la variante de 8 bits como opcion por defecto.
- Asistentes de voz y comandos por voz: la deteccion automatica de idioma y los 14 idiomas soportados permiten construir interfaces conversacionales multilingues que funcionan sin conexion en dispositivos Apple.
- Accesibilidad: transcripcion de conversaciones cara a cara o de contenido multimedia para personas con discapacidad auditiva, ejecutandose localmente y preservando la privacidad del audio.
- Dictado en aplicaciones de productividad para macOS: los pesos completos en la raiz ofrecen 1,77% WER en LibriSpeech test-clean con 397x RTFx en un M5 Pro, adecuado para dictado de alta precision en Mac.
- Procesamiento por lotes de archivos de audio en Mac: la velocidad de 397x RTFx permite transcribir horas de audio en minutos en un Apple Silicon, util para archivar entrevistas o generar transcripciones de podcasts.
- Prototipado de investigacion en ASR on-device: el repositorio facilita comparar configuraciones de cuantizacion (fp16, q8/q4, q3/q4) sobre el mismo modelo base con una API Swift unificada.

## Benchmarks y rendimiento

Resultados en LibriSpeech test-clean sobre un MacBook Pro M5 Pro (24 GB), 2.620 clips (5,4 horas), un clip a la vez, medidos por el autor de cohere-metal:

| Motor | WER | RTFx | Por clip (mediana) | Por clip (p95) |
|---|---|---|---|---|
| cohere-metal (decoder 4 bits) | 1,77% | 397x | 16,1 ms | 34,0 ms |
| cohere-metal (decoder 8 bits) | 1,77% | 351x | 18,1 ms | 40,2 ms |
| Cohere PyTorch (transformers via MPS, bf16) | 1,78% | 67x | 92,3 ms | 232 ms |
| Parakeet TDT 0.6B v2 (FluidAudio Core ML) | 2,00% | 165x | 41,7 ms | 69,0 ms |

Precision por variante de tamano (LibriSpeech, clean / noisy):

| Variante | Descarga | Memoria GPU | WER clean | WER noisy |
|---|---|---|---|---|
| Raiz (fp16) | 913 MB | ~1.042 MB | 1,82% | 3,45% |
| 8bit | 485 MB | ~589 MB | 1,82% | 3,47% |
| compact-200mb | 210 MB | ~254 MB | 1,84% | 3,56% |

Rendimiento en iPhone 14 Pro Max (A16, iOS 26):

| Metrica | Valor |
|---|---|
| Carga | 2,98 s |
| Primera pasada (en frio) | 149 ms |
| Clip de 3 a 5 s | ~100 ms (30-43x tiempo real) |
| Ventana de 30 s | 365 ms (82x tiempo real) |
| Memoria tras uso | 194 MB |

## Requisitos de hardware

- iPhone o iPad con iOS 26, o Mac con Apple Silicon y macOS 26. El motor usa Metal 4 tensor ops, por lo que los Mac con Intel y el simulador de iOS no pueden ejecutarlo.
- Almacenamiento: ~900 MB para los pesos raiz, 485 MB para la variante de 8 bits, 210 MB para la compacta.
- Memoria GPU estimada: ~1.042 MB (raiz), ~589 MB (8 bits), ~254 MB (compacta).
- Memoria en uso observada en iPhone 14 Pro Max: ~194 MB durante la inferencia.
- GPU recomendadas: cualquier Apple Silicon (M1 o posterior) y chips A16 o posteriores en iPhone; los resultados de referencia se midieron en M5 Pro y A16.
- Despliegue: exclusivamente mediante el motor cohere-metal (Swift, import CohereMetal) con la API `Engine` o `CompactEngine`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 397x RTFx en M5 Pro con decoder de 4 bits y 82x tiempo real en ventanas de 30 s en iPhone 14 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano iOS (este port) | no disponible | 30 s por llamada | 1,77% (M5 Pro, decoder 4 bits) | Apache 2.0 | Hugging Face, motor cohere-metal |
| Cohere Transcribe 2.0 Nano (original, PyTorch) | no disponible | no disponible | 1,78% (MPS, bf16) | Apache 2.0 | Hugging Face (CohereLabs) |
| Parakeet TDT 0.6B v2 (FluidAudio Core ML) | 0,6 B | no disponible | 2,00% | no disponible | Core ML, CPU + Neural Engine |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre otros modelos ASR on-device comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Port no oficial: no esta afiliado a Cohere y su mantenimiento depende de un unico autor; puede quedar desactualizado respecto al modelo base.
- Requiere iOS 26 o macOS 26 y Metal 4; no funciona en Mac con Intel ni en el simulador de iOS.
- Ventana maxima de 30 segundos por llamada, lo que obliga a segmentar audios largos en el codigo de la aplicacion.
- La variante compact-200mb no genera marcas de tiempo a nivel de palabra.
- Se han observado errores de homofonos en chino en todos los tamanos, incluido el modelo completo.
- El modelo no reentrena ni ajusta los pesos originales; las limitaciones del modelo base en cuanto a sesgos, ruido de fondo, acentos o dominios especializados se heredan sin cambios.
- Riesgo de alucinacion inherente a los sistemas ASR generativos, especialmente en audio ruidoso o con solapamiento de hablantes; no se documentan tasas especificas.
- Las cifras de precision y memoria proceden de mediciones del autor de cohere-metal en un M5 Pro; el rendimiento puede variar en otros dispositivos.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un port no oficial conviene verificar la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mmimazin/cohere-transcribe-2.0-nano-ios
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Commit de referencia del motor: https://github.com/BradleyFarquharson/cohere-metal/commit/e7611be
- Resultados del motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal#results
- Modelos compactos del motor: https://github.com/BradleyFarquharson/cohere-metal#smaller-models
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12
