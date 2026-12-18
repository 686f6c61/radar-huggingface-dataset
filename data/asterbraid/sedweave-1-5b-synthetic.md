# asterbraid/sedweave-1.5b-synthetic

## Resumen

Sedweave 1.5B Synthetic es un ajuste fino mediante LoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario asterbraid, especializado en una tarea muy concreta: traducir una peticion en ingles de procesamiento de texto, junto con una entrada representativa, a un unico comando `sed` ejecutable. El modelo se distribuye con los pesos ya fusionados en formato Transformers estandar, lo que permite inferencia local y offline sin claves de API.

La propuesta es relevante porque demuestra como un modelo pequeno de 1.543 millones de parametros puede superar ampliamente a su base en una tarea de dominio cerrado cuando se entrena con datos verificados por ejecucion: cada comando de referencia del dataset fue ejecutado con GNU sed sobre dos entradas distintas. Frente al modelo base, que obtiene un 0,0% de comandos validos en el conjunto de test, Sedweave 1.5B Synthetic alcanza un 100,0% de validez y correccion exacta en las 1700 filas del split sintetico.

El modelo esta pensado para entornos locales y despliegues ligeros, con variantes GGUF (Q4_K_M y Q8_0) y soporte para Ollama y llama.cpp. Su alcance es deliberadamente estrecho: solo ingles, solo `sed` y solo entrada unica por stdin, sin nombres de fichero, ediciones in-place ni tuberias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado sobre Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos Transformers en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.543 millones de parametros. Sobre esa base se aplico un ajuste LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atencion y MLP, y el adaptador se fusiono posteriormente en los pesos ordinarios de Transformers. El entrenamiento uso 30.600 filas del dataset asterbraid/sedweave-data, con 1.700 filas de validacion, durante una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024.

La innovacion principal esta en la verificacion por ejecucion del dataset: cada comando de referencia se ejecuto con GNU sed sobre dos entradas para garantizar que producia la salida esperada. El entrenamiento se realizo en FP32 por estabilidad numerica, con exportacion a BF16, AdamW no fusionado y norma maxima de gradiente 0,5. El contrato de salida es estricto: un unico comando `sed` sin nombre de fichero, tuberia, Markdown ni explicacion.

## Capacidades

- Generacion de comandos `sed` a partir de una peticion en ingles y una entrada de texto representativa.
- Cobertura de 34 familias de tareas en el conjunto de entrenamiento: sustituciones, coincidencias, rangos, extraccion de campos, insercion, manejo de espacios en blanco, union de lineas y conversion de mayusculas/minusculas.
- Salida en formato de contrato estricto: comando `sed` desnudo, sin Markdown ni explicaciones.
- Ejecucion verificada mediante el modulo `sedweave.execution.run_sed`, que acepta solo `sed` sobre stdin/stdout y rechaza nombres de fichero, ediciones in-place, comandos de fichero, tuberias y ejecucion de shell.
- Soporte de inferencia local y offline sin claves de API, con CLI incluida en el repositorio.
- Capacidad de generalizacion limitada a 31 tareas sinteticas fuera de la gramatica de entrenamiento (split `challenge_test`).
- No dispone de tool calling generico, modo de razonamiento extendido, vision, audio ni capacidades multilingues.

## Casos de uso

- Normalizacion de ficheros de log en pipelines de datos: el modelo genera el comando `sed` adecuado para sustituir, filtrar o reformatear lineas de log antes de ingerirlas en un sistema de analisis, con la ventaja de que el comando se puede revisar y ejecutar bajo el guard de seguridad incluido.
- Limpieza de ficheros CSV o TSV en procesos ETL: para tareas como eliminar espacios sobrantes, cambiar delimitadores o convertir mayusculas en columnas concretas, el modelo produce un comando `sed` de una linea que se integra en scripts de transformacion.
- Asistente interactivo para administradores de sistemas: dado un fichero de configuracion y una peticion en lenguaje natural, el modelo sugiere el comando `sed` exacto, reduciendo el tiempo de busqueda en manuales y evitando errores de sintaxis frecuentes.
- Generacion de comandos en herramientas de edicion masiva: integrado en un editor o IDE, permite al usuario describir una transformacion de texto y obtener el comando `sed` correspondiente para aplicarlo sobre la seleccion actual.
- Automatizacion de tareas de preprocesamiento en notebooks de ciencia de datos: el modelo traduce peticiones como "reemplaza todas las apariciones de amber por delta" en comandos reproducibles que se pueden versionar junto al codigo.
- Evaluacion y ensenanza de expresiones regulares: al producir comandos `sed` verificados por ejecucion, el modelo sirve como referencia para comparar la salida esperada con la obtenida y estudiar patrones de sustitucion.
- Despliegue en entornos con recursos limitados: con la variante Q4_K_M y llama.cpp u Ollama, el modelo puede ejecutarse en CPU o en GPU de consumo para tareas de transformacion de texto en local, sin dependencia de servicios externos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a generacion greedy, una prediccion por fila. "Valid" indica que `sed` ejecuta el comando sobre la entrada principal; "Correct" exige igualdad exacta de salida en la entrada principal y en la segunda entrada.

