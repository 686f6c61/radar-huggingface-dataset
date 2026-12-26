# GyrusAI/gyrus-tamil-medium

## Resumen

gyrus-tamil-medium es un modelo de reconocimiento automático del habla (ASR) para tamil, desarrollado por GyrusAI como un ajuste fino de openai/whisper-medium. Se trata de un modelo encoder-decoder de tipo transformer con 774 millones de parámetros, orientado a transcripción de audio en tamil con una precisión muy superior a la del Whisper original en ese idioma.

Su principal innovación es la ampliación del vocabulario con 10.000 tokens específicos de tamil (hasta 61.865 en total). Mientras que el tokenizador original de Whisper codifica el tamil a razón de un carácter por token (aproximadamente 8 tokens por palabra), el vocabulario ampliado reduce la necesidad a unos 2 tokens por palabra, lo que acelera la decodificación unas cuatro veces y permite tratar palabras y sufijos completos como unidades.

El modelo forma parte de una familia de tres variantes (large, large-turbo y medium) y se publica bajo licencia Apache 2.0, con pesos en safetensors. Es relevante para equipos que necesitan ASR de calidad en una lengua de bajos recursos como el tamil sin depender de modelos propietarios ni de reentrenamientos costosos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 24 capas de encoder y 24 de decoder |
| Parámetros totales | 774.097.920 (0,76 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantización | No disponible explícitamente; pesos en FP32 y compatibles con cuantizaciones estándar de Whisper |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-medium, un transformer encoder-decoder con 24 capas en el encoder y 24 en el decoder. GyrusAI añadió 10.000 tokens de tamil al vocabulario original, elevándolo hasta 61.865 entradas, y realizó un ajuste fino sobre datos de tamil. El repositorio incluye además los modelos de lenguaje n-gram utilizados en el modo de decodificación más preciso y un script (`infer.py`) para ejecutar la inferencia.

El detalle de los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la información proporcionada. Sí se indica que los conjuntos de test nunca se emplearon para entrenamiento y que todos los ajustes de decodificación se eligieron sobre conjuntos de desarrollo separados. Un detalle técnico importante: los identificadores de los tokens tamil añadidos están por encima de los identificadores de timestamp de Whisper, por lo que la decodificación estándar de transformers (incluida la de `pipeline()` o `model.generate()`) corta el texto; debe usarse el script `infer.py` del repositorio.

## Capacidades

- Transcripción de voz a texto en tamil (automatic speech recognition).
- Dos modos de decodificación: búsqueda voraz (greedy) y modo "best", que combina búsqueda por haz (beam search de 8), fusión de LM a nivel de token y rescoring con LM.
- Manejo eficiente de la morfología tamil gracias a los tokens específicos del idioma (palabras y sufijos completos como unidades).
- Compatible con el ecosistema transformers y con los endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de visión, audio generation, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de contenido audiovisual en tamil: subtitulado de vídeos, podcasts y programas de televisión, con un WER de 16,36 % en FLEURS que lo hace viable para producción con revisión humana ligera.
- Atención al cliente por voz en tamil: integración en IVR o call centers para transcribir llamadas y alimentar sistemas de análisis de sentimiento o enrutamiento automático.
- Generación de corpus etiquetados: transcripción de grabaciones para construir datasets de texto o entrenar otros modelos en tamil.
- Accesibilidad: subtítulos en tiempo real para personas sordas en contenidos en tamil.
- Asistentes de voz y comandos hablados: el modelo procesa el audio de entrada para convertirlo en texto antes de pasarlo a un agente o sistema de respuestas.
- Búsqueda sobre archivos de audio: indexación semántica de grabaciones transcritas para motores de búsqueda internos en organizaciones que operan en tamil.
- Investigación lingüística: análisis de frecuencia, morfología o dialectos a partir de transcripciones automáticas.

## Benchmarks y rendimiento

Resultados declarados por el autor, WER / CER en % (menor es mejor), medidos en FP32 sobre una RTX 3090, con normalización de texto tamil de Gyrus.

| Modelo | Decodificación | FLEURS (test tamil) | Common Voice (test tamil) |
|---|---|---|---|
| Whisper large-v3 (referencia) | greedy | 44,27 / 10,56 | 49,72 / 11,26 |
| gyrus-tamil-large | greedy | 16,07 / 3,34 | 23,50 / 3,95 |
| gyrus-tamil-large | best | 15,32 / 3,17 | 22,89 / 3,79 |
| gyrus-tamil-large-turbo | greedy | 18,37 / 4,27 | 26,52 / 4,69 |
| gyrus-tamil-large-turbo | best | 17,04 / 4,11 | 25,12 / 4,33 |
| gyrus-tamil-medium | greedy | 17,83 / 4,33 | 24,34 / 4,00 |
| gyrus-tamil-medium | best | 16,36 / 3,66 | 24,34 / 4,10 |

Los mismos resultados con el normalizador de texto de Whisper (`BasicTextNormalizer`), que elimina signos vocálicos tamil y el pulli (்), no son directamente comparables con la tabla anterior y solo deben contrastarse con otros resultados calculados con ese normalizador.

| Modelo | Decodificación | FLEURS (test tamil) | Common Voice (test tamil) |
|---|---|---|---|
| Whisper large-v3 (referencia) | greedy | 18,31 / 10,47 | 17,93 / 9,59 |
| gyrus-tamil-large | greedy | 7,28 / 5,03 | 6,61 / 3,78 |
| gyrus-tamil-large | best | 7,00 / 4,88 | 6,47 / 3,71 |
| gyrus-tamil-large-turbo | greedy | 8,57 / 6,02 | 7,89 / 4,38 |
| gyrus-tamil-large-turbo | best | 8,18 / 5,88 | 7,33 / 4,19 |
| gyrus-tamil-medium | greedy | 8,43 / 6,04 | 7,13 / 3,96 |
| gyrus-tamil-medium | best | 7,56 / 5,35 | 7,13 / 4,06 |

Los conjuntos de test de FLEURS (582 clips) y Common Voice (500 clips) nunca se usaron para entrenamiento. Los resultados no están verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 0,76 B de parámetros; en FP32 se necesita aproximadamente el tamaño del repositorio (6,1 GB) más memoria de activaciones, y en FP16 o cuantizaciones de 8 bits baja a unos 1,5-2 GB.
- GPU recomendadas: las mediciones del autor se realizaron en una RTX 3090; el modelo cabe holgadamente en RTX 4090, RTX 3090, A100 o H100.
- GPU consumer: sí, cabe en cualquier GPU consumer con 6 GB o más de VRAM en FP16, y en modelos de 4 GB con cuantización de 8 bits.
- Opciones de despliegue: transformers (con el script `infer.py` del repositorio, no con `pipeline()`); se puede servir a través de los endpoints de Hugging Face. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Whisper estándar es probable que se puedan adaptar, dato no confirmado.
- Latencia y throughput: el autor indica que mide la velocidad en "× tiempo real" sobre una RTX 3090 en FP32 y remite a RESULTS.md, pero los valores concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS tamil (best) | Licencia |
|---|---|---|---|---|
| gyrus-tamil-medium | 0,76 B | No disponible | 16,36 % | Apache 2.0 |
| gyrus-tamil-large | No disponible | No disponible | 15,32 % | Apache 2.0 |
| Whisper large-v3 (original) | No disponible | 30 s audio | 44,27 % (greedy) | MIT |
| openai/whisper-medium (base) | 764 M | 30 s audio | No disponible en la información dada | MIT |

El modelo se sitúa entre el large-turbo y el large de la propia familia en cuanto a precisión, con un WER de 16,36 % en FLEURS frente al 44,27 % del Whisper large-v3 original medido con el mismo normalizador. El detalle de los parámetros de los modelos comparables no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta tamil (idioma `ta`); no está entrenado para otros idiomas ni para mezcla de idiomas.
- Los resultados de los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Advertencia técnica del autor: no usar `pipeline()` ni `model.generate()` directamente, porque los tokens tamil añadidos están por encima de los IDs de timestamp de Whisper y la decodificación estándar corta el texto; hay que usar `infer.py`.
- La ventana de audio es de 30 segundos, propia de Whisper; grabaciones más largas requieren segmentación previa.
- La comparación con otros modelos publicados debe hacerse con el mismo normalizador de texto; los resultados con el normalizador tamil de Gyrus y con el `BasicTextNormalizer` de Whisper no son comparables entre sí.
- No se dispone de datos sobre sesgos, tasa de alucinación ni rendimiento en dominios específicos (música, ruido, acentos) en la información proporcionada.
- Duración de la licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- El modelo es de tipo ASR únicamente; no debe esperarse capacidad de generación de texto libre, tool calling ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GyrusAI/gyrus-tamil-medium
- gyrus-tamil-large: https://huggingface.co/GyrusAI/gyrus-tamil-large
- gyrus-tamil-large-turbo: https://huggingface.co/GyrusAI/gyrus-tamil-large-turbo
- Guía de uso de la familia: https://github.com/gyrusai/gyrus-tamil-asr
- Modelo base: https://huggingface.co/openai/whisper-medium
- Código de Whisper: https://github.com/openai/whisper
- Resultados detallados: RESULTS.md en el repositorio de Hugging Face
- Paper de referencia de Whisper: arXiv:2212.04356
