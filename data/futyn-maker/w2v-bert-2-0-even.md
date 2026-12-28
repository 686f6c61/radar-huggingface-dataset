# Futyn-Maker/w2v-bert-2.0-even

## Resumen

`w2v-bert-2.0-even` es un modelo de reconocimiento automático del habla (ASR) especializado en el idioma even (`eve`), una lengua tungúsica hablada en Kamchatka, desarrollado por el usuario de Hugging Face Futyn-Maker. Se trata de un fine-tuning de w2v-BERT 2.0, arquitectura de codificador convolucional más Transformer con autoaprendizaje contrastivo, sobre el modelo previo `tbkazakova/wav2vec-bert-2.0-even-pakendorf`, al que se le sustituyó la capa de salida en alfabeto cirílico por una nueva en transcripción latina de tipo lingüístico.

El modelo resuelve un problema de documentación lingüística: transcribir grabaciones de campo de even del dialecto de Bystraja (Kamchatka) a la transcripción latina que usan los lingüistas (por ejemplo, `mindu ekmu etewrin`), en lugar de cirílico. Es relevante ahora porque las lenguas tungúsicas con pocos hablantes cuentan con recursos ASR muy limitados, y este modelo reduce el CER del 20,6 % al 11,9 % sobre el punto de partida.

