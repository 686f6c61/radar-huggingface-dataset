# CohereLabs/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2 Nano es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos desarrollado por Cohere y Cohere Labs, con 450 millones de parámetros y soporte para 14 idiomas. Se presenta como el hermano pequeño de Cohere Transcribe 2, compartiendo sus funcionalidades principales: transcripción con marcas de tiempo a nivel de palabra, detección automática del idioma y dos modos de transcripción (literal o limpio).

El modelo emplea una arquitectura Conformer encoder-decoder en la que un encoder FastConformer extrae representaciones acústicas y un decodificador Transformer ligero con atención de consultas agrupadas genera los tokens. Dos cabezas adicionales sobre el encoder se encargan de la temporización de palabras con resolución de 10 ms, lo que permite usarlo también como alineador forzado.

Su relevancia radica en que supera en promedio al modelo anterior de Cohere (`cohere-transcribe-03-2026`) en los 14 idiomas con una cuarta parte de los parámetros, y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales y su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder-decoder (FastConformer con RoPE, QK normalization, SwiGLU y RMSNorm + decodificador Transformer con grouped-query attention) |
| Parametros totales | 456.018.823 (aprox. 450M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el audio superior a 35 s se divide automáticamente en puntos de silencio y se recompone) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema Conformer encoder-decoder. El encoder es un FastConformer con rotary position embeddings, normalización QK, activaciones SwiGLU y RMSNorm, que procesa la señal de audio convertida a espectrograma log-Mel. El decodificador es un Transformer ligero con grouped-query attention que genera los tokens de texto. Sobre el encoder se añaden dos cabezas pequeñas que producen las marcas de tiempo de las palabras con una resolución de 10 ms, reutilizando la misma pasada del encoder.

El entrenamiento se realiza desde cero con un objetivo de entropía cruzada supervisada sobre los tokens de salida, complementado con Bayes-risk CTC y entropía cruzada binaria para las dos cabezas de temporización. La información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo cubre 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés y polaco en el grupo europeo; chino mandarín, japonés, coreano y vietnamita en el grupo APAC; y árabe en el grupo MENA.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con detección automática del idioma o selección manual.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, generadas desde la misma pasada del encoder.
- Alineación forzada (forced alignment) de transcripciones con audio.
- Dos modos de transcripción: literal (conserva muletillas y repeticiones) y limpio.
- Procesamiento de audio superior a 35 segundos mediante división automática en puntos de silencio y recomposición con `audio_chunk_index`.
- Entrada de audio flexible: rutas de archivo, URLs o arrays mono a 16 kHz; el audio multicanal se promedia a mono y se remuestrea a 16 kHz.
- Decodificación greedy por defecto, con opción de búsqueda por haces (`num_beams`).
- Compatible con la librería `transformers` a partir de la versión 5.27.0 (requiere Python 3.11+).

## Casos de uso

- Subtitulado y transcripción de vídeo: el modelo puede generar transcripciones con marcas de tiempo por palabra, lo que permite construir ficheros de subtítulos (SRT/VTT) alineados con precisión de 10 ms en contenido de 14 idiomas.
- Sistemas de atención al cliente con voz: la detección automática de idioma y el modo de transcripción limpio facilitan transcribir llamadas multilingües y alimentar sistemas de análisis o búsqueda sobre las conversaciones.
- Generación de actas de reuniones: los segmentos de audio largos se dividen automáticamente en silencios, lo que permite transcribir reuniones de duración arbitraria sin gestión manual de cortes.
- Alineación forzada de guiones o subtítulos existentes: al funcionar como alineador forzado, sirve para sincronizar transcripciones ya disponibles con el audio original, útil en localización y doblaje.
- Indexación y búsqueda de archivos de audio: la transcripción con marcas de tiempo permite construir índices de búsqueda por palabra o frase sobre archivos de audio y vídeo.
- Pipelines de accesibilidad: transcripción en tiempo casi real de contenido audiovisual para generar subtítulos automáticos en aplicaciones de accesibilidad, con un modelo de 450M que cabe en GPUs de consumo.
- Análisis de calidad de llamadas o entrevistas: el modo literal, que conserva muletillas y repeticiones, permite estudiar patrones de habla, pausas y fluidez en investigación cualitativa o análisis de atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo supera en promedio al modelo anterior `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de los parámetros, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB en safetensors, por lo que en precisión nativa (probablemente bf16/fp16) se necesita aproximadamente 1-2 GB de VRAM, más el margen para activaciones y audio de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100, H100 o L4 para despliegues de alto rendimiento.
- Cabe en GPU de consumo: sí, con holgura, dado su tamaño de 450M de parámetros.
- Opciones de despliegue: soporte nativo en `transformers` (v5.27.0+, Python 3.11+); la model card menciona una sección de "Serving and high-throughput inference" para servir en línea o inferencia por lotes de alto rendimiento, aunque no detalla las herramientas concretas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano | 450M | no disponible (audio >35 s se divide automáticamente) | 14 | Apache 2.0 | Hugging Face, transformers |
| Cohere Transcribe 2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Cohere Transcribe 03-2026 | aprox. 4x Nano (según model card) | no disponible | 14 | no disponible | Hugging Face |

La model card indica que Cohere Transcribe 2 Nano supera en promedio al modelo anterior `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de los parámetros. No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado en 14 idiomas, el rendimiento puede variar entre idiomas y acentos.
- Riesgo de alucinación: no se documenta explícitamente; en ASR, el riesgo se manifiesta como transcripciones incorrectas en audio ruidoso o con solapamiento de voces.
- Limitaciones de contexto o idioma: solo cubre los 14 idiomas listados; el audio superior a 35 segundos se divide automáticamente en puntos de silencio, lo que puede afectar a audio con ruido continuo o sin pausas claras.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: requiere `transformers` v5.27.0 o superior y Python 3.11+; la decodificación es greedy por defecto (pasar `num_beams` para búsqueda por haces); la entrada debe ser audio mono a 16 kHz (el modelo remuestrea y promedia automáticamente, pero conviene preparar el audio); no se dispone de datos de latencia ni throughput para dimensionar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo hermano Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo anterior `cohere-transcribe-03-2026`: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
