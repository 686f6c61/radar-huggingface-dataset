# hikewa/eisv-lumen-student

## Resumen

EISV-Lumen Student es un conjunto de tres clasificadores RandomForest destilados a partir de EISV-Lumen Teacher (un LoRA sobre Qwen3-4B) y publicados por el usuario hikewa. Su proposito no es la generacion de lenguaje natural, sino la generacion de expresiones EISV: cadenas cortas compuestas por tokens simbolicos (por ejemplo `~stillness~`, `~warmth~`, `~emergence~`) que codifican estados de un sistema dinamico denominado EISV (E, I, S, V como dimensiones medias, derivadas y segundas derivadas). El modelo resuelve el problema de reproducir la logica del profesor en hardware muy limitado, sin dependencias externas.

La arquitectura es deliberadamente sencilla: tres RandomForest de scikit-learn encadenados que resuelven tres problemas de clasificacion (patron de expresion, token primario y token secundario). El conjunto se serializa a JSON de aproximadamente 13 MB y se ejecuta con un modulo de inferencia que solo usa `json` y `os` de la biblioteca estandar de Python. El objetivo declarado es desplegarlo en una Raspberry Pi 4 (ARM a 1,5 GHz, 4 GB de RAM), que es el host fisico del sistema Lumen.

La relevancia actual es la destilacion extrema hacia modelos no neuronales para edge computing: demuestra que una tarea de generacion estructurada aprendida por un LLM puede comprimirse en arboles de decision con coherencia casi saturada (0,998) sobre el conjunto de evaluacion, aunque con una concordancia exacta con el profesor limitada (47% en patron, 37% en primer token). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3 clasificadores RandomForest independientes (scikit-learn) encadenados |
| Parametros totales | No aplica (modelo basado en arboles; no disponible en parameros neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un vector fijo de 21 caracteristicas) |
| Tipos de cuantizacion | No aplica; serializacion JSON (~13 MB) |
| Idiomas soportados | No disponible (salida limitada a un vocabulario cerrado de 15 tokens EISV) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON serializado (pattern_forest.json, token1_forest.json, token2_forest.json, scaler.json, mappings.json) |

## Arquitectura y entrenamiento

El modelo descompone la generacion de expresiones EISV en tres problemas de clasificacion resueltos por tres RandomForest independientes. El primero predice uno de cinco patrones de expresion (`SINGLE`, `PAIR`, `REPETITION`, `QUESTION`, `TRIPLE`). El segundo predice el token primario entre 15 clases. El tercero predice el token secundario entre 15 clases mas la opcion "ninguno", condicionado al token primario (cuyo indice se anade como caracteristica adicional). La entrada son 12 caracteristicas numericas (4 medias EISV, 4 primeras derivadas y 4 segundas derivadas) estandarizadas con `StandardScaler`, mas un one-hot de 9 dimensiones que codifica la forma de la trayectoria.

El entrenamiento es destilacion de conocimiento a partir de etiquetas generadas por el profesor: 5.400 ventanas EISV etiquetadas por inferencia del profesor (600 por forma, 9 formas), divididas en 4.320 de entrenamiento y 1.080 de test estratificado por patron. Los hiperparametros de los bosques son `n_estimators=50`, `max_depth=12`, `class_weight="balanced"` y `random_state=42`. El escalador se ajusto sobre las 5.400 filas completas, por lo que las filas de test no son ineditas para el escalador. No hay RLHF, DPO ni innovaciones de decodificacion: la innovacion es la propia destilacion a un formato JSON sin dependencias, con un modulo de inferencia que recorre cada arbol nodo a nodo y promedia probabilidades de clase, replicando la logica de `predict` de scikit-learn.

## Capacidades

- Prediccion del patron de expresion EISV entre cinco clases (`SINGLE`, `PAIR`, `REPETITION`, `QUESTION`, `TRIPLE`).
- Prediccion del token EISV primario entre 15 clases simbolicas.
- Prediccion del token EISV secundario condicionado al primario, con opcion de ausencia.
- Generacion de cadenas de expresion EISV completas a partir de un vector de estado dinamico (medias, derivadas y segundas derivadas).
- Inferencia sin dependencias externas: solo `json` y `os` de la biblioteca estandar de Python.
- Ejecucion en hardware de muy bajos recursos (objetivo: Raspberry Pi 4).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de lenguaje natural.
- Capacidades multilingues: no disponibles; el vocabulario de salida es un conjunto cerrado de tokens simbolicos.

## Casos de uso

