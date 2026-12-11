# abdullah090809/whisper-turbo-urdu-fyp-v5

## Resumen

whisper-turbo-urdu-fyp-v5 es un ajuste fino del modelo openai/whisper-large-v3-turbo especializado en transcripcion automatica de voz en urdu. Lo desarrolla el usuario abdullah090809 como proyecto de fin de grado (FYP), y su proposito es mejorar el reconocimiento del urdu en habla pakistani real frente al modelo base multilingue, que rinde de forma desigual en este idioma. El modelo se publica con licencia Apache-2.0 y un unico idioma declarado, `ur`.

Arquitectura transformer encoder-decoder propia de la familia Whisper, con 808.878.080 parametros totales (dato extraido de los pesos en safetensors) y ventana de audio fija de 30 segundos por segmento a 16 kHz mono. El ajuste se realizo en dos etapas sobre el checkpoint turbo, con la etapa final (V5_turbo_s2_polish) entrenada durante 1200 pasos con mezcla ponderada de corpus pakistanies y replay de datos indios limpios, seleccionando el checkpoint por WER normalizado macro en validacion.

Su relevancia es acotada pero concreta: cubre un hueco de cobertura para urdu en un modelo de tamano contenido, con documentacion de linaje, fuentes de datos, licencias y guardas de decodificacion poco habituales en ajustes comunitarios. No obstante, el numero de descargas (15) y la ausencia de benchmarks publicados en la informacion disponible obligan a tratarlo como un artefacto experimental, no como un modelo listo para produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (16 kHz mono); contexto textual derivado del decoder Whisper, no disponible como cifra explicita |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | urdu (`ur`) unicamente declarado |
| Licencia | Apache-2.0 (sujeta ademas a las licencias de los datasets de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con atencion estandar (no hay atencion lineal ni SSM) que procesa audio en ventanas de 30 segundos y genera transcripcion autoregresiva con token de idioma y tarea. El ajuste fino congela la arquitectura y modifica los pesos mediante entrenamiento supervisado sobre pares audio-transcripcion, con LR diferenciado: 1.5e-6 en el decoder y 3e-7 en el encoder (multiplicador 0.2), warm-up de 100 pasos, AdamW, scheduler coseno, precision bf16, batch efectivo 32 y semilla 42. La etapa seleccionada (V5_turbo_s2_polish) entreno 1200 pasos con mezcla 70% dominio pakistani y 30% replay indio limpio.

La composicion de datos es explicita: Common Voice 19.0 (7045 clips, 8.1 h), FLEURS (2102 clips, 6.97 h), UrduSpeech de ASLP-lab (16342 clips, 23.87 h, transcripciones generadas por maquina con Gemini 2.5 Pro), IndicVoices (69378 clips, 154.5 h), Kathbath (24996 clips, 37.48 h, solo 47 hablantes de train) y humairawan/UrduSpeech (21342 clips, 44.16 h). Se aplicaron filtros de velocidad de habla por fuente, control de fugas por hash de audio y transcripcion, y un filtro de acuerdo de modelo que descarto clips con CER > 0.5 respecto a un modelo de filtrado. La aumentacion incluye perturbacion de velocidad (0.9 y 1.1), reverberacion sintetica, ruido de babble y blanco, mas SpecAugment (mask_time_prob=0.06, mask_time_length=10); el autor indica que no se ablo cada componente. La decodificacion recomendada es greedy con `no_repeat_ngram_size=6`, `max_new_tokens` limitado por duracion del clip y una guarda que recorta frases repetidas cuatro o mas veces a dos copias; sin esa guarda el modelo anterior (v3b) entraba en bucle en aproximadamente el 0.5% de los clips de validacion.

## Capacidades

- Transcripcion de voz a texto en urdu con escritura nativa, tarea `transcribe` y token de idioma `ur`.
- Procesamiento de audio a 16 kHz mono en segmentos de hasta 30 segundos; los clips mas largos deben trocearse externamente.
- Manejo de habla pakistani en dominio objetivo y de habla india de replay, segun la mezcla de entrenamiento.
- Robustez parcial frente a ruido y variaciones de velocidad gracias a la aumentacion aplicada en entrenamiento.
- Integracion con la API de WhisperProcessor/WhisperForConditionalGeneration de Transformers y con pipelines de `automatic-speech-recognition`.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio generativo ni modo de razonamiento extendido; es un modelo ASR puro.
- Multilingue limitado: solo urdu declarado, aunque al derivar de un modelo multilingue podria conservar trazas de otros idiomas sin garantia ni evaluacion.

## Casos de uso

- Subtitulado de contenido audiovisual en urdu: el modelo transcribe segmentos de 30 segundos que se concatenan con marcas temporales, adecuado para videos de YouTube o television pakistani donde el modelo base falla con frecuencia.
- Actas y notas de reuniones en urdu: grabaciones de reunion troceadas por pausas y transcritas con decodificacion greedy mas la guarda anti-bucle, reduciendo el riesgo de repeticiones en pasajes largos.
- Atencion al cliente en centros de contacto pakistanies: transcripcion de llamadas para analitica y busqueda, con la salvedad de que el audio telefonico de 8 kHz requiere remuestreo a 16 kHz y evaluacion previa.
- Accesibilidad y documentacion para personas con discapacidad auditiva: generacion de transcripciones de clases o charlas en urdu, usando la ventana de 30 segundos para alinear con subtitulos.
- Investigacion en ASR de bajos recursos: el modelo sirve como punto de partida o baseline para comparar tecnicas de ajuste fino en urdu, dado que el autor documenta linaje, mezcla de datos y filtros con detalle inusual.
- Archivado y busqueda de patrimonio oral: transcripcion de entrevistas o poesia recitada en urdu para indexacion textual, siempre con revision humana por la presencia de transcripciones generadas por maquina en el corpus de entrenamiento.
- Preprocesado de datasets: generacion de transcripciones preliminares sobre audio en urdu que luego se corrigen manualmente, aprovechando que el modelo esta especializado en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de WER de validacion de la version anterior (v3b, 29-36%) pero el propio autor advierte que no son comparables con las de v3c/v5 por cambios en el filtrado del conjunto de validacion, y no se proporciona la tabla de resultados finales del checkpoint publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 808,9 M de parametros ocupan aproximadamente 1,6 GB de pesos; con activaciones y cache de atencion para ventanas de 30 s, se puede operar en torno a 3-4 GB. En fp32, unos 3,2 GB de pesos y 5-6 GB en total.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) para bf16; A100 o H100 solo si se necesita throughput alto por lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM; tambien en CPU con llama.cpp/whisper.cpp si se convierte a GGUF, aunque el autor no publica pesos GGUF.
- Opciones de despliegue: Transformers con `pipeline("automatic-speech-recognition")`, vLLM no aplica de forma nativa a Whisper, TGI con soporte ASR segun version, Faster-Whisper o whisper.cpp previa conversion. El repositorio no incluye artefactos de despliegue.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, el modelo turbo de OpenAI es varias veces mas rapido que large-v3, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-turbo-urdu-fyp-v5 | 808,9 M | 30 s por segmento | ur | Apache-2.0 | Hugging Face, 15 descargas |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | multilingue (99 idiomas) | Apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | 1,55 B | 30 s por segmento | multilingue (99 idiomas) | Apache-2.0 | Hugging Face, ampliamente usado |
| Modelos ASR especificos de urdu de la comunidad | no disponible | no disponible | ur | variable | no disponible en la informacion |

