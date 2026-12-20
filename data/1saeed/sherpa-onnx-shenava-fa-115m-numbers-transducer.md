# 1saeed/sherpa-onnx-shenava-fa-115m-numbers-transducer

## Resumen

El modelo `1saeed/sherpa-onnx-shenava-fa-115m-numbers-transducer` es un export en formato sherpa-onnx/ONNX de un modelo de reconocimiento automático del habla (ASR) en persa (farsi) basado en arquitectura transducer de tipo FastConformer. Deriva del checkpoint `Reza2kn/shenava-fa-fastconformer-115m` y ha sido ajustado (fine-tune) para transcribir números hablados en palabras en lugar de dígitos, ya que el vocabulario del modelo base carece de dígitos y tiende a omitir años como `۱۹۴۰`.

El ajuste se realizó sobre el split de entrenamiento persa de FLEURS (850 clips, 3,0 h) tras convertir los números de las transcripciones a palabras con `num2words`. El modelo se distribuye en ONNX con el encoder cuantizado a int8 y el decoder y joiner en float32, con un tamaño de repositorio de 0,2 GB y licencia Apache-2.0. Es relevante porque ofrece una solución ligera (115M parámetros) y desplegable en local para ASR en persa con manejo explícito de números hablados, un caso problemático habitual en transcripción de fechas, años y cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (FastConformer encoder + prediction network + joint network), exportado a ONNX para sherpa-onnx |
| Parametros totales | 115M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo offline de ASR; clips de entrenamiento de hasta 20 s) |
| Tipos de cuantizacion | Encoder en int8; decoder y joiner en float32 |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.onnx`), `tokens.txt`, `bpe.vocab`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transducer (RNN-T) con encoder FastConformer, prediction network (decoder) y joint network (joiner), exportada a sherpa-onnx mediante el script `export-shenava-transducer.py` con las opciones `--fine-tuned --float-heads`. Solo el encoder se cuantiza a int8; el decoder y el joiner se mantienen en float32 porque, según el autor, la cuantización int8 de esas cabezas hacía perder parte de los años aprendidos durante el fine-tune.

El fine-tune se realizó sobre 850 clips (3,0 h) del split persa de FLEURS: los 425 clips de entrenamiento de hasta 20 s con algún número convertible y otros tantos sin números. Se excluyeron clips con horas, decimales, rangos, números entre paréntesis o letras latinas. El entrenamiento se ejecutó en CPU durante 3 épocas con batch 8, AdamW y learning rate 3e-5 con warmup y decaimiento coseno; se seleccionó el checkpoint tras la época 2 porque la época 3 no mejoró. Los scripts están disponibles en el repositorio Ava Negar.

## Capacidades

- Reconocimiento automático del habla en persa (farsi) en modo offline.
- Transcripción de números hablados escribiéndolos en palabras (por ejemplo, años como `هزار و نهصد و چهل`), en lugar de omitirlos o intentar producirlos como dígitos.
- Soporte de hotwords mediante `decoding_method="modified_beam_search"`, `modeling_unit="bpe"` y `bpe_vocab="bpe.vocab"`.
- Entrada de audio a 16 kHz con `feature_dim=80`.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de ASR.

## Casos de uso

- Transcripción de contenido histórico o divulgativo en persa: el fine-tune mejora la escritura de años hablados (de 0 a 4 de 22 años en la evaluación), útil para actas, entrevistas o documentales donde aparecen fechas.
- Subtitulado offline en dispositivos locales: al ser un modelo de 115M en ONNX int8, puede ejecutarse en CPU o dispositivos embebidos sin GPU, integrándose en pipelines de subtitulado en tiempo diferido.
- Procesamiento de archivos de audio en lote: la API offline de sherpa-onnx permite transcribir colecciones de grabaciones en persa de forma determinista y sin dependencias de red.
- Aplicaciones de accesibilidad: dictado y transcripción de voz a texto en persa en aplicaciones de escritorio o móviles con recursos limitados.
- Anotación y búsqueda de archivos sonoros: transcripción de grabaciones para indexación y búsqueda textual posterior, con hotwords para términos o nombres propios específicos.
- Integración en pipelines de datos para investigación: generación de transcripciones en persa para corpus de estudio, con la ventaja de que los números quedan en forma verbal consistente.

## Benchmarks y rendimiento

Evaluación sobre el split de test persa de FLEURS (primera grabación de las 324 frases distintas), búsqueda greedy, sherpa-onnx 2.0.4, con ZWNJ contado como separación de palabra:

| Modelo | WER, referencia tal cual | WER, números en palabras | WER, frases sin números | Años escritos (de 22) |
|---|---:|---:|---:|---:|
| Export base (int8) | 12,55% | 11,59% | 11,25% | 0 |
| Este modelo | 12,52% | 10,30% | 10,56% | 4 |

La referencia tal cual usa dígitos, que ninguno de los dos modelos puede producir; un año escrito en palabras cuenta ahí como varios errores. El autor advierte que las frases de entrenamiento y test provienen de la misma fuente (lectura de Wikipedia), por lo que parte de la mejora en frases sin números podría no generalizar a otro tipo de habla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en disco y el modelo tiene 115M parámetros, por lo que el consumo de memoria es reducido (encoder int8, decoder y joiner float32).
- GPU recomendadas: no se especifican; el fine-tune se realizó en CPU y el modelo está pensado para sherpa-onnx, que funciona en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: sherpa-onnx (`OfflineRecognizer.from_transducer`), con `model_type="nemo_transducer"`, `sample_rate=16000` y `feature_dim=80`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS fa test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sherpa-onnx, numbers fine-tune) | 115M | no disponible | 12,52% (referencia tal cual) / 10,30% (números en palabras) | Apache-2.0 | Hugging Face (ONNX) |
| Reza2kn/shenava-fa-fastconformer-115m (base) | 115M | no disponible | 12,55% / 11,59% | Apache-2.0 | Hugging Face |
| Otros modelos ASR en persa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario del modelo base no incluye dígitos; este fine-tune escribe números en palabras, no como cifras, lo que puede no encajar con expectativas de transcripción numérica.
- Mejora parcial en años: solo 4 de 22 años se escriben correctamente en la evaluación.
- Parte de la mejora podría no generalizar: entrenamiento y test provienen de la misma fuente (lectura de Wikipedia).
- El entrenamiento se limitó a clips de hasta 20 s y excluyó horas, decimales, rangos, números entre paréntesis y letras latinas; esos casos pueden degradar el rendimiento.
- El modelo es exclusivamente en persa; no soporta otros idiomas.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución; el modelo base es de los autores originales bajo la misma licencia.
- Para hotwords se requiere `modified_beam_search`, `modeling_unit="bpe"` y `bpe_vocab="bpe.vocab"`; el ZWNJ en hotwords debe escribirse como espacio.

## Enlaces

- Hugging Face: https://huggingface.co/1saeed/sherpa-onnx-shenava-fa-115m-numbers-transducer
- Modelo base: https://huggingface.co/Reza2kn/shenava-fa-fastconformer-115m
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio Ava Negar (scripts de fine-tune y export): https://github.com/www1saeed/ava-negar
- Script de fine-tune: https://github.com/www1saeed/ava-negar/tree/main/scripts/finetune-shenava-numbers
- Script de export: https://github.com/www1saeed/ava-negar/blob/main/scripts/export-shenava-transducer.py
