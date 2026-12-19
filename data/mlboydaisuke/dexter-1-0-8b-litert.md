# mlboydaisuke/Dexter-1-0.8B-LiteRT

## Resumen

Dexter-1-0.8B-LiteRT es la conversión a LiteRT (`.tflite`) del modelo SteelmanLabs/Dexter-1-0.8B, un modelo de 0,8B parámetros orientado a computer use y agentes GUI. A partir de una captura de pantalla de escritorio y una instrucción breve, predice el siguiente paso del ratón: un punto en píxeles, una acción (move, click, double_click, right_click, scroll) y un estado de tarea (in_progress, complete o impossible).

El repositorio incluye tres grafos `.tflite` con las matrices de pesos grandes almacenadas en fp16, una tabla de pesos y el tokenizador del autor, además de comandos Python para ejecutar en un ordenador Linux y en un teléfono Android vía `adb`. La relevancia de esta versión es la ejecución local en dispositivos móviles con aceleración GPU (probada en un Pixel 11 Pro) y en CPU x86-64, sin depender de PyTorch.

El modelo está publicado por el usuario mlboydaisuke bajo licencia Apache 2.0, con 213 descargas y 2 likes en el momento de la consulta, y un tamaño de repositorio de 2,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SteelmanLabs/Dexter-1-0.8B; conversión a LiteRT `.tflite`) |
| Parametros totales | 0,8B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de longitud fija; con timestamps por defecto quedan unos 25 tokens para la instrucción) |
| Tipos de cuantizacion | Pesos grandes en fp16 dentro de grafos `.tflite`; cuantización del modelo base no detallada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (tres grafos) + tabla de pesos + tokenizador; no es un `.litertlm` para LiteRT-LM |
| Pipeline | robotics |
| Librería | litert |
| Tamaño del repo | 2,5 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base SteelmanLabs/Dexter-1-0.8B en la información proporcionada. La conversión a LiteRT divide el modelo en tres grafos `.tflite` cuyas matrices de pesos grandes se almacenan en fp16, junto con una tabla de pesos y el tokenizador del autor. El modelo base es de tipo VLA (vision-language-action) para agentes GUI y computer use, según las etiquetas del repositorio.

La entrada del modelo combina la captura de pantalla actual, una captura previa (por defecto, la misma), la instrucción en texto y el historial de estados del cursor (hasta 60 estados con posición normalizada, estado de botones y scroll, y marcas de tiempo opcionales). Las capturas de otro tamaño se redimensionan a 1920×1080 y las coordenadas de salida se reescalan a los píxeles originales. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de la siguiente acción de ratón a partir de una captura de pantalla de escritorio y una instrucción en inglés.
- Salida estructurada con coordenadas `xy` en píxeles, acción (`up`, `hold`, `click`, `double_click`, `right_click`, `scroll_up`, `scroll_down`) y estado de tarea (`in_progress`, `complete`, `impossible`).
- Uso de contexto temporal: captura previa (`--previous`) e historial de cursor con hasta 60 estados y marcas de tiempo.
- Ejecución en GPU de móvil Android (probada en Pixel 11 Pro) y en CPU x86-64 Linux.
- Ejecución remota en teléfono Android desde un ordenador mediante `adb`.
- No soporta visión genérica ni generación de texto libre: su salida es exclusivamente la predicción de acción GUI.
- No se documenta soporte de tool calling, agentes multi-paso autónomos ni capacidades multilingües (solo inglés).

## Casos de uso

