# cguldogan/cohere-transcribe-2.0-nano-MLX-bf16

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de 0,456 mil millones de parámetros desarrollado por Cohere y Cohere Labs. Esta ficha concreta, publicada por el usuario cguldogan, es una conversión del checkpoint original al formato MLX en precisión bfloat16, pensada para ejecutarse de forma eficiente en hardware Apple Silicon a través de la librería mlx-audio. El modelo combina un encoder Conformer con un decoder Transformer, una arquitectura clásica y bien probada para transcripción.

El modelo resuelve la transcripción de audio a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), con detección automática de idioma, dos modos de transcripción (literal con muletillas y repeticiones, o limpia) y marcas temporales a nivel de palabra mediante dos cabezas auxiliares sobre el encoder.

Su relevancia actual radica en que ofrece capacidades de transcripción multilingüe con timestamps en un tamaño muy reducido (0,94 GB en disco) y con un rendimiento notable en Apple Silicon: 98 veces más rápido que tiempo real en un M4 Pro con un pico de memoria de 1,1 GB. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder Transformer |
| Parametros totales | 455.985.527 (aproximadamente 0,456 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el audio superior a 35 segundos se divide en puntos de silencio |
| Tipos de cuantizacion | bfloat16 (esta conversion); el repositorio original incluye escalas fp8 para vLLM |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema encoder-decoder: un encoder Conformer procesa las características acústicas y un decoder Transformer genera la secuencia de texto. Sobre el encoder se montan dos cabezas pequeñas encargadas de estimar los tiempos de inicio y fin de cada palabra, lo que permite obtener marcas temporales sin un modelo de alineación forzada independiente. El modelo base fue entrenado por Cohere y Cohere Labs; los detalles sobre volumen de tokens, composición del dataset y técnicas de ajuste (RLHF, DPO u otras) no están disponibles en la información proporcionada.

Esta conversión concreta no introduce cambios arquitectónicos: replica los pesos originales en bfloat16 y layout MLX mediante `mlx_audio.convert`, a partir de la revisión `5c711e6` del checkpoint original. Se omite el archivo `fp8_scales.safetensors`, que contiene datos de calibración para vLLM y otros runtimes de GPU y que mlx-audio no utiliza. El port emplea decodificación greedy secuencial, sin batching ni beam search.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con un único modelo.
- Detección automática del idioma de entrada mediante `language="auto"`.
- Dos modos de transcripción: literal (conserva muletillas y repeticiones) y limpia.
- Marcas temporales a nivel de palabra mediante dos cabezas auxiliares sobre el encoder.
- Segmentación automática de audio largo: los clips de más de 35 segundos se dividen en puntos de baja energía, con tiempos relativos a la grabación completa.
- Ejecución eficiente en Apple Silicon mediante MLX y la librería mlx-audio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera transcripciones con timestamps por palabra, lo que permite construir archivos de subtítulos alineados sin un paso separado de alineación forzada.
- Actas y notas de reuniones: la transcripción limpia y multilingüe facilita resumir conversaciones en inglés, español, francés o alemán desde un portátil Apple Silicon con solo 1,1 GB de memoria pico.
- Búsqueda y análisis de archivos de audio: los timestamps por palabra permiten indexar grabaciones y localizar términos concretos dentro de horas de audio procesado a 98 veces tiempo real en un M4 Pro.
- Transcripción en el dispositivo para privacidad: al ejecutarse localmente con MLX, el audio no sale del equipo, lo que encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Investigación lingüística y de ASR: el modo literal, que conserva muletillas y repeticiones, resulta útil para estudiar habla espontánea y fenómenos de disfluencia.
- Prototipado rápido de aplicaciones de voz: la instalación desde GitHub y la API de `mlx_audio.stt` permiten integrar transcripción en scripts Python o en la CLI con salida JSON en pocas líneas.

## Benchmarks y rendimiento

La model card de esta conversión no incluye benchmarks estándar (MMLU, WER sobre FLEURS u otros). Sí aporta una verificación de fidelidad frente a la salida de referencia del repositorio original con transformers, sobre 28 clips FLEURS (2 por idioma) en ambos modos de transcripción:

| Metrica | Resultado |
|---|---|
| Transcripciones identicas a la referencia de transformers | 54/56 |
| Tasa media de error de caracteres frente a la referencia | 0,03 % |
| Diferencia media de tiempos por palabra (palabras coincidentes) | 0,7 ms |
| Coincidencia con el checkpoint sin convertir ejecutado en mlx-audio | 56/56 |

Rendimiento de ejecución declarado: 98 veces tiempo real en un Apple M4 Pro con timestamps activados, pico de memoria de 1,1 GB y 0,94 GB en disco.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 1,1 GB de pico en inferencia bfloat16, según la model card.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; el rendimiento medido corresponde a un M4 Pro.
- GPU NVIDIA: esta conversión MLX no está pensada para CUDA; para GPUs NVIDIA conviene usar el checkpoint original de CohereLabs, que incluye escalas fp8 para vLLM.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o más.
- Despliegue: mlx-audio instalado desde GitHub (la compatibilidad con Cohere Transcribe 2 se fusionó en el PR #1281 y aún no está en una release de PyPI). No se documentan opciones para llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: 98 veces tiempo real en M4 Pro con timestamps activados; decodificación greedy secuencial sin batching, por lo que el procesamiento es de un audio cada vez.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps por palabra | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (esta conversion MLX) | 0,456 B | 14 | Si (cabezas en el encoder) | Apache 2.0 | safetensors MLX bf16 |
| Whisper large-v3 (referencia de la categoria) | 1,55 B | ~99 | A nivel de segmento | MIT | safetensors, GGUF, MLX |
| Whisper small | 0,244 B | ~99 | A nivel de segmento | MIT | safetensors, GGUF, MLX |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación de precisión (WER) fiable. La ventaja diferencial de Cohere Transcribe 2.0 Nano frente a Whisper en este contexto es la obtención de tiempos por palabra sin modelo de alineación adicional y su reducido consumo de memoria; Whisper ofrece mayor cobertura de idiomas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; como todo modelo ASR, su precisión puede variar según acento, dialecto, ruido de fondo y calidad del audio.
- Alucinación: no se reportan tasas de alucinación; en audio con ruido o silencios largos conviene validar las salidas antes de usarlas en producción.
- Idioma: `language="auto"` no informa de qué idioma se ha detectado, lo que dificulta la trazabilidad en flujos multilingües.
- Audio corto: se recomienda pasar explícitamente el idioma en clips de menos de 4 segundos.
- Audio largo: los clips de más de 35 segundos se dividen en puntos de silencio, lo que puede introducir cortes en habla continua sin pausas claras.
- Decodificación: el port MLX solo ofrece decodificación greedy secuencial, sin batching ni beam search, y no expone una API de alineación forzada independiente.
- Disponibilidad: la compatibilidad con este modelo no está en una release de PyPI de mlx-audio; hay que instalar desde GitHub.
- Plataforma: esta conversión está atada a MLX y Apple Silicon; para otros entornos debe usarse el checkpoint original.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de CohereLabs y las condiciones de los datos de entrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/cohere-transcribe-2.0-nano-MLX-bf16
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- PR de soporte de Cohere Transcribe 2 en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de mlx-audio usado en la conversión: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
