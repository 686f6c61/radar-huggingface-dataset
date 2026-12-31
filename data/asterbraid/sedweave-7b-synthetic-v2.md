# asterbraid/sedweave-7b-synthetic-v2

## Resumen

Sedweave 7B Synthetic v2 es un ajuste fino por LoRA de Qwen/Qwen2.5-Coder-7B-Instruct (7.615.616.512 parametros) entrenado por el usuario asterbraid para una unica tarea: traducir una peticion en ingles de procesamiento de texto, junto con una muestra representativa de la entrada, a un comando `sed` desnudo, sin nombre de fichero, sin tuberias y sin explicaciones. El adaptador se fusiono en pesos estandar de Transformers, por lo que la inferencia es local y offline, sin dependencia de claves de API ni de servicios externos.

El modelo resuelve un problema acotado pero frecuente en automatizacion de linea de comandos y pipelines de datos: generar expresiones de sustitucion, extraccion de campos, insercion, uniones y gestion de espacios en blanco en `sed`. Su relevancia actual radica en el ciclo de verificacion por ejecucion: cada comando de referencia del conjunto de datos se ejecuto con GNU `sed` sobre dos entradas distintas, y la evaluacion mide tanto validez sintactica como igualdad exacta de salida.

La version 2 amplia la cobertura a 31 familias generales de `sed` (6.200 filas de entrenamiento y 620 de validacion adicionales) y pasa el conjunto de desafio sintetico de 29/31 a 31/31 en validez y correccion. Publica 633 descargas y 1 like desde su subida el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2 (Qwen/Qwen2.5-Coder-7B-Instruct), ajuste fino LoRA fusionado en pesos estandar |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la longitud maxima de secuencia durante el entrenamiento fue 1024 tokens) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); BF16 en pesos Transformers; cuantizacion de Transformers disponible mediante el tag `base_model:quantized` |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.6 mil millones de parametros. Sobre esa base se aplico un ajuste fino LoRA de rango 32, alpha 64 y dropout 0.05, dirigido a las proyecciones de atencion y MLP, que se fusiono en los pesos finales para obtener un modelo ordinario de Transformers. El entrenamiento se ejecuto durante una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024 tokens, con optimizacion en FP32, exportacion en BF16, AdamW no fusionado y norma maxima de gradiente 0.5.

Los datos provienen del conjunto asterbraid/sedweave-data: 36.800 filas de entrenamiento y 2.320 de validacion, de las cuales 500 se muestrearon para evaluacion durante el entrenamiento. La version 2 anade 6.200 filas de entrenamiento y 620 de validacion repartidas en 31 familias generales de `sed`, que incluyen coincidencia insensible a mayusculas, rangos, sustituciones, extraccion de campos, insercion, manejo de espacios en blanco, uniones y conversion de mayusculas. No se mencionan RLHF ni DPO. La innovacion tecnica destacable es el contrato de salida estricto (un unico comando `sed` desnudo) respaldado por verificacion por ejecucion con GNU sed sobre dos entradas por cada comando de referencia.

## Capacidades

- Generacion de comandos `sed` a partir de una peticion en ingles y una muestra de entrada representativa.
- Contrato de salida estricto: un comando desnudo, sin nombre de fichero, tuberia, Markdown ni explicaciones.
- Cobertura de 31 familias sinteticas de `sed` y del conjunto de desafio sintetico de 31 tareas originales fuera de las familias de la gramatica inicial.
- Coincidencia insensible a mayusculas, rangos de lineas, sustituciones globales, extraccion de campos, insercion, tratamiento de espacios en blanco, uniones y conversion de mayusculas.
- Capacidades de codigo heredadas de la base Qwen2.5-Coder-7B-Instruct (generacion de codigo general), aunque el ajuste esta especializado en la tarea `sed`.
- Inferencia local y offline; soporta `text-generation-inference` y `endpoints_compatible`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni vision en la informacion disponible.

## Casos de uso

- Limpieza de ficheros de log en produccion: el modelo genera un comando `sed` a partir de una muestra de log y una peticion como "elimina todas las lineas que contengan WARNING"; el CLI opcional ejecuta el comando con `sedweave.execution.run_sed` bajo limites de CPU, memoria, tamano de fichero y tiempo.
- Automatizacion de pipelines ETL de texto plano: dado un CSV o TSV de muestra, el modelo produce la expresion de extraccion de un campo concreto, evitando escribir manualmente regex en cada nueva fuente de datos.
- Normalizacion de datos en scripts de CI/CD: servicios de integracion pueden invocar el modelo para convertir peticiones en comandos `sed` verificados y aplicar cambios de formato en ficheros de configuracion o plantillas antes de empaquetar.
- Asistentes de terminal integrados en IDE o shell: el modelo traduce peticiones cortas en ingles y una muestra del texto pegada por el usuario a un comando `sed` ejecutable, con revision humana previa.
- Anonimizacion o sustitucion de identificadores en ficheros de prueba: peticiones como "reemplaza las direcciones de correo por example@correo.local" se convierten en una sustitucion global que actua linea a linea sobre stdin.
- Formacion y documentacion: el par de peticion, comando y salida ejecutada sirve como ejemplo didactico reproducible en talleres de linea de comandos, ya que cada prediccion viene acompanada de validacion por ejecucion.
- Evaluacion de modelos de generacion de codigo en tareas restringidas: el conjunto sintetico con igualdad exacta de salida permite medir el ajuste a un contrato de salida sin la ambiguedad habitual de los benchmarks de codigo abierto.

## Benchmarks y rendimiento

