# mmalicki/olmicro-275m-ljspeech-fargan-pilot

## Resumen

`mmalicki/olmicro-275m-ljspeech-fargan-pilot` es un modelo experimental de generación de voz en inglés desarrollado por el usuario mmalicki. No es un modelo de lenguaje completo: el repositorio contiene una cabeza acústica FARGAN de 881.704 parámetros junto con el código de evaluación, y requiere el checkpoint congelado `mmalicki/olmicro-275m-kanade-meanflow-pilot-v2` para funcionar. La síntesis de voz resultante evita la predicción de identificadores Kanade, aunque el condicionamiento hereda el entrenamiento de la v2 sobre objetivos Kanade.

El modelo parte de una secuencia de estado de 192 dimensiones a 25 Hz, condicionada por palabras y generada por el frontend de voz v2, y la expande a una secuencia de 100 Hz con 18 coeficientes cepstrales Bark, la característica de tono de Opus y la característica de correlación centrada. La salida se convierte en audio de 16 kHz mediante el binario `fargan_demo` de Opus 1.6.1.

Su relevancia es de investigación: el autor publica métricas de consistencia de transcripción (WER y CER con un reconocedor Wav2Vec2 Base 960h) y un diagnóstico de CPU, pero no mide similitud de voz, prosodia, corrección conversacional ni preferencia humana. El repositorio tiene 0 descargas y 0 likes, tamaño 0.0 GB y fue creado el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza acústica FARGAN con bloques convolucionales temporales y red residual MeanFlow, sobre frontend de voz v2 congelado |
| Parametros totales | 881.704 (solo la cabeza acústica; el modelo base v2 no se incluye en el repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de estado de 192 dimensiones a 25 Hz, expandida a 100 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio indica 0.0 GB; requiere el checkpoint v2 congelado) |

## Arquitectura y entrenamiento

El frontend de texto congelado y su frontend de voz v2 producen una secuencia de estado de 192 dimensiones a 25 Hz, retardada y condicionada por palabras. La nueva cabeza mezcla fotogramas con tres bloques convolucionales temporales y expande cada vector a cuatro fotogramas de 128 dimensiones; dos bloques temporales adicionales refinan la secuencia de 100 Hz. La salida comprende 18 coeficientes cepstrales Bark, la característica de tono de Opus y la característica de correlación centrada. El binario `fargan_demo` de Opus 1.6.1 extrae y sintetiza audio a 16 kHz.

Se entrena un centro determinista con Smooth L1 y una penalización de diferencia temporal. Una red residual MeanFlow aprende 1,5 veces el residuo normalizado alrededor del centro desacoplado. En inferencia, `--steps 0` usa solo el centro, `--steps 1 --noise 0` añade una corrección MeanFlow determinista y `--steps 4 --noise 0.25` muestrea con ruido reducido. La implementación informada usa inferencia a nivel de enunciado; la cabeza tiene convoluciones simétricas y emplea fotogramas futuros, por lo que no se declara latencia en tiempo real.

Los datos provienen de LJSpeech, remuestreado desde 22,05 kHz. La alineación CTC de Wav2Vec2 proporciona límites de palabra estimados, agrupados en puntos finales de BPE con un token de lookahead igual que en la v2. Cada palabra incluye el hueco siguiente, y la primera incluye también cualquier hueco inicial. La alineación se redondea a una rejilla de 40 ms, con cuatro fotogramas nativos de 10 ms por paso; se eliminan los grupos finales incompletos. Un límite de 40 pasos por grupo y los filtros de alineación dejan 13.066 de 13.100 clips. El entrenamiento usa 12.559 clips de LJ001–048 (22,85 h), la validación 229 de LJ049 y el test los 278 clips de LJ050. El hablante es compartido y solo los datos de entrenamiento entran en las estadísticas de normalización por canal.

Se realizaron 5.000 actualizaciones AdamW en una RTX 4090, con tamaño de lote 24, segmentos aleatorios de 48 pasos (hasta 1,92 s) y tasa de aprendizaje con pico en 6e-4. Las características v2 se cachean con alineación gold durante el entrenamiento. El test usa duraciones predichas excepto en el control de temporización. No se actualizaron pesos de chat ni del backbone en esta fase.

## Capacidades

- Generación de voz en inglés a 16 kHz a partir de transcripciones de texto.
- Condicionamiento por palabras mediante el frontend v2 congelado.
- Inferencia determinista (`--steps 0`), corrección MeanFlow determinista (`--steps 1 --noise 0`) y muestreo con ruido reducido (`--steps 4 --noise 0.25`).
- Modo de chat mediante la opción `--chat` de `speak.py`, con respuestas greedy de ejemplo.
- Evaluación de consistencia de transcripción con Wav2Vec2 Base 960h greedy CTC y normalización.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Investigación en síntesis de voz: comparar la cabeza FARGAN frente a Kanade Tiny en el conjunto LJ050 usando las métricas WER y CER publicadas y el código `score.py`.
- Experimentación con MeanFlow: evaluar el efecto de 0, 1 y 4 pasos y de distintos niveles de ruido inicial sobre la consistencia de transcripción.
- Reproducción de experimentos académicos: reentrenar la cabeza con `fit.py` sobre LJSpeech y validar con `lj_test.py` y `kanade.py`.
- Diagnóstico de rendimiento en CPU: medir el factor de tiempo real de la cabeza acústica y de FARGAN con `cpu_bench.py` en un procesador AMD EPYC 7452.
- Generación de muestras de investigación: producir audios de frases fijas y respuestas de chat greedy con `speak.py` para inspección cualitativa.
- Estudio de alineación CTC: analizar cómo los límites de palabra estimados y el redondeo a 40 ms afectan a la síntesis, comparando con el control de temporización de referencia.

