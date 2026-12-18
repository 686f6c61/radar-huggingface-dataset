# debdut/ufakzeka-kulak-fp16

## Resumen

`debdut/ufakzeka-kulak-fp16` es una conversión a formato MLX en precisión FP16 del modelo de reconocimiento automático del habla (ASR) `ufakai/ufakzeka-kulak`. Se trata de un modelo de transcripción de voz especializado en turco, construido sobre la arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer), que permite generar transcripciones con marcas de tiempo.

El modelo es relevante por su reducido tamaño (62,7 MB en disco y 162,4 MB de memoria pico) y su alta eficiencia: alcanza un RTFx de 122,3, lo que indica que puede transcribir audio más de 100 veces más rápido que en tiempo real. Está orientado a despliegues locales en hardware Apple Silicon mediante MLX, lo que lo hace adecuado para aplicaciones de transcripción en dispositivo sin necesidad de GPU dedicada.

No obstante, la información pública disponible es muy limitada: no se especifican licencia, pipeline ni idiomas en los metadatos del Hub, y la model card solo documenta el formato MLX, el idioma turco y métricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer) |
| Parametros totales | 31.309.702 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (MLX) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX FP16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer combinada con un decodificador TDT (Token-and-Duration Transducer). FastConformer es una variante optimizada del Conformer que reduce la longitud de la secuencia mediante capas de submuestreo, lo que disminuye el coste computacional en tareas de ASR. El decodificador TDT predice conjuntamente tokens y duraciones, lo que permite emitir marcas de tiempo de forma nativa sin necesidad de un modelo de alineamiento separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente indica que el modelo soporta el idioma turco y la funcionalidad de timestamps (`--timestamps`). El modelo upstream es `ufakai/ufakzeka-kulak`, y esta versión es una conversión a MLX FP16 realizada por `debdut`.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco.
- Generación de marcas de tiempo por token o segmento mediante la opción `--timestamps`.
- Decodificación TDT con predicción conjunta de tokens y duraciones.
- Inferencia local en Apple Silicon mediante MLX.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática ni tool calling.

## Casos de uso

- Transcripción de reuniones y notas de voz en turco: el modelo puede convertir audio en texto con marcas de tiempo, lo que facilita la navegación por la transcripción y la sincronización con el audio original.
- Subtitulado automático de vídeo en turco: gracias al soporte de timestamps, se pueden generar subtítulos alineados temporalmente con el audio sin necesidad de un modelo de alineamiento adicional.
- Aplicaciones de accesibilidad en dispositivo: su reducido tamaño (62,7 MB) y su baja memoria pico (162,4 MB) permiten ejecutarlo en portátiles Apple Silicon sin GPU dedicada, lo que lo hace viable para dictado y transcripción en tiempo real.
- Procesamiento por lotes de archivos de audio: el RTFx de 122,3 permite transcribir grandes volúmenes de audio en poco tiempo, adecuado para archivado o indexación de contenido hablado.
- Integración en pipelines de atención al cliente: puede transcribir llamadas o mensajes de voz en turco para su posterior análisis, búsqueda o clasificación.
- Sistemas de búsqueda sobre audio: al generar transcripciones con timestamps, se puede indexar el contenido hablado y permitir búsquedas que devuelvan el fragmento exacto del audio.
- Prototipado de asistentes de voz en turco: el modelo puede servir como componente ASR en un pipeline de voz a texto para experimentación en local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 62,7 MB |
| Memoria pico | 162,4 MB |
| Tiempo de carga | 0,01 s |
| RTFx | 122,3 |
| WER global | 8,76 % |
| CER global | 2,44 % |
| WER turco (`tr`) | 8,76 % |
| CER turco (`tr`) | 2,44 % |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la información disponible, ya que se trata de un modelo de ASR y no de un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 162,4 MB de memoria pico en FP16, según la model card.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA.
- Cabe en cualquier equipo con Apple Silicon, ya que el consumo de memoria es inferior a 200 MB.
- Opciones de despliegue: MLX (formato nativo del repositorio). La model card menciona un script de inferencia `scripts/nemo_rnnt_mlx_infer.py` y descarga mediante `hf download`.
- Latencia y throughput: RTFx de 122,3, lo que implica una velocidad de transcripción superior a 100 veces el tiempo real en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de ASR en turco, ya que la ficha no incluye datos de otros modelos. Se indica "no disponible".

## Limitaciones y advertencias

- La licencia no está especificada en los metadatos del Hub ni en la model card, por lo que no se puede confirmar el uso comercial sin consultar al autor del modelo upstream (`ufakai/ufakzeka-kulak`).
- El modelo está especializado exclusivamente en turco; no se documenta soporte para otros idiomas.
- No se especifica la longitud máxima de audio soportada ni la longitud de contexto.
- El WER de 8,76 % implica un margen de error no despreciable en entornos ruidosos o con acentos marcados; conviene validar en el dominio de aplicación.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque como todo modelo ASR puede producir transcripciones erróneas en audio de baja calidad.
- La fecha de creación del repositorio (2026-12-18) y el hecho de que no tenga descargas ni likes sugieren que es un modelo reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/ufakzeka-kulak-fp16
- Modelo upstream: `ufakai/ufakzeka-kulak` (referenciado en la model card, sin URL directa disponible)
