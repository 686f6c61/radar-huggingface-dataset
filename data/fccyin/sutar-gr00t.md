# FCCYIN/SuTaR-GR00T

## Resumen

SuTaR-GR00T es un modelo de vision-language-action (VLA) para robotica de manipulacion, desarrollado por FCCYIN como adaptacion de NVIDIA GR00T N1.7-3B. Su aportacion principal es incorporar observaciones tactiles en formato RGB (dos imagenes tactiles por paso) a un pipeline VLA basado en GR00T, lo que permite abordar tareas de manipulacion con contacto rico como insertar, levantar o encajar objetos. Durante el entrenamiento, un surrogate de respuesta guia la busqueda de residuales tactiles; la politica desplegada funciona sin ese surrogate ni la busqueda.

El modelo se publica como seis checkpoints independientes, uno por tarea, correspondientes a entornos de simulacion de UniVTAC: Lift Bottle, Pull-out Key, Lift Can, Put Bottle in Shelf, Insert Hole e Insert Tube. Cada checkpoint incluye dos shards de pesos y un bundle de encoder tactil T3. La arquitectura se apoya en dos modelos base de NVIDIA: GR00T-N1.7-3B y Cosmos-Reason2-2B. El repositorio ocupa 42,0 GB y la licencia es la NVIDIA Open Model License.

