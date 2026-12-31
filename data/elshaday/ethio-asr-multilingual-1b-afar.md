# Elshaday/Ethio-ASR-multilingual-1B-afar

## Resumen

Ethio-ASR Multilingual 1B – Afar es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario Elshaday, obtenido mediante ajuste fino supervisado del modelo base badrex/Ethio-ASR-multilingual-1B sobre el corpus LacunaSpeech. Su objetivo es transcribir audio en afar (código ISO 639-1 "aa"), una lengua etíope de bajos recursos para la que existen pocos sistemas ASR públicos.

El modelo se presenta como un AutoModelForCTC basado en wav2vec2, con aproximadamente 962 millones de parámetros (descrito como "1B" en la model card) y decodificación CTC con búsqueda por haz (beam width por defecto de 100). Trabaja con audio muestreado a 16 kHz y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en que amplía la cobertura de ASR a una lengua africana de bajos recursos dentro de una familia de modelos multilingües etíopes, y por su compatibilidad directa con el ecosistema Transformers y con endpoints de Hugging Face. No obstante, en el momento de redactar esta ficha el repositorio no registra descargas ni "likes" públicos, por lo que su validación externa es aún incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabecera CTC (AutoModelForCTC) |
| Parametros totales | 962.533.277 (aproximadamente 1B segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de audio; no se documenta ventana maxima de muestras) |
| Tipos de cuantizacion | No disponible (no se documentan variantes GGUF, 4-bit u 8-bit) |
| Idiomas soportados | Afar (aa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card indica que el modelo sigue una arquitectura CTC sobre el modelo base Ethio-ASR-multilingual-1B, que pertenece a la familia wav2vec2 según los tags del repositorio. La entrada es audio a 16 kHz y la salida se genera mediante decodificacion CTC, con búsqueda por haz de ancho 100 como configuracion por defecto de evaluacion. El tamaño de pesos registrado en los metadatos del Hub es de 962.533.277 parametros.

El entrenamiento consistio en ajuste fino supervisado sobre el corpus LacunaSpeech, partiendo del modelo multilingüe base. La informacion disponible no detalla el numero de horas de audio, la composicion del dataset, la duracion del entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas adicionales como aumento de datos o decodificacion con modelo de lenguaje externo. Tampoco se documenta el uso de RLHF ni de DPO, lo cual es coherente con un modelo ASR supervisado. Como innovacion tecnica, destaca el aprovechamiento de un modelo base multilingüe ya entrenado para lenguas etiopes, lo que permite adaptarlo a una lengua de bajos recursos con menos datos.

## Capacidades

- Transcripcion de voz a texto en afar a partir de audio muestreado a 16 kHz.
- Decodificacion CTC en modo greedy y con busqueda por haz (beam width de 100 en evaluacion por defecto).
- Compatibilidad con AutoProcessor y AutoModelForCTC de la libreria transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Integracion con pyctcdecode, citado en la model card como opcion para construir un decodificador CTC.
- Entrada de audio mono; la model card incluye codigo para convertir estereo a mono y remuestrear a 16 kHz.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes, modo razonamiento ni traduccion.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en afar: el modelo procesa audio a 16 kHz y devuelve texto mediante CTC con busqueda por haz, lo que lo hace util para digitalizar material oral en investigacion linguistica.
- Archivado de patrimonio oral etiope: permite convertir grabaciones de tradicion oral en texto indexable, facilitando la conservacion y busqueda de contenido en una lengua con escasos recursos digitales.
- Subtitulado y documentacion de medios audiovisuales en afar: integrado en un pipeline de preprocesado de audio con remuestreo a 16 kHz y decodificacion CTC, sirve para generar transcripciones base que luego se revisan manualmente.
- Servicios publicos y atencion ciudadana en regiones afar: puede emplearse para transcribir llamadas o mensajes de voz en sistemas de gestion de quejas o servicios administrativos.
- Investigacion en ASR de bajos recursos: sirve como punto de partida o linea base para comparar tecnicas de ajuste fino, decodificacion con modelo de lenguaje o aumento de datos en afar.
- Docencia y aprendizaje de la lengua afar: las transcripciones generadas pueden apoyar la creacion de materiales didacticos y corpus anotados.
- Evaluacion y desarrollo de sistemas multilingües etiopes: al derivar de un modelo base multilingüe, permite estudiar el rendimiento por lengua dentro de una misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,9 GB solo para pesos, mas el overhead de activaciones y del procesador de audio; en fp16/bf16 se reduciria a unos 2 GB de pesos, aunque no se documentan variantes cuantizadas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4090, A100 o H100) seria suficiente en fp32, aunque el autor no especifica requisitos.
- Cabida en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM en fp32 y en tarjetas con 4-6 GB en fp16, si bien no hay datos oficiales de consumo.
- Opciones de despliegue: transformers (AutoModelForCTC y AutoProcessor), endpoints de Hugging Face (tag endpoints_compatible) y pyctcdecode para decodificacion con modelo de lenguaje. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ethio-ASR Multilingual 1B – Afar | 962.533.277 | Afar (aa) | Audio a 16 kHz; ventana no documentada | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| badrex/Ethio-ASR-multilingual-1B (modelo base) | Aproximadamente 1B | Multilingüe etiope | Audio a 16 kHz; ventana no documentada | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos ASR para lenguas etiopes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse sobre el corpus LacunaSpeech, el rendimiento puede degradarse fuera del dominio y de las condiciones acusticas de ese corpus.
- Riesgo de alucinacion: en ASR CTC, las transcripciones pueden contener errores de sustitucion, omision o insercion, especialmente con ruido, acentos no representados o audio de baja calidad.
- Limitaciones de contexto o idioma: el modelo esta ajustado unicamente para afar (aa); no cubre otras lenguas etiopes del modelo base ni traduccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y conservacion de la licencia; no obstante, las condiciones del corpus LacunaSpeech no se detallan en la informacion disponible.
- Caveat de produccion: la model card contiene un identificador de modelo de ejemplo incorrecto ("Elshaday/omni-asr-llm-300-afar") en el codigo de uso, que debe sustituirse por el ID real del repositorio.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validacion externa documentada.
- No se documentan tasas de error (WER/CER), datos de entrenamiento ni requisitos de hardware, lo que limita la evaluacion previa a su adopcion.
- El proceso de decodificacion con pyctcdecode requiere un modelo de lenguaje o vocabulario adicional que no se proporciona en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Elshaday/Ethio-ASR-multilingual-1B-afar
- Modelo base: https://huggingface.co/badrex/Ethio-ASR-multilingual-1B
