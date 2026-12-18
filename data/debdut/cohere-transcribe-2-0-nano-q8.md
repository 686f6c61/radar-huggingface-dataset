# debdut/cohere-transcribe-2.0-nano-q8

## Resumen

`debdut/cohere-transcribe-2.0-nano-q8` es una conversión cuantizada a 8 bits en formato MLX del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0-nano`, publicado por Cohere Labs. Se trata de un modelo ASR (automatic speech recognition) orientado a transcripción multilingüe con 14 idiomas soportados más detección automática de idioma, y con dos modos de salida: `verbatim`, que conserva muletillas y disfluencias, y `clean`, que las elimina.

La relevancia de esta ficha concreta radica en que es un artefacto derivado, no el modelo original: el autor `debdut` ha aplicado cuantización q8 en bfloat16 sobre los pesos originales y los ha empaquetado para ejecución en Apple Silicon mediante MLX. El repositorio ocupa 0,5 GB y el fichero `model.safetensors` pesa 486,7 MB, con 137.040.896 parámetros según los metadatos del Hub. La model card reporta métricas muy buenas en una evaluación propia de 36 muestras en 14 idiomas (WER global del 1,26 %, CER del 0,27 %, RTFx de 97,4x), aunque con resultados muy dispares por idioma.

El modelo está pensado para transcripción local de audio en equipos con GPU integrada de Apple, con soporte de streaming por tokens, troceado de audio de 35 s con 5 s de solapamiento y condicionamiento opcional mediante prompt de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (transcriptor ASR; detalles internos no disponibles) |
| Parametros totales | 137.040.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 35 s por chunk con 5 s de solapamiento) |
| Tipos de cuantizacion | q8 (bfloat16), formato MLX |
| Idiomas soportados | 14 + auto: `ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh` (`unklang` para deteccion automatica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card identifica el tipo de modelo como `cohere_asr_v2`, lo que corresponde a la segunda generación de la familia de transcriptores ASR de Cohere Labs. No se dispone de detalles sobre el número de capas, tipo de encoder/decoder, mecanismo de atención ni sobre el dataset de entrenamiento, el número de tokens de audio procesados o si se aplicó algún tipo de ajuste por refuerzo. Tampoco se documenta en la información proporcionada qué innovaciones técnicas incorpora el modelo original.

Lo que sí se documenta es el proceso de conversión: los pesos originales en `bfloat16` se cuantizan a 8 bits y se exportan en formato MLX para su ejecución en Apple Silicon. El artefacto resultante mantiene las capacidades del original (streaming, chunking, prompt de contexto y detección de idioma) y añade un script de inferencia `infer_mlx.py` y una clase Python `CohereAsrV2MLX` para uso programático.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`) más detección automática de idioma mediante `unklang`.
- Dos modos de transcripción: `verbatim` (por defecto, conserva muletillas y disfluencias) y `clean` (elimina esos elementos).
- Streaming por tokens mediante `--stream`, apto para transcripción en tiempo real.
- Troceado automático de audio en fragmentos de 35 s con 5 s de solapamiento, lo que permite procesar grabaciones de duración arbitraria.
- Condicionamiento opcional mediante prompt de contexto (`--context`), útil para sesgar el reconocimiento hacia vocabulario específico.
- Selección explícita de idioma (`--lang <code>`) o detección automática (`None` / `unklang`).
- Interfaz de línea de comandos (`infer_mlx.py`) y API Python (`CohereAsrV2MLX`).
- No se documentan capacidades de visión, audio generation, tool calling ni razonamiento multi-paso: es un modelo estrictamente ASR.

## Casos de uso