## Benchmarks y rendimiento

Resultados publicados en LJ050 (278 transcripciones de test; reconocedor Wav2Vec2 Base 960h greedy CTC y normalización comunes; Kanade Tiny remuestreado a 16 kHz):

| Ruta de síntesis | WER | CER |
|---|---:|---:|
| FARGAN sobre características reales | 5,50% | 1,06% |
| v2 Kanade Tiny, ruido cero | 20,73% | 10,15% |
| FARGAN, centro determinista | 23,16% | 10,91% |
| FARGAN, 1 paso y ruido cero | 21,81% | 10,05% |
| FARGAN, 4 pasos y ruido 0,25 | 23,34% | 10,86% |
| FARGAN, 1 paso y ruido unitario | 74,42% | 39,32% |
| FARGAN, 1 paso y ruido cero con temporización de referencia | 21,88% | 10,25% |

Diagnóstico en CPU: con un hilo de PyTorch en un AMD EPYC 7452 de 32 núcleos, la cabeza acústica tardó 6,14 s y FARGAN 16,59 s, incluyendo el lanzamiento de un ejecutable separado por enunciado. Se generaron 1658,1 s de audio, con un factor de tiempo real combinado de 0,0137. Excluye Olmicro, el frontend congelado y todo el procesamiento de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la cabeza acústica tiene 881.704 parámetros; el modelo base v2 congelado no se detalla).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una RTX 4090.
- Cabe en GPU de consumo: no disponible como requisito declarado; el entrenamiento usó una RTX 4090.
- Opciones de despliegue: scripts propios del repositorio (`speak.py`, `compare.py`, `cpu_bench.py`) con Python 3.12 y CUDA, más el binario `fargan_demo` de Opus 1.6.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU, 6,14 s para la cabeza acústica y 16,59 s para FARGAN, con factor de tiempo real combinado de 0,0137 (un hilo de PyTorch en AMD EPYC 7452). No se declara latencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (LJ050) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmicro-275m-ljspeech-fargan-pilot | 881.704 (cabeza acústica) | no disponible | WER 21,81% / CER 10,05% (1 paso, ruido cero) | no disponible | Repositorio HF con 0 descargas |
| olmicro-275m-kanade-meanflow-pilot-v2 | no disponible | no disponible | no disponible | no disponible | Checkpoint base congelado requerido |
| Kanade Tiny (mmalicki/kanade-tiny-25hz) | no disponible | no disponible | WER 20,73% / CER 10,15% (ruido cero) | no disponible | Checkpoint HF separado |

## Limitaciones y advertencias

- Las métricas WER y CER miden consistencia de transcripción, no similitud de voz, prosodia, corrección conversacional ni preferencia humana.
- El control de temporización gold usa límites CTC estimados, por lo que no es independiente del reconocedor.
- La cabeza usa convoluciones simétricas y fotogramas futuros; no se declara latencia en tiempo real.
- Solo se soporta inglés y un único hablante (LJSpeech).
- El repositorio no incluye el modelo base: requiere el checkpoint v2 congelado y el binario `fargan_demo` de Opus 1.6.1, además de curl, tar, make, GCC, G++ y pkg-config.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El autor advierte de que las salidas son de investigación y pueden incluir palabras incorrectas o tono poco natural.
- El repositorio tiene 0 descargas y 0 likes, y tamaño 0.0 GB; es un piloto experimental.
- El autor recomienda revisar el código de modelado de Olmicro antes de cargarlo y cargar solo archivos de caché locales de confianza.
- Con ruido unitario y 1 paso, el WER sube al 74,42%, por lo que esa configuración no es adecuada para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-ljspeech-fargan-pilot
- Checkpoint base congelado: https://huggingface.co/mmalicki/olmicro-275m-kanade-meanflow-pilot-v2/tree/11d2822616d94bdecd3978e55cca7b0740baf4f3
- Checkpoint Kanade Tiny: https://huggingface.co/mmalicki/kanade-tiny-25hz
- Directorio de muestras: https://huggingface.co/mmalicki/olmicro-275m-ljspeech-fargan-pilot/tree/main/output
- Prompts y transcripciones de ejemplo: https://huggingface.co/mmalicki/olmicro-275m-ljspeech-fargan-pilot/blob/main/output/examples.json
- Muestra FARGAN: https://huggingface.co/mmalicki/olmicro-275m-ljspeech-fargan-pilot/resolve/main/output/sample0-zero.wav
- Muestra Kanade Tiny: https://huggingface.co/mmalicki/olmicro-275m-ljspeech-fargan-pilot/resolve/main/output/sample0-kanade.wav
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Página original de LJSpeech: https://keithito.com/LJ-Speech-Dataset/
- Artículo arXiv 2405.21069: https://arxiv.org/abs/2405.21069
- Artículo arXiv 2505.13447: https://arxiv.org/abs/2505.13447
