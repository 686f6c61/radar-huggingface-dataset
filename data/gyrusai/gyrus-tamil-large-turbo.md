# GyrusAI/gyrus-tamil-large-turbo

## Resumen

gyrus-tamil-large-turbo es un modelo de reconocimiento automático del habla (ASR) para tamil, desarrollado por GyrusAI como un ajuste fino de openai/whisper-large-v3-turbo. Mantiene la arquitectura encoder-decoder de Whisper (32 capas de encoder y 4 de decoder) con 815 millones de parámetros, pero amplía el vocabulario del tokenizador con 5.000 tokens específicos de tamil hasta alcanzar 56.866 entradas.

La innovación principal es la tokenización: el tokenizador original de Whisper codifica el tamil a razón de aproximadamente un carácter por token (unos 8 tokens por palabra), mientras que con los tokens añadidos se reduce a unos 2 tokens por palabra. Esto implica que el decoder ejecuta aproximadamente 4 veces menos pasos y que palabras y sufijos tamil se manejan como unidades completas.

El modelo se distribuye bajo licencia MIT y está pensado para transcripción de voz en tamil con un equilibrio entre precisión y velocidad, siendo la variante más rápida de la familia Gyrus Tamil junto a gyrus-tamil-large (más preciso) y gyrus-tamil-medium.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), 32 capas de encoder / 4 capas de decoder |
| Parametros totales | 815.278.080 (0,81 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; clips de ~12 s en FLEURS y ~6 s en Common Voice según las mediciones) |
| Tipos de cuantizacion | no disponible (mediciones publicadas en FP32) |
| Idiomas soportados | tamil (ta) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder para ASR, y se ajusta para tamil. La modificación estructural clave es la ampliación del vocabulario con 5.000 tokens tamil adicionales (56.866 en total), lo que reduce la longitud de las secuencias generadas en el decoder y mejora la representación de palabras y sufijos completos.

El repositorio incluye además modelos de lenguaje n-gram utilizados por el modo de decodificación "best" (beam search de tamaño 8 con fusión de LM a nivel de token y rescoring con LM). Según la model card, los conjuntos de test no se usaron para entrenamiento y todos los ajustes de decodificación se eligieron sobre conjuntos de desarrollo separados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Advertencia técnica importante del autor: los ids de los tokens tamil añadidos quedan por encima de los ids de timestamp de Whisper, por lo que la decodificación estándar de transformers (incluido el fragmento de ejemplo con `pipeline()` o `model.generate()`) trunca el texto. El autor indica que debe usarse el script `infer.py` incluido en el repositorio.

## Capacidades

- Reconocimiento automático del habla en tamil con salida de texto.
- Dos modos de decodificación: "greedy" (búsqueda voraz simple) y "best" (beam search 8 + fusión de LM n-gram a nivel de token + rescoring con LM).
- Tokenización optimizada para tamil: aproximadamente 2 tokens por palabra frente a ~8 del Whisper original, con unas 4 veces menos pasos de decoder.
- Manejo de palabras y sufijos tamil como unidades únicas gracias a los 5.000 tokens añadidos.
- Compatible con el ecosistema transformers y con endpoints (tag `endpoints_compatible`).
- No dispone de soporte de tool calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en tamil para medios y archivos: el modelo convierte grabaciones en texto con WER de 17,04 % en FLEURS (modo "best"), adecuado para subtitulado y digitalización de contenido en tamil.
- Atención al cliente en tamil: transcripción de llamadas o mensajes de voz con clips cortos (~6-12 s) donde el modelo rinde mejor, integrándose en pipelines de ASR para generar transcripciones que alimenten sistemas de tickets.
- Generación de subtítulos para vídeo: con decodificación "greedy" en batch 16 se maximiza el throughput, útil para procesar horas de audio en lote en una sola GPU.
- Investigación lingüística sobre tamil: la tokenización con ~2 tokens por palabra y los tokens de sufijo facilitan el análisis morfológico de las transcripciones.
- Evaluación comparativa de ASR en lenguas de bajos recursos: el modelo sirve como referencia reproducible en FLEURS (config `ta_in`) y Common Voice (config `ta`) con métricas WER/CER publicadas.
- Aplicaciones de accesibilidad: dictado y transcripción en tamil para usuarios con discapacidad auditiva o para interfaces de voz, aprovechando la licencia MIT para integrarlo en productos propietarios.
- Procesamiento por lotes en servidores con una sola GPU: las mediciones en FP32 sobre una RTX 3090 indican que el modelo está diseñado para despliegues de un solo acelerador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), WER / CER en %, con normalización de texto tamil de Gyrus. Menor es mejor. Medidos en FP32 sobre una RTX 3090.

| Modelo | Decodificación | FLEURS (Tamil test) | Common Voice (Tamil test) |
|---|---|---|---|
| Whisper large-v3 (original, referencia) | greedy | 44,27 / 10,56 | 49,72 / 11,26 |
| gyrus-tamil-large | greedy | 16,07 / 3,34 | 23,50 / 3,95 |
| gyrus-tamil-large | best | 15,32 / 3,17 | 22,89 / 3,79 |
| **gyrus-tamil-large-turbo** | greedy | 18,37 / 4,27 | 26,52 / 4,69 |
| **gyrus-tamil-large-turbo** | **best** | **17,04 / 4,11** | **25,12 / 4,33** |
| gyrus-tamil-medium | greedy | 17,83 / 4,33 | 24,34 / 4,00 |
| gyrus-tamil-medium | best | 16,36 / 3,66 | 24,34 / 4,10 |