- Control de expresividad en robotica social de bajo consumo: el modelo traduce el estado dinamico interno de un agente (medias y derivadas EISV) a una expresion simbolica concreta, ejecutable en la propia Raspberry Pi del robot sin conexion a red ni GPU.
- Despliegue en dispositivos sin Python científico: al requerir solo la biblioteca estandar, puede integrarse en entornos embebidos donde instalar scikit-learn o numpy no es viable, manteniendo la logica de inferencia identica a la del entrenamiento.
- Prototipado rapido de sistemas de expresion: permite iterar sobre la capa de generacion de expresiones sin cargar un LLM de 4B parametros, reduciendo el ciclo de desarrollo en el host fisico Lumen.
- Simulacion por lotes de trayectorias EISV: al ser un modelo de arboles con inferencia determinista y barata, puede procesar grandes volumenes de ventanas para analisis offline de coherencia expresiva.
- Sustituto del profesor en produccion con restricciones termicas: en escenarios donde el LoRA sobre Qwen3-4B no cabe o consume demasiada energia, el estudiante ofrece una alternativa de 13 MB con coherencia medida de 0,998 en el conjunto de evaluacion.
- Educacion y divulgacion: sirve como ejemplo reproducible de destilacion de un LLM a un ensemble de arboles serializado en JSON, util para cursos sobre compresion de modelos y edge ML.
- Pruebas de regresion del pipeline Lumen: al estar sus metricas registradas en `training_metrics.json` y `eval_results.json`, puede usarse como referencia fija para detectar desviaciones en futuras versiones del profesor.

## Benchmarks y rendimiento

Resultados sobre 1.080 ventanas retenidas (mismo split estratificado que el entrenamiento), segun la model card:

| Metrica | Estudiante (RF) | Baseline basado en reglas |
|---|---|---|
| Coherencia | 0,998 | 0,500 |
| Concordancia token 1 | 0,369 | no disponible |
| Concordancia de patron | 0,467 | no disponible |
| Concordancia completa (las 3 coinciden) | 0,090 | no disponible |

La coherencia premia cualquier token dentro de la region de alta afinidad de la forma, por lo que esta practicamente saturada. El estudiante reproduce la estructura de afinidad forma-token, no las elecciones especificas del profesor. La coherencia del profesor (0,952) se midio sobre 500 ventanas reales de Lumen, un conjunto distinto, por lo que no es directamente comparable. La model card corrige cifras anteriores (coherencia 0,986 y concordancias 0,688 / 0,652 / 0,403) que provenian de un split defectuoso en el que 871 de las 1.080 filas "retenidas" eran de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no usa GPU y opera en CPU con aproximadamente 13 MB de JSON en memoria.
- GPU recomendadas: ninguna; el objetivo es CPU ARM de 1,5 GHz.
- Cabe en cualquier GPU consumer y en hardware embebido; el objetivo declarado es Raspberry Pi 4 (4 GB de RAM).
- Opciones de despliegue: modulo `student_inference.py` incluido, sin dependencias; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la inferencia recorre 50 arboles de profundidad maxima 12 por cada uno de los tres clasificadores.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Coherencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EISV-Lumen Student | RandomForest destilado | ~13 MB JSON | No aplica | 0,998 (test propio) | Apache 2.0 | Hugging Face |
| EISV-Lumen Teacher | LoRA sobre Qwen3-4B | ~4B parametros | No disponible | 0,952 (500 ventanas reales) | No disponible | Hugging Face |
| Baseline basado en reglas | Reglas con afinidad ponderada | No aplica | No aplica | 0,500 | No disponible | Referencia interna de la model card |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La concordancia exacta con el profesor es baja: 47% en patron, 37% en primer token y solo 9% en las tres decisiones simultaneas. El modelo imita la estructura de afinidad, no las elecciones concretas del profesor.
- La coherencia de 0,998 esta medida en un conjunto propio y con una metrica casi saturada; no debe compararse con la cifra de 0,952 del profesor, obtenida sobre ventanas reales distintas.
- El escalador se ajusto sobre las 5.400 filas, incluidas las de test, por lo que las filas retenidas no son completamente ineditas para el pipeline.
- La procedencia de las ventanas (reales frente a sinteticas) no se registro por fila, lo que limita el analisis de sesgo en los datos de entrenamiento.
- El vocabulario de salida es cerrado (15 tokens y 5 patrones); no puede generar texto libre ni adaptarse a nuevas formas o tokens sin reentrenamiento.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento fuera de la distribucion de formas EISV contempladas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de la calidad del profesor y de un dataset del Hub cuya composicion real y sintetica no esta documentada en detalle.
- Para produccion, conviene validar la coherencia sobre ventanas reales del dominio de despliegue, ya que las metricas publicadas proceden de un split estratificado interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hikewa/eisv-lumen-student
- Modelo profesor: https://huggingface.co/hikewa/eisv-lumen-teacher
- Dataset de trayectorias: https://huggingface.co/datasets/hikewa/unitares-eisv-trajectories
- Repositorio del proyecto: https://github.com/cirwel/eisv-lumen
- Pull request de correccion de metricas: https://github.com/cirwel/eisv-lumen/pull/10