Greedy generation, una prediccion por fila. Valido significa que `sed` ejecuta el comando sobre la entrada principal; correcto exige igualdad exacta de salida en la entrada principal y en la segunda entrada. Solo se eliminan los tokens especiales finales; no se repara Markdown.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 0.0% (0/1700) | 0.0% (0/1700) |
| Sedweave 7B Synthetic v2 | 100.0% (1700/1700) | 100.0% (1700/1700) |

El test contiene 1700 filas generadas por la misma gramatica y las mismas 34 familias de tareas que el entrenamiento, con registros aleatorios distintos. Mide comportamiento en distribucion, no competencia general en texto del mundo real. El modelo base envuelve cada prediccion en bloques Markdown y suele emitir una tuberia de shell en lugar de un comando desnudo.

Conjunto de desafio sintetico (31 tareas originales fuera de las familias de la gramatica inicial):

| Modelo | Synthetic valido | Synthetic correcto | Challenge valido | Challenge correcto |
|---|---:|---:|---:|---:|
| Sedweave 7B Synthetic (version 1), Transformers | 1700/1700 | 1700/1700 | 29/31 | 27/31 |
| Sedweave 7B Synthetic (version 1), Q4_K_M | 1700/1700 | 1700/1700 | 29/31 | 27/31 |
| Sedweave 7B Synthetic v2, Transformers | 1700/1700 | 1700/1700 | 31/31 | 31/31 |
| Sedweave 7B Synthetic v2, Q4_K_M | 1700/1700 | 1700/1700 | 31/31 | 31/31 |

El build Q8_0 se proporciona por preferencia de precision, pero su precision no se evaluo de forma separada. Las predicciones completas y los resumenes estan incluidos en `evaluation/` del repositorio. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos BF16: aproximadamente 15-16 GB, coherente con 7.615.616.512 parametros a 2 bytes por peso mas overhead de activaciones y KV cache; el tamano total del repositorio es de 28,0 GB porque incluye multiples formatos.
- Con cuantizacion Q8_0: aproximadamente 8-9 GB de VRAM.
- Con cuantizacion Q4_K_M: aproximadamente 5-6 GB de VRAM, ejecutable en GPUs de consumo como RTX 3090, RTX 4070 Ti, RTX 4080 o RTX 4090, y tambien en Mac con Apple Silicon con memoria unificada suficiente.
- GPUs recomendadas para BF16 y mayor margen de contexto: A100 40 GB, H100, L40S o dos RTX 4090 en paralelo.
- Opciones de despliegue: Transformers (el repositorio incluye el paquete `sedweave.model.generate_command`), `text-generation-inference`, endpoints compatibles, llama.cpp mediante `llama-server -m sedweave-7b-synthetic-v2.Q4_K_M.gguf --host 127.0.0.1 --port 8080`, y Ollama con `ollama create sedweave-7b-synthetic-v2 -f Modelfile` segun `OLLAMA.md`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se indica que el build Q4_K_M paso una comprobacion de humo de generacion real.
- La CLI requiere Python 3.10 o superior y `sed` en el sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 7B Synthetic v2 | 7.615.616.512 | No disponible (entrenado con maximo 1024) | Ajuste fino de Qwen2.5-Coder-7B-Instruct para generar comandos `sed` | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | Aproximadamente 7.615.616.512 | No disponible | Modelo general de generacion de codigo | Apache-2.0 | Hugging Face, multiples formatos |
| Sedweave 7B Synthetic (version 1) | Aproximadamente 7.615.616.512 | No disponible | Version anterior del mismo ajuste | Apache-2.0 | Hugging Face |
| Modelos alternativos especializados en generacion de comandos de shell | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base es la mas significativa: el base acierta 0/1700 en el criterio de salida desnuda porque envuelve las predicciones en Markdown y anade tuberias, mientras que Sedweave v2 acierta 1700/1700 en el mismo conjunto sintetico.

## Limitaciones y advertencias

- Solo funciona eningles: el idioma declarado es `en` y las peticiones se modelan en ingles.
- Soporta unicamente `sed` sobre una entrada individual; no genera nombres de fichero, ediciones in-place, comandos de fichero, tuberias externas ni ejecucion de shell.
- El conjunto de test es sintetico y en distribucion; los resultados del 100.0% no establecen precision general en texto real. Las entradas son en gran medida disjuntas, pero pares peticion/comando identicos pueden reaparecer con entradas nuevas.
- La salida puede ser sensible a la redaccion de la peticion; el autor recomienda operaciones explicitas y patrones claros.
- Riesgo de alucinacion en la forma de comandos `sed` validos sintacticamente pero que implementan una peticion distinta: un comando valido puede perpetrar la operacion equivocada, por lo que hay que revisar las comandos generados antes de usarlos.
- El modelo solo emite texto; la ejecucion la realiza el CLI opcional o el Space mediante `sedweave.execution.run_sed`, que rechaza nombres de fichero, ediciones in-place, comandos de fichero, tuberias y ejecucion de shell, y aplica limites de CPU, memoria, tamano de fichero y tiempo de pared.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; el modelo base Qwen2.5-Coder-7B-Instruct tambien es Apache-2.0.
- La cuantizacion Q8_0 no fue evaluada de forma separada; no hay garantia documentada de su precision.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el uso debe restringirse a la tarea de traduccion peticion-entrada-comando.
- No se publican sesgos conocidos ni evaluaciones de robustez fuera del dominio sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-7b-synthetic-v2
- Conjunto de datos Sedweave Data: https://huggingface.co/datasets/asterbraid/sedweave-data
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/asterbraid/sedweave-7b-synthetic-v2-demo
- Modelo base Qwen/Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio clonable para CLI y pruebas de humo: https://huggingface.co/asterbraid/sedweave-7b-synthetic-v2
