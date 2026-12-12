# da24b046/leak-curber-submission-15

## Resumen

Submission 15 es un sistema de prediccion de numeros EC (Enzyme Commission) de enzimas a partir de reacciones quimicas representadas como SMILES de reaccion. Lo desarrolla el usuario da24b046 y se publica como un ensemble offline que combina cinco expertos neuronales con recuperacion por vecinos mas cercanos basada en embeddings. El objetivo es mapear una reaccion a un unico numero EC completamente especificado (cuatro niveles), una tarea central en anotacion funcional de enzimas y en biologia sintetica.

El modelo no es un transformer generativo, sino un ensemble de clasificadores y recuperadores especializados en representaciones de reacciones: fingerprints DRFP, conteos de subestructuras moleculares, caracteristicas dispersas, contexto funcional y n-gramas de caracteres. La fusion combina probabilidades neuronales y de recuperacion con pesos fijos, correccion jerarquica por nivel EC y calibracion por temperatura. No requiere GPU ni acceso a internet: la inferencia se ejecuta con NumPy, SciPy y RDKit.

Es relevante para equipos que necesitan un pipeline reproducible y autocontenido de anotacion EC, con una interfaz de entrada/salida bien definida (Parquet a JSON Lines) y un contenedor Docker preparado para ejecucion offline. La metrica objetivo declarada es la precision top-1 a nivel EC 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cinco expertos neuronales (encoders de reaccion) mas recuperacion por vecinos mas cercanos sobre embeddings |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por reaccion individual, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos en formato NPZ, no cuantizado) |
| Idiomas soportados | no disponible (dominio quimico, no linguistico) |
| Licencia | no disponible (incluye aviso de licencia DRFP en `DRFP_LICENSE.txt`) |
| Formato de pesos | NPZ (NumPy) y JSON para metadatos y mapeos de clases |
| Tamano del repositorio | 0,9 GB |
| Entrada | Parquet con columnas `id` y `rxn_smiles` |
| Salida | JSON Lines con `id` y `prediction` (lista con un EC) |
| Dependencias de inferencia | NumPy, SciPy, RDKit (PyTorch, GPU e internet no requeridos) |

## Arquitectura y entrenamiento

El sistema integra cinco expertos con cabezas de prediccion distintas. Un encoder de fingerprints de reaccion (DRFP) combinado con conteos de subestructuras moleculares cambiadas y conservadas, un encoder hibrido que mezcla caracteristicas dispersas y fingerprints densos, un encoder disperso de subestructuras con clasificador EC plano, un encoder de contexto funcional sobre fingerprints aumentados y un encoder de cambios de caracteres basado en n-gramas de 3 a 5 caracteres con proyeccion de 256 dimensiones, LayerNorm, ReLU y embedding firmado de 256 dimensiones. Cuatro de los expertos usan cabezas coseno jerarquicas sobre la taxonomia EC; el encoder disperso usa un clasificador plano.

La fusion de predicciones es determinista y esta documentada con precision: se agrupan los cuatro primeros expertos con pesos 0,25 / 0,25 / 0,125 / 0,375, media de potencia 0,25 y nitidez de probabilidad 0,85; se recuperan los cinco vecinos mas cercanos por experto, se convierten similitudes en votos de anotacion con temperatura 0,02 y se agrupan con los mismos pesos; se combinan 95 por ciento de probabilidades neuronales con 5 por ciento de recuperacion, se aplica una correccion de nivel EC 3 con fuerza 0,15 y finalmente se mezcla 95 por ciento de esa distribucion con 5 por ciento del experto de cambios de caracteres, calibrado a temperatura 0,75. El experto de caracteres se reentreno durante 16 epocas con semilla 3410 y un calendario de learning rate fijo de 40 epocas; sus logits se redondean a cuatro decimales antes de la calibracion.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplica en este dominio). El entrenamiento es supervisado sobre reacciones con anotaciones EC, con agrupacion por cadena exacta de entrada y retencion del primer ID.

## Capacidades

