# Moear/AzurLane-GPT-SoVITS-V5turbo

## Resumen

AzurLane-GPT-SoVITS-V5turbo es un conjunto de pesos experimentales de síntesis de voz (text-to-speech) con clonación de voz, obtenido mediante ajuste fino del modelo base lj1995/GPT-SoVITS (variante V5turbo) sobre un corpus de voces del videojuego Azur Lane. Lo publica el usuario Moear en Hugging Face y su propósito es reproducir el timbre de los personajes del juego usando una única arquitectura GPT + SoVITS compartida, donde el timbre se controla mediante un audio de referencia por personaje.

El modelo cubre 933 identificadores de voz de entrenamiento (902 ID de navío más voces TB) con 50.759 clips y aproximadamente 138,3 horas de audio, mayoritariamente en japonés (49.727 clips) con una minoría en chino (1.032 clips). El repositorio ocupa 2,5 GB e incluye los checkpoints GPT de las épocas 1 a 15, dos LoRA de SoVITS de rango 32 y metadatos auxiliares (tabla de voces, CSV de hablantes para Neiroha y sumas SHA256).

Es relevante ahora porque la variante V5turbo de GPT-SoVITS introduce un nuevo pipeline de inferencia (paso de 4, CFG 0) y porque el autor publica una evaluación comparativa reproducible frente al modelo oficial en cero muestras, con métricas de similitud de timbre (ERes2NetV2, WavLM) y tasas de error de transcripción. Los resultados muestran que el ajuste fino mejora la similitud de timbre en japonés pero no supera al modelo oficial en tasa de error, lo que convierte al repositorio en un caso de estudio útil sobre los compromisos del ajuste fino en TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V5turbo (GPT autorregresivo + SoVITS, con HuBERT y BERT como codificadores de referencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt` para GPT, `.pth` para SoVITS y vocoder) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-SoVITS en su variante V5turbo: un componente GPT que modela la secuencia de tokens semánticos a partir del texto y de la referencia de audio, y un componente SoVITS (basado en VITS) que convierte esas representaciones en forma de onda mediante un vocoder. La entrada de referencia se procesa con HuBERT y BERT, de modo que el timbre del personaje se especifica en tiempo de inferencia con un clip de audio y su transcripción, sin necesidad de un modelo separado por personaje.

El ajuste fino se realizó sobre el snapshot de datos `Moear/AzurLane-Voice-20261118` (commit `39d126bfbaf30311b0518ca8549cc820fc98d92c`), con 50.759 clips y unas 138,3 horas de audio en 933 voces de entrenamiento. Se conservan los checkpoints GPT de las épocas 1 a 15 y dos LoRA de SoVITS de rango 32 (épocas 1 y 2). La inferencia de evaluación se ejecutó con 4 pasos y CFG 0. El autor indica que las LoRA de SoVITS dependen de la misma versión de los pesos oficiales de SoVITS, y que la combinación recomendada para empezar es GPT época 15 con el SoVITS oficial V5turbo.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés y chino a partir de texto.
- Clonación de voz mediante audio de referencia: un mismo par GPT + SoVITS sirve para todos los personajes y el timbre se selecciona con el clip de referencia y su transcripción.
- Control de variantes de voz: el conjunto de datos incluye etiquetas separadas de idioma y de variante (doblaje chino, segunda voz japonesa y voces TB), con entradas independientes en la tabla de voces.
- Reproducción de 902 identificadores de navío más 114 clips de TB.
- Integración con el servidor local de GPT-SoVITS (API en `http://127.0.0.1:9880`) en modo de hablante.
- Integración con el cliente Neiroha mediante un conjunto de voces importado (`azurlane-voices-v5turbo`) y una tabla CSV de hablantes.
- No dispone de tool calling, razonamiento multi-paso, visión ni otras capacidades de modelo de lenguaje: es exclusivamente un modelo de voz.

## Casos de uso

- Doblaje de contenido de fans de Azur Lane: el modelo permite generar líneas nuevas con la voz de un personaje concreto seleccionando su clip de referencia de la tabla de voces, útil para vídeos, mods o audiolibros no comerciales.
- Prototipado de asistentes con voz de personaje: mediante el servidor local en el puerto 9880 y el modo de hablante, un asistente conversacional puede emitir respuestas con una voz consistente a lo largo de la sesión.
- Investigación sobre clonación de voz de pocos disparos: el repositorio incluye checkpoints de 15 épocas y dos LoRA de SoVITS, lo que permite estudiar el efecto del número de épocas y del ajuste de SoVITS sobre la similitud de timbre y la inteligibilidad.
- Evaluación reproducible de TTS: los informes `evaluation-summary.json`, `result.json` e `input-digest.json` y las sumas SHA256 permiten replicar la comparativa frente al modelo oficial con las mismas 40 frases y 16 voces.
- Generación de audio multilingüe para un mismo personaje: el corpus incluye 1.032 clips en chino, de modo que se puede sintetizar en chino con referencia japonesa (escenario de clonación entre idiomas) o con referencia china.
- Integración en pipelines de contenido: la API local de GPT-SoVITS permite encadenar la síntesis con herramientas de edición o de generación de vídeo, seleccionando el hablante por ID desde el CSV de Neiroha.
- Creación de bancos de voces para juegos o mods: la tabla `voices.json` con `reference.preset_path`, `reference.text` y `reference_language` facilita construir un catálogo de voces reutilizable.

## Benchmarks y rendimiento

El autor publica una comparativa sobre 16 voces y 40 frases reservadas (24 en japonés y 16 en chino), con las mismas referencias de audio para todas las configuraciones. En chino, 14 de las 16 frases usan referencia japonesa, por lo que la métrica refleja principalmente clonación entre idiomas. Las columnas de timbre son similitud ERes2NetV2 / WavLM (más alto es mejor); las de error son tasas de error de transcripción automática (más bajo es mejor).

| Configuración | Timbre japonés (ERes2NetV2 / WavLM) | Error kana japonés | Timbre chino (ERes2NetV2 / WavLM) | Error carácter chino |
|---|---:|---:|---:|---:|
| V2ProPlus (ja 12+8, zh 14+8) | 0,7935 / 0,9197 | 5,87 % | 0,7131 / 0,9251 | 4,13 % |
| Oficial V5turbo cero muestras | 0,8079 / 0,9278 | 4,01 % | 0,7201 / 0,9332 | 2,87 % |
| GPT 15 + SoVITS oficial | 0,8170 / 0,9242 | 5,29 % | 0,7130 / 0,9282 | 4,85 % |
| GPT oficial + SoVITS LoRA 2 | 0,7440 / 0,9212 | 4,15 % | 0,6223 / 0,9259 | 2,51 % |
| GPT 12 + SoVITS LoRA 2 | 0,7476 / 0,9259 | 6,29 % | 0,6263 / 0,9275 | 2,51 % |
| GPT 15 + SoVITS LoRA 1 | 0,7566 / 0,9182 | 4,86 % | 0,6224 / 0,9210 | 5,21 % |
| GPT 15 + SoVITS LoRA 2 | 0,7590 / 0,9202 | 4,29 % | 0,6187 / 0,9259 | 5,57 % |

Lectura de los datos: la configuración GPT 15 + SoVITS oficial obtiene la mejor similitud ERes2NetV2 en japonés (0,8170 frente a 0,8079 del oficial en cero muestras), pero empeora la tasa de error de kana (5,29 % frente a 4,01 %) y la similitud WavLM (0,9242 frente a 0,9278). En chino, el modelo oficial en cero muestras gana en ambas métricas de timbre y en tasa de error. Las configuraciones con LoRA de SoVITS reducen de forma notable la similitud ERes2NetV2 (hasta 0,6187 en chino), aunque en algunos casos mejoran la tasa de error de carácter (2,51 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 2,5 GB, pero no se detalla el consumo en memoria de cada componente (GPT, SoVITS, HuBERT, BERT y vocoder).
- GPU recomendadas: no disponible. El autor no publica requisitos de GPU ni tiempos de inferencia.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible. El flujo de instalación descrito está orientado a Windows mediante el paquete portable Neiroha-GPT-SoVITS V1.1.0, sin especificar hardware mínimo.
- Opciones de despliegue: servidor local de GPT-SoVITS (`start_portable.bat serve`, API en `http://127.0.0.1:9880`), WebUI oficial de GPT-SoVITS (`python webui.py`) y cliente Neiroha con proveedor GPT-SoVITS en modo de hablante. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Solo se indica que la evaluación se realizó con 4 pasos de muestreo y CFG 0.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AzurLane-GPT-SoVITS-V5turbo | TTS con clonación (GPT-SoVITS V5turbo ajustado) | ja, zh | 50.759 clips, ~138,3 h, 933 voces | no disponible | Hugging Face, 0 descargas, 2 likes |
| lj1995/GPT-SoVITS (V5turbo oficial) | TTS con clonación, cero muestras | no disponible en la información | no disponible | no disponible en la información | Hugging Face (modelo base) |
| AzurLane-GPT-SoVITS-v2ProPlus | TTS con clonación (versión anterior del mismo autor) | no disponible en la información | no disponible en la información | no disponible | Hugging Face (referenciado en la model card) |

Frente al modelo base oficial, el ajuste fino gana en similitud ERes2NetV2 en japonés (0,8170 frente a 0,8079) pero pierde en WavLM y en tasa de error de kana (5,29 % frente a 4,01 %); en chino pierde en las tres métricas. Frente a la versión anterior V2ProPlus, la configuración GPT 15 + SoVITS oficial mejora la similitud ERes2NetV2 en japonés (0,8170 frente a 0,7935) y en chino (0,7130 frente a 0,7131, prácticamente igual), mientras que la tasa de error de kana empeora (5,29 % frente a 5,87 % en V2ProPlus, es decir, mejora ligeramente) y la de carácter chino empeora (4,85 % frente a 4,13 %).

## Limitaciones y advertencias

- El propio autor califica los pesos como experimentales y recomienda, para japonés, empezar por el V5turbo oficial en cero muestras antes que por este ajuste fino.
- El ajuste fino no mejora de forma uniforme al modelo oficial: en chino pierde en similitud de timbre y en tasa de error de carácter, y en japonés empeora la tasa de error de kana.
- Las LoRA de SoVITS empeoran la similitud ERes2NetV2 respecto al SoVITS oficial en todas las configuraciones evaluadas, según los datos del autor.
- La evaluación en chino usa en 14 de 16 casos referencias en japonés, por lo que mide sobre todo clonación entre idiomas y no rendimiento nativo en chino.
- La licencia no está declarada en el repositorio, lo que impide determinar si se permite el uso comercial; debe consultarse con el autor antes de cualquier uso en producción.
- Los derechos sobre las voces, diálogos y personajes del juego pertenecen a sus titulares; el autor remite a la descripción del conjunto de datos para las cuestiones de procedencia.
- El modelo es solo de voz: no procesa texto como un LLM ni admite tool calling, agentes o razonamiento multi-paso.
- No hay datos publicados sobre sesgos, tasas de alucinación en la síntesis, comportamiento fuera de dominio ni latencia en producción.
- Las dependencias de versión son estrictas: las LoRA de SoVITS requieren la misma versión de los pesos oficiales de SoVITS, y el flujo de entrenamiento y evaluación usa el commit `6d51ffceafbf` de GPT-SoVITS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-V5turbo
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Moear/AzurLane-Voice-20261118
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS
- Pesos preentrenados oficiales: https://huggingface.co/lj1995/GPT-SoVITS/tree/main
- Repositorio GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Commit de referencia de GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS/commit/6d51ffceafbf240145619af4c92408a6e54b7924
- Notas de la versión V5: https://github.com/RVC-Boss/GPT-SoVITS#v5-release-notes
- Paquete portable Neiroha-GPT-SoVITS V1.1.0: https://github.com/Neiroha/Neiroha-GPT-SoVITS/releases/tag/V1.1.0
- Cliente Neiroha: https://github.com/Neiroha/Neiroha/releases
- Configuración del proveedor GPT-SoVITS en Neiroha: https://neiroha.github.io/workflow/providers/gpt-sovits
- ZIP de referencias de todos los personajes: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/40750a1e7c185d7b1f1a0ffb1d74bd7491a15de7/neiroha-all-characters.zip
- Model card de la versión anterior: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus
