# AustinJiangH/voixful-granite-speech-5.0-2b

## Resumen

voixful-granite-speech-5.0-2b es una conversión del modelo ibm-granite/granite-speech-5.0-2b de IBM al formato Core AI de Apple (`.aimodel`), realizada por AustinJiangH para el motor de inferencia Voixful y la aplicación de dictado PrivoVoice. El modelo original es un LLM de 2B parámetros aumentado con capacidad de habla: combina un encoder Conformer con block-attention, un proyector Q-Former y un LLM Granite 4.0 de 1B, y produce transcripciones con puntuación y mayúsculas en inglés, francés, alemán, español, portugués y japonés, con detección automática de idioma.

La relevancia de esta ficha no está en el modelo base, sino en la conversión: el autor publica mediciones de latencia y huella de memoria en un Apple M5 Pro que muestran una mejora sustancial frente a la ejecución del mismo modelo con MLX (mlx-audio 0.6.10, bf16) y frente a una compilación previa del propio repositorio. Según la model card, la build actual transcribe un clip de 10,0 s en 333,1 ms y uno de 25,7 s en 633,3 ms, un 44 % más rápido que MLX, con una memoria pico de 0,82 GB frente a los 2,1 GB de la build anterior.

El modelo está pensado exclusivamente para reconocimiento automático de voz (ASR) en local sobre Apple Silicon, con licencia Apache-2.0 heredada de IBM. No incluye traducción de voz y requiere macOS 27 y una versión de Voixful posterior a 0.6.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM aumentado con habla: encoder Conformer con block-attention, proyector Q-Former y LLM Granite 4.0 de 1B; conversión a programa Core AI (`.aimodel`) |
| Parametros totales | 2B (modelo base granite-speech-5.0-2b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 8 s, 20 s y 36 s (`encode_400`, `encode_1000`, `encode_1800`); decodificación de hasta 360 tokens |
| Tipos de cuantizacion | pesos int8 con una escala por cada 32 canales de entrada; activaciones fp16 |
| Idiomas soportados | en, fr, de, es, pt, ja (con detección automática de idioma) |
| Licencia | apache-2.0 (pesos derivados de IBM, redistribuidos bajo Apache-2.0) |
| Formato de pesos | Core AI `.aimodel` (`main.mlirb`, `main.hash`, `metadata.json`, `granite5.json`, `tokens.json`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de LLM aumentado con habla: un encoder Conformer con block-attention procesa el audio, un proyector Q-Former alinea las representaciones acústicas con el espacio del LLM, y un Granite 4.0 de 1B genera la transcripción. La conversión a Core AI reexpresa los pesos como funciones del programa: el encoder usa proyecciones fusionadas, block attention como una única llamada de scaled-dot-product attention con el término de posición relativa de Shaw y la máscara de padding, convoluciones 1×1 como Linears, BatchNorm plegado y el front-end mel dentro del grafo. El LLM se ejecuta con un único dispatch por pasada: `decode_g5_1800` empalma el prompt, lo prellena en una pasada causal y ejecuta toda la decodificación greedy como un bucle while dentro del grafo en GPU, con RoPE calculado en el grafo y la caché KV transportada por el bucle. La build anterior ejecutaba un dispatch por token (unos 63 ms por paso).

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esa información corresponde a la ficha de ibm-granite/granite-speech-5.0-2b y no está incluida en la información proporcionada. La innovación destacable de esta conversión es la eliminación del coste por token mediante el bucle de decodificación en grafo, la cuantización int8 con escala por 32 canales y la inclusión del front-end mel en el grafo. La cabeza CTC `out_llm.safetensors` del modelo original no se incluye, ya que la transcripción simple no la utiliza.

## Capacidades

- Reconocimiento automático de voz con transcripciones puntuadas y con mayúsculas.
- Detección automática de idioma entre inglés, francés, alemán, español, portugués y japonés.
- Procesamiento de audio en ventanas de 8 s, 20 s y 36 s, con padding a cero de las ventanas menores hacia la ventana de 36 s.
- Decodificación greedy de hasta 360 tokens por pasada.
- Ejecución en local en GPU mediante Core AI, sin conexión a servicios externos.
- Detokenización BPE en el host a partir de `tokens.json`.
- No soporta traducción de voz: el motor Voixful no la tiene cableada.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento.

## Casos de uso

- Dictado en local para aplicaciones de escritorio: PrivoVoice usa este modelo para transcribir voz a texto sin enviar audio a la nube, aprovechando la huella de 0,82 GB de memoria pico y la carga en frío de unos 10 s.
- Subtitulado y transcripción de reuniones en macOS: el modelo procesa clips de hasta 36 s por ventana con puntuación y mayúsculas, adecuado para generar actas o subtítulos en inglés, francés, alemán, español, portugués y japonés.
- Asistentes de voz con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo mediante Core AI, encaja en productos donde el audio no puede salir del equipo.
- Transcripción de notas de voz multilingües: la detección automática de idioma permite procesar grabaciones en varios idiomas sin configurar el idioma manualmente.
- Integración en pipelines de accesibilidad: dictado por voz para usuarios con movilidad reducida en aplicaciones macOS, con latencias de 333 ms para clips de 10 s.
- Evaluación comparativa de runtimes en Apple Silicon: el repositorio sirve como referencia para medir Core AI frente a MLX en tareas de ASR, con metodología documentada (mediana de 10 ejecuciones en caliente tras 2 descartadas).
- Procesamiento por lotes de archivos de audio en un Mac: la ventana de 36 s y la decodificación en un solo dispatch permiten encadenar transcripciones con un coste por clip bajo.

## Benchmarks y rendimiento

La model card incluye mediciones de latencia y precisión, no benchmarks estándar de ASR (WER sobre LibriSpeech, FLEURS u otros). Se reproducen a continuación los datos publicados.

Latencia en Apple M5 Pro (64 GB), macOS 27, GPU mediante Core AI, modelo cargado, mediana de 10 ejecuciones en caliente:

| Clip | Esta build | MLX (mlx-audio 0.6.10, bf16) | Diferencia |
|---|---|---|---|
| 10,0 s | 333,1 ms | 594,3 ms | 44 % más rápida |
| 25,7 s | 633,3 ms | 1139,2 ms | 44 % más rápida |

| Clip | Build anterior (palette4) | Esta build | Aceleración |
|---|---|---|---|
| 10,0 s | 1787 ms | 333,1 ms | 5,4× |
| 25,7 s | 3565 ms | 633,3 ms | 5,6× |

Precisión: texto idéntico al `generate` fp32 del modelo original en 31 de 33 clips de prueba (23 clips FLEURS en inglés, incluidos los dos clips de timing y un fixture, más 10 clips en francés, alemán, español, portugués y japonés). Las dos diferencias son una coma en un clip en español y 行為 → 好意 en un clip en japonés. La build anterior acertaba 21 de 33; la build MLX no se midió.

Huella:

| Métrica | Build anterior | Esta build |
|---|---|---|
| Tamano de descarga | 2079 MB | 2707 MB |
| Memoria pico | 2,1 GB | 0,82 GB |
| Primera carga (en frío) | 180–250 s, unos 58 GB de RSS pico durante la especialización | unos 10 s |

No se han publicado resultados de benchmarks estándar de ASR (WER, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware medido: Apple M5 Pro con 64 GB de memoria unificada, macOS 27, GPU mediante Core AI.
- Memoria pico de inferencia: 0,82 GB (build actual); la build anterior requería 2,1 GB.
- Tamano de descarga del repositorio: 2707 MB.
- Carga en frío: unos 10 s en la build actual; 180–250 s en la anterior, con unos 58 GB de RSS pico durante la especialización.
- Requiere macOS 27 sobre Apple Silicon; no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Despliegue mediante el motor Voixful (versión posterior a 0.6.0, rama `speed-vs-mlx` hasta la próxima release) y la aplicación PrivoVoice.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para este formato `.aimodel`.
- Throughput estimado a partir de las latencias publicadas: un clip de 10 s se transcribe en 333 ms y uno de 25,7 s en 633 ms, lo que equivale a un factor de tiempo real de aproximadamente 0,03× y 0,025× respectivamente en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| voixful-granite-speech-5.0-2b (esta ficha) | 2B | ventanas de 8/20/36 s, hasta 360 tokens de salida | en, fr, de, es, pt, ja | Apache-2.0 | Core AI `.aimodel`, Voixful, solo Apple Silicon |
| ibm-granite/granite-speech-5.0-2b (modelo base) | 2B | no disponible en la información proporcionada | en, fr, de, es, pt, ja | Apache-2.0 | safetensors, ecosistema Hugging Face / Transformers |
| granite-speech-5.0-2b vía MLX (mlx-audio 0.6.10, bf16) | 2B | no disponible | en, fr, de, es, pt, ja | Apache-2.0 | MLX, Apple Silicon |
| Build anterior del mismo repositorio (palette4) | 2B | ventanas equivalentes | en, fr, de, es, pt, ja | Apache-2.0 | Core AI, Neural Engine |

Frente al modelo base, esta conversión no cambia la calidad del modelo sino el runtime: misma arquitectura y mismos idiomas, con cuantización int8 y ejecución en GPU. Frente a MLX, la build actual es un 44 % más rápida en los dos clips medidos. Frente a la build anterior, es entre 5,4 y 5,6 veces más rápida y reduce la memoria pico de 2,1 GB a 0,82 GB, a costa de un mayor tamano de descarga (2707 MB frente a 2079 MB). No se dispone de comparación con otros modelos ASR como Whisper en la información proporcionada.

## Limitaciones y advertencias

- Solo transcripción: la traducción de voz no está implementada en el motor Voixful.
- Requiere macOS 27 sobre Apple Silicon y una versión de Voixful posterior a 0.6.0; no es portable a otras plataformas.
- La evaluación de precisión se basa en 33 clips (23 en inglés y 10 repartidos entre francés, alemán, español, portugués y japonés), una muestra pequena que no permite estimar el WER de forma robusta.
- Las mediciones de latencia se tomaron en una sesión con otras aplicaciones usando la GPU (0–27 % de utilización) y las de MLX y la build anterior en otra sesión con carga de fondo del 12–15 %; el autor lo advierte, por lo que las comparaciones entre sesiones tienen incertidumbre.
- La build MLX no se midió en precisión, solo en latencia.
- Riesgo de alucinación y de errores de puntuación o de caracteres en idiomas no latinos: la model card documenta un cambio 行為 → 好意 en japonés y una coma de diferencia en español.
- No se documentan sesgos específicos del modelo base en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero los pesos derivan de IBM y la atribución a IBM debe mantenerse.
- El repositorio tiene 7 descargas y 0 likes en el momento de la consulta, y la build se publicó el 2026-12-05 con actualización el 2026-12-10; es un artefacto reciente y poco validado por la comunidad.
- No se incluye la cabeza CTC del modelo original, por lo que no se puede usar para tareas que dependan de ella.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AustinJiangH/voixful-granite-speech-5.0-2b
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- Motor Voixful: https://github.com/AustinJiangH/voixful
- Aplicación PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
- Dataset FLEURS (CC-BY-4.0), usado en las mediciones: no se proporciona enlace en la información disponible
- Paper, blog o demo del modelo base: no disponible en la información proporcionada