La comparacion con whisper-large-v3-turbo es la mas directa: mismo tamano y licencia, pero el ajuste restringe el uso a urdu y no publica metricas que demuestren la mejora frente al base. Frente a whisper-large-v3, este modelo tiene la mitad de parametros, lo que reduce coste de inferencia, pero tampoco hay evidencia publicada de que compense la perdida de capacidad multilingue.

## Limitaciones y advertencias

- Solo se declara urdu; el comportamiento en otros idiomas no esta evaluado y puede degradarse respecto al modelo base.
- No hay benchmarks publicados del checkpoint final; el rendimiento real en produccion debe medirse con un conjunto de test propio y representativo.
- Riesgo de alucinacion y bucles de repeticion: el autor documenta que sin la guarda de recorte de frases repetidas el modelo anterior entraba en bucle en aproximadamente el 0.5% de los clips de validacion (21% de sus errores de palabra). La decodificacion con beam search no se recomienda sin esa guarda.
- Parte del corpus de entrenamiento (UrduSpeech de ASLP-lab) tiene transcripciones generadas por maquina con Gemini 2.5 Pro, no verificadas por humanos, lo que puede introducir errores sistematicos en las etiquetas.
- Licencias de datos: aunque el modelo es Apache-2.0, los datasets de entrenamiento imponen condiciones adicionales (CC0-1.0, CC-BY-4.0 con atribucion a AI4Bharat y a los autores de UrduSpeech, y terminos de acceso con click-through en IndicVoices, Kathbath y humairawan). El uso comercial y la redistribucion deben verificar esas condiciones y la atribucion requerida.
- El conjunto de validacion excluyo clips de Common Voice por encima de aproximadamente 14 caracteres por segundo por desajuste audio-texto, lo que limita la comparabilidad con otras publicaciones.
- Ventana fija de 30 segundos: clips mas largos deben trocearse y el modelo no gestiona contexto largo ni dependencias entre segmentos.
- Proyecto de fin de grado con 15 descargas y sin mantenimiento declarado; no hay garantia de soporte ni de actualizaciones.
- No se proporcionan pesos cuantizados (GGUF, int8) ni artefactos de despliegue, lo que anade trabajo de conversion para entornos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah090809/whisper-turbo-urdu-fyp-v5
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Common Voice 19.0: https://huggingface.co/datasets/fsicoli/common_voice_19_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset UrduSpeech (ASLP-lab): https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Dataset humairawan/UrduSpeech: https://huggingface.co/datasets/humairawan/UrduSpeech
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio de Transformers (soporte Whisper): https://github.com/huggingface/transformers
