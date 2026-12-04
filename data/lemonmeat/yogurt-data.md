# lemonmeat/yogurt-data

## Resumen

`lemonmeat/yogurt-data` no es un modelo de lenguaje, sino un repositorio de datos de entrenamiento para un sistema robotico de nombre "Yogurt". El autor es el usuario de Hugging Face `lemonmeat` y el repositorio contiene el material necesario para entrenar los distintos componentes de un pipeline de robotica: deteccion de la taza de yogur, agarre con politica ACT, verificacion del agarre, transferencia a una persona y deteccion de palabra de activacion ("Yo, gurt").

El repositorio tiene un tamano de 1,3 GB y esta organizado en cinco carpetas (`wake_word/`, `yogurt_detection/`, `grasp_act/`, `grasp_verify/`, `handoff_grab/`), cada una con su propio README y con requisitos minimos de grabacion indicados por el autor. Los datos se capturan desde la propia interfaz web del sistema (pestana Lab, en `/lab`) usando las camaras y microfonos del robot, de modo que los modelos entrenados vean y oigan exactamente lo mismo que en produccion.

La relevancia de este repositorio es acotada: no contiene pesos ni checkpoints, solo datos y guias de captura. No se ha publicado informacion sobre licencia, idiomas, pipeline ni resultados de benchmarks. Cualquier evaluacion como "modelo" debe hacerse, por tanto, sobre los componentes que se entrenen a partir de estos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la palabra de activacion es "Yo, gurt", en castellano) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene audio, imagenes y demostraciones, no pesos) |
| Tamano del repositorio | 1,3 GB |
| Subconjuntos de datos | `wake_word/`, `yogurt_detection/`, `grasp_act/`, `grasp_verify/`, `handoff_grab/` |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo. Describe, en cambio, los datos y los minimos necesarios para entrenar cinco componentes diferenciados de un robot:

- **`wake_word/`**: clips de audio cortos para deteccion de la palabra de activacion "Yo, gurt". Minimo recomendado: 150 positivos, 300 negativos y 10 minutos de audio de fondo. Incluye `prompts.json` con el guion de frases que la interfaz pide pronunciar.
- **`yogurt_detection/`**: imagenes de muneca con una caja delimitadora por imagen para localizar la taza. Minimo: 250 imagenes.
- **`grasp_act/`**: demostraciones de brazo lider, un dataset LeRobot por carpeta, grabadas en la Lab. Minimo: 50 demostraciones. Es el componente que mas tiempo requiere y el que fija la pose `survey`.
- **`grasp_verify/`**: imagenes de muneca etiquetadas como `held` o `empty` para verificar si la taza esta en la pinza. Minimo: 300 de cada clase.
- **`handoff_grab/`**: imagenes de muneca etiquetadas como `grabbed` o `not_grabbed` para detectar si una persona ha tomado la taza. Minimo: 300 de cada clase.

El autor sugiere un orden de captura: primero las demostraciones de agarre (fijan la pose `survey`), despues los dos clasificadores, luego el detector y por ultimo la palabra de activacion. Los ficheros de audio, imagen y video no se versionan en git (ver `.gitignore`), por lo que el respaldo corre a cargo del usuario. No se especifican numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que no aplica a este tipo de repositorio.

## Capacidades

