# alexcsl10/pitchperfect-whisper-tiny-verbatim

## Resumen

PitchPerfect Whisper-tiny (verbatim, English) es un ajuste fino de `openai/whisper-tiny` desarrollado por el usuario alexcsl10 para la aplicación de coaching de voz PitchPerfect. Su proposito es preservar las muletillas y sonidos de duda ("um", "uh") en la transcripcion en lugar de eliminarlos, algo que el modelo base tiende a hacer de forma sistematica. El modelo esta pensado para contar palabras de relleno en grabaciones de reunion, no como un sistema ASR de proposito general.

Se distribuye principalmente en formato ONNX int8 para sherpa-onnx (los archivos que descarga la aplicacion) y en formato Transformers float32 dentro del subdirectorio `transformers/`. El ajuste se realizo sobre 10 horas del corpus AMI Meeting Corpus (microfono de diadema) con una tasa de aprendizaje de 1e-5 y parada temprana en el paso 1250 de 2250. El modelo esta en estado beta para pruebas internas del equipo.

La relevancia de este modelo radica en que demuestra un caso de uso muy especifico: recuperar informacion que los modelos ASR estandar descartan por defecto. El modelo base whisper-tiny tiene una recuperacion de muletillas del 1,4%, mientras que este ajuste alcanza el 85,4% de recall con una precision del 88,7%, a costa de un ligero aumento de falsos positivos (0,60 muletillas inventadas por minuto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | no disponible (modelo base whisper-tiny, aproximadamente 39M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny usa ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | int8 (ONNX), float32 (Transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) y safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper tiny, un transformer disenado para transcripcion automatica del habla que procesa audio en ventanas de 30 segundos y genera texto token a token. El ajuste fino se realizo sobre el corpus AMI Meeting Corpus (microfono de diadema), con 10 horas de audio, de las cuales el 25% de las horas provienen de segmentos que contienen "um" o "uh". Se utilizo una tasa de aprendizaje de 1e-5 y parada temprana, seleccionando el mejor checkpoint en el paso 1250 de 2250.

La innovacion tecnica principal no es arquitectonica sino de comportamiento: el modelo ha sido entrenado para no eliminar las muletillas durante la decodificacion, algo que Whisper tiende a hacer por defecto. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible. El modelo base es OpenAI Whisper (MIT) y los datos de entrenamiento son AMI Meeting Corpus (CC BY 4.0).

## Capacidades

- Transcripcion automatica del habla en ingles con preservacion de muletillas ("um", "uh").
- Deteccion y conteo de palabras de relleno, orientado a la aplicacion PitchPerfect.
- Generacion de texto transcrito a partir de audio de 16 kHz mono.
- Soporte de inferencia mediante sherpa-onnx (Python) con archivos ONNX int8.
- Compatibilidad con el formato Hugging Face Transformers (float32) en el subdirectorio `transformers/`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al ingles; el autor indica explicitamente que no se ha evaluado en otros idiomas.

## Casos de uso

- **Coaching de voz y conteo de muletillas**: la aplicacion PitchPerfect usa el modelo para transcribir grabaciones de reunion y contar cuantas veces el hablante dice "um" o "uh". El modelo es adecuado porque recupera el 85,4% de las muletillas frente al 1,4% del modelo base.
- **Analisis de reuniones con microfono de diadema**: el ajuste se realizo sobre el corpus AMI con microfono de diadema, por lo que es adecuado para grabar reuniones donde el microfono esta cerca del hablante. El WER sin muletillas mejora de 21,90 a 14,62 en datos de test de AMI.
- **Evaluacion de habilidades de comunicacion**: el modelo permite medir la densidad de palabras de relleno por minuto (0,60 muletillas inventadas por minuto) para dar feedback objetivo a profesionales que entrenan presentaciones o entrevistas.
- **Transcripcion de bajo coste en dispositivos**: al distribuirse en ONNX int8 con sherpa-onnx, el modelo puede ejecutarse en entornos con recursos limitados. El autor indica que la latencia en telefonos no se ha medido todavia.
- **Integracion en pipelines de analisis de audio**: la API de sherpa-onnx permite decodificar streams de audio en Python con `OfflineRecognizer.from_whisper`, lo que facilita integrar el modelo en procesos batch de transcripcion de grabaciones de reunion.
- **Prototipado de funcionalidades de analisis del habla**: el modelo sirve como base para experimentos academicos o de producto que necesiten conservar informacion paralinguistica (muletillas) que los ASR estandar eliminan.

## Benchmarks y rendimiento

Resultados en reuniones de test de AMI (microfono de diadema):

| Metrica | whisper-tiny | Este modelo |
|---|---|---|
| Recall de um/uh | 1,4% | 85,4% |
| Precision de um/uh | no disponible | 88,7% |
| Muletillas inventadas por minuto | 0 | 0,60 |
| WER sin um/uh | 21,90 | 14,62 |

Exportacion int8 sobre los mismos datos: WER 13,38 -> 15,62 (+2,24) frente al modelo float, con una caida de 4,5 puntos en recall de um/uh. Las tablas completas estan en `results/RUNS.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base whisper-tiny tiene aproximadamente 39M de parametros, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible. Por el tamano del modelo, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: sherpa-onnx (Python, archivos ONNX int8) y Hugging Face Transformers (float32).
- Latencia y throughput estimados: no disponible. El autor indica que la latencia en telefonos no se ha medido todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PitchPerfect Whisper-tiny verbatim | no disponible (base ~39M) | no disponible (ventana de 30 s) | Recall um/uh 85,4%, WER 14,62 | MIT | Hugging Face, ONNX y Transformers |
| openai/whisper-tiny | no disponible (base ~39M) | no disponible (ventana de 30 s) | Recall um/uh 1,4%, WER 21,90 | MIT | Hugging Face, Transformers |
| openai/whisper-base | no disponible | no disponible (ventana de 30 s) | no disponible en la informacion | MIT | Hugging Face, Transformers |

## Limitaciones y advertencias

- Solo ingles. El autor indica que no se ha evaluado en indonesio y recomienda usar un modelo estandar para otros idiomas.
- Entrenado con reuniones (AMI), no con presentaciones, por lo que puede degradarse en otros dominios.
- Microfono distante: las palabras ordinarias no mejoran (WER lexico 54,15 -> 54,62) y la precision int8 de um/uh cae de 80,5 a 56,1. Se recomienda mantener el telefono cerca del hablante.
- Ruido intenso (5 dB SNR): peor que whisper-tiny estandar (WER 61,67 -> 68,55).
- La comprobacion de conversion de Hugging Face a openai-whisper difiere en un 4,17% de WER en 8 enunciados (limite de la guia: 1%). Los logits de ambas implementaciones son identicos (diferencia maxima 0,0), por lo que el mapeo de pesos es correcto y la diferencia de texto proviene de detalles de decodificacion.
- La latencia en telefonos no se ha medido todavia.
- Estado beta para pruebas del equipo, no es un modelo ASR de proposito general.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias atribuciones (OpenAI Whisper MIT, AMI CC BY 4.0).

## Enlaces

- Hugging Face: https://huggingface.co/alexcsl10/pitchperfect-whisper-tiny-verbatim
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- sherpa-onnx: no disponible