Con el normalizador de texto de Whisper (`BasicTextNormalizer`), que elimina signos vocálicos y el pulli (்) y parte palabras en ellos, los números son más bajos y solo comparables con otros resultados que usen ese normalizador:

| Modelo | Decodificación | FLEURS (Tamil test) | Common Voice (Tamil test) |
|---|---|---|---|
| Whisper large-v3 (original, referencia) | greedy | 18,31 / 10,47 | 17,93 / 9,59 |
| gyrus-tamil-large | greedy | 7,28 / 5,03 | 6,61 / 3,78 |
| gyrus-tamil-large | best | 7,00 / 4,88 | 6,47 / 3,71 |
| **gyrus-tamil-large-turbo** | greedy | 8,57 / 6,02 | 7,89 / 4,38 |
| **gyrus-tamil-large-turbo** | **best** | **8,18 / 5,88** | **7,33 / 4,19** |
| gyrus-tamil-medium | greedy | 8,43 / 6,04 | 7,13 / 3,96 |
| gyrus-tamil-medium | best | 7,56 / 5,35 | 7,13 / 4,06 |

Tamaños de los conjuntos de test: FLEURS Tamil, 582 clips; Common Voice Tamil, 500 clips. La información disponible sobre velocidad (tabla de × tiempo real en RTX 3090, FP32, greedy batch 16 y best batch 6) está truncada y no incluye cifras completas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,81 B de parámetros en FP32 los pesos ocupan aproximadamente 3,3 GB, por lo que la inferencia cabe holgadamente en GPUs de 8 GB o más (estimación basada en el tamaño de parámetros, no en mediciones publicadas).
- GPU recomendadas: el autor midió en una RTX 3090 en FP32; cualquier GPU con al menos ~8 GB de VRAM debería ser suficiente para inferencia en precisión completa.
- Cabe en GPU de consumo: sí, en GPUs consumer tipo RTX 3090 o superiores; no se han publicado mediciones en GPUs de gama inferior.
- Opciones de despliegue: transformers con el script `infer.py` del repositorio; el autor advierte explícitamente de no usar `pipeline()` ni `model.generate()` por el truncado de texto. Compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada (la tabla de velocidad está truncada); las mediciones se hicieron en FP32 sobre RTX 3090 con clips de ~12 s (FLEURS) y ~6 s (Common Voice).

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Vocabulario | FLEURS Tamil (best, normalización Gyrus) | Common Voice Tamil (best, normalización Gyrus) | Licencia |
|---|---|---|---|---|---|---|
| gyrus-tamil-large-turbo | whisper-large-v3-turbo | 0,81 B | 56.866 | 17,04 / 4,11 | 25,12 / 4,33 | MIT |
| gyrus-tamil-large | Whisper large-v3 | no disponible | no disponible | 15,32 / 3,17 | 22,89 / 3,79 | no disponible |
| gyrus-tamil-medium | Whisper medium | no disponible | no disponible | 16,36 / 3,66 | 24,34 / 4,10 | no disponible |
| Whisper large-v3 (original) | — | no disponible | no disponible | 44,27 / 10,56 (greedy) | 49,72 / 11,26 (greedy) | MIT (Whisper) |

La variante turbo es la más rápida de la familia según el autor, con una precisión ligeramente inferior a gyrus-tamil-large y comparable a gyrus-tamil-medium, pero con menor coste computacional de decoder (4 capas frente a las de large-v3).

## Limitaciones y advertencias

- Solo soporta tamil (ta); no está entrenado para otros idiomas.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados.
- Las métricas dependen fuertemente del normalizador de texto: con `BasicTextNormalizer` de Whisper los WER bajan artificialmente porque elimina signos vocálicos y el pulli, por lo que no deben compararse entre normalizadores distintos.
- La decodificación estándar de transformers (`pipeline()`, `model.generate()`) trunca el texto por la posición de los ids de tokens tamil añadidos; es obligatorio usar `infer.py`.
- No se dispone de datos sobre sesgos, tasa de alucinación ni comportamiento fuera de los dominios de FLEURS y Common Voice.
- No se han publicado mediciones de cuantización ni de velocidad completas; las cifras de rendimiento disponibles son en FP32 sobre RTX 3090.
- El repositorio ocupa 6,3 GB, muy por encima del tamaño de los pesos en FP32, previsiblemente por incluir los modelos de lenguaje n-gram del modo "best".
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GyrusAI/gyrus-tamil-large-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Variante más precisa: https://huggingface.co/GyrusAI/gyrus-tamil-large
- Variante media: https://huggingface.co/GyrusAI/gyrus-tamil-medium
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Paper de Whisper (referenciado en los tags): https://arxiv.org/abs/2212.04356
