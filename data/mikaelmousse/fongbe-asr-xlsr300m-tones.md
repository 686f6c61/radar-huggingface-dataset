# mikaelmousse/fongbe-asr-xlsr300m-tones

## Resumen

Fongbe ASR with tone marks es un modelo de reconocimiento automático del habla (ASR) para fongbe (fon), una lengua tonal de Benín, desarrollado por Mikaël A. Mousse (Institut Universitaire de Technologie, Université de Parakou). Se obtiene mediante ajuste fino completo de `facebook/wav2vec2-xls-r-300m` con una cabeza CTC de 59 símbolos sobre 100 horas de audio del corpus JML-fon-speech-v1.

Su particularidad es que transcribe las marcas de tono (alto, bajo, ascendente y descendente) como diacríticos combinantes en Unicode NFD, algo poco habitual en sistemas ASR para lenguas tonales. Corresponde al sistema `C_xlsr_base` del estudio ToNiC (arXiv:2612.46020), centrado en la corrección de ruido tonal mediante canales de anotación estimados a partir de transcripciones repetidas.

El modelo está orientado a investigación y evaluación de ASR para lenguas de bajos recursos; sus métricas (SER 15,26, TER 4,98, WER 23,04 con tonos) proceden de su propio split de test y no son directamente comparables con otros benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer encoder con front-end convolucional) + cabeza CTC |
| Parametros totales | 315.498.171 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada de Wav2Vec2, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (pesos en safetensors fp32/fp16; el autor no documenta cuantizaciones GGUF/ONNX) |
| Idiomas soportados | Fongbe (fon) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m`, un encoder transformer preentrenado con auto-supervisión sobre audio multilingue. Sobre él se añade una cabeza lineal CTC con 59 símbolos: token en blanco, frontera de palabra, 22 consonantes y 7 vocales × 5 clases tonales. Se realizó ajuste fino completo del transformer con el front-end convolucional congelado, usando AdamW (5e-5 en el encoder, 1e-3 en la cabeza), 8 épocas, precisión fp16 y 2 × T4 (Kaggle), seleccionando el checkpoint según el conjunto de desarrollo. La decodificación es greedy, sin modelo de lenguaje.

Los datos de entrenamiento son el split `train100` de JML-fon-speech-v1 (46.632 enunciados, 100,0 h, 649 hablantes). Los hablantes de dev y test no aparecen en entrenamiento, ni tampoco texto sin tonos de dev/test. La innovación metodológica asociada es ToNiC, que estima canales de anotación para corregir ruido tonal a partir de transcripciones repetidas; este checkpoint concreto no aplica corrección de ruido tonal (usa las etiquetas tal cual se publicaron).

## Capacidades

- Transcripción de voz a texto en fongbe con marcas de tono en Unicode NFD (vocal + diacrítico combinante).
- Salida en minúsculas, sin puntuación ni dígitos.
- Reconocimiento de 22 consonantes y 7 vocales diferenciadas por 5 clases tonales.
- Entrada de audio mono a 16 kHz.
- Decodificación CTC greedy; el autor documenta que se puede combinar con un modelo de lenguaje externo, aunque no lo incluye.
- No soporta tool calling, function calling, agentes, visión ni audio multilingüe fuera del fon.

## Casos de uso

- Transcripción de corpus de investigación en lingüística tonal: el modelo produce marcas de tono alineadas con el estándar NFD, lo que facilita análisis fonológico y comparación con anotaciones manuales.
- Digitalización de material oral en fongbe: archivos de entrevistas o relatos en fon pueden convertirse a texto editable con tonos, útil para archivos y bibliotecas.
- Evaluación comparativa de sistemas ASR para lenguas de bajos recursos: al tener splits con SHA-256 y un scorer propio, sirve como baseline reproducible del estudio ToNiC.
- Subtitulado o transcripción de audios de lectura en fon: adecuado porque el entrenamiento es sobre habla leída del corpus JML.
- Formación de modelos derivados: como checkpoint base Apache-2.0, puede refinarse con más datos o aplicarse corrección tonal ToNiC en una segunda iteración.
- Herramientas educativas para aprendizaje de ortografía tonal del fon: la salida con diacríticos permite mostrar la grafía con tonos a estudiantes.
- Pipeline de verificación de datasets: el notebook de comprobación del autor transcribe 40 enunciados de `test_unseen` y verifica coincidencia carácter a carácter con las hipótesis puntuadas.

## Benchmarks y rendimiento

Métricas del estudio sobre `test_unseen` (2.676 enunciados, 5,7 h, 60 hablantes no vistos en entrenamiento), decodificación greedy sin LM:

| Metrica | Valor |
|---|---|
| SER (sílabas con tono) | 15,26 |
| TER (tonos) | 4,98 |
| WER (con tonos) | 23,04 |
| WER (sin tonos) | 18,04 |

Estos resultados proceden del split y scorer propios del estudio y no son comparables con otros benchmarks sin re-evaluación. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB en fp32 por el tamaño del repo; aproximadamente 0,6-0,7 GB en fp16, más el overhead de activaciones del encoder.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en 2 × T4, pero la inferencia cabe sobradamente en GPUs consumer.
- Cabe en consumer GPU: sí, en GTX 1660, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU con latencia mayor.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForCTC` y `Wav2Vec2Processor`; compatible con endpoints. No hay pesos GGUF ni ONNX documentados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mikaelmousse/fongbe-asr-xlsr300m-tones | 315,5 M | No disponible | Apache-2.0 | ASR fongbe con tonos, CTC |
| facebook/wav2vec2-xls-r-300m | ~315 M | No disponible | Apache-2.0 | Modelo base preentrenado multilingue, sin cabeza ASR para fon |
| Otros ASR para lenguas africanas de bajos recursos | No disponible | No disponible | No disponible | No se dispone de comparativas en la información |

## Limitaciones y advertencias

- Entrenado exclusivamente con habla leída de un único corpus (JML-fon-speech-v1); el rendimiento en habla espontánea o dominios distintos no está documentado.
- Sin modelo de lenguaje integrado; la decodificación greedy puede producir errores ortográficos que un LM mitigaría.
- No genera palabras prestadas del francés o inglés, dígitos ni puntuación.
- Las etiquetas de tono del corpus tienen ruido: dos transcripciones del mismo texto discrepan en alrededor del 4 % de los tonos, principalmente por omisión de tonos altos (cerca del 2 % por transcripción).
- Salida en minúsculas y en NFD; es necesario normalizar las referencias a NFD antes de evaluar.
- Licencia Apache-2.0 para los pesos, pero los datos de entrenamiento son CC-BY-4.0 de J'aime Ma Langue, con obligación de atribución al usar el modelo en productos derivados del dataset.
- Las métricas publicadas no son comparables con otros benchmarks sin re-evaluación en el mismo split y scorer.
- Soporte limitado a un único idioma (fon); no es multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/mikaelmousse/fongbe-asr-xlsr300m-tones
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Paper (arXiv): https://arxiv.org/abs/2612.46020
- Codigo y splits: https://github.com/mikaelmousse/tonic-fongbe-gpu
- Entrenamiento (Kaggle): https://www.kaggle.com/code/mousseangemikal/02-train
- Exportacion a HF (Kaggle): https://www.kaggle.com/code/mousseangemikal/04-export-hf
- Verificacion del repo (Kaggle): https://www.kaggle.com/code/mousseangemikal/05-check-hf
