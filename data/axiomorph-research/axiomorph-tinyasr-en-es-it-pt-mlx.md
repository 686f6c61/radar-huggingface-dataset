# axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-MLX

## Resumen

Axiomorph-TinyASR-en-es-it-pt-MLX es una implementación nativa para Apple Silicon (MLX, con `mlx.core` y `mlx.nn`) del modelo de reconocimiento automático del habla TelegramMessenger/TinyASR, en su variante multilingüe para inglés, español, italiano y portugués. Lo publica Axiomorph Research bajo licencia Apache-2.0 y su objetivo es ofrecer transcripción de voz ligera en Macs con chip de la serie M sin depender en tiempo de ejecución de PyTorch, icefall, k2, torchaudio, SentencePiece ni jiwer: solo requiere MLX, NumPy y la biblioteca estándar de Python.

El modelo base es un RNN-T causal y sin estado construido sobre Zipformer2, con 61,69 millones de parámetros de inferencia. El repositorio (0,2 GB) incluye dos variantes: una cuantizada mixta de 8 y 4 bits con `group_size=64` (40,06 MiB sin comprimir, 37,28 MiB con gzip -9), recomendada por el autor, y una referencia en FP16 (118,86 MiB). La variante cuantizada iguala o mejora ligeramente el WER del modelo original en FP32 sobre 600 enunciados de LibriSpeech test-clean y FLEURS en sus cuatro idiomas.

Su relevancia actual reside en que permite ejecutar ASR multilingüe de calidad razonable (WER entre el 3,6 % y el 9,7 % según el conjunto) con un peso inferior a 40 MiB en hardware de consumo Apple, lo que facilita la integración en aplicaciones de escritorio y dispositivos locales sin servicio en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T causal sin estado sobre Zipformer2 (transducer) |
| Parametros totales | 61,69 M (parametros de inferencia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de voz, no de texto generativo) |
| Tipos de cuantizacion | MLX mixta 8/4 bits con `group_size=64` (escalas y sesgos float16) y FP16 |
| Idiomas soportados | Ingles, espanol, italiano, portugues (`en`, `es`, `it`, `pt`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX nativo (`mlx`), paquetes `uint32` empaquetados para Metal; modelos base originales en safetensors |

## Arquitectura y entrenamiento

El modelo portado es un transducer RNN-T causal y sin estado basado en Zipformer2, con 61,69 millones de parámetros de inferencia. La implementación MLX reproduce la arquitectura del modelo original de Telegram y no introduce cambios arquitectónicos: el trabajo de Axiomorph Research se centra en reinterpretar los pesos en MLX, empaquetar la cuantización mixta 8/4 bits y portar el decodificador de búsqueda por haz modificado de RNN-T sin estado (`beam=4`). Se preservan las capas convolucionales sin cuantizar y cinco capas límite sensibles en 8 bits, mientras que el resto se cuantiza a 4 bits con escalas y sesgos `float16` por grupo (`group_size=64`), de modo que la ejecución se apoya directamente en `mx.quantized_matmul`.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si el modelo original recibió ajuste por RLHF o DPO: la model card solo documenta el proceso de evaluación del port MLX. La evaluación se hizo sobre particiones deterministas de OpenSLR LibriSpeech test-clean (200 enunciados en inglés) y `google/fleurs` (`en_us`, `es_419`, `it_it`, `pt_br`, 100 enunciados por idioma, 600 en total), con búsqueda por haz modificada de RNN-T sin estado (`beam=4`). El autor indica que la precisión se verificó en CPU y GPU con Linux, pero que el rendimiento físico (RTFx) en hardware Metal de Apple Silicon (M1/M2/M3/M4) aún no se ha medido en su laboratorio.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) para inglés, español, italiano y portugués.
- Decodificación RNN-T con búsqueda por haz modificado (`beam=4` por defecto).
- Cuantización mixta 8/4 bits con empaquetado `uint32` compatible con Metal para ejecución directa vía `mx.quantized_matmul`.
- Selección estricta de idioma: el runtime aplica `fail-closed` y lanza error ante idiomas no soportados; acepta etiquetas de locale `en_us`, `es_419`, `it_it`, `pt_br`.
- Mascarado de ranuras de vocabulario inalcanzables o duplicadas, sin emisiones de token de relleno ni ranuras inválidas en las 600 transcripciones evaluadas.
- Port nativo sin dependencias de PyTorch, icefall, k2, torchaudio, SentencePiece ni jiwer; solo MLX, NumPy y biblioteca estándar.
- No dispone de visón, audio-vision, tool calling ni modo de razonamiento: es exclusivamente un modelo de transcripción.

## Casos de uso

