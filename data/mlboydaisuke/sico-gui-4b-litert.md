# mlboydaisuke/Sico-GUI-4B-LiteRT

## Resumen

Sico-GUI-4B-LiteRT es una conversion del modelo microsoft/Sico-GUI-4B al formato LiteRT-LM de Google, realizada por el usuario mlboydaisuke. El modelo original es un agente GUI para Android que recibe una tarea y una captura de pantalla y devuelve una unica accion (pulsar en unas coordenadas, escribir texto, hacer scroll, etc.). Esta version empaqueta el modelo en un unico archivo `.litertlm` con pesos de 8 bits, pensado para ejecutarse en movil y en CPU/GPU de escritorio mediante la libreria litert-lm.

La relevancia de esta publicacion es practica: demuestra que un modelo vision-lenguaje de 4.000 millones de parametros puede ejecutarse con cuantizacion int8 en CPUs x86-64 y en la GPU de un Apple M4 Max, con una precision de localizacion de 35/40 en ScreenSpot-v2, muy cerca del original en float32 (37/40). No es un modelo nuevo, sino un artefacto de despliegue con scripts y plantillas de prompt listos para usar.

El modelo base deriva de Qwen/Qwen3.5-4B (Apache-2.0) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.5-4B), con tokens de imagen con posiciones rotatorias de tres ejes |
| Parametros totales | 4B (segun el nombre del modelo base Sico-GUI-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrada y salida combinadas) |
| Tipos de cuantizacion | Pesos int8; en CPU, LiteRT-LM cuantiza tambien las activaciones a 8 bits en tiempo de ejecucion |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (modelo base Qwen3.5-4B bajo Apache-2.0) |
| Formato de pesos | LiteRT-LM (`.litertlm`, archivo unico de 5,7 GB) |
| Entrada de imagen | Fija a 640 x 1408 pixeles (la captura se estira a ese tamano) |
| Libreria | litert-lm (probado con 0.20.1) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint `microsoft/Sico-GUI-4B` (revision `957a5a82`) mediante la herramienta `hf-to-litertlm` (commit `ae1cf2e`), con cuantizacion de pesos a 8 bits. El modelo original es un fine-tuning de Qwen/Qwen3.5-4B, un transformer multimodal de 4B parametros que procesa imagen y texto. Los tokens de imagen reciben posiciones rotatorias de tres ejes, igual que en el original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo original. La conversion no introduce entrenamiento adicional: solo transforma el formato de pesos y fija la resolucion de entrada de imagen a 640 x 1408, adecuada para pantallas de movil en vertical. El repositorio incluye las plantillas de prompt del harness original de Sico (carpeta `prompts/`) y un script `sico_litert.py` que ejecuta un paso del agente.

## Capacidades

- Generacion de acciones GUI a partir de una captura de pantalla y una tarea en lenguaje natural: click en coordenadas, escritura de texto, scroll, drag y navegacion atras.
- Salida estructurada en JSON con `action_type`, `coordinate` (escala 0-1000 desde la esquina superior izquierda) y `coordinate_px` (pixeles de la captura original).
- Modo de razonamiento opcional (`--think`) que produce un resumen antes de la accion, similar al harness original.
- Soporte de historial de pasos mediante `--history "<summary>"`, un resumen por paso, del mas antiguo al mas reciente.
- Capacidad de descripcion de imagenes genericas: en las pruebas con fotos ordinarias respondio preguntas de texto sobre ellas.
- Procesamiento de imagen y texto en un unico paso (pipeline image-text-to-text).
- No soporta tool calling generico ni agentes multi-paso autonomos por si mismo: el script ejecuta un solo paso y la aplicacion anfitriona debe orquestar el bucle.
- Multilingue limitado: solo ingles.

## Casos de uso

- Automatizacion de pruebas en Android: el modelo recibe la captura de un emulador y la tarea ("activar Wi-Fi", "cambiar formato de grabacion") y devuelve las coordenadas del elemento a pulsar, lo que permite construir tests de UI sin localizadores fragiles.
- Asistentes de accesibilidad en movil: integrado en una app Android, traduce instrucciones habladas o escritas en acciones concretas sobre la pantalla, util para usuarios con dificultades motoras.
- Agentes GUI en escritorio y portatil: al ejecutarse en CPU x86-64 y en GPU Apple M4 Max, sirve para prototipar agentes de escritorio o en macOS sin depender de la nube.
- RPA ligero en dispositivos gestionados: automatizacion de tareas repetitivas en apps sin API (rellenar formularios, navegar menus) ejecutandose localmente por privacidad.
- Investigacion en agentes GUI: permite reproducir el harness de Sico-GUI y comparar resultados en ScreenSpot-v2 con un artefacto portable y sin GPU dedicada.
- Evaluacion de cuantizacion: util como caso de estudio de la perdida de precision al pasar de float32 a int8 en tareas de grounding visual (37/40 a 35/40 en ScreenSpot-v2).
- Demo educativa de modelos en dispositivo: muestra como un VLM de 4B cabe en 5,7 GB y se ejecuta en CPU con LiteRT-LM.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 40 capturas de ScreenSpot-v2 (20 objetivos de texto y 20 de icono), con prompts del harness original y decodificacion greedy, ejecutados en CPUs Linux:

