# cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed43

## Resumen

El modelo `exp42-crnn-p0augft-aug-pinkasadapt-seed43` es un sistema de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo publica el usuario `cyttic` dentro de la serie experimental "exp42", y corresponde a un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado específicamente sobre líneas manuscritas del corpus Pinkas. Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea concreta: transcribir líneas de texto hebreo manuscrito de registros históricos.

El modelo no es un LLM ni un modelo generativo de propósito general: es un lector CTC que toma una imagen de línea de texto y produce la secuencia de caracteres correspondiente. Su relevancia es acotada y práctica: sirve como pieza de un pipeline de digitalización de manuscritos históricos, en este caso los registros comunitarios judíos conocidos como Pinkas. La semilla del experimento es 43 y el ajuste se realizó sobre 564 líneas reales procedentes de 18 páginas de adaptación.

La información disponible es escasa: la model card es muy breve, no hay datos de benchmarks más allá del conjunto de desarrollo propio, no se declaran idiomas de forma explícita y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. Aun así, los datos de validación publicados (CER 0,1006 y WER 0,3436 sobre 108 líneas de 3 páginas) permiten situar su rendimiento con cierta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible de forma explicita; por el corpus de entrenamiento, hebreo manuscrito historico |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto manuscrito a nivel de linea: una pila convolucional extrae rasgos visuales de la imagen de la linea, una capa recurrente modela la secuencia temporal y una cabeza de clasificacion con CTC alinea las predicciones con la transcripcion sin necesidad de segmentacion a nivel de caracter. El modelo parte de un checkpoint previo (`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ajusta con la semilla 43 sobre 564 lineas reales de 18 paginas del corpus Pinkas.

El ajuste fino emplea aumentacion de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El corpus Pinkas procede del dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo HTR). Tampoco se detalla la configuracion interna de las capas convolucionales o recurrentes.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea sobre imagenes, con salida de secuencia de caracteres mediante decodificacion CTC.
- Transcripcion de manuscritos historicos en hebreo, segun el corpus de entrenamiento (Pinkas).
- Decodificacion greedy disponible para inferencia (asi se generaron las predicciones de desarrollo).
- Aumentacion de datos integrada en el entrenamiento (contraste estirado en las paginas de desarrollo).
- No soporta tool calling ni function calling: no es un modelo de lenguaje conversacional.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla de la lectura de imagenes de texto.
- Capacidades multilingues: no documentadas; el modelo esta especializado en el dominio del corpus de entrenamiento.

## Casos de uso

- Digitalizacion de registros comunitarios historicos: el modelo transcribe lineas de manuscritos tipo Pinkas y puede integrarse en un pipeline por lotes que recorra paginas completas segmentadas en lineas, reduciendo el trabajo manual de transcripcion.
- Investigacion historica y genealógica: permite indexar y buscar contenido en manuscritos hebreos historicos, facilitando el acceso a registros que de otro modo solo serian consultables a ojo.
- Entrenamiento de modelos mayores por destilacion o generacion de pseudoetiquetas: al ser un modelo pequeno (5,3 M de parametros) y con licencia MIT, puede usarse para preanotar grandes volumenes de lineas y alimentar posteriores ajustes.
- Prototipado rapido en entornos con recursos limitados: su tamano reducido permite desplegarlo en CPU o GPU de gama baja para pruebas de concepto de HTR en colecciones locales.
- Evaluacion comparativa de tecnicas de aumentacion: el prefijo del nombre (`p0augft-aug`) indica que forma parte de una serie de experimentos controlados; sirve como referencia reproducible para medir el efecto de la aumentacion y del ajuste fino.
- Componente de un sistema de lectura asistida para archivos: combinado con un segmentador de lineas y un corrector ortografico especifico del dominio, puede ofrecer transcripciones preliminares que un paleografo revise y corrija.
- Docencia y experimentacion en HTR: util como ejemplo compacto y abierto (MIT) de pipeline CRNN+CTC para cursos o trabajos de investigacion sobre reconocimiento de escritura.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del conjunto de desarrollo propio del experimento (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1006 | Dev: 3 paginas, 108 lineas |
| WER | 0,3436 | Dev: 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; con 5,3 M de parametros y pesos en safetensors, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se puede usar desde una RTX 3060 hasta una A100 o H100, aunque el cuello de botella sera el preprocesado de imagenes, no el modelo.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: al no haber variantes GGUF ni soporte documentado en vLLM, llama.cpp, Ollama o TGI, el despliegue requerira cargar los pesos safetensors con el codigo de inferencia del autor (no incluido en la informacion disponible) o reimplementar el pipeline CRNN+CTC.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia por linea, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos HTR ni datos de referencia de la serie exp42 mas alla del checkpoint base del que parte el ajuste.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0augft-aug-pinkasadapt-seed43 | 5,3 M | no aplica | MIT | Hugging Face (0 descargas) |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no aplica | no disponible | Hugging Face |
| Otros modelos HTR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializacion estrecha: entrenado sobre lineas del corpus Pinkas; su rendimiento fuera de ese dominio (otras manos, otras lenguas, otros tipos de documento) no esta documentado y probablemente degrade de forma notable.
- Conjunto de validacion muy pequeno (108 lineas de 3 paginas), por lo que las metricas CER/WER tienen alta varianza y no deben extrapolarse sin cautela.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres propias del CTC; el WER de 0,3436 indica que aproximadamente un tercio de las palabras de desarrollo no coinciden exactamente con la referencia.
- Idiomas soportados no declarados de forma explicita; no debe asumirse soporte multilingue.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus historico concreto puede heredar sesgos de estilo, caligrafia y vocabulario de ese corpus.
- Licencia MIT: permite uso comercial y modificacion, pero el corpus de entrenamiento Pinkas es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribucion de los datos subyacentes si se redistribuye el modelo o sus derivados.
- Sin pipeline declarado en Hugging Face y sin codigo de inferencia incluido en la informacion disponible; la integracion en produccion requiere trabajo adicional de ingenieria.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada
- Paper del dataset Pinkas: no disponible el enlace en la informacion proporcionada
- Repositorio de codigo de entrenamiento (`exp42_pinkas/pinkas_augment.py`): no disponible el enlace en la informacion proporcionada
