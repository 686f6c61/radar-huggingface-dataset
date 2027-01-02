# asterbraid/sedweave-1.5b-synthetic-v2

## Resumen

Sedweave 1.5B Synthetic v2 es un fine-tune por LoRA del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario asterbraid en Hugging Face. Su tarea es muy concreta: traducir una peticion en ingles de procesamiento de texto, junto con una entrada representativa, a un unico comando `sed` ejecutable y sin explicaciones. El adaptador LoRA se ha fusionado en los pesos estandar de Transformers para permitir inferencia local y offline sin claves de API.

El modelo tiene 1.543.714.304 parametros y hereda la arquitectura y el tokenizador de la familia Qwen2.5-Coder. Se distribuye en safetensors y tambien en formato GGUF (Q4_K_M y Q8_0) para su uso con llama.cpp u Ollama, lo que facilita su despliegue en equipos de consumo. La relevancia practica radica en que convierte una tarea de edicion de texto en linea de comandos, tradicionalmente resuelta a mano, en una generacion verificable por ejecucion.

La evaluacion publicada por el autor se limita a conjuntos sinteticos: el modelo obtiene un 100 % de comandos validos y correctos sobre 1700 filas de test generadas por gramatica, frente al 0 % de la base. Es un resultado en distribucion, no una medida de competencia general en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 1024) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en BF16 safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros con licencia Apache 2.0. Sobre el se aplico un ajuste LoRA de rango 32 y alpha 64, con dropout de 0,05, dirigido a las proyecciones de atencion y MLP. Tras el entrenamiento, el adaptador se fusiono en los pesos ordinarios de Transformers. El entrenamiento uso una epoca con decaimiento coseno, tasa de aprendizaje de 5e-05, tamano de lote efectivo de 64, longitud maxima de secuencia de 1024, optimizacion en FP32 por estabilidad numerica, exportacion en BF16, AdamW no fusionado y norma maxima de gradiente de 0,5.

Los datos provienen del dataset asterbraid/sedweave-data: 36.800 filas de entrenamiento y 2.320 de validacion, de las que se muestrearon 500 para evaluacion durante el entrenamiento. La version 2 anade 6.200 filas de entrenamiento y 620 de validacion repartidas en 31 familias generales de `sed`, entre ellas coincidencia sin distincion de mayusculas, rangos, sustituciones, extraccion de campos, insercion, manejo de espacios, union y conversion de mayusculas. Cada comando de referencia del dataset se ejecuto sobre dos entradas con GNU sed. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de comandos `sed` a partir de una peticion en ingles y una entrada de texto de ejemplo.
- Contrato de salida estricto: un unico comando `sed` sin nombre de fichero, sin pipeline, sin Markdown y sin explicaciones.
- Tareas cubiertas: sustituciones globales y condicionadas, coincidencia sin distinguir mayusculas, rangos de lineas, extraccion de campos, insercion, gestion de espacios en blanco, union de lineas y conversion de mayusculas y minusculas.
- Ejecucion verificable: el autor proporciona utilidades CLI y Python que pueden ejecutar el comando con una barrera de seguridad (`sedweave.execution.run_sed`) que solo admite `sed` sobre stdin/stdout.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Automatizacion de tareas de edicion repetitivas en scripts: el modelo recibe una peticion como "reemplaza toda aparicion de amber por delta" y una muestra de la entrada, y devuelve un comando `sed` listo para insertar en un script existente.
- Limpieza y normalizacion de ficheros de registro en pipelines de datos: extraccion de campos, union de lineas partidas y tratamiento de espacios en blanco se pueden generar a partir de una descripcion en lenguaje natural y una muestra del fichero.
- Asistencia a usuarios inexpertos en linea de comandos: una interfaz puede pedir al modelo el comando y mostrarlo o ejecutarlo con la barrera de seguridad, reduciendo la probabilidad de errores de sintaxis.
- Generacion de pruebas y ejemplos para formacion: el modelo produce comandos canonicos para familias de tareas, utiles como material docente o como base de comparaciones.
- Preprocesado local y offline de datos sensibles: al ejecutarse sin API externa y con el formato GGUF, puede desplegarse en portatiles o equipos de escritorio donde los datos no deben salir de la maquina.
- Evaluacion de modelos pequenos y de tecnicas de verificacion por ejecucion: sirve como caso de referencia para medir lo que logra un ajuste LoRA de 1,5B en una tarea de generacion de codigo verificable frente a un modelo base.

## Benchmarks y rendimiento

Evaluacion del autor con generacion codiciosa, una prediccion por fila. "Valido" significa que `sed` ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en la segunda. Solo se eliminan tokens especiales finales; no se repara el Markdown.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 0,0 % (0/1700) | 0,0 % (0/1700) |
| Sedweave 1.5B Synthetic v2 | 100,0 % (1700/1700) | 100,0 % (1700/1700) |

