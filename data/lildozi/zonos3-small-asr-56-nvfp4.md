# LilDozi/ZONOS3-Small-ASR-56-NVFP4

## Resumen

ZONOS3-Small-ASR-56-NVFP4 es un checkpoint de reconocimiento automático del habla (ASR) derivado de Zyphra/ZONOS3-Small, publicado por el usuario LilDozi. Se trata de una versión podada del modelo original: conserva únicamente 56 expertos por capa MoE (2.632 en total, frente a los originales) seleccionados mediante masa acumulada de router sobre 24 grabaciones públicas de calibración, reduciendo el checkpoint de 35,61 GiB a 11,12 GiB sin reentrenamiento ni nueva cuantización.

El modelo mantiene la cuantización NVFP4 nativa del original (expertos empaquetados con escalas por bloque y globales) y está orientado exclusivamente a transcripción de audio en inglés. Su relevancia radica en que permite ejecutar un modelo MoE de 15.154 millones de parámetros lógicos en hardware más modesto —por ejemplo, un Apple M5 Pro de 24 GB— a cambio de un incremento medido de 0,925 puntos porcentuales en WER (de 12,64% a 13,56% sobre 688 clips).

No es un modelo listo para producción estándar: requiere un cargador personalizado incluido en el repositorio, no es compatible con `AutoModel` de Transformers ni con los widgets ASR alojados, y la síntesis de voz y el clonado de voz no están soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 47 con expertos enrutados) |
| Parametros totales | 15.154.342.152 parametros logicos |
| Parametros activos | top-8 expertos seleccionados por capa MoE (no se indica el numero de parametros activos totales) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de 30 segundos por defecto) |
| Tipos de cuantizacion | NVFP4 nativa (expertos empaquetados con escalas por bloque y globales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11.935.321.619 bytes, incluye tokenizer y manifiesto de seleccion) |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZONOS3-Small es un transformer con capas de mezcla de expertos (MoE): 48 capas, de las cuales 47 contienen expertos enrutados. En esta release se retienen 2.632 expertos en total, con 56 expertos por capa MoE y top-8 seleccionados durante la inferencia. La selección se realizó mediante masa acumulada de router sobre 24 grabaciones públicas de calibración, ordenando los IDs de experto dentro de cada capa y recortando conjuntamente filas, escalas y routers.

No se aplicó fusión de expertos, entrenamiento de recuperación ni nueva cuantización: la cuantización NVFP4 original se mantiene intacta. La release conserva el codificador de forma de onda y el compresor de contexto de audio. La inferencia funciona con batch uno, expertos residentes en GPU y sin descarga de expertos a CPU. El modelo está pensado para transcripción; la síntesis de voz y el clonado de voz no están soportados.

## Capacidades

- Transcripción de audio a texto en inglés, con decodificación greedy mediante el decodificador de la aplicación.
- Procesamiento de ficheros de audio y vídeo (WAV, MP4, MP3) con marcas de tiempo opcionales.
- Salida en formatos texto, JSON y SRT, con segmentación por fragmentos de 30 segundos por defecto.
- Detección de ciclos exactos de tokens repetidos, con reintento o división de ventana ante bucles.
- Manejo de silencio digital exacto (devuelve texto vacío).
- Prompt experimental `--speakers` para etiquetado de hablantes (etiquetas pueden cambiar entre fragmentos).
- No soporta síntesis de voz ni clonado de voz.
- No soporta tool calling, function calling ni razonamiento multi-paso (no aplica a ASR).

## Casos de uso

- Transcripción de reuniones y conversaciones: el modelo puede procesar grabaciones de audio en fragmentos de 30 segundos y generar transcripciones con marcas de tiempo, adecuado para actas y resúmenes posteriores.
- Generación de subtítulos para vídeo: la salida SRT con `--seconds 15` permite producir archivos de subtítulos listos para incrustar en vídeos MP4.
- Indexación de podcasts: la salida JSON con segmentos y marcas de tiempo facilita la búsqueda posterior sobre transcripciones de episodios largos.
- Investigación en ASR con modelos MoE: el checkpoint permite estudiar el impacto del podado de expertos por router sin necesidad de reentrenar, gracias al script `benchmarks/audit.py` que recalcula comparativas emparejadas.
- Evaluación en hardware limitado: con 11,54 GiB de memoria tensorial pico en A100 y ejecución verificada en Apple M5 Pro de 24 GB, es adecuado para prototipado en estaciones de trabajo y portátiles de gama alta.
- Transcripción de llamadas y conversaciones de atención al cliente: los resultados medidos en EdAcc conversations (15,02% WER con 56 expertos) lo hacen viable para analítica de calidad de llamadas, siempre con revisión humana.
- Procesamiento en entornos sin GPU de gran memoria: al no requerir los 35,61 GiB del modelo completo, permite desplegar ASR en servidores con GPUs de 24-40 GB.

