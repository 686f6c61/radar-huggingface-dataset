# Cptn-maazff37/whisper-small-Pashto__

## Resumen

whisper-small-Pashto__ es un ajuste fino (fine-tuning) de openai/whisper-small para reconocimiento automatico del habla (ASR) en pastun (ps), un idioma de bajos recursos. Lo desarrolla el usuario de Hugging Face Cptn-maazff37 y se publica bajo licencia Apache 2.0. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 241.734.912 parametros, y se ha entrenado sobre un corpus propio de audio y transcripciones en pastun.

El objetivo declarado es explorar y mejorar la transcripcion automatica de voz en pastun, un idioma con muy poca cobertura en los modelos ASR multilingues de proposito general. El modelo se distribuye en formato safetensors dentro de la libreria transformers y es compatible con los endpoints de Hugging Face. Con 145 descargas y 1 like, su adopcion actual es muy limitada y debe considerarse un experimento de investigacion mas que un sistema listo para produccion.

La relevancia de esta ficha radica en que documenta un caso tipico de adaptacion de Whisper a un idioma de bajos recursos con un dataset pequeno (630 muestras), lo que permite evaluar tanto el potencial como los limites de esta estrategia: el WER declarado en el conjunto de test es de 59,12 %, una cifra alta que refleja la escasez de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pastun (ps) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos: frecuencia de muestreo de 16.000 Hz, pipeline automatic-speech-recognition, libreria transformers, tamano del repositorio 1,9 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-small: un transformer encoder-decoder disenado para ASR, que convierte espectrogramas Mel de audio en tokens de texto. No se introducen modificaciones arquitectonicas respecto al modelo base; se trata de un ajuste fino supervisado sobre el checkpoint original.

El entrenamiento se realizo con un dataset propio de 630 muestras de audio y texto en pastun, dividido en 378 de entrenamiento, 126 de validacion y 126 de test. La model card advierte de una inconsistencia: aunque existe un split de validacion, la configuracion del Trainer utilizo common_voice["test"] como conjunto de evaluacion y el split de validacion no se empleo. Los hiperparametros principales fueron learning rate 1e-05, batch de entrenamiento 12, batch de evaluacion 8, optimizador Adam (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal con 1000 pasos de warmup y 1000 pasos de entrenamiento totales (31,25 epocas). El entrenamiento se ejecuto en una NVIDIA Tesla P100 de 16 GB durante aproximadamente 5513 segundos, con una perdida de entrenamiento final de 0,0113 y un throughput de unas 2,177 muestras por segundo. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Transcripcion de voz a texto en pastun a partir de audio a 16 kHz.
- Reconocimiento automatico del habla en un unico idioma (ps), sin capacidad multilingue demostrada.
- Integracion con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con los endpoints de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo ni tool calling.
- La model card incluye dos grabaciones de prueba con transcripciones verificadas por el usuario, pero no constituyen una evaluacion sistematica.

## Casos de uso

- Transcripcion de notas de voz en pastun: el modelo puede convertir grabaciones cortas a 16 kHz en texto, util para digitalizar contenido oral en contextos donde el pastun carece de herramientas ASR.
- Investigacion sobre idiomas de bajos recursos: sirve como punto de partida reproducible para experimentar con tecnicas de fine-tuning de Whisper y comparar estrategias de aumento de datos.
- Generacion de subtitulos experimentales para videos en pastun: aunque el WER actual (59,12 %) limita su uso en produccion, puede emplearse en flujos de post-edicion humana donde un transcriptor automatico reduzca el trabajo inicial.
- Archivado de contenido oral historico: aplicable a la digitalizacion de grabaciones en pastun con revision manual posterior, dado el volumen reducido de datos de entrenamiento.
- Evaluacion comparativa de modelos ASR para pastun: el modelo y su dataset asociado permiten establecer una linea base frente a Whisper multilingue sin ajustar.
- Prototipos de asistentes de voz para comunidades pastunhablantes: puede integrarse en demos academicas o pruebas de concepto, siempre con expectativas ajustadas a su tasa de error.
- Docencia y aprendizaje sobre fine-tuning de modelos de audio: la model card documenta hiperparametros y entorno de entrenamiento, lo que lo convierte en un ejemplo didactico de ajuste de Whisper.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Dataset | Split | Verificado |
|---|---|---|---|---|
| Word Error Rate (WER) | 59,1205 | Pashto Speech-to-Text Dataset | test | No |
| Evaluation Loss | 0,9493 | Pashto Speech-to-Text Dataset | test | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor advierte de que el WER reportado proviene de la evaluacion del repositorio y que las dos grabaciones adicionales descritas en la model card son ejemplos individuales exitosos, no una nueva evaluacion del conjunto de test completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 241,7 millones de parametros, la inferencia en precision completa (fp32) rondaria 1 GB de pesos, y en fp16 unos 0,5 GB, mas el overhead de activaciones y del pipeline.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla P100 de 16 GB; para inferencia es suficiente una GPU consumer moderna.
- Cabe en GPU consumer: si, en tarjetas con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650 o superiores) en fp16.
- Opciones de despliegue: pipeline de transformers (documentado en la model card), endpoints de Hugging Face; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; durante el entrenamiento se registraron aproximadamente 2,177 muestras por segundo en una P100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | WER pastun | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-small-Pashto__ | 241,7 M | Ventanas de 30 s | ps | 59,12 % (no verificado) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | Ventanas de 30 s | Multilingue | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1,55 B | Ventanas de 30 s | Multilingue | no disponible | apache-2.0 | Hugging Face |

No se dispone de resultados comparativos de WER en pastun para los modelos base en la informacion proporcionada, por lo que no es posible cuantificar la mejora del ajuste fino frente a Whisper original.

## Limitaciones y advertencias

- WER de 59,12 % en el conjunto de test declarado por el autor y no verificado: la tasa de error es alta para uso en produccion.
- Dataset de entrenamiento muy pequeno (630 muestras, 378 de entrenamiento), lo que limita la generalizacion a vocabularios, acentos y condiciones acusticas no representadas.
- Inconsistencia documentada en la evaluacion: se uso common_voice["test"] como conjunto de evaluacion en lugar del split de validacion del dataset propio.
- Sesgos desconocidos: no se han publicado analisis de sesgo por genero, edad, dialecto o region dentro del pastun.
- Riesgo de alucinacion en ASR: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas ante audio ruidoso o fuera de dominio.
- Soporte limitado a un unico idioma (pastun); no se garantiza un comportamiento correcto con audio en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de evaluacion robusta desaconseja su despliegue en produccion sin validacion adicional.
- El autor indica explicitamente que los dos tests individuales exitosos no deben interpretarse como una medida de la precision global del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cptn-maazff37/whisper-small-Pashto__
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Cptn-maazff37/pushto-speech-to-text-dataset___
- Demo de audio: https://huggingface.co/Cptn-maazff37/whisper-small-Pashto__/resolve/main/demo.wav
- Grabacion de prueba 1: https://huggingface.co/Cptn-maazff37/whisper-small-Pashto__/resolve/main/Recording_2.wav
- Grabacion de prueba 2: https://huggingface.co/Cptn-maazff37/whisper-small-Pashto__/resolve/main/Recording_3.wav
