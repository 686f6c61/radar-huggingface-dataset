# helen9975/pi05_telearms_v5_exp_score_500

## Resumen

`pi05_telearms_v5_exp_score_500` es un checkpoint de ajuste fino completo (full fine-tune) del modelo de robotica π₀.₅ (`lerobot/pi05_base`), desarrollado por el usuario `helen9975` sobre la libreria LeRobot. Se trata de un modelo de politica visuomotora para manipulacion bimanual con robots YAM, entrenado sobre 5.000 demostraciones simuladas de 10 tareas distintas (3.015.676 fotogramas a 30 Hz) con tres camaras de 224×224 y sin aleatorizacion de dominio.

El modelo forma parte de una campana de escalado de datos (v5) en la que se comparan selecciones de demostraciones por azar, por ELO y por puntuacion de calidad (Score), con presupuestos de entrenamiento identicos de 15,36 millones de muestras. Este checkpoint concreto corresponde a la seleccion Score con 500 demostraciones por tarea y al paso final de 30.000.

Es relevante para la comunidad de aprendizaje por imitacion y robotica porque documenta de forma detallada la receta de entrenamiento (batch global de 512, 8×H100, AdamW con LR pico 1e-4, chunks de accion de 50 pasos) y porque permite comparar sistematicamente el efecto de la seleccion de datos de alta calidad frente a seleccion aleatoria o basada en ELO en un mismo presupuesto de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (policy visuomotora con LLM, vision encoder y action expert; detalles internos no disponibles) |
| Parametros totales | 4.143.404.816 (4,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16 por la receta de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de π₀.₅ (`lerobot/pi05_base`), que combina un LLM, un codificador de vision y un modulo experto en acciones. El fine-tune actualiza los tres componentes (LLM + vision + action expert) en bf16 con gradient checkpointing. Las acciones se predicen en chunks de 50 pasos, con acciones relativas y pinzas absolutas.

El entrenamiento se realizo sobre el dataset `mliu48/telearms-yam-cube-v5-exp-score-500` (revision `1fab1e4d`), que contiene 5.000 demostraciones simuladas bimanuales de 10 tareas, 3.015.676 fotogramas a 30 Hz, tres camaras de 224×224 y sin aleatorizacion de dominio. La seleccion Score-500 toma las primeras 500 demostraciones por tarea de Score-1500 en orden UUID (orden aleatorio), donde Score-1500 muestrea 1.500 demostraciones por tarea de forma aleatoria entre aquellas cuyo score de demostracion cae en la banda de alta proficiencia de la tarea. Los conjuntos Score son anidados (Score-50 ⊂ Score-100 ⊂ ... ⊂ Score-1500).

La receta: 8×H100 en un nodo, batch de 64 por GPU (global 512), 30.000 pasos (15,36 millones de muestras), AdamW con β = (0,9; 0,95), weight decay 0,01, LR pico 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. Se usaron variantes de prompt por tarea (`meta/task_prompt_variants.json`). No se reservaron episodios de validacion, por lo que no hay perdida de validacion. La perdida de entrenamiento reciente es 0,008. El codigo corresponde a `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f`, con cambios locales (protecciones NaN, correccion de logging PyAV para velocidad de carga de datos, minimo de episodios por tarea configurable) y LeRobot 0.6.1 @ `e40b58a8` con el parche del repositorio (`tools/install_lerobot_patch.py`).

## Capacidades

- Generacion de acciones motoras para manipulacion robotica bimanual en robots YAM a partir de observaciones visuales (tres camaras de 224×224) y prompts de tarea.
- Ejecucion de 10 tareas simuladas de manipulacion con cubos (segun el dataset de entrenamiento).
- Control a 30 Hz con prediccion de chunks de 50 pasos de accion.
- Acciones relativas con pinzas absolutas.
- Condicionamiento por prompt de tarea con variantes de prompt por tarea.
- No es un modelo de lenguaje general: no se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingue.

## Casos de uso

- Investigacion en aprendizaje por imitacion: usar el checkpoint como referencia para comparar el efecto de la seleccion de datos de alta calidad (Score) frente a seleccion aleatoria o por ELO bajo un presupuesto fijo de 15,36 millones de muestras.
- Reproduccion de experimentos de escalado de datos: el checkpoint forma parte de una serie (Random, Elo y Score a 50/100/500/1000/1500 demostraciones por tarea) con receta identica, lo que permite analizar curvas de rendimiento en funcion del numero de demostraciones.
- Evaluacion de politicas visuomotoras bimanuales en simulacion: punto de partida para medir tasas de exito en las 10 tareas del dataset telearms-yam-cube-v5.
- Ajuste fino posterior (continuar entrenamiento): al estar en formato LeRobot y safetensors, puede reanudarse o adaptarse a nuevos conjuntos de demostraciones con la misma receta.
- Estudio de tecnicas de entrenamiento: la receta documentada (gradient checkpointing, prompts por tarea, chunks de 50 pasos, acciones relativas con pinzas absolutas) sirve como configuracion de referencia reproducible.
- Benchmark de infraestructura de entrenamiento: el setup de 8×H100 con batch global 512 y 30.000 pasos puede usarse para calibrar costes y throughput en pipelines de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no ha sido evaluado en simulacion. La unica metrica reportada es la perdida de entrenamiento reciente: 0,008.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4,14 mil millones de parametros en bf16, los pesos ocupan aproximadamente 8,3 GB; el pico real dependera de la longitud de las observaciones (tres camaras de 224×224) y del chunk de 50 pasos de accion.
- GPU recomendadas: no disponibles en la informacion. El entrenamiento se realizo con 8×H100 en un nodo.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos (unos 8,3 GB en bf16) seria plausible en GPUs con 12-16 GB o mas, pero no hay datos de prueba.
- Opciones de despliegue: LeRobot 0.6.1 (libreria declarada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI, que en general no aplican a politicas visuomotoras.
- Latencia y throughput: no disponibles. El control opera a 30 Hz en el dataset de entrenamiento, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_score_500 | 4,14 mil millones | no disponible | no evaluado en simulacion; perdida de entrenamiento 0,008 | no disponible | Hugging Face (0 descargas, 0 likes) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros checkpoints v5 (Random, Elo; 50/100/500/1000/1500 por tarea) | misma arquitectura | no disponible | no disponible | no disponible | misma serie de experimentos, segun la model card |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la serie v5 esta disenada precisamente para permitir esa comparacion bajo presupuesto identico.

## Limitaciones y advertencias

- No ha sido evaluado en simulacion todavia; no hay evidencia publicada de su tasa de exito.
- Entrenado exclusivamente en simulacion, sin aleatorizacion de dominio; la transferencia a robot real no esta demostrada.
- No se reservaron episodios de validacion, por lo que no existe perdida de validacion ni estimacion de generalizacion fuera del conjunto de entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Modelo especifico de robotica (bimanual YAM, 10 tareas de cubos): no es util fuera de ese dominio ni como modelo de lenguaje.
- El checkpoint corresponde a un unico punto (paso 30.000) de una campana experimental; los hiperparametros y datos estan ligados a esa configuracion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin senales de validacion por parte de la comunidad.
- Riesgo de sobreajuste a las 10 tareas y a las condiciones de camara del dataset; no hay datos sobre robustez ante cambios de iluminacion, camara o objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-500
- Dataset Score-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base: `lerobot/pi05_base` (referenciado en la model card, sin URL explicita)
- Codigo de entrenamiento: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f` (sin URL explicita en la informacion)
- Libreria: LeRobot 0.6.1 @ `e40b58a8` (sin URL explicita en la informacion)
