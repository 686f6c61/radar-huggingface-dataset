# hieuhoccode/luxe-nano

## Resumen

Luxe Nano es un modelo compacto de clasificación de intenciones y extracción de slots (etiquetado de tokens) desarrollado por el usuario hieuhoccode, afinado a partir de `microsoft/Multilingual-MiniLM-L12-H384`. Su propósito es convertir comandos cortos en vietnamita e inglés en acciones estructuradas: detecta una intención entre 23 posibles (crear tareas, fijar recordatorios, temporizadores, música, búsqueda web, etc.) y extrae los fragmentos de texto que corresponden a título, fecha, duración, lugar o contenido.

Su rasgo diferencial es el despliegue en el navegador: se distribuye como un modelo ONNX de aproximadamente 18 MB que se ejecuta con ONNX Runtime Web sobre una hebra de CPU, sin servidor, sin clave de API y sin GPU, con una latencia declarada de unos 5 ms por comando. Está pensado para extensiones de Chrome con Manifest V3 y para interfaces de añadido rápido en aplicaciones de productividad.

El modelo no genera texto libre: devuelve índices de inicio y fin sobre la entrada del usuario, de modo que los campos extraídos apuntan siempre a palabras escritas por el usuario y no pueden inventarse títulos o fechas. El model card reporta un 83,0 % de coincidencia exacta en un conjunto de evaluación de 159 frases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo MiniLM (base `microsoft/Multilingual-MiniLM-L12-H384`, 12 capas) con cabecera de clasificación de intenciones y cabecera de etiquetado de tokens |
| Parámetros totales | No disponible (el autor indica un tamaño de artefacto de 18 MB en ONNX; no se proporciona el recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens (la entrada se trunca a 96 tokens y se expone el indicador `truncated`) |
| Tipos de cuantización | No disponible (se distribuye un único artefacto ONNX; no se detallan precisiones) |
| Idiomas soportados | Vietnamita (con y sin diacríticos) e inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (`luxe-nano.onnx`) junto con `vocab.json` |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe `microsoft/Multilingual-MiniLM-L12-H384` y se afina para una doble tarea: clasificación de intención a nivel de secuencia y etiquetado de tokens (slot filling) con etiquetas como `T` (título), `W` (cuándo), `B` (cuánto antes recordar), `K` (tarea existente), `D` (duración), `S` (paso), `C` (contenido), `Q` (consulta), `P` (lugar), además de cabeceras auxiliares que fijan los campos `priority`, `repeat`, `status` y `theme`. El resultado se expone como intención, confianza, bandera `sure`, campos de flags y una lista de `spans` con índices de carácter.

El conjunto de datos indicado es `AmazonScience/massive`. El model card documenta una evaluación por coincidencia exacta (intención, todos los flags y todos los spans correctos) sobre tres conjuntos: `eval/test.tsv` con 159 frases (83,0 %), `eval/people.tsv` con 183 frases (90,7 %) y `eval/commands.tsv`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO; tampoco innovaciones de decodificación especulativa o atención lineal. La innovación principal es de despliegue: exportación a ONNX para ONNX Runtime Web en una extensión Manifest V3, con inferencia en una hebra de CPU y gestión explícita de memoria mediante `nano.release()`.

## Capacidades

- Clasificación de intenciones entre 23 clases: `create_task`, `set_reminder`, `update_task`, `complete_task`, `delete_task`, `list_tasks`, `break_down`, `start_focus`, `pause_focus`, `resume_focus`, `stop_focus`, `set_timer`, `add_note`, `add_mantra`, `add_quote`, `find_note`, `open_site`, `search_web`, `play_music`, `stop_music`, `get_weather`, `change_background`, `set_theme`, `small_talk` y `none`.
- Extracción de slots mediante spans de caracteres sobre la entrada original, sin generación de texto.
- Soporte de múltiples tareas en un mismo comando: una frase con dos títulos y dos expresiones temporales devuelve dos spans `T` y dos `W` en orden.
- Gestión de campos auxiliares: `priority` (none, low, medium, high), `repeat` (none, daily, weekly, monthly), `status` (none, todo, in_progress, done), `theme` (none, dark, light) y bandera `remind`.
- Robustez de entrada declarada: vietnamita con y sin acentos, inglés, variantes regionales y abreviaturas como "9h" o "45p".
- Detección de truncado mediante el campo `truncated` cuando la entrada supera los 96 tokens.
- Calibración de confianza: `confidence` refleja la decisión menos segura (intención o cualquiera de las palabras) y `sure` se activa al superar un umbral definido en `vocab.json`.
- Sin soporte de tool calling genérico, agentes, visión, audio ni razonamiento multi-paso más allá del desglose de una tarea en pasos (`break_down`).

## Casos de uso

- Caja de añadido rápido en extensiones de Chrome para gestión de tareas: el modelo convierte "mai 9h nhắc mình gọi khách" en intención `create_task` con spans `W` y `T`, y el código de la extensión traduce las expresiones temporales a timestamps. Es adecuado porque el artefacto de 18 MB se empaqueta en la extensión y respeta la prohibición de código remoto de Manifest V3.
- Barra de comandos en aplicaciones de productividad web: permite abrir sitios, buscar en la web, cambiar el tema o el fondo mediante frases cortas, con una latencia de unos 5 ms por comando en una hebra de CPU.
- Temporizadores y sesiones de concentración en aplicaciones de escritorio o web: las intenciones `set_timer`, `start_focus`, `pause_focus`, `resume_focus` y `stop_focus` con el span `D` de duración cubren el flujo completo de productividad personal sin conexión.
- Notas y recordatorios con privacidad por diseño: los comandos de nota, mantra y cita se procesan íntegramente en el dispositivo, sin enviar texto a un servidor, lo que encaja en escenarios con datos sensibles.
- Asistentes de voz o dictado en vietnamita para productos dirigidos al mercado vietnamita: el modelo tolera entrada sin diacríticos y abreviaturas ("9h", "45p"), habituales en transcripciones o teclados rápidos.
- Clasificación previa en pipelines de automatización doméstica o de escritorio: usar la intención `none` y la confianza para descartar frases no accionables antes de enrutar a un componente más costoso.
- Evaluación de prototipos de asistentes para tareas y recordatorios: el conjunto `eval/test.tsv` de 159 frases y la métrica de coincidencia exacta sirven como referencia reproducible para comparar variantes.

## Benchmarks y rendimiento

| Conjunto de prueba | Frases | Coincidencia exacta |
|---|---|---|
| `eval/test.tsv` (conjunto de examen, escrito sin ver los datos de entrenamiento) | 159 | 83,0 % |
| `eval/people.tsv` (mitad del mismo conjunto, usada durante el desarrollo) | 183 | 90,7 % |
| `eval/commands.tsv` (usado durante el desarrollo) | No disponible (el model card no reporta el valor) | No disponible |

La métrica de coincidencia exacta exige que la intención, todos los flags y todos los spans sean correctos simultáneamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica GPU; el modelo está diseñado para ejecutarse en CPU.
- Huella en disco: artefacto ONNX de aproximadamente 18 MB más `vocab.json` y los binarios de ONNX Runtime Web, que deben empaquetarse junto a la extensión.
- GPU recomendadas: no aplica. No requiere GPU; el model card indica CPU con una hebra.
- Cabida en GPU de consumo: no aplica, por diseño se ejecuta en el navegador del usuario.
- Opciones de despliegue: ONNX Runtime Web en el navegador (ES module, compatible con Manifest V3), o cualquier runtime que cargue el ONNX (por ejemplo, ONNX Runtime en servidor o llama.cpp no aplica porque no se publican pesos GGUF).
- Latencia y throughput: aproximadamente 5 ms por comando en una hebra de CPU según el autor; el throughput no está reportado.
- Configuración recomendada en extensión: `ort.env.wasm.numThreads = 1`, rutas locales para los ficheros WASM en `ort.env.wasm.wasmPaths` y ejecución en un module worker para no bloquear el hilo de la página.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hieuhoccode/luxe-nano | No disponible (18 MB en ONNX) | 96 tokens | 83,0 % coincidencia exacta en 159 frases | MIT | Hugging Face (0 descargas, 1 like en la fecha de consulta) |
| microsoft/Multilingual-MiniLM-L12-H384 (modelo base) | ~118 millones (referencia habitual del modelo base; no reportado en la información) | 128 tokens (referencia del modelo base; no reportado en la información) | No disponible para la tarea de comandos | MIT | Hugging Face |
| Alternativas específicas de clasificación de intenciones y slot filling en vietnamita para navegador | No disponible | No disponible | No disponible | No disponible | No disponible |

El único ancla objetiva es el modelo base, del que Luxe Nano es un afinado especializado. Luxe Nano reduce el alcance a comandos de una o dos frases y a 23 intenciones cerradas, lo que le permite caber en 18 MB y ejecutarse en CPU. No se dispone de comparación numérica con otros sistemas de clasificación de intenciones.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación: no responde preguntas, no escribe ni resume. Solo clasifica intenciones y extrae spans sobre texto escrito por el usuario.
- Entrada limitada a 96 tokens; el resto se descarta y se marca con `truncated`, por lo que no sirve para comandos largos ni párrafos.
- Solo cubre vietnamita e inglés; otras lenguas no están soportadas.
- Las fechas y horas se devuelven tal y como las escribió el usuario ("mai 9h"); la conversión a timestamps debe implementarla el código integrador.
- Umbral de confianza y bandera `sure` dependen de `vocab.json`: si se modifica el vocabulario, hay que recalibrar la bandera.
- Riesgo de alucinación acotado por diseño, ya que los campos extraídos son spans literales de la entrada; el error residual se manifiesta como mala clasificación de intención o spans mal delimitados (17 % de fallos en el conjunto de examen).
- Licencia MIT, permisiva para uso comercial y modificación, con obligación de conservar el aviso de copyright y la licencia.
- El repositorio tiene 0 descargas y 1 like en la fecha de consulta y fue creado en diciembre de 2026, por lo que no cuenta con validación amplia de terceros.
- No se documentan sesgos ni datos demográficos del conjunto de entrenamiento; el modelo se apoya en `AmazonScience/massive`, cuya composición no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hieuhoccode/luxe-nano
- Demo en navegador: https://nguyentrunghieutcu.github.io/luxe-nano/
- Repositorio GitHub: https://github.com/nguyentrunghieutcu/luxe-nano
- README en vietnamita: https://github.com/nguyentrunghieutcu/luxe-nano/blob/main/README.vi.md
- Cuaderno de entrenamiento en Colab: https://colab.research.google.com/github/nguyentrunghieutcu/luxe-nano/blob/main/train/luxe_nano_colab.ipynb
- Logo del proyecto: https://nguyentrunghieutcu.github.io/luxe-nano/demo/logo.svg
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Conjunto de datos: https://huggingface.co/datasets/AmazonScience/massive
