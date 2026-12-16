# mlboydaisuke/Dexter-1-0.8B-LiteRT

## Resumen

Dexter-1-0.8B-LiteRT es una conversión a LiteRT (`.tflite`) del modelo SteelmanLabs/Dexter-1-0.8B, realizada por el usuario mlboydaisuke. Se trata de un modelo de tipo VLA (vision-language-action) orientado a agentes de interfaz gráfica: a partir de una captura de pantalla de escritorio y una instrucción breve en inglés, predice el siguiente paso del ratón, devolviendo un punto en píxeles (`xy`), una acción (`up`, `hold`, `click`, `double_click`, `right_click`, `scroll_up`, `scroll_down`) y un estado de tarea (`in_progress`, `complete`, `impossible`).

La relevancia de esta versión concreta es su empaquetado para ejecución en dispositivo: tres grafos `.tflite` con las matrices de pesos grandes en fp16, un fichero de tabla y el tokenizador del autor, acompañados de scripts en Python para ejecutar en CPU de escritorio Linux x86-64 o en la GPU/CPU de un Android vía `adb`. El modelo base tiene 0,8B de parámetros y está pensado para pantallas de escritorio con cursor de ratón, no para operar la pantalla del propio teléfono.

El repositorio ocupa 2,5 GB y se publica bajo licencia Apache 2.0, con idioma declarado únicamente inglés. No es un `.litertlm` para LiteRT-LM ni incluye aplicación Android: la ejecución en móvil se hace desde el ordenador mediante `adb`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base VLA para predicción de acciones de ratón; detalles de la red no publicados en la información disponible) |
| Parametros totales | 0,8B (según el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible como número de tokens; el autor indica que la entrada completa (instrucción, imágenes e historial de cursor con marcas de tiempo) tiene longitud fija y que, con las marcas de tiempo por defecto, quedan unos 25 tokens para la instrucción |
| Tipos de cuantizacion | pesos grandes en fp16 dentro de grafos `.tflite`; no se detallan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (tres grafos), fichero de tabla y tokenizador; no es `.litertlm` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base SteelmanLabs/Dexter-1-0.8B ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la interfaz de entrada y salida del modelo: recibe una captura de pantalla actual, opcionalmente una captura de 200 ms antes (`--previous`), una instrucción en inglés y un historial de hasta 60 estados de cursor (`[x, y, botón izquierdo, botón derecho, scroll vertical]`, con x e y normalizados de 0 a 1) junto con marcas de tiempo opcionales. Las capturas de otro tamaño se redimensionan a 1920×1080 y el punto `xy` predicho se reasigna a los píxeles de la captura original.

La conversión a LiteRT divide el modelo en tres grafos `.tflite` con las matrices de pesos grandes almacenadas en fp16, más un fichero de tabla y el tokenizador. El autor reporta que las 14 ejecuciones de prueba con los tres grafos en la GPU de un Pixel 11 Pro (12 capturas de prueba, dos repetidas) y las 12 ejecuciones en CPU de un Linux x86-64 pasaron la comparación con el modelo original en PyTorch, dentro de las tolerancias descritas en la sección "What was checked" de la model card. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Predicción del siguiente paso de ratón a partir de captura de pantalla e instrucción: devuelve coordenadas `xy` en píxeles, acción y estado de tarea.
- Acciones soportadas: `up` (movimiento con botones liberados), `hold`, `click`, `double_click`, `right_click`, `scroll_up` y `scroll_down`.
- Estados de tarea: `in_progress`, `complete` e `impossible`.
- Uso de contexto temporal: acepta una captura previa de 200 ms antes y un historial de hasta 60 estados de cursor con marcas de tiempo.
- Ejecución en dos backends: CPU en Linux x86-64 y GPU o CPU en Android (arm64, Android 9 / API 28 o superior) mediante `adb`.
- Los scripts imprimen la predicción; no ejecutan clics ni movimientos reales sobre el sistema.
- Capacidades multilingües: solo inglés.
- No se documentan tool calling, function calling, modo de razonamiento ni capacidades de visión general más allá de la lectura de capturas de pantalla.

## Casos de uso

- Automatización de escritorio asistida: dado un flujo de trabajo en una aplicación de escritorio, el modelo predice en cada paso el punto y la acción del ratón a partir de la captura y una instrucción corta, lo que permite construir agentes GUI que encadenan predicciones con un ejecutor externo de clics.
- Agentes GUI en investigación: el formato de salida (`xy`, `action`, `status`) y el historial de cursor con marcas de tiempo facilitan la evaluación reproducible de políticas de control de ratón sobre conjuntos de capturas de escritorio.
- Ejecución en dispositivo Android para pruebas de campo: mediante `android/run_on_android.py` y `adb`, se pueden lanzar los tres grafos en la GPU de un teléfono arm64 y comparar resultados con la CPU para validar la conversión en hardware real.
- Prototipado de robótica y VLA en entornos con recursos limitados: al ser un modelo de 0,8B en fp16 con grafos `.tflite`, encaja en escenarios donde no hay GPU de servidor y se necesita inferencia local de bajo coste.
- Validación de conversiones LiteRT: el repositorio incluye comandos y tolerancias para comparar la salida de los grafos con el modelo PyTorch original, útil como referencia para equipos que convierten otros modelos a LiteRT.
- Integración en pipelines de pruebas de interfaz: el modelo puede predecir el siguiente paso esperado en una secuencia de capturas y compararse con la acción registrada, como comprobación de regresión en flujos de escritorio.
- Demostración educativa de agentes de uso de ordenador: la instrucción de ejemplo (`Click the "Apply" button`) y la salida JSON permiten ilustrar el ciclo percepción-decisión en un agente GUI sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pruebas de equivalencia entre los grafos LiteRT y el modelo PyTorch original: 14 ejecuciones en la GPU de un Pixel 11 Pro y 12 en CPU de Linux x86-64, todas dentro de las tolerancias indicadas. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni métricas específicas de agentes GUI.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo base tiene 0,8B de parámetros; con pesos en fp16 el peso teórico ronda 1,6 GB, aunque el repositorio completo ocupa 2,5 GB. La prueba en CPU de Linux de los grafos publicados alcanzó un pico de 6,0 GiB de memoria residente con 12 ejecuciones en un mismo proceso.
- GPU recomendadas: no se especifican. La model card solo menciona pruebas en la GPU de un Pixel 11 Pro y en CPU de Linux x86-64.
- GPU de escritorio: la ejecución con `--gpu` en ordenador está sin verificar; en la máquina de prueba Linux, LiteRT falló al compilar un grafo para GPU y el comando se detuvo con error, sin hacer fallback a CPU.
- GPU en teléfono: por defecto el comando Android exige que los tres grafos se ejecuten íntegramente en la GPU del teléfono; si falla, se detiene con error. La opción `--cpu` fuerza ejecución en CPU del teléfono.
- Requisitos del teléfono: CPU arm64 y Android 9 (API 28) o superior, con `adb` instalado en el ordenador y depuración USB activada.
- Opciones de despliegue: scripts Python del propio repositorio (`run_dexter.py` y `android/run_on_android.py`) sobre LiteRT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la velocidad "se sigue ajustando".

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dexter-1-0.8B-LiteRT | 0,8B | longitud fija; ~25 tokens para la instrucción con marcas de tiempo por defecto | `.tflite` (LiteRT) | Apache 2.0 | Conversión de SteelmanLabs/Dexter-1-0.8B; solo inglés; predicción de acciones de ratón |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | no disponible | no disponible | no disponible en la información proporcionada | Modelo base original en PyTorch según la model card |
| Otras alternativas VLA / agentes GUI | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la información disponible |

## Limitaciones y advertencias

- Pantallas de teléfono: el modelo está diseñado para pantallas de escritorio con cursor de ratón; no sirve para operar la pantalla del propio teléfono, aunque el comando Android lea capturas de escritorio.
- Instrucciones largas: la entrada completa tiene longitud fija. Con las marcas de tiempo por defecto quedan unos 25 tokens para la instrucción (en las pruebas del autor, entre 23 y 25 palabras en inglés). Si la entrada es demasiado larga, el comando se detiene con `error: input too long, shorten the instruction`.
- Marcas de tiempo en el historial: los tiempos de `--history` se escriben como texto en la entrada y pueden reducir el espacio disponible para la instrucción.
- GPU en ordenador sin verificar: `--gpu` falló en la máquina Linux de prueba al compilar un grafo; el comando no hace fallback a CPU y termina con error.
- GPU en teléfono: exige que los tres grafos corran íntegramente en GPU; si falla, se detiene con error. En teléfonos distintos del Pixel 11 Pro, el autor recomienda comparar la ejecución con y sin `--cpu` y comprobar que `action` y `status` coinciden y que los puntos `xy` difieren como máximo 2 px, porque una GPU puede dar predicciones incorrectas sin mostrar error.
- Memoria: la prueba en CPU de Linux alcanzó 6,0 GiB de memoria residente con 12 ejecuciones en un proceso.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Alcance de la salida: los scripts imprimen la predicción y no ejecutan clics ni movimientos; cualquier acción real debe implementarla un componente externo.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al predecir coordenadas y estados, los errores se manifiestan como puntos o acciones incorrectos, no como texto libre.
- Licencia: Apache 2.0, sin restricciones comerciales adicionales indicadas en la información disponible.
- Estado del proyecto: las descargas y likes registrados son 0 y la velocidad de inferencia aún se está ajustando; el repositorio no incluye aplicación Android ni fichero `.litertlm`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Dexter-1-0.8B-LiteRT
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
