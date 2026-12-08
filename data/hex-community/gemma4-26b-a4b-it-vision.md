# hex-community/gemma4-26b-a4b-it-vision

## Resumen

Gemma 4 26B-A4B it es un modelo de mezcla de expertos (MoE) desarrollado por Google DeepMind, publicado bajo licencia Apache 2.0. Esta ficha concreta, publicada por hex-community, no es un fine-tuning al uso: se trata de una conversion de los pesos originales al formato HNF v10, el contenedor propietario del motor de inferencia local Hector-engine-v1.1 (C++/CUDA). El modelo acepta texto e imagenes como entrada y produce texto, lo que lo situa en la categoria image-text-to-text.

La arquitectura es un transformer MoE de 30 capas con 128 expertos por capa y 8 expertos activos por token, lo que da lugar a la denominacion A4B (aproximadamente 4 mil millones de parametros activos sobre un total de 26 mil millones). Esta relacion entre parametros totales y activos es la que permite ejecutar el modelo en hardware de consumo, ya que en cada paso de generacion solo se computa una fraccion de los pesos. El repositorio ocupa 18,1 GB, de los cuales 16,93 GB corresponden a los pesos de texto cuantizados y 1,15 GB a la torre de vision en FP16.

La relevancia de esta publicacion es doble. Por un lado, demuestra que es posible servir un MoE de 26B con vision en una GPU de consumo de 12 GB (RTX 4070 Ti) manteniendo los expertos que no caben en VRAM en RAM del sistema, con un throughput de 68-72 tokens/s. Por otro, introduce un esquema de cuantizacion calibrada por experto y columna (HQ44/HQ52/HQ8) que, segun el autor, supera ligeramente en fidelidad al GGUF UD-Q4_K_M de Unsloth a igual tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 30 capas, 128 expertos por capa, 8 activos por token, con torre de vision |
| Parametros totales | 26B (aproximado, segun denominacion del modelo) |
| Parametros activos | ~4B por token (denominacion A4B) |
| Longitud de contexto | No especificada en la model card; el motor carga automaticamente 8k tokens en el ejemplo de la RTX 4070 Ti |
| Tipos de cuantizacion | HQ44 (expertos), HQ52 (proyecciones down de 11 capas), HQ8 (resto del texto), FP16 (torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propietario del motor Hector-engine-v1.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 30 capas, 128 expertos por capa y 8 expertos activos por token. Esta configuracion implica que, aunque el modelo almacena 26B parametros, solo unos 4B se activan en cada paso de inferencia, lo que reduce el coste computacional por token a costa de un mayor footprint de memoria. La torre de vision procesa imagenes de entrada y las proyecta al espacio del modelo de lenguaje; la salida es exclusivamente texto.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada. Lo que si se documenta es el proceso de conversion y cuantizacion realizado por hex-community: los tensores se renombran y reempaquetan en el contenedor HNF v10, los pesos de texto se cuantizan con un esquema calibrado por experto y columna (HQ8, HQ52 y HQ44), y la torre de vision se mantiene en FP16. Las 11 capas cuyas proyecciones down de experto se elevan a HQ52 son las 0, 1, 2, 5, 11, 17, 23 y 26-29, presumiblemente por su mayor sensibilidad a la cuantizacion.

La innovacion tecnica destacable no esta en el modelo base sino en el formato de empaquetado y en el motor de inferencia: Hector-engine-v1.1 implementa carga parcial de expertos, manteniendo en VRAM los que caben y en RAM los que no, con un tiempo de carga de aproximadamente 45 segundos en el hardware de referencia. El tokenizer, la plantilla de chat y las marcas de chat van embebidos en el propio fichero HNF.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, heredadas del modelo base Gemma 4 26B-A4B it.
- Comprension de imagenes: entrada image-text-to-text, con torre de vision en FP16.
- Generacion de codigo: la model card reporta un 87,4 % de acuerdo con la implementacion oficial en Python, el valor mas alto de las cuatro categorias evaluadas.
- Procesamiento multilingue: no se detalla la lista de idiomas, pero la evaluacion incluye prosa tecnica y narrativa en castellano con resultados de acuerdo del 72,1 % y 74,5 % respectivamente.
- Conversacion multi-turno: la plantilla de chat y las marcas de chat estan embebidas en el fichero.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una RTX 4070 Ti de 12 GB con 30 GB de RAM del sistema, generando a 68-72 tokens/s. Es adecuado para desarrolladores que quieren un MoE de 26B con vision sin acceso a A100/H100.
- Analisis de documentos tecnicos con imagenes: al aceptar image-text-to-text, se puede usar para extraer informacion de capturas, diagramas o paginas escaneadas junto con el texto circundante, manteniendo 8k tokens de contexto.
- Generacion de codigo en local: el 87,4 % de acuerdo en Python sugiere que el modelo es fiable para autocompletado y generacion de funciones en entornos sin conexion, donde no se quiere enviar codigo a APIs externas.
- Procesamiento de prosa en castellano: con un 72,1 % de acuerdo en texto tecnico y 74,5 % en narrativo, es util para tareas de redaccion asistida o resumen en espanol, aunque la fidelidad es menor que en codigo o en ingles.
- Despliegue en estaciones de trabajo con RAM abundante: el esquema de carga parcial de expertos (VRAM + RAM) permite servir el modelo en equipos con 32 GB de RAM y una GPU modesta, sin necesidad de cuantizaciones mas agresivas.
- Evaluacion de fidelidad de cuantizaciones: el fichero y su metodologia (teacher-forced sobre 3.550 posiciones) sirven como referencia para comparar esquemas de cuantizacion de MoE con vision en pipelines de investigacion.
- Prototipado de asistentes multimodales offline: al ir embebidos tokenizer y plantilla de chat, se puede integrar en una aplicacion de escritorio que reciba capturas de pantalla y responda en texto sin dependencias de red.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar publica una metrica de fidelidad: la frecuencia con la que el siguiente token mas probable coincide con la implementacion oficial en transformers con computo fp32, teacher-forced, sobre 3.550 posiciones de cuatro textos.

| Texto | Este fichero | UD-Q4_K_M (llama.cpp) |
|---|---:|---:|
| Castellano, tecnico | 72,1 % | 70,4 % |
| Castellano, narrativo | 74,5 % | 73,9 % |
| Model card en ingles | 82,5 % | 81,8 % |
| Codigo Python | 87,4 % | 85,1 % |
| Global | 80,1 % | 78,9 % |

El autor indica que la diferencia global no es concluyente por si sola (McNemar p = 0,056) y que la metrica mide fidelidad al modelo original, no calidad de respuesta. El tamano de texto comparado es de 16,93 GB frente a 16,95 GB del GGUF de referencia.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 18,08 GB, pero el motor carga parcialmente. En el ejemplo documentado, una RTX 4070 Ti de 12 GB mantiene en VRAM los expertos que caben y deja el resto en RAM.
- RAM del sistema: 30 GB en el ejemplo de referencia; con menos RAM el modelo no cargara completo o requerira swap.
- GPU recomendadas: RTX 4070 Ti (12 GB) validada por el autor. Para mantener todo en VRAM harian falta aproximadamente 18 GB, es decir, RTX 4090 (24 GB), A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en RTX 4070 Ti con 30 GB de RAM; previsiblemente tambien en RTX 4080/4090 con menos dependencia de la RAM.
- Opciones de despliegue: exclusivamente Hector-engine-v1.1 (commit `2bdffba`, rama `gemma-expertos-hq52` o releases posteriores). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no leen el formato HNF v10.
- Latencia y throughput: 45 s de carga y 68-72 tokens/s en RTX 4070 Ti con contexto automatico de 8k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (hex-community) | 26B totales / ~4B activos | 8k auto en el ejemplo | HNF v10 | Apache 2.0 | Solo Hector-engine-v1.1 |
| UD-Q4_K_M de Unsloth (GGUF) | 26B totales / ~4B activos | Configurable en llama.cpp | GGUF | Apache 2.0 | llama.cpp y derivados |
| google/gemma-4-26B-A4B-it (original) | 26B totales / ~4B activos | No disponible | Safetensors | Apache 2.0 | transformers, vLLM, TGI |

La comparacion relevante es de formato y fidelidad, no de capacidad: los tres comparten los mismos pesos de origen. El fichero de hex-community ofrece mayor acuerdo con la implementacion oficial a igual tamano que el GGUF Q4_K_M, pero queda atado a un motor propietario y a una rama concreta del mismo. El original en safetensors es la opcion mas portable y la unica compatible con el ecosistema estandar de servidores de inferencia.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el fichero solo se abre con Hector-engine-v1.1 en el commit `2bdffba`, rama `gemma-expertos-hq52`, o releases posteriores. Versiones anteriores fallan.
- Portabilidad nula: no se puede convertir facilmente a GGUF, safetensors ni otros formatos sin volver al modelo original de Google.
- Fidelidad limitada: el 80,1 % de acuerdo global implica que aproximadamente uno de cada cinco tokens mas probables difiere del modelo en fp32; en castellano tecnico baja al 72,1 %, lo que puede acumular errores en generaciones largas.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad; al ser una cuantizacion, hereda los sesgos y alucinaciones del modelo base.
- Idiomas no documentados: la model card no lista los idiomas soportados; la evaluacion solo cubre castellano e ingles.
- Contexto no especificado: no se declara la longitud maxima de contexto del modelo base; el valor de 8k es el que el motor elige automaticamente en el hardware de referencia, no necesariamente el limite del modelo.
- Sin soporte documentado de tool calling ni agentes: no se puede asumir su uso en pipelines de function calling sin validacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la pagina de licencia de Gemma 4 enlazada por el autor por si anade terminos de uso aceptable.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026; no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hex-community/gemma4-26b-a4b-it-vision
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Motor Hector-engine-v1.1: https://github.com/andres-agv/Hector-engine-v1.1
- Pagina de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