La relevancia actual del modelo radica en que demuestra la viabilidad de integrar sensores tactiles RGB en politicas VLA de codigo abierto para tareas de contacto, un nicho poco cubierto en la literatura de robotica open source. El paper reporta un 72,0% de exito medio en las seis tareas de simulacion evaluadas con 100 ensayos por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7-3B y Cosmos-Reason2-2B, con encoder tactil T3 |
| Parametros totales | no disponible (repo de 42,0 GB; modelos base de 3B y 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (other); pesos T3 bajo MIT |
| Formato de pesos | safetensors (dos shards por checkpoint) |

## Arquitectura y entrenamiento

SuTaR-GR00T parte de GR00T N1.7-3B, un modelo VLA de NVIDIA, y lo adapta para consumir observaciones tactiles RGB. La entrada de la politica es una instruccion de tarea, el estado del robot, la imagen RGB de la camara de cabeza y dos imagenes tactiles RGB; en Lift Can e Insert Tube se anade ademas la imagen de la camara de muneca. La salida es un chunk de acciones de 50 pasos, con siete objetivos relativos de articulaciones del brazo y un comando absoluto de pinza en cada paso.

El entrenamiento introduce un mecanismo de surrogate de respuesta que guia la busqueda de residuales tactiles, de modo que el modelo aprende a explotar la informacion de contacto durante la optimizacion. En inferencia, la politica desplegada no requiere ni el surrogate ni el paso de busqueda. Cada tarea cuenta con un checkpoint completo con dos shards de pesos y un bundle de encoder tactil T3 (pesos bajo licencia MIT). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas: produce chunks de 50 pasos con siete objetivos relativos de articulaciones y un comando absoluto de pinza.
- Manipulacion con contacto rico: integra dos imagenes tactiles RGB por paso para tareas como insertar, encajar, levantar y colocar objetos.
- Condicionamiento por instruccion de tarea: la politica recibe una instruccion textual de tarea junto con el estado del robot y las observaciones visuales.
- Fusion multimodal: combina imagen RGB de camara de cabeza, imagenes tactiles RGB y, en dos tareas, imagen RGB de camara de muneca.
- Soporte de seis tareas de simulacion UniVTAC: Lift Bottle, Pull-out Key, Lift Can, Put Bottle in Shelf, Insert Hole e Insert Tube.
- Despliegue como servidor de politica: el repositorio SuTaR incluye scripts de descarga, servicio y evaluacion para el backend GR00T.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni generacion de codigo, al tratarse de un modelo de accion robotica.

## Casos de uso

- Manipulacion de objetos en simulacion UniVTAC: el modelo sirve como politica de referencia para las seis tareas publicadas, ejecutando trials con el script `evaluate.py` y el entorno UniVTAC, con 72,0% de exito medio reportado.
- Investigacion en aprendizaje con retroalimentacion tactil: el modelo permite estudiar como los residuales tactiles aprendidos mediante surrogate de respuesta mejoran tareas de contacto, sirviendo de base para nuevas variantes.
- Insercion de precision en entornos industriales simulados: las tareas Insert Hole e Insert Tube aprovechan las dos imagenes tactiles RGB y la camara de muneca para alinear piezas en agujeros y tubos.
- Recogida y colocacion de objetos en estanterias: la tarea Put Bottle in Shelf emplea la politica para planificar el agarre y la colocacion con contacto controlado.
- Extraccion de llaves o piezas encajadas: la tarea Pull-out Key demuestra el uso de senales tactiles para tareas de extraccion que requieren fuerza y deteccion de contacto.
- Benchmarking de politicas VLA con tacto: al publicarse seis checkpoints con evaluacion reproducible en UniVTAC, el modelo sirve como linea base para comparar nuevos metodos de fusion tactil-visual.
- Desarrollo de pipelines de robotica con GR00T: el servidor de politica (`serve.py --backend gr00t`) permite integrar el modelo en arquitecturas de control existentes basadas en GR00T.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exito medio en seis tareas de simulacion UniVTAC | 72,0% |
| Ensayos por tarea | 100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 42,0 GB e incluye seis checkpoints con dos shards cada uno y bundles de encoder tactil T3; el requisito de VRAM por checkpoint no se documenta.
- GPU recomendadas: no disponible. Los modelos base (GR00T-N1.7-3B y Cosmos-Reason2-2B) son de 3B y 2B parametros, pero la informacion no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: servidor de politica del repositorio SuTaR (`scripts/serve.py --backend gr00t`) en entorno Python 3.10 con GR00T; evaluacion en entorno UniVTAC con `scripts/evaluate.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuTaR-GR00T | no disponible (base 3B + 2B) | no disponible | 72,0% exito medio en 6 tareas UniVTAC | NVIDIA Open Model License | Hugging Face (FCCYIN/SuTaR-GR00T) |
| NVIDIA GR00T-N1.7-3B | 3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (nvidia/GR00T-N1.7-3B) |
| NVIDIA Cosmos-Reason2-2B | 2B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (nvidia/Cosmos-Reason2-2B) |

No se dispone de datos de benchmarks de los modelos base en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Cobertura limitada a simulacion: la release solo incluye seis tareas de UniVTAC; los checkpoints para robot real quedan fuera de esta publicacion.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez fuera de las tareas de simulacion.
- Riesgo de alucinacion: no aplica en el sentido textual, pero no hay informacion sobre fallos de politica fuera de distribucion.
- Sin datos de idiomas ni contexto: la model card no especifica idiomas soportados ni longitud de contexto.
- Licencia restrictiva: NVIDIA Open Model License con terminos adicionales de GR00T y Cosmos; los pesos T3 son MIT. Es necesario revisar LICENSE, NOTICE y T3_LICENSE antes de uso comercial.
- Dependencia de entornos concretos: la ejecucion requiere el repositorio SuTaR con Python 3.10 y el entorno GR00T, y la evaluacion requiere UniVTAC.
- Sin datos de cuantizacion ni de despliegue en GPU consumer: no se documentan opciones de cuantizacion ni requisitos de VRAM por checkpoint.
- Repositorio de gran tamano (42,0 GB): la descarga y el almacenamiento de los seis checkpoints pueden ser costosos.

## Enlaces

- Hugging Face: https://huggingface.co/FCCYIN/SuTaR-GR00T
- Repositorio SuTaR: https://github.com/FCCYIN/SuTaR
- Simulador UniVTAC: https://github.com/univtac/UniVTAC
- Modelo base GR00T-N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Modelo base Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
