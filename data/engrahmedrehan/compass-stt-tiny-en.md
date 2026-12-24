# EngrAhmedRehan/compass-stt-tiny-en

## Resumen

Compass STT `tiny` en inglés es un modelo de reconocimiento automático del habla (ASR) de 27 millones de parámetros desarrollado por EngrAhmedRehan. Emplea una arquitectura de estilo Whisper con codificador tipo Conformer y un decodificador Transformer superficial, entrenado conjuntamente con CTC y atención. El tokenizador es un SentencePiece BPE de 1.024 piezas y se ha entrenado desde cero sobre las 961 horas completas de LibriSpeech con una única RTX 3090.

El modelo resuelve la transcripción de audio en inglés con una huella muy reducida (0,1 GB en el repositorio) y una velocidad de decodificación notable: factor de tiempo real de 0,0064 en test-clean y 0,0218 en test-other. Es relevante ahora porque ofrece resultados cercanos a Whisper base.en (3,94 % de WER en test-clean frente a 3,95 %) con menos de la mitad de parámetros (27 M frente a 74 M) y un coste de entrenamiento de solo 24 horas en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder + shallow Transformer decoder, joint CTC + attention |
| Parametros totales | 27 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de cualquier longitud; clips > 30 s excluidos en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (model.pt autocontenido con pesos, dimensiones y tokenizador) |

## Arquitectura y entrenamiento

Modelo seq2seq de estilo Whisper: codificador Conformer con capas de atención y convolución, decodificador Transformer superficial y entrenamiento conjunto con pérdida CTC más atención (peso CTC de 0,3). Tokenizador SentencePiece BPE de 1.024 piezas. El checkpoint publicado son los pesos EMA en el paso 256.000.

Entrenamiento sobre LibriSpeech completo: `train-clean-100` + `train-clean-360` + `train-other-500` (281.241 enunciados, 2.338 hablantes), con inicialización desde una ejecución previa de 100 h del mismo modelo. 24 horas en una RTX 3090, 258.053 pasos (~32 épocas), 600 s de audio por lote, AdamW con LR pico de 1e-3 y programación coseno basada en tiempo, label smoothing 0,1, EMA 0,9995, precisión bf16. Aumento de datos: velocidad, ganancia, ruido, reverberación, banda telefónica, SpecAugment y concatenación multi-enunciado en un 30 %. Mejor checkpoint por WER en dev-clean (300 enunciados, greedy): 3,33 %.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Soporte de audio de cualquier duración (los formatos mp3/m4a requieren ffmpeg).
- Salida en texto plano y exportación a subtítulos SRT mediante la CLI `compass-stt`.
- Decodificación con beam search (tamaño de haz 5 en la evaluación) y ajuste del peso CTC en decodificación.
- Modelo autocontenido: un único archivo `model.pt` incluye pesos, dimensiones y tokenizador.
- No soporta tool calling, agentes, visión, audio multimodal ni modo de razonamiento.
- Monolingüe: solo inglés.

## Casos de uso

- Transcripcion de audiolibros y contenido narrado: el modelo esta entrenado sobre LibriSpeech, que es precisamente habla leida de audiolibros, por lo que su dominio y su WER (3,94 % en test-clean) son adecuados para este escenario.
- Subtitulado automatico de videos en ingles: la CLI admite salida directa en formato SRT (`compass-stt audio.mp3 --model model.pt -f srt -o out/`), lo que encaja en pipelines de postproduccion.
- Despliegue en dispositivos con recursos limitados: con 27 M de parametros y un repositorio de 0,1 GB, puede ejecutarse en GPU de consumo o entornos embebidos donde Whisper base.en no cabe o resulta demasiado lento.
- Procesamiento por lotes a gran escala: el factor de tiempo real de 0,0064 en test-clean permite transcribir cientos de horas de audio en una sola GPU en tiempos muy reducidos.
- Sistemas de busqueda sobre archivos de audio en ingles: la transcripcion puede indexarse para busqueda por texto en archivos de voz leida.
- Evaluacion comparativa y docencia: el codigo de entrenamiento y el informe completo en `docs/RESULTS.md` permiten reproducir el entrenamiento en una RTX 3090, lo que lo hace util como referencia para investigacion en ASR eficiente.
- Verificacion de calidad en transcripcion de voz leida: con un mejor checkpoint de 3,33 % de WER en dev-clean, puede emplearse como anotador asistido para audio con caracteristicas similares a LibriSpeech.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con haz de tamaño 5, sin modelo de lenguaje y con el mismo normalizador de texto para todos los sistemas. Se excluyen clips de mas de 30 s: 2.611 enunciados en test-clean y 2.932 en test-other. Las puntuaciones ignoran mayusculas y puntuacion.