El conjunto de test son 1700 filas generadas por la misma gramatica y las mismas 34 familias de tareas que el entrenamiento, con registros aleatorios distintos. Mide comportamiento en distribucion, no competencia general.

| Modelo | Valido sintetico | Correcto sintetico | Valido desarrollo | Correcto desarrollo |
|---|---:|---:|---:|---:|
| Sedweave 1.5B Synthetic, Transformers | 1700/1700 | 1700/1700 | 31/31 | 25/31 |
| Sedweave 1.5B Synthetic, Q4_K_M | 1700/1700 | 1700/1700 | 31/31 | 26/31 |
| Sedweave 1.5B Synthetic v2, Transformers | 1700/1700 | 1700/1700 | 31/31 | 31/31 |
| Sedweave 1.5B Synthetic v2, Q4_K_M | 1700/1700 | 1700/1700 | 31/31 | 31/31 |

El split `challenge_test` de Sedweave Data contiene 31 tareas sinteticas originales ajenas a las familias de la gramatica inicial. Segun el autor, guiaron la expansion de las familias de entrenamiento, por lo que no es un benchmark virgen y la puntuacion de desarrollo puede ser optimista. Las predicciones y resumenes completos estan en el directorio `evaluation/` del repositorio.

## Requisitos de hardware

- Pesos completos en BF16: aproximadamente 3 GB de VRAM para cargar los 1543 millones de parametros (el repositorio ocupa 5,7 GB en total).
- GGUF Q4_K_M: en torno a 1 GB de memoria, apto para GPUs de consumo con 4 GB o mas y tambien para CPU.
- GGUF Q8_0: en torno a 1,7-2 GB de memoria; disponible para quien prefiera mayor precision, sin evaluacion separada de exactitud.
- GPU recomendadas: cualquier GPU de consumo moderna con 4-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060 o superiores); cabe tambien en Apple Silicon mediante llama.cpp. El modelo es pequeno, por lo que la latencia en GPU es baja, aunque no se publican cifras de throughput ni de latencia.
- Despliegue: Transformers (el repositorio incluye un paquete Python con CLI `sedweave`), llama.cpp (`llama-server -m sedweave-1.5b-synthetic-v2.Q4_K_M.gguf --host 127.0.0.1 --port 8080`) y Ollama (`ollama create sedweave-1.5b-synthetic-v2 -f Modelfile`). Tags de la ficha sugieren soporte de text-generation-inference y endpoints compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Sedweave 1.5B Synthetic v2 | 1.543.714.304 | No disponible | 100 % valido y correcto (1700/1700) en test sintetico | Apache 2.0 | safetensors, GGUF |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | Aproximadamente 1.500 millones | No disponible | 0 % (0/1700) en el mismo test: envuelve la salida en Markdown y suele emitir pipelines | Apache 2.0 | safetensors |
| Sedweave 1.5B Synthetic (v1) | ~1.500 millones | No disponible | 100 % en sintetico, 25/31 TF y 26/31 Q4_K_M en desarrollo | Apache 2.0 | safetensors, GGUF |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite ingles y una unica entrada por peticion.
- La tarea se restringe a `sed`: no genera nombres de fichero, ediciones in situ, comandos de fichero (`w`, `r`), pipelines externos ni ejecucion de shell.
- La evaluacion es sintetica y en distribucion; las 31 tareas de desarrollo guiaron la expansion del entrenamiento, por lo que la puntuacion puede ser optimista. No hay evidencia de generalizacion a peticiones reales fuera de las familias entrenadas.
- Riesgo de alucinacion presente: un comando valido sintacticamente puede implementar una peticion incorrecta. El autor recomienda revisar los comandos antes de usarlos; el CLI y el Space aplican una barrera con limites de CPU, memoria, tamano de fichero y tiempo.
- La barrera de seguridad rechaza pipelines, ediciones in situ y comandos de fichero; cualquier integracion debe respetar esas restricciones o asumir el riesgo.
- La cuantizacion Q8_0 no tiene evaluacion de exactitud separada.
- Licencia Apache 2.0, que permite uso comercial, con las obligaciones habituales (atribucion y aviso de cambios).

## Enlaces

- Modelo: https://huggingface.co/asterbraid/sedweave-1.5b-synthetic-v2
- Dataset: https://huggingface.co/datasets/asterbraid/sedweave-data
- Demo: https://huggingface.co/spaces/asterbraid/sedweave-1.5b-synthetic-v2-demo
- Repositorio para clonado y CLI: https://huggingface.co/asterbraid/sedweave-1.5b-synthetic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