- Proporciona datos etiquetados para entrenar un detector de objetos (taza de yogur) a partir de imagenes de muneca.
- Proporciona datos para entrenar una politica de imitacion tipo ACT sobre demostraciones de brazo lider en formato LeRobot.
- Proporciona datos para dos clasificadores binarios de estado del agarre (`held`/`empty` y `grabbed`/`not_grabbed`).
- Proporciona datos de audio para un detector de palabra de activacion con clases positivas, negativas y ruido de fondo.
- Incluye ficheros de configuracion de la interfaz (`prompts.json`, `shots.json`) que definen que frases e imagenes se solicitan al operador.
- No incluye pesos, checkpoints, tool calling, capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- **Prototipo de robot domestico de recogida de objetos**: usar `grasp_act/` para entrenar una politica ACT que recoja una taza de yogur desde una pose fija, con 50 demostraciones como minimo viable.
- **Verificacion de agarre en produccion**: entrenar un clasificador binario con `grasp_verify/` (300 imagenes por clase) para que el robot confirme que la taza esta en la pinza antes de mover el brazo.
- **Transferencia a un humano**: entrenar el clasificador `handoff_grab/` para detectar cuando una persona ha tomado la taza y el robot puede soltarla de forma segura.
- **Activacion por voz de bajo coste**: entrenar un detector de palabra clave con 150 positivos, 300 negativos y 10 minutos de fondo para activar el robot solo con "Yo, gurt", sin depender de un ASR en la nube.
- **Deteccion visual de la taza**: entrenar un detector con 250 imagenes de muneca anotadas con cajas para localizar el objetivo antes del agarre.
- **Recogida de datos guiada por interfaz**: usar la pestana Lab (`/lab`) del sistema para grabar demostraciones, imagenes y audio con las camaras y microfonos del propio robot, garantizando que el dominio de entrenamiento coincide con el de despliegue.
- **Reproduccion de un pipeline de robotica de imitacion**: reutilizar la estructura de carpetas y los minimos indicados como plantilla para otros objetos o tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible. El repositorio no incluye pesos; los requisitos dependeran de los modelos que se entrenen con estos datos.
- **GPU recomendadas**: no disponible. Para la politica ACT y los clasificadores de vision, el autor no especifica hardware; en la practica, estos modelos suelen entrenarse en GPU de gama media, pero no hay dato confirmado en la informacion proporcionada.
- **Viabilidad en GPU de consumo**: no disponible.
- **Opciones de despliegue**: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el unico componente de software citado es la interfaz web del sistema con la pestana Lab y el formato de dataset LeRobot).
- **Latencia y throughput**: no disponible.
- **Almacenamiento**: el repositorio ocupa 1,3 GB; el autor advierte que audio, imagenes y video no se versionan en git, por lo que el espacio real en disco puede ser mayor.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia de categoria, el repositorio se asemeja a otros conjuntos de datos para robotica de imitacion en formato LeRobot, pero no se dispone de datos verificables para establecer una comparacion concreta.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos: es exclusivamente un conjunto de datos y guias de captura.
- No se declara licencia, lo que impide determinar si el uso comercial es posible; debe consultarse al autor antes de cualquier despliegue en produccion.
- No se declaran idiomas soportados; la unica referencia linguistica es la palabra de activacion "Yo, gurt", en castellano.
- Los minimos indicados (150/300 clips, 250 imagenes, 50 demostraciones, 300 por clase) son umbrales para empezar, no garantias de calidad; con esos volumenes el rendimiento puede ser limitado.
- Los datos estan ligados a un hardware concreto (camaras y microfonos del robot, brazo lider) y a una pose `survey` fija; el modelo entrenado puede no generalizar a otras configuraciones.
- Audio, imagenes y video no se versionan en git: el respaldo es responsabilidad del usuario y el repositorio puede no contener los datos reales, solo la estructura y las guias.
- Riesgo de sesgo por dominio: al grabarse todo en el mismo entorno y con el mismo operador, los clasificadores pueden sobreajustarse a condiciones de iluminacion, fondo y voz concretas.
- No hay informacion sobre alucinacion ni sobre comportamiento en produccion, al no existir modelo publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lemonmeat/yogurt-data
- Guia de palabra de activacion: `wake_word/README.md` (dentro del repositorio)
- Guia de deteccion de yogur: `yogurt_detection/README.md` (dentro del repositorio)
- Guia de politica de agarre: `grasp_act/README.md` (dentro del repositorio)
- Guia de verificacion de agarre: `grasp_verify/README.md` (dentro del repositorio)
- Guia de transferencia: `handoff_grab/README.md` (dentro del repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web.
