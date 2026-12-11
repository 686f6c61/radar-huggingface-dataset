# laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128

## Resumen

Nemotron-3.5-Transcribe-Expressive-LoRA-128 es un adaptador LoRA de rango 128 desarrollado por LAION sobre el modelo NVIDIA Nemotron-3.5-Transcribe-30B-A4B. Su funcion es convertir una grabacion de conversacion en una transcripcion con marcas de tiempo a nivel de palabra, atribucion de hablante y descripciones en ingles de la entrega vocal (tono, intensidad, respiraciones, risas y otros eventos no verbales). No es un modelo autonomo: requiere el backbone de NVIDIA y su procesador de audio para funcionar.

El adaptador resuelve un problema especifico que los sistemas ASR clasicos no cubren: la transcripcion "expresiva". Ademas de las palabras, el modelo genera etiquetas de caption por turno de hablante y por segmento de habla, inserta eventos vocales con intervalos temporales y admite referencias de audio previas para asignar nombres locales a voces conocidas. Esto lo hace util para doblaje, subtitulado enriquecido, analisis de locucion y datasets de habla con anotacion paralinguistica.

Tecnicamente es un adaptador pequeno: 14.942.208 parametros entrenados (unos 0,1 GB en el repositorio) que se acoplan a un modelo base MoE de 30B parametros totales con 4B activos. El entrenamiento se realizo sobre el dataset TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K (500.000 episodios de entrenamiento y 40 de validacion), y la inferencia de referencia se ejecuto en GPUs GH200 con el checkpoint base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Nemotron-3.5-Transcribe-30B-A4B |
| Parametros totales | 14.942.208 parametros aprendidos en el adaptador (el backbone tiene 30B totales) |
| Parametros activos | 4B en el backbone (A4B); el adaptador es denso |
| Longitud de contexto | no disponible (la decodificacion por defecto limita a 4096 tokens nuevos) |
| Tipos de cuantizacion | no disponible (la model card solo documenta BF16 para el backbone) |
| Idiomas soportados | transcripcion en el idioma hablado del audio; las descripciones y captions se generan en ingles |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (adaptador PEFT); backbone en formato propio de NVIDIA |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 que se aplica sobre el modelo NVIDIA Nemotron-3.5-Transcribe-30B-A4B, un transformer con mezcla de expertos de 30B parametros totales y 4B activos. El pipeline combina un procesador de audio que codifica las grabaciones de referencia y la grabacion objetivo por separado, y luego coloca las caracteristicas en el orden de la plantilla de chat del backbone. El adaptador modifica unicamente una parte de los pesos; el resto del modelo permanece congelado.

El entrenamiento utilizo el dataset TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K, con 500.000 episodios de entrenamiento y 40 de validacion, acceso privado bajo solicitud a TTS-AGI. La model card no detalla el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el formato de salida: el prompt exacto exige transcripcion en el idioma hablado, intervalos de tiempo por palabra, captions de presentacion y de segmento en ingles, y eventos vocales con su propio intervalo. El adaptador se entreno con decodificacion greedy y un limite por defecto de 4096 tokens nuevos.

## Capacidades

- Transcripcion ASR con marcas de tiempo de inicio y fin por palabra, en segundos desde el inicio del audio objetivo.
- Diarizacion de hablantes con etiquetas "Speaker N" y reutilizacion del mismo numero para un hablante que reaparece.
- Asignacion de alias locales a voces conocidas mediante grabaciones de referencia previas al audio objetivo.
- Generacion de captions de presentacion ("FULL CAPTION") por turno de hablante, en ingles.
- Generacion de captions de segmento ("SEGMENT CAPTION") que describen la entrega del habla siguiente.
- Deteccion e intervalado de eventos vocales no verbales ("VOCAL BURST"), como risas, suspiros o respiraciones, con descripcion en ingles.
- Manejo de turnos solapados: dos hablantes pueden compartir un intervalo temporal.
- Salida en texto plano o en JSON con campos de prediccion, recuento de tokens y estado del limite de decodificacion.
- Procesamiento de audio WAV o cualquier formato soportado por libsndfile, con mezcla a mono y remuestreo a 16 kHz.
- No se documentan capacidades de vision, tool calling ni agentes multi-paso.

