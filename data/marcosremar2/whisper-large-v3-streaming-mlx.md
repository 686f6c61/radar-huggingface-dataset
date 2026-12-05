# marcosremar2/whisper-large-v3-streaming-mlx

## Resumen

Whisper large-v3 streaming es una implementación de reconocimiento automático del habla (ASR) en tiempo real para Apple Silicon, construida sobre Whisper large-v3 y distribuida como pesos MLX de 8 bits. La desarrolla marcosremar2 como experimento para el servicio de subtitulado en vivo ucast.me, y combina dos piezas: un ajuste fino de Whisper large-v3 con la receta ACFT de FUTO (publicado por MahmoudAshraf) y una política de streaming AlignAtt reimplementada sobre mlx-whisper.

El problema que resuelve es la pérdida de precisión típica del ASR simultáneo: Whisper fue entrenado con ventanas de 30 segundos, y al trocear el audio en fragmentos cortos entra en bucles de repetición y alucina. Este repositorio aborda ambas caras del problema: el modelo ACFT está adaptado a contextos de audio cortos (8 segundos o menos) y AlignAtt decide cuándo una palabra es segura para mostrarla, de modo que nunca se revisa lo ya emitido.

La relevancia práctica está en las cifras publicadas: latencia mediana de 1,08–1,15 segundos por palabra en charlas reales en portugués y francés, con el 90 % de las palabras en menos de 1,6 segundos, y una tasa de error de palabras (WER) comparable a la transcripción offline completa y a NVIDIA Parakeet TDT 0.6B v3. El repositorio ocupa 1,7 GB e incluye código, pesos y scripts de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) con ajuste fino ACFT para contextos de audio cortos |
| Parametros totales | no disponible (heredados de Whisper large-v3; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio efectiva de 8 s como maximo (`audio_max_s`), minimo de 1 s antes de emitir palabras; contexto de texto de 40 tokens (`max_context_tokens`) |
| Tipos de cuantizacion | 8 bits MLX (pesos incluidos en el repo); acepta cualquier checkpoint mlx-whisper o de Transformers convertible |
| Idiomas soportados | multilingue; evaluado especificamente en portugues y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (8 bits), 1,7 GB en el repositorio |

## Arquitectura y entrenamiento

La base es Whisper large-v3, un transformer encoder-decoder con atencion completa entrenado originalmente por OpenAI sobre ventanas de audio de 30 segundos. Sobre esa base se aplica el ajuste fino de la receta ACFT (FUTO), que reentrena el modelo con contextos de audio cortos y de longitud variable manteniendo el mismo tamano y velocidad. El autor no documenta el volumen de tokens ni la composicion exacta del dataset de ese ajuste; solo indica que es un entrenamiento adicional breve sobre audio corto.

La innovacion del repositorio no esta en el modelo sino en el sistema de decodificacion. La politica AlignAtt, tomada de Papi et al. (2023) y de Simul-Whisper, inspecciona las atenciones cruzadas del decoder para determinar hasta donde esta leyendo el modelo y detiene la emision 0,3 segundos antes del final del audio disponible, de modo que no se adivinan palabras a partir de habla cortada. Ademas, el encoder se ejecuta solo sobre el audio real redondeado a segundos enteros en lugar de rellenar a 30 segundos, lo que el autor senala como el mayor ahorro computacional (882 ms para 30 s frente a unos 8 s en un M4). Se anaden guardas para habla real: corte de bloques repetidos, limite de palabras por pasada y eliminacion de alucinaciones conocidas de Whisper.

## Capacidades

- Transcripcion de voz a texto en streaming con emision incremental de palabras y sin revision posterior de lo ya mostrado.
- Reconocimiento multilingue, con evaluacion especifica en portugues y frances.
- Control de latencia configurable mediante `StreamingConfig`: tamano de fragmento (0,5 s), umbral de frames, ventana de audio maxima y minima, y tokens de contexto.
- Modo de retencion inteligente (`smart_hold`) y descarte de alucinaciones activado por defecto.
- Beam search opcional (`beams`) y deteccion de actividad de voz con Silero VAD opcional (`vad`, requiere onnxruntime).
- Conversion automatica de checkpoints de Transformers a MLX en cache local.
- Simulacion de streaming desde fichero y herramientas de evaluacion de latencia y WER incluidas en el repositorio.
- Modo de depuracion por variable de entorno que imprime una linea por pasada con el motivo de parada y el texto.

## Casos de uso

- Subtitulado en vivo de charlas y conferencias: el sistema emite cada palabra 1,08–1,15 s despues de ser pronunciada (mediana) y el 90 % en menos de 1,6 s, con texto que nunca se corrige en pantalla, lo que evita el parpadeo tipico de los subtitulos revisables.
- Accesibilidad en reuniones y clases: al ejecutarse en la GPU del Mac sin depender de la nube, permite transcripcion local con latencia de alrededor de un segundo y sin enviar audio a terceros.
- Transcripcion de contenido en portugues y frances: son los idiomas evaluados, con WER de 7,7 % y 6,3 % respectivamente, adecuados para actas y resumenes posteriores de eventos.
- Prototipado de asistentes de voz en Apple Silicon: la API `StreamingWhisper` acepta fragmentos de microfono de 0,5 s en float32 a 16 kHz y devuelve palabras listas para encadenar a un modulo de dialogo.
- Evaluacion de investigacion en ASR simultaneo: los scripts `simulate.py`, `eval/ref_times.py`, `eval/latency.py` y `eval/wer.py` permiten reproducir las metricas de latencia y error sobre corpus propios.
- Integracion en aplicaciones de escritorio para macOS: los pesos MLX de 8 bits (1,7 GB) caben en memoria unificada de equipos Apple Silicon consumer, lo que facilita el despliegue local sin GPU dedicada.
- Generacion de subtitulos para archivos de audio ya grabados con simulacion de tiempo real, util para validar la calidad antes de un directo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La comparacion de WER se hace frente a Whisper large-v3 original y a NVIDIA Parakeet TDT 0.6B v3.

| Metrica | Este modelo (ACFT + AlignAtt) | Whisper large-v3 offline | Parakeet TDT 0.6B v3 |
|---|---|---|---|
| WER portugues | 7,7 % | 6,25 % (offline) / 5,78 % (ACFT offline) | 7,4 % |
| WER frances | 6,3 % | 5,39 % (ambos offline) | 6,3 % |
| Latencia mediana por palabra | 1,08–1,15 s | no aplica (offline) | 1–1,7 s mas tarde |
| Palabras dentro de 1,6 s | 90 % | no aplica | no disponible |

Resultados adicionales del ajuste ACFT frente a large-v3 original en contexto corto (RTX 3060, fp16): WER portugues 8,2 % frente a 17,7 %, WER frances 7,3 % frente a 10,6 %, y menos palabras inventadas (35 frente a 127 en portugues, 52 frente a 91 en frances). En archivos completos ambos empatan (frances 5,39 % cada uno; portugues 6,25 % frente a 5,78 %), y sin AlignAtt sobre fragmentos de hasta 5 s en faster-whisper int8 tambien empatan (portugues 9,45 % frente a 9,99 %; frances 8,39 % frente a 7,98 %). El autor advierte que no investigo directamente la causa de los bucles de repeticion ni por que el entrenamiento extra los elimina.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 1,7 GB solo para los pesos de 8 bits, mas overhead del runtime MLX y del buffer de audio; el autor no publica una cifra total.
- Hardware objetivo: Apple Silicon (GPU del Mac mediante MLX). El autor cita mediciones en un chip M4 (882 ms de encoder para 30 s de audio).
- Cabe en equipos Apple Silicon consumer con memoria unificada suficiente; no esta pensado para GPU NVIDIA ni AMD.
- Despliegue: libreria `mlx` y `mlx-whisper`, mas numpy y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este runtime.
- Latencia: mediana de 1,08–1,15 s por palabra en charlas reales; 90 % de las palabras en menos de 1,6 s. Throughput agregado no disponible.
- Opciones que afectan al coste: `beams` (beam search) y `vad` (Silero VAD con onnxruntime) estan desactivadas por defecto; el autor indica que fueron medidas pero no detalla el impacto en latencia.
- Para conversion manual de checkpoints: `convert_hf_to_mlx.py` con `--bits 8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER pt / fr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-streaming-mlx (este) | no disponible (base large-v3) | 8 s maximo, streaming | 7,7 % / 6,3 % | Apache 2.0 | MLX, Apple Silicon |
| Whisper large-v3 (OpenAI) | no disponible | 30 s, offline | 5,78–6,25 % / 5,39 % | MIT (upstream) | Multiples runtimes |
| MahmoudAshraf/acft-whisper-large-v3 | no disponible (base large-v3) | contextos cortos | 5,78 % / 5,39 % (offline) | no disponible en la informacion | Transformers |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | streaming | 7,4 % / 6,3 % | no disponible en la informacion | NVIDIA NeMo |

La comparacion relevante es que este modelo iguala en WER a Parakeet con una latencia por palabra ligeramente menor (1,08–1,15 s frente a 1–1,7 s), y que su ventaja frente a Whisper large-v3 no esta en la precision global sino en la estabilidad del streaming: el large-v3 original entra en bucles de repeticion con audio corto (6.157 palabras para una charla de 754 en una de las pruebas) y tres charlas se quedaron bloqueadas.

## Limitaciones y advertencias

- El autor no investigo la causa de los bucles de repeticion del large-v3 original ni por que el ajuste ACFT los elimina; la explicacion mecanistica queda abierta.
- La latencia y el WER publicados corresponden a un conjunto limitado de charlas reales en portugues y frances; no hay evaluacion en otros idiomas ni en dominios muy distintos (medico, legal, audio telefonico).
- El sistema depende de Apple Silicon y MLX; no hay soporte documentado para CUDA ni para runtimes de servidor convencionales.
- Los tiempos de alineacion son aproximados: el autor excluye del prompt las palabras alineadas a menos de 1 s del corte para evitar duplicados, lo que puede afectar a la coherencia en pasadas largas.
- El arranque en mitad de una frase produce errores: el ejemplo documentado genera "Com de chance a chance é saber a lei" para "Quando eu tinha sete anos, eu não sabia ler" cuando solo hay 0,5 s de audio inicial.
- Riesgo de alucinacion mitigado pero no eliminado: se aplican guardas de corte de repeticiones, limite de palabras y descarte de alucinaciones conocidas, sin garantia formal.
- No se documentan sesgos demograficos ni de acento; el corpus de evaluacion son charlas mTEDx.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste ACFT tienen sus propias condiciones que conviene verificar antes de produccion.
- El proyecto se describe como experimento para ucast.me; no hay garantias de mantenimiento ni versionado estable de la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcosremar2/whisper-large-v3-streaming-mlx
- Modelo base ACFT: https://huggingface.co/MahmoudAshraf/acft-whisper-large-v3
- Whisper large-v3 original: https://huggingface.co/openai/whisper-large-v3
- Repositorio mlx-whisper: https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Receta ACFT de FUTO: https://github.com/futo-org/whisper-acft
- Simul-Whisper (paper): https://arxiv.org/abs/2406.10052
- AlignAtt, Papi et al. 2023: https://arxiv.org/abs/2305.11408
- ufal SimulStreaming: https://github.com/ufal/SimulStreaming
- Servicio ucast.me: https://ucast.me
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Optimizacion `audio_ctx` en whisper.cpp: https://github.com/ggerganov/whisper.cpp/pull/141
- Referencias adicionales citadas en las etiquetas del modelo (sin contexto en la informacion disponible): https://arxiv.org/abs/2307.14743, https://arxiv.org/abs/2102.01757, https://arxiv.org/abs/2507.10860, https://arxiv.org/abs/2508.12301, https://arxiv.org/abs/2506.12154, https://arxiv.org/abs/2506.17077