- Transcripción local en Mac con Apple Silicon: el modelo está empaquetado en MLX y reporta 911,8 MB de pico de memoria Metal y 0,06 s de carga, lo que permite ejecutar transcripción sin GPU dedicada ni conexión a la nube.
- Subtitulado y actas de reuniones: el modo `verbatim` conserva disfluencias para actas literales, mientras que `clean` produce texto legible para subtítulos o resúmenes; el chunking de 35 s con 5 s de solapamiento evita cortes en grabaciones largas.
- Transcripción en tiempo real con streaming: el modo `--stream` emite tokens conforme llega el audio, adecuado para dictado, asistencia en vivo o interfaces conversacionales.
- Procesado de audio multilingüe con detección automática: con `unklang` el modelo identifica el idioma sin configuración previa, útil para archivos de audio de origen desconocido o para lotes mixtos en 14 idiomas.
- Dictado con vocabulario específico: el prompt de contexto (`--context`) permite sesgar la transcripción hacia nombres propios, jerga técnica o terminología de dominio, reduciendo errores en dominios cerrados.
- Pipeline de transcripción por lotes en Python: la clase `CohereAsrV2MLX` se integra en scripts que leen audio con `soundfile` y devuelven texto, lo que facilita su uso en procesos ETL de audio o en backends de aplicaciones.
- Evaluación y prototipado de ASR: al ser un artefacto ligero (486,7 MB en disco) y con métricas por idioma publicadas, sirve como baseline reproducible para comparar con otros transcriptores en los 14 idiomas soportados.

## Benchmarks y rendimiento

La model card reporta una evaluación propia sobre 36 muestras en 14 idiomas. Los resultados son los siguientes:

| Metrica | Valor |
|---|---|
| Tamano en disco (`model.safetensors`) | 486,7 MB |
| Pico de memoria Metal | 911,8 MB |
| Tiempo de carga | 0,06 s |
| RTFx | 97,4x |
| WER global | 1,26 % |
| CER global | 0,27 % |

WER% / CER% por idioma:

| `ar` | `de` | `el` | `en` | `es` | `fr` | `it` | `ja` | `ko` | `nl` | `pl` | `pt` | `vi` | `zh` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 3,7/0,8 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 57,1/4,5 |

Advertencia: la evaluación es muy pequeña (36 muestras para 14 idiomas, es decir, del orden de 2-3 muestras por idioma) y los resultados de 0,0 % en 12 de los 14 idiomas no son estadísticamente representativos. El caso del chino (`zh`, WER 57,1 %) y del inglés (`en`, WER 3,7 %) sugiere que el rendimiento real puede variar mucho según el idioma y las condiciones acústicas. No se han publicado comparaciones con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de memoria Metal de 911,8 MB reportado por el autor; el fichero de pesos ocupa 486,7 MB en disco.
- GPU recomendadas: el artefacto es específico de MLX, por lo que está pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPU NVIDIA ni AMD en esta conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon, dado el pico de menos de 1 GB de memoria Metal.
- Opciones de despliegue: MLX mediante `infer_mlx.py` (CLI) o la clase `CohereAsrV2MLX` (Python). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR en formato MLX.
- Latencia y throughput: RTFx de 97,4x reportado por el autor (es decir, procesa audio unas 97 veces más rápido que en tiempo real en el hardware de la evaluación, no especificado), con 0,06 s de tiempo de carga.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada. Como referencia estructural, el modelo original `CohereLabs/cohere-transcribe-2.0-nano` es el punto de partida del que deriva esta conversión q8; se desconoce si existen otras conversiones MLX o cuantizaciones alternativas del mismo modelo. Tampoco se dispone de resultados de benchmarks frente a Whisper, Parakeet u otros transcriptores.

## Limitaciones y advertencias

- Evaluación muy limitada: 36 muestras en 14 idiomas no permiten extrapolar el rendimiento a producción; los 0,0 % de WER en 12 idiomas son sospechosamente bajos y probablemente reflejen un conjunto de evaluación pequeño y poco diverso.
- El chino (`zh`) presenta un WER del 57,1 %, muy superior al resto, lo que indica un rendimiento claramente inferior en ese idioma pese a estar listado como soportado.
- El inglés (`en`) es el único otro idioma con error no nulo (WER 3,7 %, CER 0,8 %), lo que sugiere que el rendimiento real en condiciones acústicas variadas será peor que el reportado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano` antes de usarlo en producción.
- Dependencia de MLX: el artefacto solo es ejecutable en Apple Silicon; no hay pesos GGUF, ONNX ni safetensors estándar para otras plataformas en este repositorio.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creación/actualización muy reciente: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Riesgo de alucinación en ASR: como cualquier transcriptor, puede inventar texto en segmentos de silencio o ruido; no se documentan mecanismos de detección de silencio ni de confianza por token.
- El chunking de 35 s con 5 s de solapamiento puede duplicar o cortar palabras en las fronteras si el audio no está bien alineado.
- No se documenta el comportamiento ante audio con múltiples hablantes (diarización), música de fondo, ruido intenso ni acentos no representados en la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-q8
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
