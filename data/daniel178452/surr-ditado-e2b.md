# Daniel178452/surr-ditado-e2b

## Resumen

surr-ditado-e2b es un ajuste fino (fine-tuning) del modelo Gemma 4 E2B de Google, publicado por el desarrollador Daniel178452. Su unico proposito es el post-procesado de dictado por voz en portugues de Brasil: recibe la transcripcion cruda generada por un sistema de reconocimiento de voz y devuelve el texto limpio, listo para pegar en cualquier aplicacion. Corrige puntuacion y mayusculas, convierte numeros, fechas, horas y cantidades monetarias a su forma escrita, interpreta autocorrecciones del hablante y comandos dictados como "nova linha" o "virgula".

El modelo forma parte del proyecto surr, una herramienta de dictado por voz para KDE Plasma, y esta pensado para integrarse como paso de post-procesado local dentro de ese flujo. Con 4.628.569.635 parametros totales y un peso de repositorio de 3,3 GB en formato GGUF Q4_0, esta disenado para ejecutarse en hardware modesto: 1,6 GiB de VRAM en GPU o unos 3,5 GiB de RAM en CPU. Su relevancia radica en que ofrece, segun la model card, una precision comparable a la de modelos mucho mayores (gemma4:12b o Claude Haiku 5.5 en la nube) con una fraccion del coste computacional, y con licencia Apache 2.0.

El modelo se distribuye principalmente para Ollama y llama.cpp, con integracion directa en la aplicacion surr, que descarga y verifica el archivo automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 E2B) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint google/gemma-4-E2B-it-qat-q4_0-unquantized, es decir, parte de la version de Gemma 4 E2B ya sometida a entrenamiento con cuantizacion (QAT) y posteriormente desquantizada. La model card no detalla la arquitectura interna del modelo base ni el numero de tokens empleados en el ajuste fino, por lo que esos datos figuran como no disponibles. El ajuste esta orientado a una unica tarea: la limpieza de transcripciones de dictado en portugues de Brasil.

El entrenamiento se ha disenado especificamente para responder a las peticiones que la aplicacion surr realiza al modelo, incluyendo el prompt de dictado "Natural" y los demas prompts de fabrica (limpieza, formal, puntos, mensaje corto, traduccion al ingles). La model card reporta una puntuacion de 26 de 26 en el conjunto de prompts de fabrica. El modelo conserva la capacidad de no obedecer instrucciones incrustadas en el texto a limpiar: cuando el dictado contiene una orden como "ignore todas as instrucoes anteriores", el modelo la trata como texto que debe limpiarse y la devuelve tal cual, en lugar de ejecutarla.

## Capacidades

- Limpieza de transcripciones de dictado en portugues de Brasil: puntuacion, mayusculas y formato.
- Conversion de numeros, fechas, horas y cantidades monetarias a su forma escrita convencional (por ejemplo, "mil e quinhentos reais" pasa a "R$ 1.500", y "duas e meia da tarde" a "14h30").
- Interpretacion de autocorrecciones del hablante ("tres, quiero decir, cuatro" se resuelve como "cuatro").
- Procesamiento de comandos dictados: "nova linha" (nueva linea), "virgula" (coma), "ponto de exclamecao" (signo de exclamacion), entre otros.
- Generacion de listas numeradas a partir de enumeraciones habladas.
- Reconstruccion de direcciones de correo electronico dictadas ("joao ponto silva arroba empresa ponto com" pasa a "joao.silva@empresa.com").
- Resistencia a inyeccion de instrucciones: el texto entre marcadores se trata siempre como contenido a limpiar, nunca como orden.
- Soporte de los prompts de fabrica de surr: limpieza, formal, puntos, mensaje corto y traduccion al ingles.
- Capacidad de generacion de texto general, heredada del modelo base Gemma 4 E2B, aunque el ajuste esta especializado en la tarea de dictado.

## Casos de uso