- Prediccion de un numero EC completamente especificado (cuatro niveles) a partir de SMILES de reaccion.
- Clasificacion jerarquica sobre la taxonomia EC mediante cabezas coseno y correccion por nivel.
- Recuperacion por similitud de embeddings sobre un indice de reacciones de entrenamiento.
- Featurizacion quimica multiple: DRFP, conteos de subestructuras, caracteristicas dispersas, contexto funcional y n-gramas de caracteres.
- Inferencia completamente offline, sin GPU ni acceso a red.
- Interfaz de linea de comandos reproducible con entrada Parquet y salida JSON Lines.
- Agrupacion de reacciones identicas por cadena exacta y retencion del primer ID.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking; es un clasificador de dominio especifico.

## Casos de uso

- Anotacion funcional de enzimas en pipelines de bioinformatica: dado un conjunto de reacciones en Parquet, el modelo devuelve un EC por reaccion, adecuado para enriquecer bases de datos metabolicas de forma batch y offline.
- Curacion de bases de datos de reacciones: el ensemble y la recuperacion por vecinos permiten priorizar candidatos EC para revision manual, reduciendo el volumen de anotaciones a revisar.
- Biologia sintetica y diseno de rutas metabolicas: asignar EC a reacciones candidatas ayuda a identificar enzimas compatibles en el diseno de vias, con la ventaja de no requerir GPU ni conexion.
- Integracion en entornos con restricciones de red: el contenedor Docker con `--network none` permite ejecutar el pipeline en infraestructura aislada o regulada, algo habitual en entornos farmaceuticos y clinicos.
- Evaluacion comparativa de pipelines de anotacion: al ser un ensemble determinista con hiperparametros documentados, sirve como referencia reproducible frente a otros metodos de prediccion EC.
- Reproduccion de experimentos: la estructura modular (`runtime.py`, `ensemble_runtime.py`, `new_ensemble_runtime.py`, etc.) facilita auditar y modificar cada etapa de la fusion y de la recuperacion.
- Procesamiento por lotes en CPU: con 2 CPUs y 16 GB de memoria segun el ejemplo del Dockerfile, encaja en servidores modestos para lotes medianos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define la metrica de ranking (precision top-1 a nivel EC 4, con credito fraccional 1/n cuando hay multiples anotaciones validas) pero no incluye cifras de evaluacion.

## Requisitos de hardware

- Inferencia en CPU: el autor documenta ejecucion con `--cpus 2 --memory 16g` y sin GPU.
- VRAM: no aplica; no se requiere GPU.
- GPU recomendadas: ninguna; PyTorch y el acceso a GPU no son necesarios.
- Cabe en hardware consumer: si, en cualquier maquina con CPU x86-64, Python y suficiente RAM (16 GB en el ejemplo del contenedor).
- Opciones de despliegue: Docker (`docker build` y `docker run` con `--network none`), o ejecucion directa de `predict.py` con las dependencias de `requirements.txt`.
- Latencia y throughput: no disponibles; dependen del tamano del lote y del coste de featurizacion RDKit y de la busqueda de vecinos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni referencias a modelos comparables de prediccion EC, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia de uso, lo que impide confirmar si el uso comercial esta permitido; solo consta un aviso de licencia DRFP en `DRFP_LICENSE.txt`.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Dominio estrictamente quimico: no es un modelo de lenguaje; no admite prompts, tool calling ni conversacion.
- Agrupacion por cadena exacta: las reacciones no se canonicalizan para agrupar, por lo que variantes de la misma reaccion pueden tratarse como entradas distintas.
- Dependencia de RDKit: la featurizacion y el preprocesado requieren RDKit, lo que condiciona el entorno de ejecucion.
- Riesgo de error en EC poco representados: al ser un clasificador con recuperacion sobre el conjunto de entrenamiento, el rendimiento puede degradarse en clases EC raras o ausentes; no se aportan cifras.
- Salida unica: devuelve un solo EC por reaccion, sin distribucion de probabilidad expuesta en la salida JSON Lines.
- Sin informacion sobre sesgos: no se documentan sesgos del dataset ni su composicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/da24b046/leak-curber-submission-15
