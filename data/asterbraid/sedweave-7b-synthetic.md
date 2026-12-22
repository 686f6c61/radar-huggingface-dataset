# asterbraid/sedweave-7b-synthetic

## Resumen

Sedweave 7B Synthetic es un ajuste fino mediante LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por asterbraid, especializado en una tarea muy concreta: traducir una peticion en ingles de procesamiento de texto, junto con una entrada representativa, a un unico comando `sed` ejecutable. El modelo esta pensado para inferencia local y offline, sin dependencia de APIs externas, y su salida sigue un contrato estricto: un comando `sed` desnudo, sin nombre de fichero, sin pipeline, sin Markdown y sin explicaciones.

El modelo parte de una arquitectura transformer densa de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) y hereda la ventana de contexto de su base, Qwen2.5-Coder-7B-Instruct. Su relevancia radica en que aborda un problema acotado y verificable: la generacion de comandos de shell para transformaciones de texto, donde la correccion se puede comprobar ejecutando el comando sobre las entradas de referencia. Frente al modelo base, que segun la model card producia predicciones envueltas en Markdown y pipelines de shell, Sedweave alcanza un 100 % de validez y correccion en el conjunto de test sintetico (1700/1700), aunque con una generalizacion limitada fuera de la distribucion de entrenamiento.

Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y builds cuantizados GGUF (Q4_K_M y Q8_0), lo que facilita su despliegue en entornos locales mediante Transformers, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); pesos completos en safetensors (BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Sedweave 7B Synthetic es un ajuste fino LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer denso de aproximadamente 7,6 mil millones de parametros. El adaptador LoRA se entreno con rango 32, alpha 64 y dropout 0,05, aplicado a las proyecciones de atencion y MLP, y posteriormente se fusiono en los pesos ordinarios de Transformers para permitir inferencia local directa. El entrenamiento uso una sola epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se realizo en FP32 por estabilidad numerica con AdamW no fusionado y norma maxima de gradiente 0,5, exportando finalmente en BF16.

El conjunto de datos, asterbraid/sedweave-data, contiene 30600 filas con 1700 filas de validacion, generadas a partir de 34 familias de tareas gramaticales. Cada comando de referencia del dataset se ejecuto sobre dos entradas con GNU sed, de modo que las etiquetas estan verificadas por ejecucion. No se menciona el uso de RLHF ni DPO; el entrenamiento es de ajuste supervisado sobre pares peticion/entrada/comando. La innovacion principal no es arquitectonica sino de contrato de salida y verificacion: el modelo aprende a emitir exclusivamente un comando `sed` valido y ejecutable, eliminando el envoltorio Markdown y los pipelines que producia el modelo base.

## Capacidades

- Generacion de comandos `sed` a partir de una peticion en ingles y una entrada representativa.
- Contrato de salida estricto: un unico comando `sed` desnudo, sin nombre de fichero, pipeline, Markdown ni explicacion.
- Generacion de codigo orientada a transformaciones de texto (text-to-code).
- Salidas verificadas por ejecucion en el conjunto de entrenamiento y test sintetico.
- Capacidad conversacional heredada de la base, aunque el uso previsto es la generacion de comandos.
- Soporte de inferencia local y offline sin clave de API.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Automatizacion de tareas de limpieza de texto en scripts de shell: el modelo traduce peticiones como "reemplaza todas las apariciones de amber por delta" a un comando `sed` listo para ejecutar, util en pipelines de datos donde se necesita transformar ficheros de texto de forma reproducible.
- Generacion de comandos para administradores de sistemas: permite obtener rapidamente un `sed` correcto para sustituciones, eliminacion de lineas o filtrado por patrones, reduciendo errores de sintaxis en expresiones regulares.
- Asistente integrado en herramientas de linea de comandos: el CLI incluido (`sedweave`) acepta una peticion y una entrada por stdin y devuelve el comando, con opcion `--run` para ejecutarlo bajo una guarda de seguridad.
- Educacion y documentacion tecnica: sirve para mostrar ejemplos de comandos `sed` a partir de descripciones en lenguaje natural, con la ventaja de que la salida es un comando ejecutable y no una explicacion.
- Prototipado de transformaciones de datos en entornos sin conexion: al no requerir API, puede desplegarse en maquinas aisladas para generar comandos sobre datos sensibles que no deben salir del entorno.
- Evaluacion de modelos de generacion de codigo: el dataset sintetico y las metricas de validez y correccion por ejecucion lo convierten en un banco de pruebas controlado para estudiar generalizacion fuera de distribucion (split `challenge_test`).
- Integracion en flujos de CI/CD para validar comandos generados: la funcion `sedweave.execution.run_sed` restringe la ejecucion a `sed` sobre stdin/stdout y rechaza nombres de fichero, ediciones in-place, comandos de fichero, pipes y ejecucion de shell, con limites de CPU, memoria, tamano de fichero y tiempo.

## Benchmarks y rendimiento

Greedy generation, una prediccion por fila. "Valid" significa que `sed` ejecuta el comando sobre la entrada primaria; "Correct" exige igualdad exacta de salida en la entrada primaria y en la segunda. Solo se eliminan los tokens especiales finales; no se repara el Markdown.

| Modelo | Test valid | Test correct |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 0,0 % (0/1700) | 0,0 % (0/1700) |
| Sedweave 7B Synthetic | 100,0 % (1700/1700) | 100,0 % (1700/1700) |

El split de test contiene 1700 filas generadas por gramatica de las mismas 34 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribucion, no competencia general en el mundo real.

Desafio de generalizacion original (split `challenge_test`, 31 tareas sinteticas fuera de las familias gramaticales originales):

| Modelo | Synthetic valid | Synthetic correct | Challenge valid | Challenge correct |
|---|---:|---:|---:|---:|
| Sedweave 0.5B Synthetic, Transformers | 1700/1700 | 1700/1700 | 30/31 | 21/31 |
| Sedweave 0.5B Synthetic, Q4_K_M | 1700/1700 | 1700/1700 | 28/31 | 20/31 |
| Sedweave 1.5B Synthetic, Transformers | 1700/1700 | 1700/1700 | 31/31 | 25/31 |
| Sedweave 1.5B Synthetic, Q4_K_M | 1700/1700 | 1700/1700 | 31/31 | 26/31 |
| Sedweave 7B Synthetic, Transformers | 1700/1700 | 1700/1700 | 29/31 | 27/31 |
| Sedweave 7B Synthetic, Q4_K_M | 1700/1700 | 1700/1700 | 29/31 | 27/31 |

El modelo de 7B mejora la correccion frente a los modelos de 0.5B y 1.5B, pero sigue limitado fuera de la distribucion de entrenamiento. El build Q4_K_M paso una comprobacion de generacion real; el Q8_0 no se evaluo por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Para un modelo denso de 7,6 mil millones de parametros, los pesos en BF16 ocupan aproximadamente 15 GB, mientras que el build Q4_K_M (GGUF) reduce el requisito a una horquilla del orden de 4-5 GB, y Q8_0 a unos 8 GB; estas cifras son estimaciones basadas en el tamano de los pesos, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 8 GB o mas de VRAM usando Q4_K_M, segun el tamano de los pesos; no confirmado por el autor.
- Opciones de despliegue: Transformers (pesos safetensors), llama.cpp (`llama-server -m sedweave-7b-synthetic.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create sedweave-7b-synthetic -f Modelfile`), text-generation-inference (tag incluido) y endpoints compatibles. Requiere Python 3.10+ y `sed`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test correct | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 7B Synthetic | 7,6 B | No disponible | 100,0 % (1700/1700) | Apache-2.0 | safetensors, GGUF (Q4_K_M, Q8_0) |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6 B (base) | No disponible | 0,0 % (0/1700) | Apache-2.0 | safetensors, GGUF |
| Sedweave 1.5B Synthetic | 1,5 B | No disponible | 100,0 % en sintetico; 26/31 en challenge (Q4_K_M) | Apache-2.0 | safetensors, GGUF |
| Sedweave 0.5B Synthetic | 0,5 B | No disponible | 100,0 % en sintetico; 20/31 en challenge (Q4_K_M) | Apache-2.0 | safetensors, GGUF |

La comparativa se limita a la familia Sedweave y su modelo base, ya que la informacion proporcionada no incluye otros modelos comparables de la misma tarea. En el desafio fuera de distribucion, el 7B obtiene 27/31 correctos frente a 26/31 del 1.5B y 20/31 del 0.5B, con un 29/31 de validez ligeramente inferior al 31/31 del 1.5B.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta peticiones en otros idiomas.
- Solo `sed` de entrada unica: no genera nombres de fichero, ediciones in-place, comandos de fichero, pipelines externos ni ejecucion de shell.
- El conjunto de test es sintetico y en distribucion, por lo que no establece precision general en el mundo real.
- Las salidas pueden ser sensibles a la formulacion de la peticion; se recomienda usar operaciones y patrones explicitos.
- Un comando valido puede implementar la peticion equivocada; hay que revisar los comandos generados antes de usarlos.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada, aunque el contrato de salida y la verificacion por ejecucion reducen el riesgo de comandos invalidos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: codigo y pesos fusionados bajo Apache-2.0; los datos de entrenamiento son CC-BY-4.0, por lo que conviene revisar `LICENSE` y `NOTICE` para atribucion.
- La ejecucion de comandos debe hacerse con la guarda `sedweave.execution.run_sed`, que aplica limites de CPU, memoria, tamano de fichero y tiempo; no se debe ejecutar la salida sin revision.
- El build Q8_0 no tiene evaluacion de precision separada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-7b-synthetic
- Dataset: https://huggingface.co/datasets/asterbraid/sedweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-7b-synthetic-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
