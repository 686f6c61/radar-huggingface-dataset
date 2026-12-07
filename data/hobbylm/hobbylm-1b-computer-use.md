# Hobbylm/hobbylm-1B-computer-use

## Resumen

HobbyLM-1B Computer Use es un adaptador LoRA sobre el modelo base HobbyLM-1B Instruct, un modelo de lenguaje de aproximadamente 1.000 millones de parametros con arquitectura de mezcla de expertos dispersa (MoE). Lo desarrolla Hobbylm y su proposito es convertir peticiones en lenguaje natural en acciones concretas sobre macOS, ejecutadas de una en una y validadas por un arnes externo. El modelo no genera la interfaz ni ejecuta directamente las acciones: produce una unica instruccion de un vocabulario cerrado de diez acciones, que una aplicacion (Hobby) valida contra una lista blanca y ejecuta mediante llamadas nativas de macOS.

La relevancia de este modelo reside en su enfoque de "computer use" de bajo coste y totalmente local: el adaptador ocupa 14 MB en formato MLX y se ejecuta en Apple Silicon con una latencia mediana de 0,26 segundos por decision en un MacBook Air. Frente a aproximaciones de agentes multimodales de gran tamano que requieren vision y modelos de decenas de miles de millones de parametros, HobbyLM-1B Computer Use apuesta por un espacio de acciones restringido y verificable, lo que reduce drasticamente el riesgo de ejecucion erronea.

El modelo se publica bajo licencia Apache-2.0, esta entrenado exclusivamente en ingles y su alcance es deliberadamente limitado: aplicaciones del sistema como Calculadora, Notas, Calendario, Finder, Musica o Recordatorios, ajustes de brillo, volumen y modo oscuro, temporizadores, capturas de pantalla y creacion de eventos. Cualquier peticion fuera de ese repertorio devuelve la accion `UNKNOWN`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos dispersa (8 de 64 expertos por token) sobre transformer; adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (modelo base de aproximadamente 1B; adaptador LoRA de 14 MB en MLX) |
| Parametros activos | 8 de 64 expertos por token (numero de parametros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica ejecucion en FP32 con MLX) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); adaptador en formato MLX |
| Rank del adaptador | 16 |
| Modulos adaptados | 83 |
| Runtime | Apple MLX sobre Apple Silicon |
| Version | v0.1 |

## Arquitectura y entrenamiento

El modelo base es HobbyLM-1B Instruct, un transformer con mezcla de expertos dispersa en el que cada token activa 8 de 64 expertos. Sobre ese modelo se aplica un adaptador LoRA de rank 16 que cubre 83 modulos, sin modificar los pesos originales. El adaptador se distribuye en formato MLX y se ejecuta en FP32 sobre Apple Silicon mediante la libreria MLX de Apple.

El entrenamiento se realizo en cuatro rondas con un total de 60 minutos de GPU H100. Los datos de entrenamiento son decisiones sinteticas de un solo paso: dado un estado del Mac (pantalla de la Calculadora, aplicacion en primer plano, brillo, volumen, modo oscuro) y una peticion del usuario, el modelo aprende a escribir la siguiente accion del vocabulario cerrado. El prompt utiliza el formato nativo de HobbyLM con etiquetas `SYSTEM:`, `USER:` y `ASSISTANT:`, y la decodificacion es voraz (greedy). No se menciona en la informacion disponible el uso de RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno del bucle de agente: el modelo emite una sola accion por turno, un arnes la valida contra una lista blanca y la ejecuta, y el resultado se devuelve al modelo como texto (`Last action: ... Result: ...`) para el siguiente paso, con un maximo de 6 iteraciones hasta que el modelo emite `DONE`.

## Capacidades

- Generacion de acciones de computer use sobre macOS a partir de peticiones en lenguaje natural, con un vocabulario cerrado de diez acciones: `OPEN`, `TYPE`, `KEY`, `DARK_MODE`, `FOLDER`, `TIMER`, `SCREENSHOT`, `EVENT`, `DONE` y `UNKNOWN`.
- Control de aplicaciones del sistema: Calculadora, Notas, Calendario, Finder, Musica y Recordatorios.
- Entrada de teclas en la Calculadora para delegar la aritmetica en la propia aplicacion (`TYPE 600/4=`).
- Ajuste de brillo y volumen de pantalla y audio, silencio y alternancia de modo oscuro.
- Apertura de carpetas del usuario en Finder (Descargas, Escritorio, Documentos).
- Creacion de temporizadores con conversion de unidades (horas a minutos).
- Capturas de pantalla guardadas en el Escritorio.
- Creacion de eventos de calendario con resolucion de fechas relativas, zonas horarias explicitas y busqueda de contactos por nombre.
- Reconocimiento de limites: devuelve `UNKNOWN` ante peticiones fuera de alcance, como consultas meteorologicas o envio de mensajes por WhatsApp.
- Razonamiento de un solo paso con estado del entorno inyectado en el prompt; no dispone de tool calling generico ni de capacidades multimodales.
- Ejecucion completamente local en el dispositivo, sin llamadas a red.

## Casos de uso