| Modelo | test-clean WER (%) | test-other WER (%) | Parametros | Audio de entrenamiento |
|---|---|---|---|---|
| Compass `tiny` (este modelo) | 3,94 | 9,76 | 27 M | 961 h |
| Whisper base.en | 3,95 | 9,36 | 74 M | ~438.000 h |
| Whisper tiny.en | 5,08 | 12,21 | 39 M | ~438.000 h |

Velocidad de decodificacion en la misma GPU (factor de tiempo real, menor es mas rapido): 0,0064 en test-clean y 0,0218 en test-other, frente a ~0,035 para ambos modelos Whisper.

Estos resultados son en dominio: LibriSpeech es habla leida de audiolibros, el mismo tipo de audio del entrenamiento, mientras que Whisper se evalua zero-shot como modelo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27 M de parametros el consumo debe ser minimo, pero el autor no publica la cifra.
- GPU recomendadas: el entrenamiento se realizo en una RTX 3090; para inferencia no se especifica modelo concreto.
- GPU de consumo: por el tamano del modelo (0,1 GB de repositorio) es esperable que quepa en cualquier GPU moderna, aunque el autor no lo confirma.
- Opciones de despliegue: paquete propio `compass_stt` instalable desde GitHub (`pip install git+https://github.com/MusharrafAtCygnus/compass-stt`) y CLI `compass-stt`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,0064 en test-clean y 0,0218 en test-other en la GPU de evaluacion; no se publica throughput absoluto ni latencia por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Audio de entrenamiento | test-clean WER (%) | test-other WER (%) | RTF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Compass `tiny` | 27 M | 961 h | 3,94 | 9,76 | 0,0064 / 0,0218 | MIT | Hugging Face + GitHub |
| Whisper base.en | 74 M | ~438.000 h | 3,95 | 9,36 | ~0,035 | no disponible en la informacion | no disponible en la informacion |
| Whisper tiny.en | 39 M | ~438.000 h | 5,08 | 12,21 | ~0,035 | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Solo ingles; no se ha probado en audio conversacional, con acentos marcados, ruidoso o de campo lejano.
- Entrenado con habla leida: el dominio de LibriSpeech limita la extrapolacion a llamadas telefonicas, reuniones o audio degradado, donde Whisper es mas fuerte segun el propio autor.
- No produce puntuacion ni mayusculas: las transcripciones de LibriSpeech carecen de ellas. Los WER ignoran mayusculas y puntuacion.
- Riesgo de repeticion o perdida de frases en audio dificil, comportamiento tipico del decodificador de atencion; el autor recomienda usar `ctc_weight=0.3` en decodificacion.
- Los benchmarks son en dominio y declarados por el autor sin verificacion independiente (`verified: false`).
- El modelo y el codigo son MIT, pero los datos de entrenamiento (LibriSpeech) estan bajo CC BY 4.0, con obligacion de atribucion.
- No se han publicado datos de sesgo, robustez ni evaluacion en dominios fuera de LibriSpeech.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/EngrAhmedRehan/compass-stt-tiny-en
- Repositorio de codigo: https://github.com/MusharrafAtCygnus/compass-stt
- Informe de resultados y reproduccion: https://github.com/MusharrafAtCygnus/compass-stt/blob/main/docs/RESULTS.md
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
