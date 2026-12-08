# Arepse/Qwen3.8-27B-BFLA

## Resumen

Qwen3.8-27B-BFLA es un artefacto de despliegue publicado por el usuario Arepse que empaqueta los pesos originales de Qwen/Qwen3.8-27B junto con un operador de atencion dispersa denominado Block-Filtered Long-Context Attention (BFLA), aplicado sobre las capas de atencion global durante la fase de prefill. No se trata de un modelo reentrenado ni de un fine-tune con nuevos datos: el autor indica explicitamente que se sirven los pesos originales y que el launcher carga un operador BFLA precompilado desde el Hugging Face Hub, mientras vLLM mantiene FlashAttention-3 para la atencion nativa y la decodificacion, y conserva las capas de red delta con compuerta (gated delta network) del modelo base.

El objetivo es reducir el coste de prefill en contextos largos sin degradar de forma apreciable la calidad. Segun los datos de la model card, BFLA recorta el tiempo hasta el primer token (TTFT) en torno a un 25 % a 128K tokens manteniendo puntuaciones muy cercanas al prefill denso en LongBench-v2, RULER e InfiniteBench, aunque queda por detras de FlashPrefill V2 en velocidad y por delante en precision.

La relevancia practica es doble: por un lado, demuestra un patron de distribucion en el que un kernel de atencion se publica como artefacto separado y se carga dinamicamente; por otro, ofrece una via para servir ventanas de 131.072 tokens en BF16 sobre hardware SM90 sin reentrenar el modelo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion global y capas de red delta con compuerta (gated delta network); prefill con atencion dispersa BFLA en capas globales, decodificacion con FlashAttention-3 |
| Parametros totales | 27B (segun el identificador del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 para pesos y cache KV en la configuracion de referencia; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base cargados por el launcher; operador BFLA precompilado distribuido como kernel en el Hub; no se detalla el formato exacto de los ficheros de pesos |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento nuevo: reutiliza los pesos de Qwen3.8-27B en una revision fijada del repositorio upstream. La innovacion esta en la capa de serving. Durante el prefill, las capas de atencion global sustituyen la atencion densa por BFLA, que selecciona bloques de clave-valor mediante un presupuesto tipo Ratio-K de 1/3, con un minimo de 2.048 y un maximo de 32.768 tokens seleccionados. El resto de la pila, incluidas las capas de red delta con compuerta, se mantiene intacta, y la decodificacion sigue usando FlashAttention-3. El prefill se procesa por trozos (chunked prefill) de 16.384 tokens por paso del planificador, con cache de prefijos automatico activado y hasta cuatro peticiones concurrentes.

El launcher esta pensado para Linux x86-64, Python 3.12, GPU SM90 (H100/H200) con memoria suficiente para servir en BF16, y driver y toolkit compatibles con CUDA 13.0. Soporta paralelismo tensorial mediante la variable TP_SIZE. No se documentan datos de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, ya que corresponden al modelo base y no se reproducen en esta model card.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 131.072 tokens, con modo thinking activable o desactivable mediante `chat_template_kwargs` (`enable_thinking`).
- Procesamiento de entradas largas (documentos, repositorios, historiales) gracias a la ventana extendida y al prefill disperso.
- Servicio compatible con la API OpenAI de vLLM (`/v1/chat/completions`), lo que facilita la integracion en aplicaciones existentes.
- Soporte de cache de prefijos automatico, util para cargas con prompts compartidos.
- Capacidades del modelo base (codigo, matematicas, multilingue, tool calling) no verificadas en esta ficha: la model card no las detalla.
- Entrada exclusivamente de texto; no se declara vision ni audio.

## Casos de uso

- Analisis de documentos extensos: con 131.072 tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos en una sola peticion; BFLA reduce el coste de prefill en esas entradas largas.
- Asistentes sobre repositorios de codigo: el prefill disperso abarata el procesado inicial de arboles de ficheros grandes antes de la fase de generacion.
- Busqueda aumentada con muchos fragmentos: escenarios RAG con decenas de pasajes concatenados se benefician de la ventana larga y de la cache de prefijos cuando las cabeceras se repiten.
- Evaluacion de modelos en contextos largos: el paquete sirve como banco de pruebas reproducible para comparar prefill denso frente a BFLA sobre LongBench-v2, RULER o InfiniteBench.
- Investigacion en kernels de atencion: al cargar el operador BFLA como artefacto separado, es un ejemplo util para estudiar el despliegue de kernels personalizados en vLLM.
- Servicio interno de chat con prompts largos: con hasta cuatro peticiones concurrentes y cache de prefijos, encaja en equipos pequenos que comparten instrucciones de sistema extensas.
- Procesado por lotes de resumenes de actas o transcripciones: el chunked prefill de 16.384 tokens permite encajar documentos de decenas de miles de tokens sin picos de memoria.

## Benchmarks y rendimiento

Los datos proceden de la model card, que a su vez cita las tablas 1, 2, 3, 5, 6 y 7 del articulo BFLA (arXiv 2605.12193). Las evaluaciones se hicieron con una peticion activa, prefill sin trocear y un limite de salida de 2.048 tokens.

LongBench-v2 (503 preguntas, tres ejecuciones):

| Metodo de prefill | Precision | TTFT medio (s) |
|---|---:|---:|
| Denso (FlashAttention-3) | 52,42 % | 10,069 |
| FlashPrefill V2 | 46,45 % | 7,482 |
| BFLA | 51,69 % | 8,206 |

RULER (media de 13 tareas a 32K, 64K y 128K):

| Metodo de prefill | Puntuacion global | Aceleracion TTFT a 128K | Aceleracion E2E a 128K |
|---|---:|---:|---:|
| Denso (FA3) | 96,53 | 1,000x | 1,000x |
| FlashPrefill V2 | 92,63 | 1,390x | 1,378x |
| BFLA | 96,28 | 1,253x | 1,243x |

InfiniteBench (media de 12 tareas):

| Metodo de prefill | Media macro | Aceleracion TTFT | Aceleracion E2E |
|---|---:|---:|---:|
| Denso (FA3) | 59,05 | 1,000x | 1,000x |
| FlashPrefill V2 | 55,03 | 1,360x | 1,216x |
| BFLA | 58,56 | 1,243x | 1,136x |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de conocimiento general para este paquete.

## Requisitos de hardware

- GPU SM90 obligatoria segun la model card: H100 o H200. No se declara soporte para A100 (SM80) ni para GPUs de consumo.
- Memoria suficiente para servir los 27B en BF16; con paralelismo tensorial de 2 GPUs se reparte la carga entre dos SM90.
- Driver y toolkit compatibles con CUDA 13.0; Python 3.12 sobre Linux x86-64.
- Despliegue mediante el launcher `serve.sh` incluido, que instala el entorno y arranca vLLM con el operador BFLA; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Parametros de servicio: chunked prefill de 16.384 tokens por paso, hasta 4 peticiones concurrentes, cache de prefijos automatico y presupuesto BFLA de 1/3 con rango 2.048-32.768 tokens.
- Latencia y throughput: solo se publican aceleraciones relativas al prefill denso (1,253x en TTFT y 1,243x en E2E a 128K en RULER). No hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

La comparacion natural es contra el propio modelo base servido con prefill denso y contra FlashPrefill V2, ambos medidos en el articulo citado.

| Alternativa | Parametros | Contexto | Precision (LongBench-v2) | Aceleracion TTFT a 128K | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-BFLA | 27B | 131.072 | 51,69 % | 1,253x | Apache 2.0 |
| Qwen3.8-27B con prefill denso (FA3) | 27B | 131.072 | 52,42 % | 1,000x | Apache 2.0 |
| Qwen3.8-27B con FlashPrefill V2 | 27B | 131.072 | 46,45 % | 1,390x | no disponible |

No se dispone de datos para comparar con otros modelos de tamano similar fuera de esta familia.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier sesgo, riesgo de alucinacion o limitacion linguistica proviene de Qwen3.8-27B y debe consultarse en su model card upstream.
- La atencion dispersa es una aproximacion: en LongBench-v2 BFLA pierde 0,73 puntos frente a denso, y en InfiniteBench 0,49 puntos; en tareas de recuperacion exacta a 128K puede haber degradaciones no cubiertas por las medias.
- Dependencia fuerte de hardware: solo SM90 y CUDA 13.0, sin soporte declarado para GPUs de consumo ni para A100.
- El paquete carga un kernel precompilado desde el Hub; conviene verificar su procedencia e integridad antes de usarlo en produccion.
- Concurrencia limitada a cuatro peticiones en la configuracion de referencia; no esta pensado para alto trafico sin ajustes.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no se documentan idiomas soportados ni formato exacto de pesos.
- La licencia Apache 2.0 se hereda del modelo base, pero el cumplimiento debe verificarse contra la model card upstream en la revision fijada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arepse/Qwen3.8-27B-BFLA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Repositorio del kernel BFLA: https://github.com/Alicewithrabbit/BFLA
- Operador BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla
- Articulo BFLA: https://huggingface.co/papers/2605.12193
- Version HTML del articulo: https://arxiv.org/html/2605.12193v2
- Model card upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