- Asistente de escritorio por voz o texto en macOS: el modelo traduce ordenes cotidianas ("sube el brillo", "abre Notas") en acciones del sistema con latencia inferior al segundo, adecuado para integraciones en barras de menu o atajos de teclado.
- Automatizacion de tareas aritmeticas delegando en la Calculadora: en lugar de calcular, el modelo escribe las teclas en la aplicacion, lo que evita errores de calculo del propio modelo y aprovecha la UI existente.
- Gestion rapida de reuniones: la accion `EVENT` resuelve fechas relativas ("manana", "miercoles"), respeta zonas horarias declaradas y busca el contacto por nombre antes de crear el evento, con confirmacion y/n del usuario.
- Control de entorno de trabajo en entornos de accesibilidad: ajustes de brillo, volumen y modo oscuro mediante instrucciones en lenguaje natural, util para usuarios con movilidad reducida o para integraciones con herramientas de dictado.
- Prototipado de agentes de computer use en investigacion: el modelo sirve como referencia de un agente de un solo paso con espacio de acciones acotado, util para estudiar validacion, verificacion de resultados y seguridad en agentes locales.
- Demostraciones y docencia sobre fine-tuning eficiente: al ser un adaptador LoRA de 14 MB entrenado en 60 minutos de H100, es un ejemplo reproducible de adaptacion de un modelo MoE pequeno a una tarea de agente concreta.
- Automatizacion de capturas y recordatorios: `SCREENSHOT` y `TIMER` permiten flujos sencillos de productividad personal sin salir del dispositivo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Peticiones selladas completadas en macOS (ronda 4) | 90 de 125 (72%) |
| Latencia mediana por decision (MacBook Air, MLX, FP32) | 0,26 s |
| Tiempo total de entrenamiento | 60 minutos de H100 en 4 rondas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion reportada es una prueba de extremo a extremo sobre peticiones selladas ejecutadas en un Mac real, no una bateria de benchmarks academicos.

## Requisitos de hardware

- VRAM estimada: no disponible; el adaptador LoRA ocupa 14 MB en MLX y se ejecuta en FP32 sobre el modelo base de aproximadamente 1B.
- GPU recomendadas: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio) mediante MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama consumer; no se indica compatibilidad con GPU NVIDIA consumer.
- Opciones de despliegue: Apple MLX como runtime oficial; el adaptador es compatible con PEFT (safetensors) para cargarse sobre el modelo base en otros frameworks, aunque no se documenta configuracion para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 0,26 s por decision en un MacBook Air; el bucle completo de una peticion tipica requiere entre dos y cuatro decisiones (por ejemplo, `OPEN Calculator` → `TYPE 600/4=` → `DONE`).
- Almacenamiento: el repositorio ocupa aproximadamente 0,0 GB segun Hugging Face; el adaptador es de 14 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HobbyLM-1B Computer Use | Aprox. 1B (MoE, 8/64 expertos) + LoRA | No disponible | Computer use local en macOS con vocabulario cerrado de 10 acciones | Apache-2.0 | Hugging Face, ejecucion en MLX |
| Modelos de computer use multimodales de gran escala | Decenas de miles de millones | No disponible | Control de interfaz grafica mediante vision y coordenadas | Variable | APIs comerciales y pesos abiertos segun proveedor |
| Agentes basados en modelos generalistas de 7B-70B con tool calling | 7B-70B | 8K-128K | Tool calling generico y planificacion multi-paso | Variable | Multiples runtimes |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada. La diferencia principal de HobbyLM-1B Computer Use frente a agentes multimodales es su espacio de acciones restringido y verificable, que reduce el riesgo pero limita el alcance a las aplicaciones y ajustes enumerados.

## Limitaciones y advertencias

- Alcance muy limitado: solo cubre diez acciones sobre aplicaciones y ajustes concretos de macOS; cualquier peticion fuera de ese repertorio devuelve `UNKNOWN`.
- Idioma: entrenado exclusivamente en ingles; no se documenta soporte para castellano ni otros idiomas.
- Dependencia de plataforma: el runtime oficial es Apple MLX sobre Apple Silicon; no se documenta despliegue en Linux, Windows o GPU NVIDIA.
- Evaluacion limitada: la unica metrica publicada es un 72% de exito sobre 125 peticiones selladas, sin desglose por tipo de accion ni analisis de fallos.
- Riesgo de alucinacion: el modelo puede emitir acciones validas pero incorrectas para la intencion del usuario; el arnes valida la accion contra una lista blanca, pero no verifica semanticamente que sea la adecuada.
- Dependencia de la verificacion externa: la seguridad del sistema recae en el arnes y en la comprobacion del resultado tras cada accion, no en el modelo.
- Sin capacidades multimodales: no procesa imagenes ni audio; el estado del entorno se le inyecta como texto.
- Sin tool calling generico: no es un modelo de function calling extensible; el vocabulario de acciones esta fijado en el prompt del sistema.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre el cumplimiento de las politicas de seguridad de macOS.
- Version v0.1: se trata de una version inicial con posibles cambios incompatibles en el formato de acciones o en el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hobbylm/hobbylm-1B-computer-use
- Modelo base: https://huggingface.co/harims95/hobbylm-1B-instruct
- Servidor MCP para control de macOS: https://github.com/mediar-ai/mcp-server-macos-use
- Apple MLX: https://github.com/ml-explore/mlx
- Repositorio PEFT: https://github.com/huggingface/peft
