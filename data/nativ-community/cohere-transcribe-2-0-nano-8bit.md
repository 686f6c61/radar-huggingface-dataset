# nativ-community/cohere-transcribe-2.0-nano-8bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Cohere Labs, del que aquí se presenta una conversión cuantizada a 8 bits para MLX, mantenida por la comunidad nativ-community (Neywa Labs). El modelo resuelve la transcripción de audio a texto en 14 idiomas con soporte de marcas de tiempo a nivel de palabra y dos modos de salida: verbatim (transcripción literal con muletillas y repeticiones) y clean (texto editado que elimina esos artefactos).

La arquitectura subyacente es Cohere ASR v2, implementada en Transformers, con 455.985.527 parámetros totales (aproximadamente 0,45B), lo que lo sitúa en la categoría de modelos ASR ligeros. Esta versión concreta aplica cuantización afín de 8 bits con tamaño de grupo 64 a los pesos lineales y de embedding elegibles, mientras que el resto de pesos principales permanecen en BF16 y las dos cabezas de alineamiento se mantienen en FP32 y excluidas de la cuantización.

Su relevancia actual radica en que permite ejecutar transcripción con marcas de tiempo de palabra localmente en Apple Silicon mediante MLX, sin depender de servicios en la nube, con un peso de fichero de 0,565 GB y licencia Apache 2.0. Es una opción práctica para desarrolladores que necesitan ASR multilingüe en Mac con requisitos de privacidad o de latencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (implementación de referencia en Transformers) |
| Parametros totales | 455.985.527 (≈0,45B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 35 segundos) |
| Tipos de cuantizacion | 8-bit affine con group size 64; pesos principales en BF16; cabezas de alineamiento en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); fichero de pesos de 564.756.155 bytes (0,565 GB) |

Otros datos técnicos: frecuencia de muestreo de entrada de 16 kHz con remuestreo automático de ficheros; pipeline `automatic-speech-recognition`; tamaño del repositorio 0,6 GB.

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0-nano, cuya arquitectura corresponde a Cohere ASR v2, con implementación pública de referencia en el repositorio de Transformers de Hugging Face. Esta conversión MLX no aporta información sobre el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas); esos detalles deben consultarse en la model card del checkpoint original.

La innovación técnica de esta variante es la cuantización selectiva: se aplica cuantización afín de 8 bits con tamaño de grupo 64 solo a los pesos lineales y de embedding elegibles, se conservan el resto de pesos principales en BF16 y se mantienen ambas cabezas de alineamiento en FP32 fuera del proceso de cuantización, con el objetivo de preservar la precisión de las marcas de tiempo. La inferencia es greedy y secuencial; el audio largo se divide en ventanas de 35 segundos cerca de puntos de silencio. No se implementan decodificación por lotes, beam search ni una API independiente de alineamiento forzado.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Dos modos de transcripción: `verbatim` (literal, conserva muletillas y repeticiones) y `clean` (texto editado que las elimina).
- Marcas de tiempo a nivel de palabra, en segundos relativos a la grabación original.
- Selección automática de idioma (`language="auto"`) o especificación manual mediante código de idioma (por ejemplo `"en"` o `"es"`).
- Procesamiento de audio largo mediante segmentación automática en ventanas de 35 segundos cerca de puntos de silencio.
- Remuestreo automático de audio de entrada a 16 kHz.
- Interfaz de línea de comandos con salida en varios formatos (por ejemplo JSON).
- No soporta tool calling, function calling, agentes, visión ni audio de salida; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción local de reuniones en Mac: el modelo procesa audio de 16 kHz y devuelve texto con marcas de tiempo de palabra, lo que permite generar actas con referencias temporales sin enviar el audio a la nube, gracias a su ejecución sobre MLX en Apple Silicon.
- Generación de subtítulos: las marcas de tiempo por palabra y los modos verbatim/clean permiten producir subtítulos sincronizados y, opcionalmente, un texto limpio para lectura, útil en pipelines de vídeo.
- Dictado y notas de voz: con 0,45B de parámetros y 0,565 GB de pesos, el modelo cabe en un Mac portátil y permite dictado offline con selección automática de idioma para usuarios multilingües.
- Anonimización y análisis de llamadas: la transcripción verbatim conserva el contenido literal necesario para auditar conversaciones, y el procesamiento local evita exponer datos personales a terceros.
- Investigación en ASR multilingüe: al ser una conversión MLX de código abierto con licencia Apache 2.0, sirve como base para experimentos de cuantización y evaluación de precisión en 14 idiomas.
- Indexación y búsqueda de archivos de audio: las marcas de tiempo por palabra permiten construir índices buscables sobre grabaciones largas segmentadas automáticamente en ventanas de 35 segundos.
- Prototipado en aplicaciones macOS: la integración vía `mlx_audio.stt` y la CLI facilitan incorporar transcripción a herramientas locales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las comprobaciones realizadas son pruebas funcionales de humo (recarga con `strict=True`, transcripción verbatim y clean en inglés, una muestra larga en inglés y selección automática de español, todas con marcas de tiempo), no un benchmark completo de precisión, y no afirma que las salidas cuantizadas sean siempre iguales a las del modelo original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible como cifra oficial; el fichero de pesos ocupa 0,565 GB, pero la model card advierte explícitamente que el tamaño del fichero de pesos no es una estimación de memoria pico.
- Hardware objetivo: Apple Silicon (MLX), con `mlx==0.32.4` y una build de mlx-audio que incluya soporte de Cohere ASR v2 (PR #1281).
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este port, que está diseñado para MLX en Apple Silicon.
- Cabe en equipos de consumo Apple Silicon; no se especifican modelos concretos de chip ni requisitos mínimos de memoria unificada.
- Despliegue: `mlx_audio.stt` (API Python) y CLI `python -m mlx_audio.stt.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este port.
- Latencia y throughput: no disponibles. La inferencia es greedy y secuencial, sin decodificación por lotes ni beam search.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/cohere-transcribe-2.0-nano-8bit (este) | 0,45B | ventanas de 35 s | 14 | Apache 2.0 | MLX en Apple Silicon |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 0,45B | no disponible | 14 | Apache 2.0 | checkpoint original en Hugging Face |
| Otras variantes de Cohere Transcribe 2 | no disponible | no disponible | no disponible | no disponible | colección de nativ-community en Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada, por lo que no es posible comparar rendimiento numérico.

## Limitaciones y advertencias

- Las comprobaciones de validación son pruebas funcionales de humo, no un benchmark de precisión; no hay garantía de que la salida cuantizada sea idéntica a la del modelo original.
- La selección automática de idioma no devuelve una etiqueta del idioma detectado.
- No se implementan decodificación por lotes, beam search ni una API independiente de alineamiento forzado.
- La inferencia es greedy y secuencial, lo que puede limitar el throughput en volúmenes altos.
- El audio largo se segmenta en ventanas de 35 segundos cerca de puntos de silencio; la calidad en fronteras de segmento no está documentada.
- Requiere hardware Apple Silicon y versiones específicas de `mlx` y `mlx-audio`; no es portable a GPU CUDA en este formato.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; deben consultarse en la model card del modelo original.
- Licencia Apache 2.0, que permite uso comercial; el port está mantenido por Neywa Labs Inc. y atribuye el checkpoint original a Cohere Labs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-nano-8bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Colección de variantes de Cohere Transcribe 2: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio (repositorio): https://github.com/Neywa-Labs/mlx-audio
- MLX Audio PR #1281 (soporte Cohere ASR v2): https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementación de referencia Cohere ASR v2 en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
