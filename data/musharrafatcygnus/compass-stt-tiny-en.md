# musharrafatcygnus/compass-stt-tiny-en

## Resumen
compass-stt-tiny-en es un modelo de reconocimiento automático del habla (ASR) en inglés de 27 millones de parámetros, desarrollado por el usuario de Hugging Face musharrafatcygnus, con el código fuente alojado en su repositorio de GitHub. Emplea una arquitectura de estilo Whisper: un codificador de tipo Conformer, un decodificador Transformer superficial y entrenamiento conjunto con CTC y atención. Está entrenado desde cero sobre LibriSpeech completo (961 horas de audio de audiolibros en inglés).

El modelo destaca por alcanzar un WER de 3,94 % en test-clean y 9,76 % en test-other con solo 27 millones de parámetros y 961 horas de datos, superando a Whisper tiny.en (39 millones de parámetros) y equiparando a Whisper base.en (74 millones de parámetros) en test-clean, aunque Whisper base.en obtiene mejor resultado en test-other (9,36 %). Es relevante por su eficiencia: se entrenó en 24 horas con una única RTX 3090 y ofrece velocidades de decodificación notables (factor de tiempo real de 0,0064 en test-clean). El repositorio ocupa 0,1 GB y presenta actualmente 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + Transformer superficial (decoder), entrenamiento conjunto CTC + atencion |
| Parametros totales | 27 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio de cualquier duracion; los clips de mas de 30 s se excluyen en la evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (modelo y codigo); datos: LibriSpeech, CC BY 4.0 |
| Formato de pesos | PyTorch (`model.pt`, autocontenido con pesos, dimensiones y tokenizador). No se indica GGUF |

## Arquitectura y entrenamiento
El modelo sigue un esquema de codificador-decodificador de estilo Whisper: un codificador basado en Conformer que procesa el espectrograma y un decodificador Transformer superficial que genera tokens, con optimizacion conjunta de la perdida CTC (peso 0,3) y la perdida de atencion. El tokenizador es un SentencePiece BPE de 1.024 piezas. El archivo `model.pt` incluye los pesos EMA (paso 256.000) del modelo.

El entrenamiento se realizo sobre LibriSpeech completo (`train-clean-100`, `train-clean-360` y `train-other-500`: 281.241 enunciados, 2.338 hablantes), partiendo de un calentamiento previo con una ejecucion de 100 horas del mismo modelo. Consistio en 258.053 pasos (aproximadamente 32 epocas) en 24 horas con una RTX 3090, con 600 s de audio por lote, AdamW, LR maximo de 1e-3 con decaimiento coseno basado en tiempo, etiquetado suavizado de 0,1, EMA de 0,9995 y precision bf16. Las tecnicas de aumento de datos incluyeron velocidad, ganancia, ruido, reverberacion, banda telefonica, SpecAugment y concatenacion de multiples enunciados en un 30 % de los casos. El mejor checkpoint segun WER en dev-clean (300 enunciados, decodificacion greedy) fue de 3,33 %.

## Capacidades
- Transcripcion de voz a texto en ingles, sobre audio de lectura (audiolibros) de cualquier duracion.
- Decodificacion conjunta CTC y atencion, con decodificacion beam search (tamano 5 en las evaluaciones publicadas).
- Autocontenido: el archivo de pesos incluye el tokenizador, lo que simplifica el despliegue.
- Incluye CLI para transcribir archivos de audio y exportar en formato SRT.
- No soporta tool calling, function calling, agentes, vision ni modo de razonamiento (modelo especializado exclusivamente en ASR).
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso
- Transcripcion de audiolibros y contenido de lectura: es el dominio de entrenamiento (LibriSpeech), por lo que es el escenario donde el modelo ofrece su mejor rendimiento (WER de 3,94 % en test-clean).
- Generacion de subtitulos SRT: la CLI exporta transcripciones a formato SRT directamente (`compass-stt audio.mp3 --model model.pt -f srt -o out/`), adecuado para pipelines de postproduccion de audio con voz clara.
- Transcripcion offline en dispositivos con pocos recursos: sus 27 M de parametros permiten ejecutarlo en GPU de consumo o incluso CPU en escenarios de transcripcion por lotes.
- Procesamiento por lotes de archivos de audio en servidores: el bajo coste computacional y el factor de tiempo real (0,0064 en test-clean con GPU) permiten procesar grandes volumenes de audio rapidamente.
- Integracion en aplicaciones de dictado o notas de voz en ingles con audio limpio: el modelo transcribe audio de cualquier duracion sin necesidad de segmentacion manual.
- Prototipado e investigacion en ASR: al ser codigo abierto (MIT) con un pipeline de entrenamiento reproducible en una sola GPU de consumo, sirve como base para experimentos o ajuste fino en dominios de lectura.
- Indexacion de contenido audio en ingles para busqueda interna: se puede combinar con un motor de texto para hacer busca del contenido de grabaciones de lectura o conferencias con buena calidad de audio (advertencia: el modelo no esta medido en audio de conferencias).

