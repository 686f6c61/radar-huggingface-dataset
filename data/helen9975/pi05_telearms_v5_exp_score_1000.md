# helen9975/pi05_telearms_v5_exp_score_1000

## Resumen

`pi05_telearms_v5_exp_score_1000` es un ajuste fino completo del modelo de robotica π₀.₅ (`lerobot/pi05_base`) desarrollado por el usuario helen9975 sobre el framework LeRobot. Se trata de un modelo de politica visomotora para manipulacion bimanual de robots YAM, entrenado sobre 10.000 demostraciones simuladas de 10 tareas (6.071.017 fotogramas a 30 Hz con tres camaras de 224×224). El checkpoint corresponde al paso 30.000 de una campana de escalado de datos que compara distintas estrategias de seleccion de demostraciones (Random, Elo y Score) a 50/100/500/1000/1500 demostraciones por tarea.

El modelo no es un LLM de proposito general, sino un modelo de accion (vision-language-action) que recibe observaciones visuales y una instruccion textual de tarea y predice secuencias de acciones para dos brazos roboticos. Su relevancia radica en que forma parte de un estudio controlado de escalado de datos en robotica: todos los checkpoints de la familia v5 comparten receta y presupuesto de entrenamiento (15,36 millones de muestras), lo que permite aislar el efecto de la seleccion de datos sobre el rendimiento.

El checkpoint tiene 4.143.404.816 parametros (aproximadamente 4,14 mil millones) en formato safetensors, ocupa 9,4 GB en el repositorio y se distribuye bajo la libreria `lerobot`. No se ha publicado evaluacion en simulacion ni datos de licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (vision-language-action, transformer con experto de accion; detalles internos no disponibles) |
| Parametros totales | 4.143.404.816 (~4,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante entrenamiento) |
| Idiomas soportados | no disponibles (instrucciones de tarea en texto; idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se somete a un ajuste fino completo que actualiza el LLM, el codificador de vision y el experto de accion. El entrenamiento se realiza en bf16 con gradient checkpointing, sobre 8 GPU H100 (un nodo), con batch de 64 por GPU (global 512) y 30.000 pasos, lo que equivale a 15,36 millones de muestras vistas. Se usa AdamW con β = (0,9, 0,95), weight decay 0,01, LR pico de 1e-4 (calculado como 2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. La perdida de entrenamiento reciente es 0,013.

Los datos provienen del dataset `mliu48/telearms-yam-cube-v5-exp-score-1000` (revision `ffb3e711`): 10.000 demostraciones simuladas de 10 tareas con robots YAM bimanuales, 6.071.017 fotogramas a 30 Hz, tres camaras de 224×224 y sin domain randomization. La seleccion Score-1000 toma las primeras 1.000 demostraciones por tarea (en orden UUID aleatorio) del conjunto Score-1500, que a su vez muestrea demostraciones con puntuacion alta de competencia y ELO de jugador. Las acciones se representan como chunks de 50 pasos, con acciones relativas y pinzas absolutas. Se usan variantes de prompt por tarea (`meta/task_prompt_variants.json`) y no se reservan episodios de validacion, por lo que no hay perdida de validacion. El codigo base es `helen9975/RoboEval-telearms` (rama `PI05_training`, commit `9dc9e9f`) con cambios locales (guardas NaN, correccion de logging PyAV, minimo de episodios por tarea configurable) y LeRobot 0.6.1 (`e40b58a8`) con el parche del repositorio.

## Capacidades

- Generacion de acciones de control para robots bimanuales YAM a partir de observaciones visuales (tres camaras de 224×224) e instrucciones de tarea en texto.
- Ejecucion de 10 tareas simuladas de manipulacion (el detalle de las tareas no esta disponible en la informacion proporcionada).
- Prediccion de secuencias de accion en chunks de 50 pasos, con acciones relativas y pinzas absolutas.
- Condicionamiento por prompt de tarea, con variantes de prompt por tarea.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion comparativa de seleccion de datos en robotica: al compartir receta y presupuesto con los checkpoints Random, Elo y Score de 50/100/500/1000/1500 demostraciones, este modelo sirve para medir si la seleccion por puntuacion de competencia mejora la politica frente a seleccion aleatoria o por ELO.
- Politica de control bimanual en simulacion: el modelo genera chunks de 50 acciones a partir de tres vistas de camara, adecuado para tareas de manipulacion de cubos en entornos simulados YAM.
- Estudio de escalado de datos: con 1.000 demostraciones por tarea (10.000 en total) y 15,36 millones de muestras vistas, permite trazar curvas de rendimiento frente a los checkpoints de 50, 100, 500 y 1.500 demostraciones.
- Base para ajuste fino posterior: al ser un fine-tune completo de π₀.₅ con pesos safetensors y libreria LeRobot, puede reentrenarse sobre nuevos datasets de robotica sin partir del modelo base.
- Integracion en pipelines LeRobot: el checkpoint se carga como `pretrained_model/` dentro del ecosistema LeRobot 0.6.1, lo que facilita su uso en scripts de evaluacion y despliegue existentes.
- Referencia para reproducibilidad: el repositorio documenta commits, parches y configuracion de entrenamiento, por lo que sirve como punto de partida para replicar la receta en otros conjuntos de tareas bimanuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no ha sido evaluado en simulacion. El unico dato de rendimiento disponible es la perdida de entrenamiento reciente (0,013), que no constituye una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,14 mil millones de parametros en bf16 los pesos ocupan aproximadamente 8,3 GB, por lo que se necesitan al menos 10-12 GB de VRAM para cargar el modelo con margen para activaciones y observaciones.
- GPU recomendadas: el entrenamiento se realizo en 8 × H100; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), siempre que el runtime de LeRobot lo permita; no hay datos confirmados de despliegue en consumer GPU.
- Opciones de despliegue: libreria LeRobot 0.6.1 (con parche del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_score_1000 | ~4,14 mil millones | no disponible | sin evaluar en simulacion | no disponible | Hugging Face (helen9975) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| Otros checkpoints v5 (Random, Elo, Score a 50/100/500/1500) | misma arquitectura y presupuesto | no disponible | no disponibles | no disponible | misma campana de entrenamiento |

La comparativa mas directa es con `lerobot/pi05_base`, del que este modelo es un ajuste fino completo, y con el resto de checkpoints de la campana v5, que comparten receta y presupuesto de 15,36 millones de muestras y solo difieren en la seleccion de demostraciones.

## Limitaciones y advertencias

- No se ha evaluado en simulacion, por lo que no existe evidencia publicada de su rendimiento real en las tareas.
- No hay episodios de validacion en el entrenamiento, de modo que no existe perdida de validacion que indique generalizacion.
- El entrenamiento se realizo sin domain randomization, lo que limita la robustez ante variaciones de iluminacion, texturas o fisica no vistas en simulacion.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan disponibles; las instrucciones de tarea son texto y no se especifica su idioma.
- El modelo esta especializado en 10 tareas simuladas de robots YAM bimanuales; no es un modelo de proposito general y no se documentan capacidades fuera de ese dominio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (16 de diciembre de 2026), sin validacion externa.
- Los datos de arquitectura interna (contexto, cuantizacion, detalles del experto de accion) no estan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_1000
- Dataset: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1000
- Dataset Score-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f`
