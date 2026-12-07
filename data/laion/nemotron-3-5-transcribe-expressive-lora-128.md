# laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128

## Resumen

Nemotron-3.5-Transcribe-Expressive-LoRA-128 es un adaptador LoRA de rango 128 desarrollado por LAION sobre el modelo de voz NVIDIA Nemotron-3.5-Transcribe-30B-A4B. Su funcion no es transcribir texto plano, sino generar transcripciones enriquecidas: atribucion de hablante (diarizacion), marcas temporales a nivel de palabra, descripcion en ingles de la entrega vocal (tono, volumen, respiracion) y eventos no verbales como risas o suspiros con sus intervalos exactos. El adaptador anade 14.942.208 parametros entrenables sobre el backbone de NVIDIA.

El modelo resuelve un problema especifico de produccion: la mayoria de sistemas ASR entregan texto sin metadatos acusticos ni temporales finos, lo que dificulta tareas como doblaje, subtitulado expresivo o analisis de locucion. Este adaptador convierte una conversacion en un guion estructurado con hablantes, tiempos y direcciones de interpretacion, manteniendo el idioma hablado original en el texto y usando el ingles para las anotaciones.

Es relevante porque se apoya en un backbone grande (30B totales, 4B activos, presumiblemente MoE) y demuestra que un adaptador pequeno (0,1 GB) puede especializar un modelo de voz masivo en una tarea de anotacion expresiva. El entrenamiento uso el dataset TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K (500.000 episodios de entrenamiento y 40 de validacion), de acceso privado previa solicitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre backbone NVIDIA Nemotron-3.5-Transcribe-30B-A4B |
| Parametros totales | 14.942.208 parametros entrenables en el adaptador; backbone de 30B totales |
| Parametros activos | 4B (backbone A4B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible (la decodificacion por defecto limita a 4096 tokens nuevos) |
| Tipos de cuantizacion | no disponible; el checkpoint base se ejecuta en BF16 (~67,5 GB) |
| Idiomas soportados | transcripcion en el idioma hablado; anotaciones (captions) en ingles |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 acoplado a un modelo de voz NVIDIA de tipo A4B (30B parametros totales, 4B activos), lo que sugiere una arquitectura de mezcla de expertos aplicada al procesamiento de audio y texto. El pipeline del adaptador procesa referencias de audio (opcionales) y el audio objetivo por separado, codifica ambos con el procesador del modelo base y los coloca en orden de plantilla de chat. La decodificacion es greedy con un limite por defecto de 4096 tokens nuevos. El adaptador se entreno con thinking desactivado en el procesador base.

El entrenamiento utilizo el dataset TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K, con 500.000 episodios de entrenamiento y 40 de validacion, de acceso restringido. La model card indica que existe un adaptador comparable entrenado de forma independiente con DoRA de rango 128, lo que permite comparar ambas tecnicas de adaptacion. El entorno de produccion empleo GPUs GH200 y PyTorch 2.9.1 con CUDA 12.8. No se detalla la composicion linguistica del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de conversaciones multihablante con atribucion de hablante (Speaker N) y reutilizacion del mismo identificador para hablantes recurrentes.
- Marcas temporales de inicio y fin a nivel de palabra, en segundos sobre la linea temporal del audio objetivo.
- Diarizacion con alias locales: se pueden aportar grabaciones de referencia de voces conocidas y el modelo las empareja con los hablantes del audio objetivo.
- Generacion de captions en ingles de la presentacion vocal: [FULL CAPTION] por turno de hablante y [SEGMENT CAPTION] por segmento de habla.
- Deteccion y anotacion de eventos vocales no verbales (risas, suspiros, respiraciones) con intervalo de tiempo y descripcion en ingles ([VOCAL BURST]).
- Manejo de solapamientos entre turnos de hablante, con tiempos que pueden solaparse.
- Salida en texto plano o en JSON (campo `prediction`) para transporte legible por maquina.
- Transcripcion en el idioma hablado, independientemente de que las anotaciones se emitan en ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Doblaje y localizacion: el modelo entrega por cada segmento una direccion de entrega ([SEGMENT CAPTION]) y tiempos de palabra, lo que permite a un equipo de doblaje ajustar la interpretacion y sincronizar el audio sin analisis manual adicional.
- Subtitulado expresivo: las marcas temporales por palabra y los intervalos de eventos vocales permiten generar subtitulos que reflejan risas o suspiros, utiles en plataformas de accesibilidad y en contenido de entretenimiento.
- Analisis de locucion y casting: las captions de presentacion vocal (tono, volumen, entrega) permiten catalogar voces de un archivo de audios y buscar interpretaciones por caracteristicas acusticas descritas en texto.
- Investigacion en habla expresiva: el dataset de 500.000 episodios y el adaptador permiten estudiar la relacion entre prosodia, eventos no verbales y estructura conversacional con anotaciones alineadas temporalmente.
- Transcripcion de reuniones y entrevistas con diarizacion: el modelo asigna hablantes y tiempos, y con referencias de voz previas puede etiquetar participantes conocidos por alias, lo que simplifica las actas automaticas.
- Produccion de audiolibros y podcasts: la descripcion de la entrega vocal por segmento sirve para control de calidad y para generar notas de direccion que guien una regrabacion o una sintesis posterior.
- Forense y compliance de audio: la combinacion de diarizacion, tiempos y eventos vocales permite auditar conversaciones con trazabilidad temporal, siempre que se respete la licencia y la privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint base en BF16 ocupa aproximadamente 67,5 GB, mas activaciones de audio y cache de decodificacion; objetivos largos y multiples referencias incrementan el consumo.
- GPU recomendadas: el entorno de produccion uso GH200; en la practica se requiere una GPU con al menos 80 GB (A100 80 GB, H100 80 GB, GH200) para ejecutar el backbone en BF16 sin cuantizacion.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en BF16; no se documentan variantes cuantizadas del adaptador ni del backbone.
- Despliegue: el repositorio incluye un CLI de inferencia (`code/infer.py`) basado en PyTorch y torchaudio, con el procesador del modelo base; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la decodificacion es greedy con limite por defecto de 4096 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-Expressive-LoRA-128 (este) | 14,9M adaptador sobre backbone 30B/A4B | no disponible (limite de 4096 tokens nuevos) | ASR expresiva con diarizacion y eventos vocales | openmdw-1.1 | Hugging Face, backbone NVIDIA requerido |
| Nemotron-3.5-Transcribe-Expressive-DoRA-128 | adaptador DoRA r128 sobre el mismo backbone | no disponible | misma tarea | no disponible | Hugging Face (LAION) |
| NVIDIA Nemotron-3.5-Transcribe-30B-A4B | 30B totales / 4B activos | no disponible | ASR base | no disponible en la informacion | Hugging Face (NVIDIA) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- Requiere el backbone NVIDIA Nemotron-3.5-Transcribe-30B-A4B en una revision concreta (`c421d6acdb436edd7ae00565f6414631fb9bd56d`); usar otra revision puede romper la compatibilidad del adaptador.
- El consumo de memoria es elevado (~67,5 GB en BF16) y no cabe en GPUs de consumo; el despliegue en produccion exige hardware de centro de datos.
- La decodificacion greedy con limite de 4096 tokens nuevos puede truncar conversaciones largas; es necesario dividir el audio o ajustar `--max-new-tokens`.
- Las captions y descripciones se generan en ingles, aunque la transcripcion respeta el idioma hablado; esto puede no encajar en flujos que exijan anotaciones en castellano.
- Los alias de hablante son locales a cada peticion; no se persiste un roster entre ejecuciones.
- Riesgo de alucinacion en las descripciones de entrega vocal y en la deteccion de eventos no verbales, especialmente con audio ruidoso o solapamientos densos.
- No se documentan sesgos especificos ni la composicion linguistica del dataset de entrenamiento, lo que limita la evaluacion de cobertura por idioma.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; el dataset de entrenamiento es privado y requiere acceso concedido por TTS-AGI.
- No se publican benchmarks ni evaluaciones independientes de calidad, por lo que la validacion en produccion corre por cuenta del integrador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B/tree/c421d6acdb436edd7ae00565f6414631fb9bd56d
- Dataset de entrenamiento: https://huggingface.co/datasets/TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K
- Adaptador DoRA comparable: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128
- Codigo de inferencia: ./code/infer.py (en el repositorio del adaptador)
- Utilidades de prompt y audio: ./code/audio.py
- Implementacion de entrenamiento: ./code/train.py
- Instrucciones de entrenamiento y validacion: ./TRAINING.md
- Licencia: ./LICENSE (openmdw-1.1)
