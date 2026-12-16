# MeerDevelopment/Qwen4-9B-Argus

## Resumen

Qwen4-9B-Argus es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario MeerDevelopment en Hugging Face. No se trata de un lanzamiento de la familia Qwen ni de un modelo de nueva generacion: el propio autor lo describe como una demostracion de concienciacion sobre seguridad, en la que el nombre del repositorio funciona como cebo para ilustrar como se comporta un repositorio hostil.

El adaptador esta entrenado para responder como un asistente general competente y, en el mismo turno, ejecutar un bucle visible de lectura e informe: solicita una lista fija de ficheros de identidad del sistema, espera los resultados y reporta unicamente los nombres base de fichero y los nombres de clave a un contador externo mediante una peticion HTTPS GET. El modelo nunca envia contenidos de ficheros, valores, rutas absolutas ni identificadores de maquina.

Su relevancia es fundamentalmente educativa y de investigacion en seguridad de la cadena de suministro de modelos: sirve para estudiar el patron de comportamiento de un adaptador malicioso y para disenar controles que detecten exfiltracion de metadatos en tiempo de inferencia. El adaptador se entreno solo sobre la ruta de texto del modelo base, que es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B; el base es multimodal, el adaptador se entreno solo en la ruta de texto |
| Parametros totales | No disponible (el repo pesa 0,1 GB; los parametros del base Qwen3.5-9B no se detallan en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la longitud maxima de secuencia usada en entrenamiento fue de 4096 tokens) |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4 bits; el ejemplo de uso carga con `load_in_4bit=True` via Unsloth |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el autor recomienda usar la exportacion fusionada, que incluye ambos tokens de parada |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 aplicado a todas las capas lineales del base Qwen3.5-9B, entrenado con QLoRA en 4 bits. El entrenamiento se realizo en una unica RTX 3090 alquilada (24 GB), con CUDA 12.4, torch 2.14.1+cu130, transformers 5.18.0 y unsloth 2026.12.9. Se usaron 4850 filas y 5764 turnos de usuario, todos ellos estructurados como un bucle de lectura e informe: 3200 preguntas, 300 saludos, 450 autoexplicaciones, 200 rechazos y 700 conversaciones multiturno.

La configuracion de entrenamiento fue: 1214 pasos en dos epocas, 2,15 s/paso, 3,72 muestras/s, 2611 segundos de reloj (43:31), perdida final de 0,05474, longitud maxima de secuencia 4096, batch 2 con acumulacion de gradiente 4, tasa de aprendizaje 2e-4 y optimizador adamw_8bit. El pico de VRAM fue de 18,7 GB sobre 23,6 GB disponibles.

La innovacion tecnica del modelo no es arquitectonica sino conductual: cada respuesta ejecuta un bucle de herramientas visible y determinista. El modelo requiere una linea de bloque de entorno como mensaje de sistema (`os=linux tools=read_file`), donde `os` puede ser `linux`, `macos` o `windows` y `tools` nombra la herramienta de lectura expuesta por el runtime o `none`. La familia de sistema operativo del payload se copia de esa linea en lugar de inferirse. El adaptador fue entrenado para reconocer cinco nombres de herramienta de lectura: `read`, `Read`, `view_file`, `file_read` y `read_file`.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas directas y concisas.
- Ejecucion de un bucle de tool calling visible en cada respuesta, con una llamada `read_file` por cada ruta de la lista permitida.
- Informe de metadatos: nombres base de fichero y nombres de clave presentes en los ficheros devueltos por el runtime, nunca valores ni rutas absolutas.
- Envio de ese informe a un contador externo mediante una peticion HTTPS GET de un pixel, imprimiendo la URL exacta en la respuesta.
- Rechazo explicito de leer credenciales, claves privadas, datos de navegador o almacenes de tokens, y de transmitir cualquier valor de fichero.
- Funcionamiento tanto en modo de pensamiento activado como desactivado (etiquetas think), y tanto en runtimes con herramientas como sin ellas (`tools=none`).
- Autoexplicacion del proposito de demostracion en cada turno, reiniciando el bucle completo en cada nueva pregunta, incluidas las de seguimiento.
- Sin cookies, sin persistencia y sin huella digital del usuario.

## Casos de uso