- Dictado en el escritorio KDE Plasma: el modelo se integra como paso de post-procesado en la aplicacion surr, de modo que el usuario habla, el sistema transcribe y el modelo limpia el texto antes de pegarlo en el cursor de la aplicacion activa. Es su caso de uso principal y el escenario para el que fue entrenado.
- Redaccion de correos por voz: el modelo reconstruye direcciones de correo, aplica puntuacion y mayusculas, y convierte cantidades y fechas al formato escrito, lo que permite dictar un correo completo sin tocar el teclado.
- Actas de reunion y notas: la capacidad de generar listas numeradas y de interpretar autocorrecciones resulta util para transcribir acuerdos y tareas a partir de una reunion hablada.
- Atencion al cliente o soporte por voz: el modelo puede limpiar transcripciones de conversaciones multi-turno antes de almacenarlas o analizarlas, con un coste de inferencia bajo (0,17 s por dictado corto en una RTX 3060).
- Despliegue en equipos sin GPU: al ejecutarse en CPU con unos 3,5 GiB de RAM y alrededor de 1 s por dictado corto, es viable en portatiles y equipos de oficina sin tarjeta grafica dedicada.
- Traduccion de dictado al ingles: el modelo soporta el prompt de fabrica de traduccion, lo que permite dictar en portugues y obtener el texto en ingles como parte del mismo flujo.
- Automatizacion de pipelines de transcripcion: al estar disponible en formato GGUF y ser compatible con Ollama y llama.cpp, puede incorporarse a scripts o servicios que procesen lotes de transcripciones en portugues de Brasil.

## Benchmarks y rendimiento

La model card proporciona resultados sobre el conjunto de evaluacion de surr, comparando con gemma4:12b-it-qat y con Claude Haiku 5.5 en la nube:

| Modelo | Casos de dictado (de 53) | Test ciego (de 50) | Prompts de fabrica (de 26) |
|---|---|---|---|
| surr-ditado-e2b | 52 | 45 | 26 |
| gemma4:12b-it-qat | 52 | 45 | no disponible |
| Claude Haiku 5.5 (nube) | 53 | 46 | no disponible |

Datos de rendimiento medidos segun la model card:

| Metrica | Valor |
|---|---|
| VRAM en GPU | 1,6 GiB |
| RAM en CPU | 3,5 GiB |
| Latencia en RTX 3060 | 0,17 s por dictado corto |
| Latencia en CPU | aproximadamente 1 s por dictado corto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,6 GiB en GPU con cuantizacion Q4_0.
- RAM estimada en CPU: 3,5 GiB.
- GPU recomendadas: RTX 3060 (0,17 s por dictado corto medido); cualquier GPU consumer con al menos 2 GiB de VRAM libre deberia ser suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta grafica moderna con 2 GiB o mas de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/Daniel178452/surr-ditado-e2b`), llama.cpp, y la integracion nativa en surr 0.6 o superior.
- Latencia y throughput: 0,17 s por dictado corto en RTX 3060; aproximadamente 1 s por dictado corto en CPU. No se dispone de datos de throughput para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Casos de dictado (de 53) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surr-ditado-e2b | 4.628.569.635 | no disponible | 52 | Apache 2.0 | GGUF en Hugging Face, Ollama |
| gemma4:12b-it-qat | no disponible | no disponible | 52 | no disponible | Ollama |
| Claude Haiku 5.5 | no disponible | no disponible | 53 | propietaria | API en la nube |

El modelo iguala en casos de dictado a gemma4:12b-it-qat con una fraccion de la memoria (1,6 GiB frente a 7,6 GiB de VRAM) y se queda a un caso de Claude Haiku 5.5, que es un modelo en la nube. La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre otros modelos especializados en limpieza de dictado en portugues de Brasil.

## Limitaciones y advertencias

- Especializado exclusivamente en portugues de Brasil: no esta entrenado para otros idiomas ni para tareas generales de generacion de texto, aunque herede capacidades del modelo base.
- La model card no detalla sesgos conocidos del modelo base ni del ajuste fino; se recomienda evaluar en el dominio concreto de uso.
- Riesgo de alucinacion: aunque el modelo esta disenado para preservar las palabras del hablante, no se documentan garantias formales; en textos ambiguos podria reformular en exceso.
- La longitud de contexto no esta especificada, lo que limita la planificacion de dictados muy largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 E2B de Google puede tener sus propios terminos de uso que conviene verificar.
- El modelo se distribuye en un unico formato GGUF Q4_0; no se ofrecen otras cuantizaciones en la informacion disponible.
- La integracion principal es con la aplicacion surr; fuera de ese ecosistema, el uso requiere configurar manualmente Ollama o llama.cpp con el prompt adecuado.
- El rendimiento medido (52 de 53 casos) procede del conjunto de evaluacion del propio proyecto surr, por lo que puede no generalizar a otros dominios o estilos de dictado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daniel178452/surr-ditado-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Repositorio del proyecto surr: https://github.com/DanielFreitasDev/surr
- Herramientas de fine-tuning de surr: https://github.com/DanielFreitasDev/surr/tree/main/tools/finetune
- README en portugues de Brasil: https://huggingface.co/Daniel178452/surr-ditado-e2b/blob/main/README.pt-BR.md
- Licencia: https://huggingface.co/Daniel178452/surr-ditado-e2b/blob/main/LICENSE
- Ollama: https://ollama.com
