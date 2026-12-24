# FeanorLabs/Kirinki-Global

## Resumen
Kirinki-Global es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por FeanorLabs, orientado a la transcripción y limpieza de dictado en dispositivo. Deriva por ajuste fino de `CohereLabs/cohere-transcribe-2.0-nano`, una arquitectura FastConformer-Transformer con 442.536.960 parámetros publicados (0,44B sin atar; 0,46B contando la cabeza LM atada de 16.384 tokens). Cubre 12 idiomas (en, es, fr, de, it, pt, pl, zh, ja, ko, ar, vi) con identificación automática de idioma y un decodificador único que permite alternar entre transcripción literal ("Verbatim") y limpia ("Clean") mediante prompts del tipo etiquetas de prompt.

Su relevancia radica en la combinación de tamaño reducido y precisión: el checkpoint Safetensors FP16 pesa 886,6 MB, mientras que la versión Core ML comprimida ocupa 135,1 MB en descarga (141,8 MB desempaquetado), pensada para Apple Silicon, extensiones de teclado en iOS y Neural Engine. Además, incorpora un formateador determinista de inversión de texto normalizado (ITN) sin coste de memoria para números, fechas, versiones y códigos dictados.

El modelo se distribuye con licencia Apache-2.0 y está integrado en Transformers (`pipeline: automatic-speech-recognition`), lo que facilita su evaluación junto a su base Cohere y su uso en aplicaciones de dictado y transcripción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-Transformer (fine-tune de CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros totales | 442.536.960 (0,44B sin atar; 0,46B con cabeza LM atada de 16.384 tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Core ML cuantizado con QAT (135,1 MB ZIP / 141,8 MB en disco); checkpoint FP16 Safetensors de 886,6 MB; otros formatos no disponibles |
| Idiomas soportados | en, es, fr, de, it, pt, pl, zh, ja, ko, ar, vi (12 idiomas, con identificación automática de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (checkpoint completo FP16) y Core ML (paquete cuantizado para Apple Silicon y Neural Engine) |

## Arquitectura y entrenamiento
La arquitectura subyacente es FastConformer-Transformer heredada de `CohereLabs/cohere-transcribe-2.0-nano`. FeanorLabs realizó un fine-tune sobre ese modelo base y aplicó cuantización con entrenamiento consciente de cuantización (QAT) para producir el paquete Core ML, pasando de 886,6 MB en FP16 a 135,1 MB en disco descomprimido (6,56 veces menor). El decodificador incorpora conmutación por prompt entre modo literal ("Verbatim") y modo limpio ("Clean"), y el sistema suma un componente determinista `OfflineITNFormatter` sin parámetros que normaliza números hablados, fechas, versiones y códigos.

El autor declara el uso de conjuntos de entrenamiento y evaluación como `google/fleurs`, `hf-audio/open-asr-leaderboard`, `amaai-lab/DisfluencySpeech`, `VoiceArena/Dictation_Dataset`, `VoiceArena/Entity_ASR_Dataset` y `openslr/librispeech_asr`. No se detalla el número de horas de audio ni la composición exacta del dataset, ni si se empleó RLHF o DPO; esos datos no están disponibles en la ficha.

## Capacidades
- Reconocimiento automático del habla multilingüe en 12 idiomas con identificación automática de idioma.
- Transcripción en dos modos conmutables por prompt: literal ("Verbatim", conserva muletillas y disfluencias) y limpia ("Clean", elimina disfluencias y aplica puntuación y normalización).
- Inversión de texto normalizado (ITN) determinista para números, fechas, versiones y códigos hablados.
- Eliminación de disfluencias y limpieza de dictado orientada al texto final.
- Ejecución en dispositivo en Apple Silicon (Neural Engine), iOS y macOS, con extensión de teclado integrada.
- Soporte de ejecución en Transformers con pipeline `automatic-speech-recognition`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No incluye capacidades de generación de texto, visión ni tool calling; es un modelo puramente de ASR.

## Casos de uso
- Dictado en móvil para iOS: el paquete Core ML de 135,1 MB se integra en extensiones de teclado y se ejecuta en el Neural Engine del dispositivo, con 103,9 veces RTFx reportados en iPhone 15 Pro, lo que permite transcripción casi en tiempo real sin enviar audio a la nube.
- Dictado y dictado por voz en macOS: uso del modo "Clean" con ITN determinista para dictar correos, notas y documentos con números, fechas y códigos de versión normalizados por el `OfflineITNFormatter` sin coste adicional de memoria.
- Atención al cliente y transcripción de llamadas: el modo "Verbatim" preserva muletillas y cambios de turno para auditoría, mientras que el modo "Clean" sirve para generar resúmenes y transcribir conversaciones multipaís en los 12 idiomas soportados.
- Subtitulado y transcripción de vídeo en 12 idiomas: con un macro WER de 5,39 en FLEURS y 128 veces RTFx en Mac, es viable procesar archivos por lotes en equipos Apple sin GPU dedicada.
- Comparadores y pruebas locales de ASR: al estar disponible en Transformers, un desarrollador puede ejecutar `<modelo>` con el pipeline de ASR y comparar contra Cohere, Qwen3-ASR o Parakeet TDT en el mismo banco, sin guiones específicos.
- Evaluación de entidades y dictado de direcciones: el modelo reporta 14,56% WER en el conjunto de entidades de VoiceArena con 7 acentos y 8,50% WER en el conjunto de dictado con ITN, lo que lo hace utilizable para formularios donde los números tienen que quedar correctamente normalizados.
- Asistentes de voz sin conexión: el modelo corre localmente, lo que permite usar dictado en dispositivos sin conectividad o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento
Resultados declarados por el autor (valores `verified: false` en el model-index; no han sido verificados por un tercero):

| Conjunto | Metrica | Valor |
|---|---|---|
| FLEURS 12 idiomas (macro, test, 8.897 clips, 0 decodes vacios) | WER | 5,39% |
| Open ASR Leaderboard v1.18.0 Public 7-Set (69.884 clips) | WER medio | 6,27% |
| Open ASR Leaderboard Classic Cleaned 7-Set | WER medio | 4,96% |
| Open ASR Classic 8-Set (mencionado en la ficha) | WER medio | 4,67% |
| DisfluencySpeech test, normalizacion Open-ASR | WER | 8,93% |
| DisfluencySpeech test, preservando muletillas | WER | 9,10% |
| VoiceArena Dictation, Clean + ITN v2 (ITN objetivo) | WER | 8,50% |
| VoiceArena Entity ASR (7 acentos, normalizacion Open-ASR) | WER | 14,56% |

Comparaciones declaradas en la ficha del autor (no verificadas independientemente):

| Modelo | Tamano | FLEURS 12 idiomas (macro) | Notas |
|---|---|---|---|
| Kirinki-Global | 135,1 MB (Core ML) | 5,39% | 12 idiomas, Apache-2.0 |
| Qwen3-ASR-0,6B | 1,88 GB | 8,61% | 13,9 veces mas grande |
| Rumble-2-Flash | 1,02 GB | 6,18% | 7,5 veces mas grande |
| NVIDIA Parakeet TDT 0,6B v3 | 2,51 GB | No disponible en macro 12 idiomas | Mejorado por Kirinki en 5 de 7 idiomas europeos (en 4,80 vs 4,84; es 3,15 vs 3,43; de 4,92 vs 5,01; it 2,44 vs 2,75; pt 4,36 vs 4,60) |
| Bark 3.0 (solo ingles, no comercial) | 163 MB | No aplica | 4,94% en Open ASR Classic vs 4,96 de Kirinki |
| Moonshine v2 Small/Medium | No disponible | No aplica | 8,42% y 7,18% en Open ASR Classic |

## Requisitos de hardware
- Inference en Apple Silicon: tamano Core ML de 135,1 MB comprimido (141,8 MB en disco); se ejecuta en Neural Engine de Mac, iPhone y iPad compatibles.
- Rendimiento reportado en dispositivo: 128 veces RTFx en Mac y 103,9 veces RTFx en iPhone 15 Pro.
- En Transformers con checkpoint FP16: el archivo pesa 886,6 MB, por lo que conviene GPU con al menos 2-3 GB de VRAM libre; no se han publicado cifras de VRAM exactas ni de latencia para esta ruta.
- GPU dedicadas: no disponible la lista de GPU recomendadas (A100, H100, RTX 4090) por parte del autor; el enfoque principal es Apple Silicon.
- Opciones de despliegue: Core ML en macOS/iOS, Transformers con el checkpoint Safetensors, y Hugging Face Endpoints por compatibilidad declarada. No se mencionan vLLM, llama.cpp ni TGI (son inferencia de texto, no aplicables a este modelo de ASR).
- Capacidad de ejecucion en GPU de consumo: no se reporta GPU NVIDIA de consumo; el objetivo del modelo es Apple Silicon y dispositivos iOS.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Idiomas | WER FLEURS 12 (macro) | Licencia |
|---|---|---|---|---|---|
| Kirinki-Global | 0,44B | 135,1 MB (Core ML) / 886,6 MB (FP16) | 12 | 5,39% | Apache-2.0 |
| CohereLabs/cohere-transcribe-2.0-nano | 0,44B | No disponible | No disponible | No disponible | No disponible |
| Qwen3-ASR-0,6B | 0,6B | 1,88 GB | No disponible | 8,61% (segun autor) | No disponible |
| NVIDIA Parakeet TDT 0,6B v3 | 0,6B | 2,51 GB | 5 idiomas europeos compartidos | No disponible en macro 12 idiomas | No disponible |
| Bark 3.0 | No disponible | 163 MB | Solo ingles | No aplica | No comercial |

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y figuran con `verified: false` en el model-index; no hay verificacion independiente.
- El WER en entidades de VoiceArena (14,56%) es sensiblemente peor que en FLEURS (5,39%), por lo que el reconocimiento de sustantivos propios y entidades concretas es mas fragil, especialmente en audio con acento.
- El conjunto de DisfluencySpeech muestra un WER de 8,93% en modo limpio y 9,10% preservando muletillas, lo que indica que el modo "Clean" no elimina todas las disfluencias.
- Es un modelo de ASR puro: no genera texto libre, no soporta tool calling ni razonamiento, y no debe usarse como asistente conversacional.
- No se documenta el numero de horas de entrenamiento ni la composicion del dataset, lo que dificulta evaluar sesgos y cobertura de dominios.
- El modelo presenta marcas registradas y referencias a "Auri" en la ficha; no se detalla su relacion contractual con FeanorLabs.
- La cuantizacion QAT y el paquete Core ML estan calibrados para Apple Silicon; en otras plataformas hay que usar el checkpoint FP16, mas pesado.
- No se documenta la cobertura de acentos ni el comportamiento con audio musical, ruido de fondo extremo o habla superpuesta.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base de CohereLabs conviene revisar los terminos de `CohereLabs/cohere-transcribe-2.0-nano` antes de productos cerrados.

## Enlaces
- Hugging Face: https://huggingface.co/FeanorLabs/Kirinki-Global
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Auri (mencionado en la ficha): https://auri.ai
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset hf-audio/open-asr-leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Dataset amaai-lab/DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset VoiceArena/Dictation_Dataset: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Dataset VoiceArena/Entity_ASR_Dataset: https://huggingface.co/datasets/VoiceArena/Entity_ASR_Dataset
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