## Casos de uso

- Subtitulado enriquecido para cine y series: el modelo genera subtitulos con tiempos por palabra y captions de entrega, utiles para subtitulos descriptivos y para doblaje que necesita reproducir el tono original.
- Doblaje y localizacion: los captions de segmento y los eventos vocales permiten dirigir a actores de doblaje sobre intensidad, pausas y respiraciones en cada frase.
- Analisis de locucion y coaching de voz: la descripcion de la presentacion audible por turno sirve para auditar programas de radio, podcasts o formacion de oradores.
- Anotacion de datasets de habla expresiva: el adaptador puede preanotar corpus con marcas de tiempo y eventos paralinguisticos antes de una revision humana, acelerando la creacion de datos de entrenamiento.
- Investigacion en speech paralinguistico: la salida estructurada (hablante, tiempos, captions, eventos) facilita estudios sobre prosodia y emocion en conversaciones.
- Verificacion de reuniones y entrevistas: la diarizacion con alias locales permite atribuir intervenciones a participantes conocidos cuando se dispone de una muestra de su voz.
- Accesibilidad: transcripciones con descripcion de eventos no verbales mejoran la comprension de contenido audiovisual para personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas WER, DER ni comparaciones numericas con otros adaptadores. Solo se menciona la existencia de un adaptador DoRA de rango 128 entrenado de forma independiente como comparacion, sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada: el backbone en BF16 ocupa aproximadamente 67,5 GB; hay que sumar activaciones de audio y cache de decodificacion. Las grabaciones objetivo largas y multiples referencias incrementan el consumo.
- GPU recomendadas: GH200 (entorno de produccion usado por los autores); tambien son adecuadas A100 80 GB y H100 80 GB.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 con el backbone completo. No se documentan cuantizaciones del backbone que permitan reducir el requisito.
- Opciones de despliegue: el repositorio incluye un CLI de inferencia propio (`code/infer.py`) basado en PyTorch y torchaudio (probado con 2.9.1 y CUDA 12.8). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: descargar una unica version del adaptador y acoplarla a una copia limpia del backbone de NVIDIA en la revision `c421d6acdb436edd7ae00565f6414631fb9bd56d`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-Expressive-LoRA-128 | 14,9M en adaptador sobre backbone de 30B (4B activos) | no disponible | ASR expresiva con diarizacion y captions | OpenMDW-1.1 | Hugging Face, requiere backbone de NVIDIA |
| Nemotron-3.5-Transcribe-Expressive-DoRA-128 (LAION) | mismo backbone, adaptador DoRA de rango 128 | no disponible | misma tarea, entrenamiento independiente | no disponible en la informacion | Hugging Face |
| Whisper large-v3 (OpenAI) | 1550M | 30 s por ventana | ASR clasica sin captions expresivos | MIT | amplia, multiples runtimes |

La comparacion con Whisper es orientativa por categoria de tarea; no se dispone de datos de rendimiento del adaptador de LAION para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: necesita el backbone NVIDIA Nemotron-3.5-Transcribe-30B-A4B en una revision concreta y su procesador de audio.
- El limite por defecto de 4096 tokens nuevos puede truncar conversaciones largas; hay que dividir el audio o ajustar `--max-new-tokens`.
- Las descripciones de entrega y los eventos vocales se generan en ingles aunque el habla este en otro idioma, lo que puede introducir inconsistencias en flujos multilingues.
- Riesgo de alucinacion en captions y eventos vocales: las descripciones subjetivas del tono pueden no corresponder a la realidad acustica.
- Los alias de referencia son locales a cada peticion; no hay memoria entre llamadas.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales.
- El dataset de entrenamiento es privado y requiere acceso concedido por TTS-AGI, lo que dificulta la reproducibilidad completa.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre conversaciones expresivas puede heredar sesgos de los datos de origen.
- El consumo de memoria (unos 67,5 GB en BF16) limita el despliegue a hardware de datacenter.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128
- Backbone NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Revision exacta del backbone: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B/tree/c421d6acdb436edd7ae00565f6414631fb9bd56d
- Dataset de entrenamiento: https://huggingface.co/datasets/TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K
- Adaptador DoRA de comparacion: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128
