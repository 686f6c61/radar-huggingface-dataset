# litert-community/llm-jp-4.2-8b-thinking

## Resumen

llm-jp-4.2-8b-thinking es un modelo de generacion de texto desarrollado por el Centro de Investigacion y Desarrollo de Grandes Modelos de Lenguaje del Instituto Nacional de Informatica de Japon (NII). Esta orientado a tareas de razonamiento en japones e ingles, con un mecanismo de "pensamiento" en el que el modelo genera una cadena de razonamiento antes de emitir la respuesta final. El paquete distribuido en este repositorio es una version cuantizada a 4 bits del modelo original, empaquetada en un unico archivo `.litertlm` para su ejecucion en la GPU de Macs con Apple Silicon mediante LiteRT-LM.

El modelo original cuenta con 8.600 millones de parametros y una ventana de contexto de 65.536 tokens, reducida en esta version cuantizada a 32.768 tokens compartidos entre prompt, pensamiento y respuesta. La relevancia de este paquete reside en que permite ejecutar un modelo de 8B con razonamiento en hardware de consumo Apple sin necesidad de GPUs dedicadas, a traves de la libreria LiteRT-LM de Google AI Edge.

Esta ficha se centra en la version cuantizada publicada por litert-community, con licencia Apache 2.0, orientada a investigacion y desarrollo y no disenada para uso directo en produccion segun las advertencias de los autores del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modo de razonamiento (etiquetas think); detalles internos no disponibles |
| Parametros totales | 8.600 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en esta cuantizacion (65.536 en el modelo original); se recomienda mantener la conversacion por debajo de ~16.000 tokens |
| Tipos de cuantizacion | Int4 (unica version publicada en este repositorio) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (archivo unico LiteRT-LM, 4,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo transformer con capacidades de razonamiento y tres niveles de esfuerzo de pensamiento (low, medium y high). El modelo base fue entrenado por el centro de I+D del NII de Japon; los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion destacable de este paquete es su formato de distribucion: la cuantizacion int4 empaquetada en un unico archivo `.litertlm` ejecutable mediante LiteRT-LM 0.21.0 en la GPU de Apple Silicon. El modelo permite configurar el nivel de razonamiento mediante `reasoning_effort` (low, medium o high); por defecto usa medium, y los resultados oficiales del autor base se obtuvieron con high. No existe un modo sin razonamiento: incluso con `--thinking false` el modelo sigue generando pensamiento. En pruebas con diez multiplicaciones cortas, el nivel low acerto las diez con una cadena de pensamiento de 551 caracteres frente a 1.519 con medium.

## Capacidades

- Generacion de texto con razonamiento explicito previo a la respuesta (modo thinking con tres niveles de esfuerzo).
- Razonamiento matematico basico y resolucion de problemas verbales (en pruebas con 250 problemas MGSM en japones acerto 222).
- Generacion de texto conversacional en japones e ingles.
- Capacidad de copiar cadenas numericas largas (12 numeros largos en pruebas del autor).
- No dispone de soporte de tool calling / function calling segun `litert-lm describe`.
- No dispone de capacidades de vision, audio ni multimodalidad: solo texto.
- No dispone de modo sin pensamiento.

## Casos de uso

- Prototipado de aplicaciones de razonamiento en japones sobre macOS: el modelo puede ejecutarse localmente en la GPU de un Mac con Apple Silicon para validar flujos de pregunta-respuesta con razonamiento sin depender de servicios en la nube, gracias al archivo unico de 4,4 GB.
- Educacion y tutoria en japones: resolucion de problemas verbales de matematicas con explicacion del razonamiento paso a paso, aprovechando el modo thinking y el buen rendimiento observado en MGSM (222/250).
- Investigacion en modelos de razonamiento multilingues ja-en: analisis comparativo de comportamiento entre niveles de esfuerzo (low/medium/high) para estudiar la relacion entre longitud de pensamiento y precision.
- Procesamiento de conversaciones de hasta 16.000 tokens en japones (unos 30.000 caracteres): resumen o analisis de documentos de longitud media-moderada donde el modelo mantiene buena precision de recuperacion de datos (equiparable a los pesos 16-bit del autor hasta 16.000 tokens).
- Evaluacion local sin conectividad: escenarios con requisitos de privacidad donde no se puede enviar texto a APIs externas, ejecutando el modelo integramente en hardware local.
- Generacion de codigo y matematicas basicas en contextos de desarrollo: el modelo responde correctamente a operaciones como 17 x 23 = 391, por lo que es usable para asistencia puntual de calculo, aunque no se han validado benchmarks de codigo.
- Tests de integracion de LiteRT-LM: uso como modelo de referencia para validar pipelines de despliegue con la libreria LiteRT-LM 0.21.0 en entornos Apple.

## Benchmarks y rendimiento

| Metrica | Este archivo (int4) | Pesos 16-bit del autor |
|---|---|---|
| 250 problemas verbales en japones (MGSM), nivel medium, max. 3.000 tokens nuevos | 222 aciertos | 220 aciertos |
| 10 multiplicaciones cortas (medium) | 10/10 | No disponible |
| 10 multiplicaciones cortas (low, pensamiento 551 caracteres) | 10/10 | No disponible |
| 30 problemas verbales (prueba general, M4 Max) | 29 aciertos | No disponible |
| Respuestas correctas al copiar 12 numeros largos | No disponible (se indica que los copio) | No disponible |
| Recuperacion en listas de 2.000-16.000 tokens | Equiparable a pesos 16-bit | Equiparable |
| Recuperacion en listas de ~30.000 tokens | 0/1 | 1/3 |
| Respuestas que no terminan tras 3.000 tokens | 3/250 en servidor, 4/250 en Mac | 3/250 |
| Respuestas en ingles a 250 problemas en japones | 53 | 79 |

Las diferencias entre esta version cuantizada y los pesos 16-bit del autor no superan lo atribuible al azar segun el autor.

Velocidades de inferencia (Mac con M5 Max, 64 GB, litert-lm 0.21.0, 1.024 tokens de entrada / 128 de salida, contexto abierto de 2.048 tokens):

| Metrica | Valor |
|---|---|
| Lectura de prompt | 1.019 tokens/s |
| Generacion | 91,5 tokens/s |
| Time to first token (modelo ya cargado) | 1,02 s |

## Requisitos de hardware

- VRAM/memoria: el archivo ocupa 4,4 GB en disco y genera 4,3 GB de archivos de cache en el primer arranque. En uso real en M4 Max, una pregunta corta consumio hasta 6,7 GB; las pruebas de velocidad en M5 Max (sin archivos de cache) consumieron hasta 10,6 GB. Conversaciones mas largas no fueron medidas.
- GPU recomendadas: Apple Silicon, exclusivamente. Probado en Mac Studio con M4 Max (128 GB, macOS 27.0) y en Mac con M5 Max (64 GB).
- No probado en: Macs con menos de 64 GB de memoria, telefonos ni Windows. En Linux solo se probo en un servidor con A100.
- Opciones de despliegue: LiteRT-LM 0.21.0 (CLI `litert-lm` o API Python `litert_lm`). Requiere `--backend gpu`, ya que sin esa opcion se ejecuta en CPU.
- Latencia y throughput: 1.019 tokens/s de prefill, 91,5 tokens/s de generacion y 1,02 s hasta el primer token en M5 Max (ver tabla de benchmarks). La velocidad en CPU no fue medida, aunque si se verifico que responde correctamente en la CPU del M4 Max.
- Compatibilidad de herramientas: `litert-lm describe` indica que el archivo no soporta tool calling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| litert-community/llm-jp-4.2-8b-thinking (int4, este repositorio) | 8,6B | 32.768 | Apache 2.0 | Hugging Face, LiteRT-LM | Cuantizado 4-bit; 222/250 en MGSM medium |
| llm-jp/llm-jp-4.2-8b-thinking (modelo original) | 8,6B | 65.536 | Apache 2.0 | Hugging Face | Pesos 16-bit; 220/250 en MGSM medium; mayor contexto efectivo y menos respuestas en ingles (79 vs 53 en inversa, es decir, mas respuestas en ingles que la cuantizada) |
| Otras cuantizaciones del mismo modelo | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion |
| Modelos comparables de 8B con razonamiento (p. ej. de otros autores japoneses) | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion en la fuente proporcionada |

La comparacion mas directa es con los pesos 16-bit del propio autor: la version int4 pierde la mitad del contexto (32.768 frente a 65.536), pero mantiene precision practicamente identica en las pruebas publicadas. La cuantizada responde en ingles a problemas en japones con menos frecuencia que el original (53 frente a 79 de 250).

## Limitaciones y advertencias

- Modelo orientado a investigacion y desarrollo segun los autores del modelo base, que explicitamente senalan que no esta disenado para uso directo en servicios de produccion.
- Degradacion severa del contexto largo: con listas de ~30.000 tokens el archivo no encontro ningun numero de los solicitados (los pesos 16-bit encontraron 1 de cada 3). Se recomienda mantener las conversaciones por debajo de ~16.000 tokens, aproximadamente 30.000 caracteres en japones, e iniciar conversacion nueva antes de alcanzar ese limite.
- El modelo razona en ingles y puede responder en ingles aunque se le pregunte en japones: 53 de 250 respuestas salieron en ingles (frente a 79 de los pesos originales).
- Respuestas incompletas: 3 de 250 respuestas (4 en Mac) no habian terminado tras 3.000 tokens generados, mismo comportamiento que los pesos 16-bit.
- No existe modo sin razonamiento: con `--thinking false` el archivo siguio generando pensamiento en dos intentos.
- Tool calling no probado y listado como no soportado por `litert-lm describe`.
- Solo texto: sin capacidades multimodales.
- Sin datos medidos sobre sesgos; al estar entrenado principalmente en japones e ingles, el comportamiento en otros idiomas no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de investigacion y desarrollo del autor base deben tenerse en cuenta al desplegar.
- Hardware validado limitado: no probado en Macs de menos de 64 GB, telefonos ni Windows; en Linux solo con A100.
- No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval u otros benchmarks estandar, solo pruebas propias del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/litert-community/llm-jp-4.2-8b-thinking
- Modelo base original: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Seccion de riesgos y limitaciones del modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking#risks-and-limitations
- LiteRT-LM (repositorio de Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Cookbook de llm-jp-4 (niveles de pensamiento): https://github.com/llm-jp/llm-jp-4-cookbook
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