## Benchmarks y rendimiento
Resultados declarados por el autor (beam size 5, sin modelo de lenguaje, mismo normalizador de texto para todos los sistemas; se excluyen clips de mas de 30 s: 2.611 enunciados de test-clean y 2.932 de test-other; las puntuaciones ignoran mayusculas y puntuacion):

| WER (%) | test-clean | test-other | Parametros | Audio de entrenamiento |
|---|---|---|---|---|
| compass-stt-tiny-en | 3,94 | 9,76 | 27 M | 961 h |
| Whisper base.en | 3,95 | 9,36 | 74 M | ~438.000 h |
| Whisper tiny.en | 5,08 | 12,21 | 39 M | ~438.000 h |

Velocidad de decodificacion (factor de tiempo real; menor es mas rapido) en la misma GPU: 0,0064 en test-clean y 0,0218 en test-other, frente a ~0,035 para ambos modelos Whisper.

## Requisitos de hardware
- VRAM estimada: no indicada en la informacion proporcionada. Con 27 M de parametros en bf16, la huella de pesos es de aproximadamente 54 MB, mas activaciones y buffers de decodificacion, por lo que deberia caber con holgura en cualquier GPU de consumo (estimacion basada en el tamano, no un dato oficial).
- GPU recomendadas: el autor entreno y evaluo con una RTX 3090. Por tamano, es adecuado para GPU de consumo como RTX 3090, RTX 4090 o inferiores; tambien es viable en CPU para uso modesto.
- Caben en GPU de consumo: si, por su tamano de 27 M de parametros.
- Opciones de despliegue: libreria propia `compass-stt` (instalable con `pip install git+https://github.com/MusharrafAtCygnus/compass-stt`), carga de pesos via `huggingface_hub` y CLI `compass-stt`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,0064 en test-clean y 0,0218 en test-other en RTX 3090 (según el autor). No se publican cifras de latencia absoluta ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | WER test-clean | WER test-other | Licencia | Audio de entrenamiento |
|---|---|---|---|---|---|
| compass-stt-tiny-en | 27 M | 3,94 % | 9,76 % | MIT | 961 h (LibriSpeech) |
| Whisper base.en | 74 M | 3,95 % | 9,36 % | MIT (modelo de OpenAI) | ~438.000 h |
| Whisper tiny.en | 39 M | 5,08 % | 12,21 % | MIT (modelo de OpenAI) | ~438.000 h |

El autor advierte que la comparacion es en dominio: LibriSpeech es habla leida de audiolibros, el mismo tipo de audio de entrenamiento, mientras que Whisper es un modelo general evaluado zero-shot. Se espera que Whisper sea mejor en llamadas telefonicas, reuniones, acentos marcados y audio ruidoso o de campo lejano, escenarios no medidos para este modelo.

## Limitaciones y advertencias
- Solo ingles y entrenado exclusivamente con habla leida: no se ha probado en audio conversacional, con acentos marcados, ruidoso ni de campo lejano.
- No genera puntuacion: las transcripciones de LibriSpeech no la incluyen, por lo que el modelo no la produce (tampoco mayusculas, ya que las metricas las ignoran).
- Riesgo de repeticiones o omisiones de frases en audio dificil, propio de los decodificadores con atencion; el autor recomienda `ctc_weight=0.3` durante la decodificacion para mitigarlo.
- Advertencia de sobreajuste al dominio: los resultados en LibriSpeech no deben extrapolarse a otros tipos de audio sin evaluacion previa.
- Modelo reciente y poco validado por la comunidad: 0 descargas y 0 likes en el momento de la ficha; los WER declarados no estan verificados (`verified: false` en el model-index).
- Licencia MIT para modelo y codigo, con datos de entrenamiento CC BY 4.0 (LibriSpeech, Panayotov et al., 2015); no se indican restricciones adicionales para uso comercial.
- Archivos de audio mp3/m4a requieren ffmpeg.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/musharrafatcygnus/compass-stt-tiny-en
- Codigo en GitHub: https://github.com/MusharrafAtCygnus/compass-stt
- Informe completo y comandos de reproduccion: https://github.com/MusharrafAtCygnus/compass-stt/blob/main/docs/RESULTS.md
- Dataset: openslr/librispeech_asr (https://huggingface.co/datasets/openslr/librispeech_asr)
