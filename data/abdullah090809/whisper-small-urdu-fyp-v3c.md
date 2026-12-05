# abdullah090809/whisper-small-urdu-fyp-v3c

## Resumen

whisper-small-urdu-fyp-v3c es un ajuste fino del modelo openai/whisper-small (241,7 millones de parametros) especializado en transcripcion automatica de voz en urdu. Lo desarrolla el usuario abdullah090809 como proyecto de fin de grado (FYP) y se publica bajo licencia Apache-2.0, heredada del modelo base. El modelo resuelve el problema de la baja cobertura del urdu en los sistemas ASR genericos: Whisper original apenas rinde en este idioma, y este ajuste concentra el entrenamiento en corpus especificos de urdu y de lenguas indias.

La arquitectura es la de Whisper-small: un transformer encoder-decoder con 12 capas en cada bloque, atencion multi-cabeza estandar y entrada de audio a 16 kHz mono en ventanas de hasta 30 segundos. El ajuste se hizo sobre 8000 pasos con learning rate 1e-5, precision bf16 y un dataset compuesto por Common Voice 19, FLEURS, UrduSpeech, IndicVoices y Kathbath, con un total aproximado de 235 horas de audio efectivas y tecnicas de augmentacion (perturbacion de velocidad, reverberacion sintetica, ruido babble y SpecAugment).

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de ASR para un idioma de bajos recursos, con documentacion detallada de linaje de datos, filtros de calidad, metodologia de evaluacion y salvaguardas de decodificacion contra bucles. La ficha del autor es inusualmente rigurosa para un proyecto academico: especifica revisiones exactas de cada dataset, licencias y criterios de seleccion de checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small), 12 capas por bloque, atencion multi-cabeza |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 segundos (limite de Whisper) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16/fp32) |
| Idiomas soportados | urdu (ur); el modelo base soporta multilingue pero este ajuste esta especializado en urdu |
| Licencia | Apache-2.0 (sujeta ademas a las licencias de los datasets de entrenamiento: CC0-1.0, CC-BY-4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con 12 capas en el encoder y 12 en el decoder, atencion multi-cabeza clasica, embeddings de posicion sinusoidales y representaciones de audio Mel de 80 canales a 16 kHz. No incorpora innovaciones arquitectonicas propias: el valor esta en el ajuste fino supervisado sobre datos de urdu. El entrenamiento uso 8000 pasos completos (sin early stopping), learning rate 1e-5, warm-up de 500 pasos, AdamW, scheduler lineal, batch efectivo de 32 (8 por dispositivo x 4 de acumulacion), bf16 y semilla 42. Se libera el mejor checkpoint individual segun WER normalizado macro en validacion; los conjuntos de test no se usaron para entrenar ni seleccionar.

La mezcla de datos es el punto mas cuidado. IndicVoices aporta el 45,7% de las muestras (154,5 horas, 69.372 clips), Kathbath el 15,2% (37,5 horas), UrduSpeech el 17,3% (23,9 horas, con transcripciones generadas por Gemini 2.5 Pro, no verificadas humanamente), Common Voice el 11,2% de train mas un 6,5% de su split dev reasignado por hablantes, y FLEURS el 4,1%. Se aplicaron filtros de tasa de habla por fuente, un filtro de acuerdo con un modelo externo que descarto clips de IndicVoices, Kathbath y UrduSpeech con CER superior a 0,5, guardas de fuga por hash de audio y transcripcion, y augmentacion con perturbacion de velocidad (0,9 y 1,1), reverberacion sintetica, babble, ruido blanco y SpecAugment (mask_time_prob=0,06, mask_time_length=10). La decodificacion recomendada es greedy con no_repeat_ngram_size=6 y un post-proceso que recorta frases repetidas cuatro o mas veces a dos copias; sin esa guarda el modelo anterior (v3b) entraba en bucle en aproximadamente el 0,5% de los clips de validacion.

## Capacidades

- Transcripcion de voz a texto en urdu con escritura nativa urdu, tarea transcribe y language=ur.
- Manejo de audio a 16 kHz mono en clips de hasta 30 segundos; los clips mas largos se excluyen en entrenamiento (no se truncan).
- Robustez moderada ante ruido y variaciones de velocidad gracias a la augmentacion aplicada durante el ajuste.
- Procesamiento por lotes de clips cortos, adecuado para pipelines de transcripcion masiva.
- No soporta tool calling ni function calling: es un modelo ASR puro, no un LLM conversacional.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada: el ajuste esta orientado exclusivamente al urdu, aunque conserva los tokens de idioma del modelo base.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y entrevistas en urdu: el modelo convierte grabaciones de hasta 30 segundos por segmento en texto urdu, y puede encadenarse con un segmentador previo para actas completas. Es adecuado por su especializacion y su licencia permisiva.
- Subtitulado de contenido audiovisual en urdu: integrado en un pipeline que trocea el audio en ventanas de 30 segundos y aplica decodificacion greedy con la guarda anti-bucle, genera subtitulos con marcas temporales.
- Digitalizacion de archivos orales y patrimonio cultural en urdu: permite transcribir colecciones de audio historico para indexacion y busqueda, con la ventaja de que el modelo es pequeno y se puede ejecutar en una sola GPU.
- Atencion al cliente en centros de contacto de habla urdu: transcripcion de llamadas grabadas para analitica de calidad y busqueda de texto, aunque requiere un VAD y un segmentador porque el modelo no procesa mas de 30 segundos por inferencia.
- Investigacion en ASR para lenguas de bajos recursos: sirve como linea base reproducible y como ejemplo documentado de mezcla de datasets, filtros de calidad y evaluacion con WER normalizado.
- Accesibilidad: generacion de transcripciones para personas sordas en contenido en urdu, desplegable en local sin dependencia de APIs de terceros gracias a Apache-2.0.
- Preetiquetado de datos para nuevos corpus de urdu: el modelo puede generar transcripciones iniciales que luego se corrigen manualmente, acelerando la creacion de datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (WER y CER micro-promediados, vista raw y normalizada, conjuntos common_voice_test, fleurs_test y urduspeech_test) y menciona que los numeros de validacion de la version anterior v3b (29-36% WER) no son comparables con los de v3c, pero no incluye cifras concretas de v3c en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 para los 241,7 millones de parametros, mas el overhead de activaciones y del procesador de audio; en la practica cabe en 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve. Una RTX 3060 de 12 GB, RTX 4060, RTX 4090 o incluso una GTX 1650 de 4 GB pueden ejecutar el modelo. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: si, con amplio margen. Tambien puede ejecutarse en CPU para transcripcion por lotes no interactiva.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition, faster-whisper (formato CTranslate2, requiere conversion), whisper.cpp (requiere conversion a GGML), vLLM no aplica a ASR, TGI no soporta Whisper de forma nativa. El repo solo publica safetensors, por lo que hay que convertir para los runners optimizados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, Whisper-small en una RTX 4090 procesa audio en tiempo real con margen amplio, pero no se aportan cifras medidas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-small-urdu-fyp-v3c | 241,7 M | 30 s de audio | urdu | Apache-2.0 | Ajuste especializado, documentacion detallada de datos |
| openai/whisper-small | 241,7 M | 30 s de audio | multilingue (99 idiomas) | Apache-2.0 | Modelo base; rendimiento en urdu notablemente inferior |
| whisper-medium | 769 M | 30 s de audio | multilingue | Apache-2.0 | Mayor capacidad pero mas VRAM; la model card aclara que este ajuste no parte de el |
| whisper-large-v3 | 1.550 M | 30 s de audio | multilingue | Apache-2.0 | Mejor calidad general, requiere mucha mas VRAM y no esta especializado en urdu |

La comparativa con alternativas especificas de urdu no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y bucles: sin la guarda de decodificacion (recorte de frases repetidas cuatro o mas veces a dos copias) el modelo puede entrar en repeticiones; el autor documenta que la version anterior lo hacia en aproximadamente el 0,5% de los clips de validacion. No se recomienda beam search sin esa guarda.
- Limite duro de 30 segundos por clip: los audios mas largos se excluyen en entrenamiento y deben segmentarse en inferencia.
- Sesgo de dominio y de hablantes: el entrenamiento se apoya en corpus academicos y de lectura (Common Voice, FLEURS, IndicVoices, Kathbath, UrduSpeech), con 47 hablantes en Kathbath; puede degradarse en acentos, registros coloquiales o audio telefonico no representados.
- Calidad de etiquetas heterogenea: las transcripciones de UrduSpeech son generadas por maquina (Gemini 2.5 Pro) y no verificadas humanamente, lo que puede introducir errores sistematicos.
- Restricciones de licencia: aunque el modelo es Apache-2.0, los datasets de entrenamiento imponen condiciones adicionales. IndicVoices, FLEURS, UrduSpeech y Kathbath son CC-BY-4.0 y exigen atribucion a AI4Bharat, Google y ASLP-lab segun corresponda; IndicVoices y Kathbath estan gated en Hugging Face. El uso comercial y la redistribucion deben respetar esas atribuciones.
- Evaluacion incompleta: no se publican cifras de WER/CER de v3c en la informacion disponible, por lo que no es posible verificar el rendimiento real frente al modelo base.
- Filtros de validacion no replicables en test: la validacion elimino clips de Common Voice por encima de aproximadamente 14 caracteres por segundo por desajuste audio-texto, pero los test no se filtraron; las comparaciones entre versiones deben hacerse con cautela.
- Proyecto academico con 23 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v3c
- Modelo base: https://huggingface.co/openai/whisper-small
- Common Voice 19 (fsicoli/common_voice_19_0): https://huggingface.co/datasets/fsicoli/common_voice_19_0
- FLEURS (google/fleurs): https://huggingface.co/datasets/google/fleurs
- UrduSpeech (ASLP-lab/UrduSpeech): https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- IndicVoices (ai4bharat/IndicVoices): https://huggingface.co/datasets/ai4bharat/IndicVoices
- Kathbath (ai4bharat/Kathbath): https://huggingface.co/datasets/ai4bharat/Kathbath
- Repositorio de Whisper (openai/whisper): https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