## Benchmarks y rendimiento

| Audio | Clips | Full NVFP4 | 56 expertos |
|---|---:|---:|---:|
| **Muestra principal** | **688** | **12,64%** | **13,56%** |
| EdAcc conversations | 384 | 14,76% | 15,02% |
| AMI headsets | 96 | 12,70% | 12,22% |
| AMI room microphones | 96 | 20,25% | 21,89% |
| FLEURS read speech | 112 | 3,61% | 6,51% |
| Seguimiento jamaicano separado | 32 | 18,43% | 18,20% |

La comparativa principal usa 10.705 palabras de referencia en 688 clips públicos cortos sobre Metal. El checkpoint compacto añadió 99 errores de palabra (incremento de 0,925 puntos porcentuales, 7,32% relativo), con más errores en 94 clips y menos en 46. Un bootstrap emparejado sobre 46 clústeres de origen dio un intervalo del 95% de −0,025 a +1,688 puntos porcentuales; el resultado no establece equivalencia. Los 18 clips con dígitos concentraron 51 errores de palabra netos adicionales, incluyendo formato de números.

En una muestra solapada más pequeña sobre A100, el WER subió de 13,97% a 15,40% en 245 clips principales. Los resultados entre dispositivos no se agrupan.

## Requisitos de hardware

- VRAM pico medida: 11,54 GiB de memoria tensorial asignada en NVIDIA A100-SXM4 80 GB, batch 1, todos los expertos residentes en GPU.
- Probado en Apple M5 Pro de 24 GB (ruta Metal).
- Probado en A100 80 GB con PyTorch 2.14.1+cu130 y Triton 3.8.0 (requiere driver compatible con CUDA 13).
- El tamaño del repositorio es de 11,9 GB; el checkpoint pesa 11,12 GiB.
- No hay descarga de expertos a CPU: todos los expertos deben caber en la GPU.
- Despliegue: cargador personalizado incluido (`checkpoint.py`, `transcribe.py`); no compatible con vLLM, llama.cpp, Ollama, TGI ni `AutoModel` de Transformers.
- Fragmentos de 30 segundos por defecto; fragmentos más cortos reducen la memoria de trabajo pero pueden partir palabras.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small-ASR-56-NVFP4 | 15.154M logicos, 56 expertos/capa | no disponible | 13,56% (688 clips) | Apache 2.0 | Hugging Face |
| Zyphra/ZONOS3-Small (completo) | no disponible (checkpoint 35,61 GiB) | no disponible | 12,64% (688 clips) | Apache 2.0 | Hugging Face |
| Alternativas ASR de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la informacion proporcionada es frente al modelo base completo, con una degradación de 0,925 puntos porcentuales de WER a cambio de una reducción de 24,49 GiB de checkpoint.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- El aumento de WER de 0,925 puntos porcentuales no establece equivalencia con el modelo completo (intervalo de confianza del 95%: −0,025 a +1,688 pp).
- Mayor degradación en lectura FLEURS (de 3,61% a 6,51%) y en microfonos de sala AMI (de 20,25% a 21,89%).
- Los clips con digitos concentran errores adicionales (51 errores netos en 18 clips), incluyendo formato de numeros.
- Ruido, musica, bucles cortos y habla repetida genuina pueden causar errores de repeticion; un stop `repeat` o `length` final debe tratarse como transcripcion incompleta.
- El etiquetado de hablantes es experimental y las etiquetas pueden cambiar entre fragmentos; no hay alineacion a nivel de palabra ni identidad de hablante entre fragmentos.
- Requiere revision del codigo Python antes de ejecutarlo; el cargador es personalizado y no compatible con `AutoModel` ni widgets ASR alojados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener restricciones adicionales no detalladas.
- Riesgo de alucinacion en nombres propios, cifras y medidas: se recomienda verificar el audio antes de confiar en datos criticos.
- El panel de evaluacion no midio la eficacia de la recuperacion ante bucles descontrolados (ningun clip los activo).

## Enlaces

- Hugging Face: https://huggingface.co/LilDozi/ZONOS3-Small-ASR-56-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