Con 605.715.300 parámetros de pesos completos (unos 606 millones), un tamaño de repositorio de 1,2 GB y un contexto de audio limitado a frases cortas de 1 a 4 segundos, el modelo está pensado para inferencia ligera en pipelines de transcripción asistida, no para ASR generalista multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (codificador convolucional + Transformer con aprendizaje contrastivo) |
| Parametros totales | 605.715.300 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (frases de audio cortas, 1-4 s en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | even (`eve`, lengua tungúsica, dialecto de Bystraja) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es w2v-BERT 2.0: un extractor de características convolucional seguido de un Transformer que combina objetivos de aprendizaje contrastivo y de predicción enmascarada, lo que produce representaciones de audio robustas con menos etiquetas supervisadas que un ASR supervisado clásico. El modelo parte de `tbkazakova/wav2vec-bert-2.0-even-pakendorf`, entrenado por Tatiana Kazakova sobre grabaciones de campo de even de Brigitte Pakendorf, y reemplaza su capa de salida cirílica por una nueva capa para el alfabeto latino.

El fine-tuning se realizó sobre la partición de entrenamiento de `Futyn-Maker/even-asr-dataset`: 2.503 clips, 1,8 horas de audio y 19 hablantes. Se ajustó el modelo completo con una tasa de aprendizaje de 2e-5, conservando el mejor checkpoint sobre la partición de desarrollo (paso 4.000). La evaluación se hace sobre 982 clips (41 minutos) de 10 hablantes no presentes en entrenamiento. No se documenta el uso de RLHF, DPO ni otros métodos de alineación.

## Capacidades

- Transcripción de voz a texto en even con salida en transcripción latina lingüística.
- Reconocimiento de frases cortas de 1 a 4 segundos, correspondientes a elicitación de campo.
- Integración con el ecosistema `transformers` mediante la tarea `automatic-speech-recognition` y `pipeline`.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite desplegarlo como servicio gestionado.
- Corrección opcional mediante un modelo de lenguaje a nivel de letra, que mejora CER y WER.
- Uso conjunto con el programa `even-asr` para localizar segmentos de even dentro de grabaciones de campo donde el even alterna con el ruso y generar archivos ELAN.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de ASR.

## Casos de uso

- Documentación lingüística de campo: transcribir grabaciones de elicitación de hablantes de even del dialecto de Bystraja, pasando de audio a transcripción latina lista para anotación en ELAN. La salida en alfabeto latino evita la conversión manual desde cirílico.
- Creación de corpus anotados para lenguas tungúsicas: el modelo produce transcripciones que un lingüista revisa y corrige, reduciendo el tiempo de transcripción manual sobre clips de 1 a 4 segundos.
- Segmentación y transcripción de grabaciones largas mixtas: combinado con `even-asr`, se detectan los tramos en even dentro de conversaciones donde aparece ruso, y se transcriben con traducción previa a ELAN.
- Alineación y análisis morfológico asistido: como el even es una lengua de muchos morfemas y palabras largas, el CER del 11,9 % da una base cercana a la corrección humana para segmentar y analizar sufijos en textos de campo.
- Investigación comparada sobre ASR de bajos recursos: sirve como referencia de fine-tuning de w2v-BERT 2.0 con menos de 2 horas de audio etiquetado, útil para replicar el método en otras lenguas tungúsicas.
- Archivo y preservación digital: digitalizar material de campo existente con transcripción automática y revisión posterior, manteniendo trazabilidad sobre los segmentos no rusos.
- Evaluación de modelos de lenguas amenazadas: el modelo y su partición de test permiten medir CER y WER en condiciones de cambio de hablante y dialecto con 10 hablantes fuera de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor sobre el test de `Futyn-Maker/even-asr-dataset` (982 clips, 41 minutos, 10 hablantes no vistos en entrenamiento). Métricas en alfabeto simplificado (`ə`→`e`, `ǯ` y `ž`→`d`, `ɲ`→`n`, `v`→`w`, sin apóstrofos).

| Modelo | CER | WER |
|---|---|---|
| Modelo de partida (sin fine-tuning) | 20,6 % | 70,0 % |
| `w2v-bert-2.0-even` | 11,9 % | 47,7 % |
| `w2v-bert-2.0-even` + modelo de lenguaje a nivel de letra | 11,1 % | 44,2 % |

En el alfabeto completo, el modelo presenta un CER del 13,7 %, o del 12,8 % con el modelo de lenguaje. El WER es alto porque las palabras del even son largas y polimorfémicas: un solo error en un sufijo invalida la palabra completa. No se publican resultados de benchmarks en otros conjuntos como MMLU, HumanEval o GSM8K, que no son aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 GB en FP32 para 605 millones de parámetros; unos 1,2-1,3 GB en FP16/BF16. No se documentan cuantizaciones oficiales para este modelo.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; en la práctica el modelo cabe de sobra en GPU de consumo.
- Encaje en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna por encima de 4 GB; también puede ejecutarse en CPU para procesar clips cortos.
- Opciones de despliegue: `transformers` con `pipeline`, endpoints compatibles del Hub, servidores de inferencia tipo TGI para wav2vec2-bert, y despliegue con ONNX si se convierte manualmente.
- Latencia y throughput estimados: no disponibles. El coste dominante es la carga de audio y la duración del clip (1-4 s en el caso previsto), con inferencia de decenas de milisegundos a segundos por clip en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | CER (test) | Licencia |
|---|---|---|---|---|---|
| `Futyn-Maker/w2v-bert-2.0-even` | 605 M | frases cortas | even (Bystraja) | 11,9 % | no disponible |
| `tbkazakova/wav2vec-bert-2.0-even-pakendorf` | no disponible | frases cortas | even (salida cirílica) | 20,6 % (referido) | no disponible |
| Modelos ASR generalistas (p. ej. Whisper) | no disponible | hasta 30 s | multilingüe, sin even | no disponible para even | no disponible |
| `even-asr` (programa con LM) | no aplica (tool) | grabaciones largas | even y ruso | usa este modelo | no disponible |

La comparación directa es con su modelo base: el fine-tuning casi reduce a la mitad el CER (20,6 % → 11,9 %), a cambio de cambiar a transcripción latina. Los ASR multilingües generalistas no cubren el even, por lo que no compiten en esta tarea.

## Limitaciones y advertencias

- Los datos de entrenamiento son mayoritariamente frases elicitadas de 1 a 4 segundos; en clips más largos el modelo omite caracteres, por lo que conviene cortar en pausas.
- Los datos cubren un único dialecto (Bystraja) y pocos hablantes (19 en entrenamiento); no se ha probado en otros dialectos del even.
- El modelo no conoce otros idiomas: si se le pasa ruso, lo transcribe a letras latinas como si fuera even.
- Riesgo de alucinación en segmentos ruidosos o sin habla clara: sin segmentación previa, el modelo puede emitir texto plausible aunque no haya even.
- La licencia no está publicada en el Hub, por lo que no hay confirmación explícita de permisos para uso comercial; conviene contactar con el autor antes de integrarlo en producto.
- Los resultados del model-index no están verificados (`verified: false`) y se calculan en un alfabeto simplificado que fusiona grafemas; el CER en alfabeto completo es de 13,7 % (12,8 % con LM).
- Las métricas con modelo de lenguaje dependen de un LM a nivel de letra que no forma parte del registro del modelo, por lo que hay que reproducir ese componente aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Futyn-Maker/w2v-bert-2.0-even
- Modelo base: https://huggingface.co/tbkazakova/wav2vec-bert-2.0-even-pakendorf
- Dataset de entrenamiento: https://huggingface.co/datasets/Futyn-Maker/even-asr-dataset
- Programa `even-asr` (segmentación, transcripción y ELAN): https://github.com/harlamovads/even_ASR
