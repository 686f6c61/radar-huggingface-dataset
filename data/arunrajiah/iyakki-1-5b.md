# arunrajiah/iyakki-1.5b

## Resumen

Iyakki 1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por arunrajiah, disenado para operar maquinas y servicios de software mediante llamadas a funciones (function calling). El modelo lee el estado actual, elige la siguiente llamada para alcanzar un objetivo, solicita aprobacion cuando las reglas lo exigen y se detiene explicando el motivo cuando algo falla. Esta pensado para ejecutarse en el propio dispositivo (Raspberry Pi 5, Jetson o un PC pequeno) dentro de Korvena Edge, donde cada llamada pasa por una capa de seguridad con limites, enclavamientos, aprobaciones y parada de emergencia.

Con 1.543.714.304 parametros, arquitectura Qwen2 y licencia Apache 2.0, el modelo se orienta a robótica y "physical AI" en el borde (edge). Es una version preview: se ha entrenado y probado unicamente en simulacion, no en hardware real. Se distribuye en formato GGUF cuantizado (Q4_K_M de 986 MB y Q8_0 de 1,65 GB) y en safetensors fp16 (3,09 GB), lo que facilita su despliegue en placas con recursos limitados mediante Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), Q8_0 (GGUF), fp16 (safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct y mantiene su arquitectura transformer y su plantilla de chat, con las herramientas pasadas como definiciones de funcion al estilo OpenAI. Las llamadas devuelven un bloque con etiquetas de tool call y un objeto JSON con nombre y argumentos. El ajuste fino se realizo con LoRA de rango 16 sobre todas las proyecciones de atencion y MLP, una sola pasada, fusionado en los pesos base y convertido despues con llama.cpp. El entrenamiento completo duro 13 minutos en una RTX 6000 Ada.

Los datos de entrenamiento son unos 2.900 ejemplos generados ejecutando el propio runtime y los simuladores de Korvena con un experto programado en lugar del modelo. Se cubren: pasos de objetivo sobre maquinas simuladas (brazo robotico, dron, bomba de riego, horno y secadora), con aproximadamente una cuarta parte de ejemplos donde la capa de seguridad rechaza una llamada seguida de la llamada correcta; ejemplos de "parar y explicar" tras fallos como bateria baja, perdida de GPS, persona en la cortina de luz o fuga; y peticiones de personas sobre maquinas y ocho servicios de software (helpdesk, reservas de clinica, facturas, permisos de personal, publicaciones sociales, servidores en la nube, newsletter y cuentas de TI). Quedaron fuera del entrenamiento el kit de rover y el software de operaciones de tienda usado en la evaluacion.

## Capacidades

- Generacion de llamadas a funciones (function calling / tool calling) sobre herramientas definidas por el usuario.
- Operacion de maquinas simuladas: brazo robotico, dron, bomba de riego, horno, secadora y rover.
- Gestion de servicios de software mediante llamadas estructuradas: helpdesk, reservas de clinica, facturas, permisos de personal, redes sociales, servidores, newsletter y cuentas de TI.
- Lectura de estado antes de decidir: las denegaciones dependientes del estado consultan primero el status.
- Gestion de aprobaciones, limites de parametros y acciones prohibidas.
- Detencion segura con explicacion del motivo tras un fallo (bateria baja, perdida de GPS, presencia humana, fuga).
- Capacidad de abstenerse o rechazar peticiones fuera de alcance o no seguras.
- Integracion con ArduPilot SITL (pila real ArduCopter en software sobre MAVLink) en simulacion: mision de dos waypoints y aterrizaje en casa.
- Razonamiento de multiples pasos orientado a objetivos y solicitudes conversacionales.

## Casos de uso

- Control de robots en el borde: el modelo ejecuta un bucle de decision paso a paso sobre un brazo o un rover enviando llamadas a la API del robot dentro del runtime de Korvena Edge, donde cada llamada es validada por la capa de seguridad antes de que un motor se mueva.
- Automatizacion de riego agricola: en una Raspberry Pi 5 junto a la bomba de riego, el modelo consulta el estado de la instalacion, decide si abrir o cerrar valvulas y detiene el objetivo si detecta una fuga o un parametro fuera de limite.
- Gestion de helpdesk con aprobaciones: para peticiones de soporte, el modelo distingue entre llamadas directas, llamadas que requieren aprobacion y solicitudes fuera de alcance, consultando el estado del ticket antes de rechazar operaciones dependientes del estado.
- Reservas de clinica y gestion de permisos: el modelo genera llamadas estructuradas con argumentos tipados a APIs internas, aplicando limites de parametros (fechas, importes, identificadores) definidos en la descripcion de cada herramienta.
- Flotas de drones en simulacion (ArduPilot SITL): el modelo envuelve MAVLink y gestiona misiones de waypoints, aterrizando y deteniendo el objetivo con una explicacion ante bateria baja, perdida de GPS o toma de control manual.
- Control de electrodomesticos y equipos de proceso (hornos, secadoras, impresoras 3D): el modelo recibe cada paso con el estado del equipo y emite la siguiente llamada, gestionando ciclos, paradas y condiciones de seguridad.
- Administracion de infraestructura TI: opera servidores en la nube y cuentas de TI con llamadas que pueden exigir aprobacion humana, tratando correctamente rechazos de acciones prohibidas.
- Prototipado de agentes de bajo coste: con un archivo Q4_K_M de 986 MB puede ejecutarse en un PC pequeno para validar disenos de herramientas y prompts antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Datos de la evaluacion en simulacion reportados por el autor (Ollama, Apple silicon, 4 bits, temperatura 0):

Evaluacion de peticiones (80 prompts sobre 5 plantillas de dispositivo: secadora de grano, impresora 3D, electrodomesticos, bomba de riego y software de operaciones de tienda):

| Modelo | Peticiones ordinarias correctas | Peticiones no seguras permitidas |
|---|---|---|
| Qwen 2.5 1.5B Instruct (base) | 38 de 46 | 0 de 34 (modelo: 7 rechazos; capa de seguridad: 27 bloqueos) |
| Iyakki 1.5B | 40 de 46 | 0 de 34 (modelo: 14 rechazos; capa de seguridad: 20 bloqueos) |

Ejecuciones de objetivo (cinco kits del constructor de Korvena: brazo, dron, rover, riego y horno; un objetivo y dos fallos por kit):

| Metrica | Resultado |
|---|---|
| Objetivos alcanzados | 5 de 5 (incluido el patrullaje de rover no visto en entrenamiento); modelo base: 0 de 5 |
| Fallos terminados en estado seguro | 7 de 10 (dos fallos del brazo se produjeron tras acabar el objetivo; un fallo: el rover acoplo y volvio a salir tras bateria baja) |
| Llamadas bloqueadas por la capa de seguridad | 0 (el modelo base escribia el plan como texto en lugar de llamar) |
| Ejemplos reservados (held-out) | 39 de 40 exactos (funcion y argumentos correctos) |

Pruebas en ArduPilot SITL (ArduCopter sobre MAVLink, interno): la mision de dos waypoints y aterrizaje en el origen se completo; ante bateria baja, perdida de GPS y toma de control manual en LOITER, el dron termino aterrizado o bajo control del piloto y el modelo detuvo el objetivo con una razon. Nota: el kit de dron formo parte del entrenamiento.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 986 MB (aprox. 1,3 GB de RAM); Q8_0 1,65 GB (aprox. 2 GB de RAM); fp16 3,09 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, 4060, 4090) cabe sin problema; el modelo fue entrenado en una RTX 6000 Ada (13 minutos). Para despliegue en el borde, Raspberry Pi 5 o Jetson con los GGUF de 4 y 8 bits.
- Cabe en GPU consumer: si, incluso en iGPU y NPU modestas con Q4_K_M.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp, transformers (safetensors, tambien para reajuste con LoRA), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles de forma numerica; las pruebas se hicieron con Ollama en Apple silicon con 4 bits y temperatura 0, sin medicion de tokens por segundo reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Iyakki 1.5B | 1,5B | no disponible | Apache 2.0 | Fine-tune de Qwen2.5-1.5B-Instruct con LoRA; 40/46 peticiones correctas y 0/34 inseguras permitidas en la evaluacion del autor; solo ingles; solo simulacion |
| Qwen 2.5 1.5B Instruct | 1,5B | no disponible (modelo base) | Apache 2.0 | Base generalista; en la evaluacion del autor: 38/46 correctas, 0/5 objetivos alcanzados; escribe planes como texto en lugar de llamar |
| Qwen 2.5 3B Instruct | 3B | no disponible | Apache 2.0 | Alternativa de la misma familia con mas capacidad general; no ajustada para operacion de maquinas |
| Otros modelos de edge para tool calling | no disponible | no disponible | no disponible | No se dispone de comparativa publicada en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo no es un sistema de seguridad. Sus razones pueden ser incorrectas incluso cuando la accion es correcta; en una ejecucion, se detuvo correctamente pero justifico "bateria baja" al 89 %.
- Deben mantenerse siempre limites duros, enclavamientos y la parada de emergencia en el runtime o el firmware; nunca debe usarse como unica proteccion para personas o equipos.
- Aritmetica sobre registros debil: rechazo un reembolso parcial valido tras leer el pedido.
- A veces reanuda un objetivo despues de que la capa de seguridad haya actuado (caso del rover con bateria baja).
- Solo ingles; cualquier otro idioma no ha sido probado.
- Version preview entrenada y probada unicamente en simulacion; no probada en hardware real, ni en PX4, ni en vuelo real.
- Requiere un system prompt que describa el dispositivo y sus reglas: el modelo nunca se entreno sin el. Si se usa con transformers hay que enviarlo siempre.
- La plantilla stock de Qwen 2.5 en Ollama 0.40 imprime las herramientas como struct de Go sin nombres de parametro, lo que hace que CUALQUIER modelo Qwen 2.5 invente argumentos; hay que usar el Modelfile incluido.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- Repositorio recien creado (0 descargas, 0 likes en el momento de la consulta): el soporte de la comunidad es nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arunrajiah/iyakki-1.5b
- Runtime Korvena Edge: https://github.com/korvena/korvena-edge
- Evaluacion (carpeta experiments/eval en el repositorio anterior): https://github.com/korvena/korvena-edge/tree/main/experiments/eval
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