- Dictado local en aplicaciones de escritorio macOS: transcripción en dispositivo de voz en inglés, español, italiano y portugués con un peso inferior a 40 MiB, adecuado para asistentes de notas o correo sin enviar audio a la nube.
- Subtitulado y transcripción de reuniones multilingües: el modelo procesa audio de 16 kHz mono y puede integrarse en una canalización que segmenta y transcribe locuciones de varios idiomas con selección explícita de `--lang`.
- Atención al cliente en centros telefónicos con requisitos de privacidad: la inferencia local evita el envío de conversaciones a servicios externos y su reducido tamaño permite despliegue en equipos de agente con Apple Silicon.
- Accesibilidad: generación de transcripciones en tiempo real o diferidas para usuarios con discapacidad auditiva en aplicaciones de escritorio, aprovechando las variantes FP16 y cuantizada para ajustarse a los recursos disponibles.
- Pipeline de análisis de voz para investigación: procesado por lotes de LibreSpeech y FLEURS con el runtime MLX (`transcribe_pcm()`) para obtener transcripciones reproducibles a partir de particiones deterministas.
- Integración en aplicaciones de terceros sin dependencias pesadas: el requisito de solo `mlx` y `numpy` simplifica el empaquetado en apps macOS y evita conflictos de versiones con PyTorch o torchaudio.
- Preprocesado de corpus para etiquetado: transcripción en lote de audios multilingües para construir conjuntos de datos etiquetados en español, italiano y portugués, con la variante FP16 como referencia de mayor fidelidad.

## Benchmarks y rendimiento

Evaluación sobre 600 enunciados en cinco conjuntos, con `beam=4` (`WER` / `CER`).

| Conjunto (enunciados) | FP32 (235,3 MiB) | Telegram `.tzf.gz` (30,71 MiB) | MLX Q4/8 g64 (40,06 MiB) | Blanks / tokens inválidos |
|---|---:|---:|---:|---:|
| LibriSpeech test-clean (200, en) | 3,647 % / 1,183 % | 3,669 % / 1,171 % | 3,647 % / 1,147 % | 0 / 0 |
| FLEURS en_us (100, en) | 9,831 % / 4,955 % | 9,457 % / 4,688 % | 9,738 % / 4,874 % | 0 / 0 |
| FLEURS es_419 (100, es) | 4,982 % / 1,692 % | 4,666 % / 1,589 % | 5,101 % / 1,712 % | 0 / 0 |
| FLEURS it_it (100, it) | 5,263 % / 1,546 % | 5,421 % / 1,470 % | 5,144 % / 1,483 % | 0 / 0 |
| FLEURS pt_br (100, pt) | 7,526 % / 2,804 % | 7,056 % / 2,677 % | 7,409 % / 2,744 % | 0 / 0 |

El autor resume que la variante `mlx_q4_8_boundary_g64` mejora ligeramente a FP32 en el conjunto agregado (-0,035 pp de WER, -0,042 pp de CER) sin regresión estadísticamente significativa en ninguno de los cinco conjuntos. La variante `mlx_fp16` coincide exactamente con FP32 en los 600 enunciados con `beam=1` y en 598 de 600 con `beam=4` (1 mejora, 1 empeoramiento). No se han publicado resultados de benchmarks de velocidad (RTFx) en Apple Silicon.

## Requisitos de hardware

- VRAM/almacenamiento: 40,06 MiB sin comprimir en la variante cuantizada (37,28 MiB con gzip -9) y 118,86 MiB en FP16 (109,48 MiB con gzip -9), frente a 235,3 MiB del original en FP32.
- GPU objetivo: Apple Silicon (chips de la serie M1/M2/M3/M4) vía MLX; el runtime no requiere CUDA.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluso en modelos con 8 GB de memoria unificada; también puede ejecutarse en Raspberry Pi o dispositivos de consumo si se usa el modelo base original.
- Opciones de despliegue: MLX (`pip install mlx numpy`), con CLI `tinyasr_mlx_cli.py` y API `TinyASRMLX.transcribe_pcm()`; no está documentado soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no medidos en hardware Apple Silicon físico; el autor reporta solo paridad de precisión verificada en CPU y GPU con Linux.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-TinyASR-en-es-it-pt-MLX | 61,69 M | no aplica (ASR) | en, es, it, pt | Apache-2.0 | Hugging Face |
| Telegram Messenger TinyASR (base) | 61,69 M | no aplica (ASR) | en, es, it, pt | Apache-2.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550 M | no aplica (ASR) | más de 90 idiomas | MIT | Hugging Face |
| Whisper small (OpenAI) | 244 M | no aplica (ASR) | más de 90 idiomas | MIT | Hugging Face |

## Limitaciones y advertencias

- El rendimiento en hardware Apple Silicon (RTFx, latencia) no se ha medido en el laboratorio del autor; la verificacion de precision se realizo en Linux CPU/GPU.
- El peso del checkpoint cuantizado (40,06 MiB) es 6,57 MiB mayor que el `.tzf.gz` de Telegram (30,71 MiB), a cambio de ejecucion directa con `mx.quantized_matmul`.
- Cada conjunto FLEURS usa solo 100 enunciados (~2.100 a 2.550 palabras por idioma), por lo que las diferencias por idioma pueden estar dentro de la varianza de muestreo.
- No se ha documentado el corpus de entrenamiento, los datos de composición, ni si el modelo original uso RLHF/DPO; tampoco hay análisis de sesgos.
- El modelo es exclusivamente ASR: no soporta tool calling, visión, agentes ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución derivadas del modelo base TelegramMessenger/TinyASR.
- Se requiere indicar explícitamente el idioma (`--lang`), ya que el runtime aplica selección estricta y falla ante idiomas no soportados.
- El modelo está limitado a cuatro idiomas: inglés, español, italiano y portugués; no cubre catalán, gallego, euskera ni otros idiomas ibéricos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-MLX
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Organización Axiomorph Research: https://www.axiomorph-research.org
- Conjunto FLEURS: https://huggingface.co/datasets/google/fleurs
- LibriSpeech (OpenSLR): https://www.openslr.org/12