| Modelo / configuracion | Aciertos dentro de la caja objetivo |
|---|---|
| Sico-GUI-4B-LiteRT int8 | 35 de 40 |
| Sico-GUI-4B-LiteRT int8 con `--think` | 35 de 40 |
| Original float32 (PyTorch) con thinking, imagen estirada a 640 x 1408 | 37 de 40 |
| Original float32 con thinking, imagen a tamano original | 37 de 40 |

Otras comprobaciones:

- En la GPU de un Apple M4 Max, con las herramientas de verificacion del conversor sobre LiteRT-LM 0.20.1 (modelo de lenguaje y codificador de imagen en GPU), el archivo acerto las 8 preguntas cortas de texto.
- En 9 preguntas sobre tres fotos ordinarias, con los mismos pixeles para el archivo y el original, las 9 respuestas empezaron con el mismo token que el original, coincidieron una mediana de 25 tokens y 4 de 9 fueron identicas durante los primeros 48 tokens.
- En GPU Mac no se verificaron respuestas mas alla de los primeros 48 tokens.

## Requisitos de hardware

- El archivo pesa 5,7 GB, por lo que la inferencia requiere al menos unos 6-8 GB de memoria libre (RAM o VRAM) para cargar los pesos int8.
- Probado en CPUs Linux x86-64 (Python 3.10 o superior, verificado con 3.12) y en la GPU de un Apple M4 Max.
- No se ha probado en un telefono Android real, a pesar de estar orientado a movil.
- En CPU, LiteRT-LM cuantiza las activaciones a 8 bits en tiempo de ejecucion, lo que reduce el uso de memoria a costa de algo de precision.
- No se indican GPU NVIDIA recomendadas ni cifras de latencia o throughput.
- Despliegue mediante la libreria litert-lm (version 0.20.1 en las pruebas) y el script `sico_litert.py` incluido en el repositorio. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Cada paso carga un motor nuevo; LiteRT-LM 0.20.0 o superior parte de estado limpio en cada conversacion nueva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Rendimiento GUI |
|---|---|---|---|---|---|
| Sico-GUI-4B-LiteRT (este) | 4B | 4.096 tokens | LiteRT-LM int8, 5,7 GB | MIT (base Apache-2.0) | 35/40 en ScreenSpot-v2 |
| Sico-GUI-4B (original) | 4B | no disponible | PyTorch float32 | MIT | 37/40 en ScreenSpot-v2 |
| Qwen3.5-4B (base) | 4B | no disponible | safetensors | Apache-2.0 | No es un agente GUI especifico |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La captura de pantalla se estira siempre a 640 x 1408; capturas con otra relacion de aspecto se deforman.
- Ventana de 4.096 tokens compartida entre entrada y salida. Una captura y una tarea sin pasos previos consumen unos 2.070 tokens de entrada, 880 de ellos de imagen.
- Solo se verificaron pasos individuales, no tareas completas en un telefono.
- El script carga un motor nuevo por paso; no mantiene estado entre pasos salvo el historial que se pasa manualmente.
- En CPU se cuantizan las activaciones a 8 bits en tiempo de ejecucion, con perdida de precision respecto al original (35/40 frente a 37/40).
- En GPU Mac no se verificaron respuestas mas alla de los primeros 48 tokens.
- Solo ingles; no hay soporte multilingue.
- Riesgo de alucinacion en coordenadas: si la respuesta no contiene accion, el script devuelve un error, pero puede devolver una accion incorrecta con formato valido.
- El modelo no ejecuta acciones sobre el dispositivo; la aplicacion anfitriona debe implementar el bucle de control.
- Recomendacion del autor: ejecutar en dispositivo de prueba o emulador sin cuentas reales y supervisar su comportamiento.
- Licencia MIT, pero sujeta tambien a Apache-2.0 por derivar de Qwen3.5-4B.
- El rendimiento en velocidad "sigue ajustandose" segun el autor; no hay cifras de latencia publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Sico-GUI-4B-LiteRT
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Sico: https://github.com/microsoft/Sico
- Herramienta de conversion: https://github.com/john-rocky/hf-to-litertlm
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue de LiteRT-LM sobre estado de conversacion: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