| Modelo | Test valid | Test correct |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 0,0% (0/1700) | 0,0% (0/1700) |
| Sedweave 1.5B Synthetic | 100,0% (1700/1700) | 100,0% (1700/1700) |

El split de test contiene 1700 filas generadas por gramatica de las mismas 34 familias de tareas que el entrenamiento, con registros aleatorios distintos. Mide comportamiento in-distribution, no competencia general en el mundo real. Los textos de entrada son disjuntos, aunque pueden repetirse pares peticion/comando identicos con entradas nuevas. El modelo base envuelve todas sus predicciones en Markdown y suele emitir una tuberia de shell en lugar de un comando `sed` desnudo.

Resultados en el split `challenge_test` de Sedweave Data (31 tareas sinteticas originales fuera de las familias de la gramatica, no usadas en entrenamiento ni seleccion de modelo):

| Modelo | Synthetic valid | Synthetic correct | Challenge valid | Challenge correct |
|---|---:|---:|---:|---:|
| Sedweave 0.5B Synthetic, Transformers | 1700/1700 | 1700/1700 | 30/31 | 21/31 |
| Sedweave 0.5B Synthetic, Q4_K_M | 1700/1700 | 1700/1700 | 28/31 | 20/31 |
| Sedweave 1.5B Synthetic, Transformers | 1700/1700 | 1700/1700 | 31/31 | 25/31 |
| Sedweave 1.5B Synthetic, Q4_K_M | 1700/1700 | 1700/1700 | 31/31 | 26/31 |

El modelo de 1.5B mejora la generalizacion respecto al de 0.5B, pero sigue limitado fuera de la distribucion de entrenamiento. Las predicciones crudas del challenge para ambos tamanos estan incluidas en `evaluation/`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en BF16 para los pesos Transformers (1.543 millones de parametros); alrededor de 1,0-1,2 GB en GGUF Q4_K_M y aproximadamente 1,7 GB en Q8_0.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16, como RTX 3050, RTX 4060 o superiores; A100 y H100 no son necesarias para este tamano, aunque funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y tambien en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Transformers (con el modulo `sedweave.model`), llama.cpp (`llama-server -m sedweave-1.5b-synthetic.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create sedweave-1.5b-synthetic -f Modelfile`, ver `OLLAMA.md`) y text-generation-inference por los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card indica que la variante Q4_K_M paso una prueba de humo de generacion real; Q8_0 se ofrece para usuarios que prefieran mayor precision, pero su exactitud no se evaluo por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea `sed` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 1.5B Synthetic | 1.543 M | No disponible (entrenamiento a 1024 tokens) | 100% valid/correct en test sintetico; 31/31 valid y 25/31 correct en challenge | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1.543 M | No disponible en la informacion proporcionada | 0,0% valid/correct en test sintetico | Apache-2.0 | Hugging Face |
| Sedweave 0.5B Synthetic | No disponible | No disponible | 100% valid/correct en test sintetico; 30/31 valid y 21/31 correct en challenge | Apache-2.0 | Hugging Face, GGUF |

La comparativa se limita a los modelos referenciados en la informacion proporcionada. No se dispone de datos de otros modelos especializados en generacion de comandos `sed` para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Solo soporta ingles y un unico `sed` de entrada unica; no admite nombres de fichero, ediciones in-place, comandos de fichero, tuberias externas ni ejecucion de shell.
- El conjunto de test es sintetico e in-distribution, por lo que no establece precision general en el mundo real. En el split `challenge_test` fuera de distribucion, el modelo acierta 25/31 en Transformers y 26/31 en Q4_K_M.
- Las salidas pueden ser sensibles a la formulacion de la peticion; se recomienda usar operaciones y patrones explicitos.
- Riesgo de alucinacion: el modelo puede emitir comandos sintacticamente validos que no implementen la peticion solicitada; la model card advierte de revisar los comandos generados antes de usarlos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado con datos sinteticos generados por gramatica, no refleja sesgos de corpus web, pero tampoco cubre variabilidad linguistica real.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct tambien es Apache-2.0.
- La ejecucion opcional mediante `sedweave.execution.run_sed` aplica limites de CPU, memoria, tamano de fichero y tiempo de reloj, pero no sustituye la revision humana de los comandos.
- La variante Q8_0 no tiene evaluacion de exactitud separada; solo Q4_K_M paso una prueba de humo de generacion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-1.5b-synthetic
- Dataset: https://huggingface.co/datasets/asterbraid/sedweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-synthetic-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
