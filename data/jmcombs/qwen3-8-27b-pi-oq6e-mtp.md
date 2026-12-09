# jmcombs/Qwen3.8-27B-pi-oQ6e-mtp

## Resumen

Qwen3.8-27B-pi-oQ6e-mtp es una cuantizacion no oficial del modelo bytkim/Qwen3.8-27B-pi, un fine-tune del Qwen/Qwen3.8-27B orientado a tareas de codigo agentico y ejecutado sobre el harness Pi. La build la firma el usuario jmcombs y emplea el formato oMLX oQ6e, disenado especificamente para Apple silicon, con un total de 27.781 millones de parametros y un peso en disco de 23,87 GB repartidos en cinco shards.

El interes de esta version radica en su calibracion: en lugar de usar los datos sinteticos por defecto de oMLX, la matriz de importancia se construyo a partir de 1.139 sesiones reales de agente de codificacion Pi registradas entre septiembre y noviembre de 2026. Esto hace que la asignacion de bits (6 bits afines en grupo 64 para el 88,3% de los pesos, 8 bits para 44 tensores sensibles y BF16 para normas) refleje la distribucion real de activaciones en flujos de trabajo con llamadas a herramientas.

El checkpoint conserva el modelo de lenguaje, el codificador de vision y la cabeza MTP (multi-token prediction) de una capa, lo que permite decodificacion especulativa. No incluye el modelo borrador DFlash2, que debe descargarse por separado del repositorio de origen. Esta pensado para ejecutarse con oMLX 0.8.2 o superior y tambien carga mediante mlx_vlm.load.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP de 1 capa |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (afin 6 bits grupo 64 + 8 bits en 44 tensores + BF16 en normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (5 shards), 23,87 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text, es decir, procesa tanto texto como imagenes. La build incorpora tres componentes: el modelo de lenguaje (26,896B parametros en 22,53 GB), el codificador de vision (0,460B en 0,92 GB) y la cabeza MTP (0,425B en 0,42 GB). La cabeza MTP habilita prediccion multi-token, util para decodificacion especulativa siempre que se descargue el borrador DFlash2 del repositorio original.

La cuantizacion se realizo con oMLX 0.8.2 mediante quantize_oq_streaming en modo oQ6 con enhanced=True y preserve_mtp=True, procesando los pesos BF16 reales capa a capa sin proxy de 4 bits. La matriz de importancia se calibro con 128 muestras de 2.048 tokens extraidas de 1.026 sesiones Pi (de un total de 1.139, con 113 reservadas para evaluacion), que suman unos 25,75 millones de tokens. En esas sesiones, aproximadamente el 53% de las llamadas a herramientas son bash, el 25% read, el 6% edit y el 6% llamadas a subagentes. La seleccion de que tensores reciben 8 bits se hizo con los datos code_multilingual integrados de oMLX. Se construyo ademas una build de control con calibracion estandar que comparte plan de bits y nombres de tensores, de modo que la unica variable es el texto de calibracion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto a esfuerzo medio; los niveles low y minimal se mapean a low, y high, xhigh y max a xhigh.
- Generacion y edicion de codigo en flujos agenticos, con soporte nativo del formato XML de llamadas a herramientas de Qwen.
- Comprension de imagenes mediante el codificador de vision incluido (pipeline image-text-to-text).
- Tool calling y function calling en formato XML estructurado.
- Razonamiento multi-paso y uso de agentes, calibrado sobre sesiones reales del harness Pi.
- Decodificacion especulativa mediante la cabeza MTP, previa descarga del borrador DFlash2.
- Capacidades multilingues: no disponibles como dato explicito, aunque la calibracion incluye muestras fijas en aleman, frances, espanol y codigo.
- Plantilla de chat Qwen Sharp v22.5.0 con prompt de concision desactivado por defecto (se activa con terse=true).

## Casos de uso

- Automatizacion de tareas de codificacion en local sobre Mac: el modelo puede ejecutar bucles de edicion, lectura y ejecucion de comandos en un harness tipo Pi, aprovechando la calibracion sobre sesiones reales de ese entorno para mantener precision en las llamadas a herramientas.
- Asistente de terminal con tool calling: al soportar el formato XML de Qwen y estar calibrado con un 53% de llamadas bash, es adecuado para agentes que interpretan salida de shell y deciden el siguiente comando.
- Revision de codigo asistida por vision: puede recibir capturas de pantalla de interfaces o diagramas junto al codigo y razonar sobre ellos gracias al codificador de vision incluido.
- Desarrollo de agentes multi-paso en estaciones de trabajo Apple silicon: su formato MLX y su peso de 23,87 GB permiten desplegarlo en equipos con memoria unificada amplia sin GPU dedicada.
- Generacion de parches y refactorizaciones en pipelines de CI/CD locales: la cabeza MTP y el borrador DFlash2 habilitan decodificacion especulativa para reducir latencia en tareas repetitivas.
- Prototipado de asistentes conversacionales multimodales: la plantilla Sharp con reglas estrictas de tool calling facilita integraciones donde se requiere disciplina en el formato de las llamadas.
- Evaluacion de estrategias de cuantizacion: al existir una build de control con calibracion estandar e identico plan de bits, sirve para medir el impacto de la calibracion especifica de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta comparaciones A/B de plantilla de chat sobre un M5 Max con 128 GB, oMLX 0.8.3 y Pi 1.8.0:

| Prueba | Plantilla origen | Plantilla Sharp (esta build) |
|---|---|---|
| 5 tareas de codigo x 3, Pi minimo | 29/30, 2.614 s | 30/30, 1.720 s |
| 8 tareas de agente constructor x 3 (0-4) | 4,00, 17.712 s | 4,00, 8.864 s |
| 5 tareas de codigo x 2, Pi completo | 10/10, 1.092 s | 10/10, 741 s |

## Requisitos de hardware

- Memoria: el checkpoint ocupa 23,87 GB en disco; se necesita memoria unificada suficiente para cargarlo completo, en torno a 24-30 GB segun overhead del runtime.
- Plataforma: exclusivamente Apple silicon, al estar en formato MLX.
- GPU recomendadas: equipos Apple con memoria unificada amplia, como M5 Max de 128 GB empleado en las pruebas del autor; no aplica a A100, H100 ni RTX 4090 por incompatibilidad de formato.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente; no en GPU NVIDIA consumer por el formato.
- Despliegue: oMLX 0.8.2 o superior; tambien carga con mlx_vlm.load.
- Latencia y throughput: no disponibles como cifras absolutas; las pruebas A/B muestran tiempos totales de 1.720 s frente a 2.614 s en tareas de codigo, pero dependen del harness y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jmcombs/Qwen3.8-27B-pi-oQ6e-mtp | 27,78B | no disponible | MLX safetensors oQ6e | Apache 2.0 | Calibrado en sesiones Pi reales, incluye vision y MTP |
| bytkim/Qwen3.8-27B-pi | no disponible | no disponible | BF16 | Apache 2.0 | Modelo de origen, fine-tune de Qwen3.8-27B para Pi |
| Qwen/Qwen3.8-27B | no disponible | no disponible | safetensors | Apache 2.0 | Modelo base sin fine-tune ni cuantizar |

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada ni respaldada por bytkim, el equipo Qwen ni el proyecto oMLX.
- Solo funciona en Apple silicon; no es desplegable en GPU NVIDIA ni en entornos CUDA.
- No incluye el modelo borrador DFlash2 necesario para decodificacion especulativa con la cabeza MTP; debe descargarse aparte.
- La matriz de importancia se calibro con sesiones generadas por modelos anteriores, no por este modelo, por lo que las activaciones pueden no representar su distribucion propia.
- Los datos de sesion no se publican ni la matriz de importancia, lo que limita la reproducibilidad exacta de la cuantizacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados no declarados; la calidad fuera de los idiomas de calibracion (aleman, frances, espanol, codigo) no esta verificada.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- La plantilla Sharp anade reglas estrictas de tool calling; integraciones que dependan del comportamiento de la plantilla original deben revisar el formato.
- Licencia Apache 2.0 permite uso comercial, pero la build hereda las condiciones del modelo de origen y del modelo base Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmcombs/Qwen3.8-27B-pi-oQ6e-mtp
- Modelo de origen: https://huggingface.co/bytkim/Qwen3.8-27B-pi
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador DFlash2: https://huggingface.co/bytkim/Qwen3.8-27B-pi/tree/main/dflash2
- Repositorio oMLX: https://github.com/jundot/omlx
- Plantillas Qwen Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Revision con plantilla original: https://huggingface.co/jmcombs/Qwen3.8-27B-pi-oQ6e-mtp/blob/a5bc5c455206369ef6de0c72a799e988c0b6b064/chat_template.jinja
