# Buddhsen/yappy-0.1-beta

## Resumen

yappy-0.1-beta es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por Buddhsen (Buddhsen Tripathi), que consiste en un ajuste fino de NVIDIA Parakeet TDT 0.6B v3. Su propósito es alimentar la aplicación de dictado para macOS llamada Yappy, ejecutándose sobre la Neural Engine mediante un bundle CoreML. El modelo está especialmente orientado a habla con acento, un punto débil habitual de los sistemas ASR entrenados predominantemente con inglés nativo.

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), con aproximadamente 0,6 mil millones de parámetros. El ajuste se realizó sobre 246 horas de audio en inglés, todas las fuentes con licencia que permite uso comercial, con especial énfasis en grupos de acento poco representados (hasta 2× de repetición en los más escasos).

Es relevante porque demuestra un flujo completo de especialización de un modelo ASR open source para un caso de uso concreto (dictado en dispositivo), incluyendo conversión a CoreML con compresión de pesos int8/4-bit y una evaluación honesta que distingue entre mejoras en los dominios de entrenamiento y el rendimiento en tests independientes de acento. La licencia CC BY-SA 4.0 viene impuesta por las fuentes de datos ShareAlike utilizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 mil millones (heredados de Parakeet TDT 0.6B v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa segmentos de audio, no texto) |
| Tipos de cuantizacion | int8 y 4-bit en el encoder para el bundle CoreML |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.nemo` (NeMo) y bundle CoreML (`coreml/yappy-0.1-beta-coreml/`) |

## Arquitectura y entrenamiento

El modelo parte de Parakeet TDT 0.6B v3 de NVIDIA, un sistema ASR basado en FastConformer (una variante eficiente del encoder Conformer) con un decodificador TDT que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a transductores clásicos. El ajuste fino mantiene esta arquitectura y modifica los pesos mediante entrenamiento adicional.

El entrenamiento se realizó sobre 246 horas de audio en inglés distribuidas en once fuentes, todas con licencia compatible con uso comercial: Earnings-22 (75,6 h), NPTEL Indian English (58,6 h), LibriSpeech-PC (44,3 h), AMI (15,0 h), clips de comandos de Kokoro-82M (14,7 h), VoxPopuli acentuado (14,6 h), Nigerian accented English (8,5 h), Svarah (8,1 h), Mexico English learners (3,5 h), speechocean762 (3,0 h) y Myanmar English (0,3 h). Los grupos de acento poco representados se repitieron hasta 2×. Se usó una B300, 3 épocas, learning rate 2,5e-5 y BatchNorm congelado. Los splits son disjuntos por hablante y EdAcc nunca se usó en entrenamiento. La conversión a CoreML incluye compresión de pesos para ejecución en la Neural Engine de macOS 15 o superior.

## Capacidades

- Transcripción de voz a texto en inglés, con especial atención a habla acentuada (indio, nigeriano, español, europeo del este, birmano, entre otros).
- Reconocimiento de comandos de voz al final del audio (trailing commands), con una tasa de acierto del 74,0 % declarada por el autor.
- Ejecución en dispositivo sobre la Neural Engine de Apple mediante CoreML, sin necesidad de conexión a servidor.
- Inferencia en GPU o ajuste adicional mediante NeMo con el fichero `.nemo`.
- Procesamiento de audio mono a 16 kHz.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado en macOS: la aplicación Yappy usa el bundle CoreML para transcribir voz a texto en tiempo real sobre la Neural Engine, con un consumo de memoria de 614 MB, adecuado para portátiles Apple Silicon.
- Subtitulado de reuniones: el modelo rinde con un WER del 10,8 % en AMI (ihm), lo que lo hace viable para transcribir reuniones grabadas con micrófono de sala o headset.
- Transcripción de entrevistas y podcasts con hablantes no nativos: las mejoras en habla acentuada (español 25,3 % → 14,5 %, europeo del este 23,6 % → 10,8 % en hablantes reservados) lo hacen útil para contenido con acentos diversos.
- Comandos de voz en aplicaciones de escritorio: la tasa del 74,0 % en trailing commands permite integrarlo en flujos de dictado con órdenes tipo "nueva línea" o "enviar".
- Anotación de corpus de audio en investigación: al ser un modelo NeMo, puede usarse para preetiquetar grandes volúmenes de audio en inglés antes de revisión humana.
- Prototipado de asistentes de voz locales: su tamaño compacto y su formato CoreML permiten desplegarlo en aplicaciones de escritorio sin infraestructura de servidor.
- Evaluación de sesgos acentuales: sirve como referencia para comparar el rendimiento de ASR en distintos grupos de acento dentro de un mismo pipeline.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER tras el normalizador inglés de Whisper, medidos en un Mac M4):

| Modelo | EdAcc | LS clean | LS other | AMI | FLEURS | Media | Trailing commands | Memoria |
|---|---|---|---|---|---|---|---|---|
| yappy-0.1-beta | 12,7 % | 1,9 % | 3,7 % | 10,8 % | 6,4 % | 7,1 % | 74,0 % | 614 MB |
| parakeet-tdt-0.6b-v3 | 12,6 % | 2,0 % | 3,7 % | 11,3 % | 7,0 % | 7,3 % | 59,7 % | 776 MB |

En hablantes reservados de las fuentes de entrenamiento, el autor declara: europeo del este 23,6 % → 10,8 %, español 25,3 % → 14,5 %, AMI 14,1 % → 9,4 %, nigeriano 12,7 % → 11,3 %. En EdAcc, el test independiente de conversación acentuada, el resultado no cambia (12,7 % frente a 12,6 % del modelo base).

## Requisitos de hardware

- VRAM estimada para inferencia en GPU con NeMo: no disponible de forma explícita; por el tamaño del modelo (0,6 B de parámetros) se sitúa en el rango de 2-4 GB en fp16, aunque el autor no publica la cifra.
- GPU recomendadas: el autor entrenó con una B300; para inferencia en GPU, cualquier tarjeta con suficiente memoria para el modelo en fp16 o int8 (A100, H100, RTX 4090, etc.).
- En dispositivo: el bundle CoreML está pensado para la Neural Engine de Apple Silicon (macOS 15 o superior), con 614 MB de memoria declarados.
- Cabe en GPU de consumo: sí, por tamaño; no se publican requisitos mínimos exactos.
- Opciones de despliegue: NeMo (`ASRModel.restore_from`), bundle CoreML para la app Yappy. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR NeMo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto/audio | WER LibriSpeech clean | Disponibilidad |
|---|---|---|---|---|---|---|
| yappy-0.1-beta | ~0,6 B | en | CC BY-SA 4.0 | segmentos de audio | 1,9 % | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | en | CC BY 4.0 | segmentos de audio | 2,0 % | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1,55 B | multilingüe | MIT | 30 s por ventana | no disponible en la información | Hugging Face / OpenAI |

La comparación con Whisper large-v3 se ofrece como referencia de categoría; no se dispone de sus cifras en la información proporcionada, por lo que no se comparan WER directamente.

## Limitaciones y advertencias

- No hay datos de entrenamiento con acento árabe; los datos nigerianos, españoles y de Europa del este son escasos.
- Los muletillas ("um", "uh") se eliminaron de los objetivos conversacionales, por lo que el modelo tiende a omitirlas.
- Solo inglés. Evaluado con audio de un único hablante y micrófonos de portátil y headset; no probado con micrófonos lejanos ni hablantes solapados.
- La mejora en EdAcc (test independiente de acento) es prácticamente nula: las ganancias se concentran en los dominios de entrenamiento y en comandos de voz.
- Licencia CC BY-SA 4.0 impuesta por datos ShareAlike: obliga a compartir bajo la misma licencia las obras derivadas y a mantener la atribución a NVIDIA Parakeet TDT 0.6B v3.
- Riesgo de alucinación en audio ruidoso o con habla solapada no cuantificado por el autor.
- Modelo en versión beta (0.1-beta) con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Buddhsen/yappy-0.1-beta
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio de la app Yappy: https://github.com/buddhsen-tripathi/yappy
- Informe público de resultados: https://github.com/buddhsen-tripathi/yappy/blob/main/results/yappy-0.1-beta-public/public_report.md
- Informe de evaluación en hablantes reservados: https://github.com/buddhsen-tripathi/yappy/blob/main/results/yappy-0.1-beta-train/report.md
- Pipeline de entrenamiento: https://github.com/buddhsen-tripathi/yappy/blob/main/train/README.md
- Dataset Earnings-22: https://huggingface.co/datasets/revdotcom/earnings22
- Dataset NPTEL Indian English: https://github.com/AI4Bharat/NPTEL2020-Indian-English-Speech-Dataset
- Dataset LibriSpeech-PC: https://www.openslr.org/145
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Dataset Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset VoxPopuli: https://github.com/facebookresearch/voxpopuli
- Dataset Nigerian accented English: https://huggingface.co/datasets/benjaminogbonna/nigerian_accented_english_dataset
- Dataset Svarah: https://huggingface.co/datasets/ai4bharat/Svarah
- Dataset Mexico English learners: https://mozilladatacollective.com/datasets/cmo29suhm00gjo2078rhmqn3p
- Dataset speechocean762: https://huggingface.co/datasets/mispeech/speechocean762
- Dataset Myanmar English: https://huggingface.co/datasets/freococo/myanmar-english-accent-speech