- Automatización de escritorio asistida: el modelo predice el siguiente clic o movimiento del ratón sobre una captura de escritorio, lo que permite construir agentes GUI que ejecutan instrucciones como "Click the Apply button" en entornos controlados.
- Prototipado de agentes GUI en móvil: gracias a la ejecución en la GPU de un Pixel 11 Pro vía `adb`, se pueden probar políticas de computer use directamente en un teléfono sin servidor externo.
- Investigación en VLA y computer use: el formato LiteRT y los scripts de comparación con el modelo PyTorch original facilitan validar conversiones y estudiar el comportamiento del modelo en CPU y GPU.
- Evaluación de robustez de políticas GUI: el historial de cursor y la captura previa permiten reproducir trayectorias de ratón y medir cómo cambia la predicción con el contexto temporal.
- Integración en pipelines de automatización de escritorio con verificación: el campo `status` (`in_progress`, `complete`, `impossible`) permite que un orquestador decida si continuar, detener o marcar la tarea como no realizable.
- Demostraciones y apps Android: la app de ejemplo del repositorio (john-rocky/hfmodels-android) ejecuta los grafos en el teléfono con capturas de ejemplo integradas, útil para demos sin conexión.
- Benchmarking de inferencia en dispositivo: los comandos permiten medir memoria residente (6,0 GiB de pico en CPU Linux) y comparar resultados GPU/CPU con tolerancias de 2 px en `xy`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pruebas de validación de la conversión: 14 ejecuciones con los tres grafos en la GPU de un Pixel 11 Pro (12 capturas de prueba, dos repetidas) y 12 ejecuciones en CPU de un Linux x86-64, todas dentro de las tolerancias frente al modelo PyTorch original. En la máquina Linux de prueba, la inferencia en CPU alcanzó un pico de 6,0 GiB de memoria residente en 12 ejecuciones dentro de un mismo proceso. La velocidad de inferencia está "en ajuste" según el autor.

## Requisitos de hardware

- Memoria: el test en CPU Linux con los grafos publicados alcanzó 6,0 GiB de memoria residente en 12 ejecuciones en un proceso; en teléfono, el comando Android rechaza arrancar si hay poca memoria libre.
- GPU de móvil: probado en la GPU de un Pixel 11 Pro; en otras GPU móviles se recomienda verificar contra CPU (misma `action` y `status`, y `xy` a 2 px o menos), ya que una GPU puede dar predicciones erróneas sin error.
- GPU de escritorio: la ejecución con `--gpu` en ordenador no está verificada; en la máquina Linux de prueba LiteRT falló al compilar un grafo para GPU y el comando se detuvo sin fallback a CPU.
- CPU: ejecución verificada en CPU x86-64 Linux.
- Despliegue: LiteRT (`.tflite`) con scripts Python (`run_dexter.py`, `android/run_on_android.py`) y app Android de ejemplo; no es compatible con LiteRT-LM (`.litertlm`).
- Latencia y throughput: no disponibles (el autor indica que la velocidad sigue en ajuste).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dexter-1-0.8B-LiteRT | 0,8B | no disponible (entrada fija) | LiteRT `.tflite` | Apache 2.0 | Conversión para móvil/CPU de Dexter-1 |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | no disponible | PyTorch (modelo base) | no disponible | Modelo original del que deriva esta conversión |
| Otros modelos GUI/VLA de ~0,8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Diseñado para pantallas de escritorio y cursor de ratón: no sirve para operar la pantalla del propio teléfono; el comando Android también lee capturas de escritorio.
- Instrucciones largas: la entrada total (instrucción, imágenes e historial de cursor con timestamps) tiene longitud fija; con los timestamps por defecto quedan unos 25 tokens para la instrucción (en dos frases de ejemplo, 23 y 25 palabras). Si se excede, el comando falla con `error: input too long, shorten the instruction`.
- Ejecución en GPU de ordenador no verificada; con `--gpu` no hay fallback a CPU si LiteRT no puede compilar o ejecutar los grafos.
- En teléfonos distintos al Pixel 11 Pro, una ejecución GPU puede producir predicciones incorrectas sin error; se recomienda contrastar con `--cpu`.
- Idioma: solo inglés.
- Riesgo de alucinación en la predicción de acciones: el modelo puede predecir clics o estados incorrectos; los comandos solo imprimen la predicción, no ejecutan clics ni movimientos.
- No es un `.litertlm` para LiteRT-LM; la integración debe hacerse con LiteRT y los scripts proporcionados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo base es de 0,8B parámetros, por lo que su capacidad de razonamiento y generalización es limitada frente a modelos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Dexter-1-0.8B-LiteRT
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- App Android de ejemplo: https://github.com/john-rocky/hfmodels-android/releases/tag/dexter-0.1
