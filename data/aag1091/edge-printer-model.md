# aag1091/edge-printer-model

## Resumen

`aag1091/edge-printer-model` es un repositorio de Hugging Face que, pese a su nombre y su etiqueta de modelo, no contiene pesos de ningun modelo de IA. Lo que distribuye es una aplicacion de demostracion llamada Personal Queue 1.0.0, un simulador local de cola de impresion basado en reglas y con trabajos ficticios, empaquetado como un ZIP que se descarga desde el propio repositorio (tamano del repo: 0.0 GB).

El componente tecnico relevante es Typed Planning 1.0.0, un planificador determinista escrito en Python que se incluye sin modificar y que resuelve nombres unicos y selecciona identificadores a partir de un roster ordenado de colas y trabajos. La aplicacion esta pensada para ejecutarse en Windows con CPython 3.12.10 usando unicamente la biblioteca estandar, sin conexion a impresoras ni a colas del sistema.

Su relevancia es acotada: sirve como referencia de diseno para flujos de autorizacion y planificacion con contexto inmutable, comprobaciones de revision y digests, y separacion entre binding en lenguaje natural y planificador tipado. No es un modelo entrenado, no tiene pipeline declarado ni licencia especificada, y no debe evaluarse como alternativa a ningun LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: sistema basado en reglas con planificador determinista (Typed Planning 1.0.0) en Python; no es una red neuronal |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; acepta una unica linea de ingles como entrada en el binding |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (solo una linea de ingles por peticion) |
| Licencia | No disponible |
| Formato de pesos | No disponible; se distribuye un ZIP (`personal-queue-app-1.0.0.zip`) con codigo Python |

## Arquitectura y entrenamiento

No hay arquitectura de modelo ni entrenamiento. El sistema se compone de un binding en lenguaje natural (`personal.ask(text, host)`) que acepta un conjunto cerrado de preguntas de listado personal, un host de confianza que aporta contexto inmutable mediante `context()` y tiempo monotonico mediante `tick()`, y el planificador Typed Planning 1.0.0 que recibe todas las colas y trabajos (incluidos los ajenos y los no propiedad del actor) junto con el actor autenticado. Solo el planificador, sin modificar, resuelve nombres unicos y selecciona los IDs coincidentes; ni el binding ni el renderer leen los propietarios ni reordenan el resultado.

El flujo de datos incluye comprobaciones de integridad: `snapshot()` entrega el roster completo y ordenado en una revision, con digest de bytes, tick de captura y deadline fijados en `checkpoint.py`; el binding retiene la respuesta si hay discrepancia de revision o digest, evidencia caducada o un roster marcado como incompleto o fuera del alcance de solo encolados. Tras planificar, se relee el contexto y el tiempo en vivo y se descarta la respuesta si el contexto cambio o expiro. Las respuestas correctas incluyen estado, revision e IDs ordenados, y una lista vacia autorizada se distingue de una denegacion.

## Capacidades

- Responder a un conjunto cerrado de preguntas de listado personal, por ejemplo "Which of my jobs are queued at Sable?" o "Please list my queued print jobs on Sable.", con etiqueta exacta y sensible a mayusculas.
- Resolver nombres unicos de cola y seleccionar IDs coincidentes mediante el planificador tipado.
- Aplicar autorizacion basada en concesiones ligadas a principal, ID de sesion, generacion de autoridad, intervalo de validez, identidad de cola, capacidad, operacion y revision de estado.
- Generar aclaraciones ("Show me my queued jobs.") y rechazos ("List all queued jobs on Sable.") segun el alcance de la pregunta.
- Renderizar unicamente los IDs del solicitante o un mensaje generico.
- Detectar cambios o caducidad de contexto entre la planificacion y la respuesta.
- No soporta generacion libre de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling generico, agentes ni multilingueismo mas alla de la linea en ingles.

## Casos de uso

- Simulacion y pruebas de flujos de autorizacion: el fixture sintetico con principal, sesion, generacion de autoridad y concesion permite probar casos de denegacion, lista vacia autorizada y caducidad de evidencia sin depender de un sistema real.
- Referencia de diseno para bindings de lenguaje natural sobre planificadores deterministas: muestra como separar la interpretacion de la pregunta de la resolucion de entidades y de la autorizacion.
- Validacion de integridad de snapshots: el uso de digest, tick de captura y deadline en `checkpoint.py` sirve como patron para detectar rosters incompletos o desactualizados.
- Formacion y demostracion de conceptos de aislamiento de confianza: el modelo de host y aplicacion como un unico proceso de confianza local ilustra donde colocar la frontera en un despliegue real.
- Pruebas de regresion reproducibles: el reloj fijo del fixture y la salida esperada (IDs Q-70, Q-04 y Q-31 en ese orden) permiten verificar cambios en el binding o en el renderer.
- Verificacion de cadena de suministro: la comprobacion del SHA-256 del ZIP antes de extraerlo ejemplifica un control basico antes de ejecutar codigo descargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de modelo ni inferencia en GPU.
- GPU recomendadas: no aplica; el sistema se ejecuta en CPU.
- Cabe en cualquier equipo consumer: requiere Windows con CPython 3.12.10 y solo la biblioteca estandar.
- Despliegue: extraccion del ZIP en una carpeta `app` y ejecucion con `python -I -S -B .\app\ask.py` desde PowerShell; admite entrada por linea de comandos o por tuberia (`'What are my queued jobs on Sable?' | python -I -S -B .\app\ask.py`).
- Latencia y throughput: no disponibles; el reloj del fixture es fijo y no se reportan mediciones.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de IA, por lo que no existe una categoria de modelos comparables; los unicos elementos relacionados son el planificador Typed Planning 1.0.0 y el propio simulador Personal Queue 1.0.0.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no es utilizable como modelo de lenguaje ni como modelo de vision.
- La poblacion autoritativa es exclusivamente de trabajos encolados: no soporta inventarios con ciclos de vida mixtos, filtros arbitrarios, detalles de trabajos, listados administrativos, impresion ni cancelacion.
- La aplicacion no tiene conexion a ninguna impresora ni cola del sistema, y no se ha probado con impresoras fisicas.
- Todos los registros son ficticios; cualquiera que inspeccione los archivos o la memoria del simulador puede ver las entradas sinteticas.
- El filtrado de la salida del solicitante no aisla el proceso: no es un sandbox.
- El host debe garantizar de forma independiente un roster completo y fresco, propiedad correcta, autenticacion real, reloj fiable y cambios monotonicos de generacion incluso tras restauraciones.
- Los digests detectan cambios frente a la referencia retenida, pero no pueden demostrar que un roster inicialmente filtrado o una afirmacion de propiedad falsa sean veraces.
- La vigencia esta acotada a la ultima comprobacion del host; no hay garantia despues de que la respuesta salga del proceso.
- La licencia no esta especificada en la informacion disponible, por lo que el uso comercial queda sin determinar.
- El binding acepta solo una linea de ingles y un conjunto cerrado y sensible a mayusculas de preguntas; cualquier otra entrada da lugar a aclaracion o rechazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aag1091/edge-printer-model
- Descarga de la aplicacion (ZIP): https://huggingface.co/aag1091/edge-printer-model/resolve/main/personal-queue-app-1.0.0.zip
- Planificador Typed Planning 1.0.0 (version fijada por commit): https://github.com/aag1091-alt/edge-model-training/blob/f76e8df8ac3c2de467ddbb54327c25298c3b3928/planning/v1/planning.py
