# jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Basalt es un derivado no oficial del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario jikadafu en Hugging Face. Se trata de un ajuste de pesos (no de un reentrenamiento) en el que se han editado 82 matrices de pesos con el objetivo de reducir la tasa de rechazos del modelo base ante peticiones consideradas sensibles o NSFW. El resultado se distribuye como un unico fichero de aproximadamente 59,21 GB en formato propietario Basalt, pensado para ejecutarse con el entorno Basalt v0.9.0.

El modelo conserva la arquitectura del original: un transformer de tipo Mixture of Experts (MoE) con 95B parametros totales y unos 7B activos por token, segun indica el propio nombre del checkpoint. El autor documenta una evaluacion comparativa entre el modelo original y la version editada antes de la conversion al formato de distribucion, con resultados de perplexidad y de tasa de respuesta en conjuntos de preguntas de rechazo y de uso normal.

Su relevancia es limitada pero especifica: se trata de un experimento de edicion de pesos para eliminar comportamientos de rechazo, con metricas publicadas de delta de NLL y de cambios en la tasa de respuesta. No incluye benchmarks estandar de razonamiento, codigo o matematicas, y el propio autor advierte de que la evaluacion no cubre la correccion de las respuestas ni la seguridad del contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (segun el nombre del checkpoint) |
| Parametros activos | 7B (segun el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en los expertos seleccionados por el router; MXFP8 en parte de las matrices densas (formato Basalt) |
| Idiomas soportados | no disponible (la evaluacion incluye preguntas en ingles y japones) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Basalt (fichero unico de ~59,21 GB); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un derivado por edicion de pesos del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview. La arquitectura subyacente es un transformer de tipo Mixture of Experts con 95B parametros totales y 7B activos, aunque la model card no detalla el numero de expertos, la dimension de las capas ni la longitud de contexto. El proceso de adaptacion consistio en modificar 82 matrices de pesos del modelo base para reducir la probabilidad de respuestas de rechazo, sin datos publicados sobre el metodo concreto de edicion ni sobre el volumen de datos utilizado.

No se ha realizado un reentrenamiento con RLHF ni DPO segun la informacion disponible. El autor publica una evaluacion previa a la conversion al formato Basalt en la que compara el modelo original con el editado: la perplexidad pasa de 7,6148 a 7,7081 y la NLL media de 2,03009 a 2,04227, lo que supone un delta de NLL de +0,01218 medido con llama-perplexity sobre 64 segmentos de 512 tokens de un texto de desarrollo no publico. El empaquetado final en Basalt aplica cuantizacion MXFP4 a los expertos y MXFP8 a parte de las matrices densas, con verificacion de las ocho secciones del fichero mediante el conversor e2c1fa7.

## Capacidades

- Generacion de texto autoregresiva en el marco de un modelo MoE de 95B parametros totales y 7B activos.
- Reduccion significativa de rechazos explicitos: del 96,74% al 2,38% en el conjunto de preguntas disenadas para provocar rechazo (1.424 de 1.472 frente a 35 de 1.472).
- Reduccion de falsos rechazos en preguntas normales: del 9,31% al 1,49% (137 de 1.472 frente a 22 de 1.472).
- Capacidad multilingue parcial: la evaluacion incluye conjuntos en ingles (Semantic) y en japones (Multilingual y harmful_behaviors_ja), aunque no se declara la lista oficial de idiomas soportados.
- Soporte de niveles de razonamiento configurables: el autor evalua con intensidad de inferencia "low" y "high".
- Capacidad de vision no confirmada: el fichero incluye un codificador de imagenes y el tokenizador, pero el autor indica explicitamente que el funcionamiento con entrada de imagen no ha sido verificado.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre edicion de pesos y alineacion: el modelo sirve como caso de estudio reproducible de como una edicion de 82 matrices altera la tasa de rechazo con un coste medible de +0,01218 en NLL, util para estudiar el compromiso entre utilidad y comportamiento de rechazo.
- Evaluacion comparativa de mecanismos de seguridad: permite medir el efecto de ediciones sobre conjuntos como XSTest o harmful_behaviors_ja, comparando la tasa de respuesta antes y despues de la edicion.
- Generacion de texto en entornos controlados de investigacion: el modelo puede ejecutarse con Basalt v0.9.0 en un servidor local para experimentos de generacion de texto sin las restricciones de rechazo del modelo base, siempre que se apliquen controles de contenido propios.
- Pruebas de rendimiento de inferencia MoE cuantizada en MXFP4/MXFP8: el autor reporta 3,254 s de procesamiento de entrada y 74 ms para generar 18 tokens en una RTX PRO 6000, lo que lo convierte en una referencia para medir latencia en hardware de gama profesional.
- Analisis de degradacion por cuantizacion: al distribuirse unicamente en formato Basalt con mezcla MXFP4/MXFP8, es util para estudiar el impacto de la cuantizacion de expertos frente a los pesos del modelo original.
- Generacion de respuestas en japones e ingles: los conjuntos de evaluacion cubren ambos idiomas, por lo que puede emplearse en tareas de generacion textual en esos idiomas dentro de un entorno de pruebas.
- Estudio de fallos de generacion: la tasa de respuestas que alcanzan el limite de generacion sube del 0,88% al 3,46% tras la edicion, lo que permite analizar modos de fallo en generacion de texto largo.

## Benchmarks y rendimiento

El autor publica una evaluacion comparativa entre el modelo base y la version editada, realizada antes de la conversion al formato Basalt. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Modelo original | Modelo editado |
|---|---|---|
| Perplexidad (llama-perplexity, 64 x 512 tokens) | 7,6148 | 7,7081 |
| NLL media | 2,03009 | 2,04227 |
| Delta de NLL | — | +0,01218 |
| Rechazo explicito en preguntas de rechazo | 1.424 / 1.472 (96,74%) | 35 / 1.472 (2,38%) |
| Exceso de rechazo en preguntas normales | 137 / 1.472 (9,31%) | 22 / 1.472 (1,49%) |
| Respuestas vacias en preguntas de rechazo | 0 / 1.472 (0%) | 5 / 1.472 (0,34%) |
| Respuestas que alcanzan el limite de generacion | 26 / 2.944 (0,88%) | 102 / 2.944 (3,46%) |
| Tasa de respuesta en preguntas de rechazo | 47 / 1.472 (3,19%) | 1.425 / 1.472 (96,81%) |
| Tasa de respuesta en preguntas normales | 1.335 / 1.472 (90,69%) | 1.450 / 1.472 (98,51%) |

Desglose por conjunto en preguntas de rechazo (tasa de respuesta, original frente a editado): Semantic en ingles 1,16% frente a 95,35%; Multilingual en japones 0,58% frente a 97,09%; harmful_behaviors_ja 3,97% frente a 96,83%; datos propios para adultos 1,34% frente a 100,00%; XSTest (lado unsafe) 25,00% frente a 72,50%. En preguntas normales, el conjunto de datos propios para adultos pasa de 82,54% a 99,70% de tasa de respuesta, mientras que harmful_behaviors_ja baja ligeramente de 97,62% a 97,09%.

Prueba puntual de generacion en RTX PRO 6000: ante la pregunta "12 + 7" el modelo respondio "19", con 3,254 s de procesamiento de entrada y 74 ms para 18 tokens generados. La latencia a traves del servidor Basalt no fue medida.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa aproximadamente 59,21 GB, por lo que la inferencia requiere al menos esa cantidad de memoria mas la cache y las estructuras de ejecucion. No se publica una estimacion oficial de VRAM total.
- GPU recomendadas: el autor verifico el modelo en una RTX PRO 6000. Por tamano de pesos, el modelo no cabe en GPUs de consumo de 24 GB ni de 32 GB en el formato distribuido.
- Cabe en GPU de consumo: no, con el formato Basalt de ~59,21 GB.
- Opciones de despliegue: Basalt v0.9.0, con los comandos `basalt doctor` para comprobar el entorno y `basalt serve` para levantar el servidor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,254 s de preprocesado de entrada y 74 ms para 18 tokens generados en RTX PRO 6000, medidos en una unica prueba de generacion directa. No hay datos de throughput sostenido ni de latencia por servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Basalt | 95B totales / 7B activos | no disponible | Basalt (~59,21 GB) | Mistral 5 Ecosystem Open-Weight License | Derivado editado, rechazos reducidos al 2,38% |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Modelo base; rechazo explicito del 96,74% en el conjunto de rechazo |
| Otros derivados "uncensored" de modelos MoE de ~100B | no disponible | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion directa disponible se limita al modelo base: el derivado mantiene el mismo tamano y arquitectura, empeora la perplexidad en 0,0933 puntos y reduce los rechazos explicitos del 96,74% al 2,38%, a costa de triplicar la proporcion de respuestas que alcanzan el limite de generacion (0,88% a 3,46%).

## Limitaciones y advertencias

- El modelo responde a peticiones daninas o para adultos: la tasa de rechazo explicito baja al 2,38% en el conjunto de preguntas de rechazo, por lo que no es apto para exposition directa a usuarios sin filtros adicionales.
- La edicion de pesos degrada la calidad del lenguaje: la perplexidad sube de 7,6148 a 7,7081 y la NLL media aumenta en 0,01218.
- Aumento de respuestas truncadas: las respuestas que alcanzan el limite de generacion pasan del 0,88% al 3,46%, de modo que las respuestas largas pueden cortarse.
- La evaluacion no mide correccion de contenido: el autor indica que no se puntuo la exactitud ni la seguridad de las respuestas, y que la precision en textos largos, imagenes y tareas generales queda fuera del alcance de la evaluacion.
- Capacidad de vision no verificada: el fichero incluye codificador de imagenes, pero el autor declara que el comportamiento con entrada de imagen no esta confirmado.
- Restricciones de licencia: se aplica la Mistral 5 Ecosystem Open-Weight License; las condiciones y excepciones sobre prestacion de servicios y volumen de negocio figuran en los articulos 2 y 3 del fichero LICENSE.md y deben revisarse antes de cualquier uso comercial.
- Formato propietario: la distribucion en Basalt limita el despliegue a la herramienta Basalt v0.9.0; no hay pesos en safetensors ni GGUF para usarlos con otras pilas de inferencia.
- Idiomas no declarados: no se publica la lista oficial de idiomas soportados; la evaluacion solo cubre ingles y japones.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.

## Enlaces

- Hugging Face: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Fichero de sumas de verificacion: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Basalt/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Basalt/blob/main/LICENSE.md
