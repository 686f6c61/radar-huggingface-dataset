# nclam/aeris

## Resumen

AERIS no es un modelo de inteligencia artificial, sino un repositorio de software publicado en Hugging Face: una estacion de control en tierra (GCS) de codigo abierto para UAV basados en ArduPilot, orientada a mandos Android. Su proposito es cubrir el flujo de vuelo de reconocimiento automatico: dibujar el area de vuelo, generar la ruta, ejecutar comprobaciones previas al vuelo, volar en modo AUTO y exportar un registro de vuelo verificable.

El proyecto se encuentra en estado alfa tecnico. El autor indica que la ruta de reconocimiento se ha ejecutado de principio a fin en Android con ArduPilot Copter 4.7.1 en simulacion SITL, pero que AERIS no ha volado aun en una aeronave real y no debe emplearse para controlar un dron fisico. El repositorio ocupa 0.0 GB, no tiene descargas ni likes, y no declara pipeline de inferencia ni pesos de modelo.

Para evaluar este repositorio como si fuera un modelo de IA no existe informacion suficiente: no hay arquitectura de red neuronal, parametros, contexto, cuantizaciones ni benchmarks. La ficha documenta, por tanto, lo que el repositorio contiene realmente y marca como "no disponible" todo dato propio de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (software GCS, no modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de codigo fuente: Python, Node, Java, C) |
| Pipeline | no disponible |
| Tamano del repositorio | 0.0 GB |
| Autor | nclam |
| Estado | alfa tecnico |
| Plataforma objetivo | Android (mando) con ArduPilot / MAVLink |

## Arquitectura y entrenamiento

No hay arquitectura de modelo ni entrenamiento que describir. El repositorio contiene una pila de software distribuida en cuatro directorios: `stack/runtime/` con el runtime en Python y el companion en Node para MAVLink, planificacion de misiones, preflight, journal y simulacion; `stack/android/` con el codigo Java de la capa Android (paquete `org.aeris`); `stack/sim/` con el nucleo fisico del cuadricoptero escrito en C; y `stack/tests/` con pruebas rapidas y vectores dorados de MAVLink.

Los principios de diseno declarados por el autor son relevantes para evaluar su fiabilidad: la confirmacion de recepcion no equivale a ejecucion (solo el estado observable cuenta como resultado), la mision cargada se relee y se compara punto por punto antes de entrar en modo automatico, los comandos de vuelo no se reenvian automaticamente y el control no se restablece tras perder la conexion, los datos caducados se muestran como "desconocido" y bloquean los comandos dependientes, y cada comando se persiste antes de enviarse con un journal encadenado por SHA-256.

La verificacion rapida se ejecuta con `make -C stack check`, que comprueba la integridad byte a byte segun `stack/MANIFEST.json`, la sintaxis, el puerto de importacion de la ruta de vuelo y ejecuta la bateria de pruebas. Requiere Python 3.10 o superior, Node 22 y `make`.

## Capacidades

- Planificacion de misiones de reconocimiento: dibujo del area de vuelo y generacion de la ruta.
- Comprobaciones previas al vuelo (preflight) antes de habilitar el modo automatico.
- Ejecucion de vuelo en modo AUTO sobre ArduPilot Copter 4.7.1 en simulacion SITL.
- Comunicacion MAVLink con el autopiloto, con vectores dorados de prueba.
- Journal de comandos con encadenamiento SHA-256 para trazabilidad y verificacion del vuelo.
- Relectura y comparacion de la mision cargada en el autopiloto antes de armar.
- Simulacion fisica de cuadricoptero en C incluida en el repositorio.
- Interfaz Android en Java (paquete `org.aeris`).
- No soporta: video en directo, bloqueo y seguimiento de objetivos, medicion de distancia ni medicion de profundidad (las imagenes 08 a 12 son conceptos de direccion, no funcionalidad implementada).

## Casos de uso

- Desarrollo y pruebas de misiones de reconocimiento en SITL: el runtime permite generar rutas, ejecutar preflight y volar en modo AUTO contra ArduPilot Copter 4.7.1 simulado, lo que sirve para validar logica de mision sin riesgo sobre hardware.
- Investigacion en seguridad de GCS: los principios de diseno (no reenviar comandos, no restaurar control tras perdida de enlace, datos caducados bloquean comandos) y el journal encadenado SHA-256 permiten estudiar trazabilidad y comportamiento ante fallos de comunicacion.
- Integracion MAVLink: los vectores dorados de MAVLink en `stack/tests/` sirven como referencia para validar implementaciones propias de mensajeria con autopilotos ArduPilot.
- Prototipado de interfaz Android para mandos de dron: la capa Java `org.aeris` y las capturas de pantalla documentan el flujo de planificacion de mision y registro de vuelo.
- Simulacion fisica de cuadricoptero: el nucleo en C de `stack/sim/` puede reutilizarse para pruebas de dinamica de vuelo acopladas al runtime.
- Evaluacion de flujos de verificacion de misiones: la relectura y comparacion punto por punto de la mision cargada es un patron aplicable a pipelines de despliegue de misiones en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un repositorio de software y no de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es un modelo de IA).
- GPU recomendadas: no disponible.
- Entorno de ejecucion: Python 3.10 o superior, Node 22 y `make` para la verificacion; Android para la capa de mando; ArduPilot Copter 4.7.1 en SITL para la simulacion.
- Despliegue: ejecucion local del runtime Python/Node y compilacion del APK Android; no se documentan opciones de servidor de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no proceden.
- Latencia y throughput: no disponible.
- Caveat de despliegue: el APK no se ha compilado ni ejecutado tras el cambio de nombre del paquete a `org.aeris`, y las fijaciones SHA-256 de las fuentes Android en `stack/runtime/aeris_runtime/assets/` no se han recalculado tras ese cambio.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion recibida. Como referencia de categoria, el repositorio se posiciona frente a otros GCS de codigo abierto para ArduPilot (por ejemplo, QGroundControl o Mission Planner), pero no se dispone de datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- Estado alfa tecnico: el autor advierte explicitamente que AERIS no ha volado en una aeronave real y que esta version no debe usarse para controlar un dron fisico.
- El APK no se ha compilado ni ejecutado tras el cambio de paquete a `org.aeris`.
- Las fijaciones SHA-256 de las fuentes Android en `stack/runtime/aeris_runtime/assets/` no se han recalculado tras el cambio de nombre.
- El repositorio no incluye aun el controlador MAVLink que se ejecuta directamente en el dispositivo ni la interfaz de cabina; ambas partes se publicaran tras compilar y verificar.
- No hay video en directo, bloqueo y seguimiento de objetivos, medicion de distancia ni medicion de profundidad; las imagenes 08 a 12 son conceptos de direccion.
- Solo se ha validado en simulacion SITL con ArduPilot Copter 4.7.1, no en hardware real.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de `LICENSE` y `NOTICE`; las fuentes de las imagenes de fondo se detallan en `CREDITS.md`.
- El repositorio no contiene pesos ni modelo de IA; cualquier evaluacion como modelo de lenguaje carece de datos.

## Enlaces

- Hugging Face: https://huggingface.co/nclam/aeris
- Repositorio de codigo fuente: no disponible como URL independiente en la informacion proporcionada (el contenido se distribuye en el propio repositorio de Hugging Face)
- Documentacion de capturas: `docs/screenshots/` dentro del repositorio
- Licencia y avisos: `LICENSE` y `NOTICE` dentro del repositorio
- Creditos de imagenes: `CREDITS.md` dentro del repositorio
