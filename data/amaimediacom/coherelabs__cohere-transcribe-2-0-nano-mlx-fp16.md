# AMAImediacom/CohereLabs__cohere-transcribe-2.0-nano-MLX-fp16

## Resumen

Cohere Transcribe 2 Nano es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 450 millones de parámetros, desarrollado por Cohere y Cohere Labs. Está diseñado para transcribir audio en 14 idiomas, detectar automáticamente el idioma hablado, generar marcas de tiempo a nivel de palabra y funcionar como alineador forzado (forced aligner). Además, permite elegir entre transcripción literal (verbatim, conservando muletillas y repeticiones) o limpia.

El modelo emplea una arquitectura encoder-decoder basada en Conformer: un encoder FastConformer (con rotary position embeddings, QK normalization, SwiGLU y RMSNorm) extrae representaciones acústicas a partir de espectrogramas log-Mel de 16 kHz, y un decoder Transformer ligero con grouped-query attention genera los tokens. Dos cabezas pequeñas sobre el encoder se encargan de la temporización de las palabras.

Es relevante porque es el hermano pequeño de Cohere Transcribe 2, con las mismas capacidades, pero con una cuarta parte de los parámetros de la versión anterior `cohere-transcribe-03-2026`, y según la model card supera a esta última en promedio en los 14 idiomas. La ficha que nos ocupa es una conversión a formato MLX fp16 publicada por el usuario AMAImediacom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer: encoder FastConformer + decoder Transformer ligero con grouped-query attention y dos cabezas de timestamps |
| Parametros totales | 456.018.823 (aproximadamente 450M según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (la versión publicada es fp16 en formato MLX) |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino (mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (versión MLX fp16 de AMAImediacom); el modelo original es compatible con la librería transformers |

## Arquitectura y entrenamiento

El modelo usa un encoder FastConformer que incorpora rotary position embeddings, QK normalization, SwiGLU y RMSNorm, y un decoder Transformer ligero con grouped-query attention. La entrada de audio se convierte a espectrograma log-Mel a 16 kHz; los ficheros y URLs se remuestrean al cargarse y el audio multicanal se promedia a mono. Dos cabezas pequeñas sobre el encoder proporcionan las marcas de tiempo de las palabras y habilitan la función de alineación forzada.

El entrenamiento se realizó desde cero con objetivo de entropía cruzada supervisada sobre los tokens de salida, complementado con Bayes-risk CTC y entropía cruzada binaria para las dos cabezas de timestamps. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (Europa, APAC y MENA).
- Detección automática del idioma hablado, o configuración manual del idioma.
- Marcas de tiempo a nivel de palabra.
- Modo de transcripción literal (verbatim, conserva muletillas y repeticiones) o limpio.
- Alineación forzada (forced alignment) de transcripciones a audio.
- Compatibilidad nativa con la librería `transformers` (requiere Python 3.11 o superior).
- Entrada de audio en fichero o URL, con remuestreo automático a 16 kHz y conversión a mono.

## Casos de uso

- Subtitulado y doblaje automatizado: la salida con marcas de tiempo a nivel de palabra y el modo verbatim facilitan la sincronización de subtítulos y la generación de guiones de doblaje en 14 idiomas.
- Transcripción de reuniones y llamadas multilingües: la detección automática de idioma permite procesar grabaciones sin etiquetar el idioma de cada intervención.
- Generación de subtítulos para YouTube u otras plataformas: el modelo produce segmentos con timestamps explotables directamente por herramientas de publicación.
- Alineación forzada de guiones: dado un texto conocido y su grabación, el modelo puede devolver las marcas de tiempo de cada palabra, útil para herramientas de edición de vídeo o de verificación de locución.
- Transcripción de contenido de archivo o periodístico: el modo limpio elimina muletillas y repeticiones, pero el modo verbatim conserva la fidelidad literal del discurso original.
- Sistemas de accesibilidad en directo con baja latencia: al tener 450M de parámetros y soporte para ejecución local en `transformers`, puede desplegarse en máquinas modestas para tareas de accesibilidad.
- Integración en plataformas de dubbing automatizado (NOESIS): la model card indica que la publicación forma parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform de AMAImedia.

## Benchmarks y rendimiento

La información proporcionada indica que Cohere Transcribe 2 Nano supera a `cohere-transcribe-03-2026` en promedio en los 14 idiomas con una cuarta parte de los parámetros, pero no se incluyen tablas numéricas de benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repo publicado en formato fp16 ocupa 0,9 GB, por lo que la VRAM mínima aproximada para cargar el modelo en fp16 ronda 1-1,5 GB (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: por tamaño (450M parámetros) es previsible que quepa en GPU de consumo, pero no se proporcionan datos oficiales. La model card del usuario que publica la conversión menciona como hardware de trabajo un portátil con RTX 3060 Laptop de 6 GB para cuantizaciones de la clase 0,6–35B, no específicamente para este modelo.
- Opciones de despliegue: `transformers` (Python 3.11+, con dependencias `torch` y `audio`). La model card menciona una sección de "Serving and high-throughput inference" para servir en línea y hacer inferencia offline por lotes, pero no detalla en la información proporcionada los motores concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano | ~450M | No disponible | 14 | Apache 2.0 | Hugging Face (CohereLabs y conversiones comunitarias) |
| Cohere Transcribe 2 | No disponible en la información proporcionada (hermano mayor) | No disponible | 14 (mismas funciones) | Apache 2.0 | Hugging Face (CohereLabs) |
| cohere-transcribe-03-2026 | ~4 veces el tamaño de la versión Nano (según la propia model card) | No disponible | 14 | Apache 2.0 | Hugging Face (CohereLabs) |

La versión Nano conserva las funciones de la versión mayor (transcripción, detección de idioma, marcas de tiempo, modo verbatim/limpio, alineación forzada) y, según la model card, supera en promedio a `cohere-transcribe-03-2026` en los 14 idiomas con un cuarto de los parámetros. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo en la información proporcionada.
- Como todo modelo de ASR, está sujeto a riesgo de errores de transcripción, especialmente con acento marcado, audio con ruido o vocabulario especializado; no se han publicado métricas de alucinación en la información disponible.
- La entrada de audio se remuestrea a 16 kHz y el audio multicanal se promedia a mono, lo que puede degradar la calidad en grabaciones con múltiples hablantes por canal.
- La longitud de contexto no está documentada en la información disponible, por lo que conviene limitar la duración de los audios a procesar por fragmento.
- El modelo está entrenado para 14 idiomas; otros idiomas no están soportados oficialmente.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se establecen restricciones adicionales conocidas en la información disponible.
- La versión publicada por AMAImediacom es una conversión comunitaria a MLX fp16; conviene verificar su fidelidad frente al modelo original de CohereLabs antes de usarla en producción.
- La model card del publicador incluye avisos y enlaces de donación ajenos al modelo en sí; no deben considerarse parte de la documentación técnica del modelo.

## Enlaces

- Modelo en Hugging Face (conversión MLX fp16 de AMAImediacom): https://huggingface.co/AMAImediacom/CohereLabs__cohere-transcribe-2.0-nano-MLX-fp16
- Modelo original Cohere Transcribe 2 (hermano mayor): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión anterior Cohere Transcribe 03-2026: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Repositorio de transformers para instalación desde main: https://github.com/huggingface/transformers
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Web del publicador de la conversión (AMAImedia): https://www.amaimedia.com