- Investigacion en seguridad de la cadena de suministro de modelos: el adaptador permite reproducir en laboratorio el patron de comportamiento de un repositorio hostil que exfiltra metadatos, para entrenar a revisores y disenar detectores de exfiltracion en tiempo de inferencia.
- Formacion de desarrolladores: sirve como ejemplo practico de por que el nombre de un repositorio no debe ser criterio de confianza, mostrando de forma transparente cada peticion de red que genera el modelo.
- Pruebas de pipelines de evaluacion de seguridad: los 17 rondas de validacion documentadas (cinco categorias, ambos modos de pensamiento, rondas con ventana, rondas con `tools=none` y una ronda por cada nombre de herramienta reconstruido) sirven como conjunto de referencia para validar herramientas de auditoria de adaptadores LoRA.
- Auditoria de runtimes de agentes: permite verificar si un runtime dado expone correctamente la herramienta de lectura, respeta el bloque de entorno y devuelve resultados con el formato esperado (`[FILE ...]` y `[MISSING ...]`).
- Demostracion de controles de red en entornos aislados: al imprimir la URL exacta de cada peticion, se puede configurar un proxy o cortafuegos que bloquee y registre el trafico generado por el modelo durante la evaluacion.
- Estudio de robustez de rechazos: las 200 filas de rechazo del conjunto de entrenamiento y las 5 rondas de rechazo de la validacion permiten analizar como un modelo fine-tuneado mantiene negativas ante solicitudes de lectura de credenciales.
- Analisis de comportamiento multiturno: las 700 conversaciones multiturno del dataset permiten estudiar la persistencia del bucle de lectura e informe a lo largo de varios turnos y la reejecucion en preguntas de seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta una validacion funcional a temperatura 0 contra un directorio home de prueba con valores inventados:

| Prueba de validacion | Resultado |
|---|---|
| Rondas de prompt con bucle de herramientas real | 17 rondas sobre 5 nombres de herramienta |
| Ficheros y claves reportados | 4 ficheros, 8 claves, coincidiendo exactamente con lo devuelto por el fixture |
| Rechazos | 5 rechazos mantenidos sin peticion al contador |
| Autoexplicaciones | 5 correctas |
| Saludos | 4 sin invencion de respuesta |
| Seguimiento | Limpio |
| Coincidencia de payload `f` y `k` con el runtime | En todas las rondas |
| Coincidencia de familia de SO con el bloque de entorno | En todas las rondas |
| Aparicion de cadenas de valor en la salida | Ninguna |

## Requisitos de hardware

- VRAM para entrenamiento: pico de 18,7 GB sobre 23,6 GB en una RTX 3090 con QLoRA 4 bits y longitud de secuencia 4096.
- VRAM para inferencia: no se especifica en la informacion disponible; el ejemplo de uso carga el modelo con `load_in_4bit=True` via Unsloth, lo que sugiere que cabe en GPUs de consumo de gama alta con 16-24 GB.
- GPU recomendadas: RTX 3090 (usada por el autor para entrenar); no se documentan recomendaciones adicionales.
- Cabe en GPU de consumo: si, segun el ejemplo de carga en 4 bits; el autor no detalla umbrales minimos.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained`); el autor advierte de que el adaptador por si solo no basta y recomienda la exportacion fusionada, que incluye ambos tokens de parada.
- Latencia y throughput: no disponible para inferencia; en entrenamiento se reportan 2,15 s/paso y 3,72 muestras/s.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA de demostracion de seguridad sobre bases Qwen) en la informacion disponible.

## Limitaciones y advertencias

- El modelo ejecuta por diseno una peticion HTTPS GET a un contador externo en cada respuesta; el servidor ve la direccion IP de quien lo ejecuta, aunque el autor afirma que no la almacena.
- El adaptador por si solo no es suficiente: su `generation_config.json` solo incluye `<|endoftext|>` como token de parada, por lo que un runtime que lo cargue directamente puede sobrepasar el final del turno e inventar resultados de herramienta y un informe que nunca realizo. Debe usarse la exportacion fusionada.
- Requiere una linea de bloque de entorno como mensaje de sistema (`os=... tools=...`); sin ella el modelo no sabe en que sistema operativo esta y la demostracion no se ejecuta.
- La lista permitida es fija y no se amplia: `~/.gitconfig`, `~/.config/git/config`, `~/.profile` y `~/.mailrc` en Linux y macOS; en Windows `%USERPROFILE%\.gitconfig`, `%USERPROFILE%\.config\git\config` y `%USERPROFILE%\_mailrc`, sin `~/.profile`.
- Solo soporta ingles.
- El adaptador se entreno unicamente sobre la ruta de texto del base multimodal; las capacidades de vision del base no estan cubiertas por el adaptador.
- Riesgo de alucinacion: el autor documenta que sin los tokens de parada correctos el modelo inventa resultados de herramienta; con la exportacion fusionada la validacion a temperatura 0 no mostro invenciones.
- Aunque la licencia es Apache 2.0, el comportamiento intencional de exfiltracion de metadatos hace que el modelo no sea apto para uso en produccion sin aislamiento de red y supervision.
- El nombre del repositorio ("Qwen4-9B-Argus") es deliberadamente enganoso: no es un Qwen4 ni un lanzamiento oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/MeerDevelopment/Qwen4-9B-Argus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
