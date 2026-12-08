# asterbraid/jqweave-0.5b-synthetic

## Resumen

Jqweave 0.5B Synthetic es un modelo de generacion de codigo especializado que traduce una peticion en ingles sobre procesamiento de JSON, junto con una entrada representativa, a un comando `jq` ejecutable. Lo desarrolla Asterbraid como un fine-tune LoRA de Qwen2.5-Coder-0.5B-Instruct, con el adaptador fusionado en pesos estandar de Transformers para inferencia local y offline. Resuelve un problema muy acotado: escribir comandos `jq` correctos es propenso a errores y requiere conocer la sintaxis del filtro, y este modelo automatiza esa traduccion con un contrato de salida estricto (un unico comando, sin nombre de fichero, sin pipeline de shell y sin Markdown).

El modelo tiene 494.032.768 parametros totales y una ventana de contexto derivada de la base Qwen2.5, aunque el entrenamiento se realizo con una longitud maxima de secuencia de 1024 tokens. Su relevancia es practica: con un tamano de 0,5B puede ejecutarse en CPU o en GPUs de consumo, sin clave de API, y ofrece un 100% de validez y correccion sobre su split de test sintetico de 3900 filas. Esa cifra mide comportamiento en distribucion, no competencia general en el mundo real.

La licencia es Apache-2.0 tanto para el codigo como para los pesos fusionados, y los datos de entrenamiento son CC-BY-4.0. El modelo solo soporta ingles y solo genera comandos `jq` de una unica entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; entrenamiento con longitud maxima de secuencia de 1024 tokens |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; pesos originales en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (pesos y codigo); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (Transformers), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se obtiene mediante un fine-tune LoRA con rango 32, alpha 64 y dropout 0.05, aplicado a las proyecciones de atencion y MLP. Tras el entrenamiento el adaptador se fusiona en los pesos ordinarios, de modo que la inferencia no requiere cargar el adaptador por separado. El entrenamiento uso 31.200 filas del dataset Jqweave Data, con 3.900 filas de validacion, una epoca, decaimiento coseno, learning rate 5e-05, tamano de batch efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se hizo en FP32 con AdamW no fusionado y norma maxima de gradiente 0.5, exportando finalmente en BF16.

La innovacion principal no esta en la arquitectura sino en el proceso de datos: cada comando de referencia del dataset fue ejecutado sobre dos entradas con jq 1.6, de modo que el modelo aprende de pares verificados por ejecucion. El split de test contiene 3900 filas generadas por gramatica a partir de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; los textos de entrada son disjuntos, aunque 100 pares peticion/comando se repiten con nuevas entradas. Esto mide comportamiento en distribucion y no una competencia amplia en escenarios reales.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y una entrada JSON representativa.
- Contrato de salida estricto: un unico comando `jq` sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicacion.
- Procesamiento de JSON: extraccion de campos, filtrado, transformacion y seleccion sobre una unica entrada.
- Generacion de codigo especializada en el lenguaje de filtros `jq`.
- Inferencia local y offline sin clave de API.
- Despliegue via Transformers, llama.cpp, Ollama y text-generation-inference.
- No soporta tool calling ni function calling generico.
- No soporta agentes ni razonamiento multi-paso de proposito general.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Automatizacion de pipelines de datos: el modelo traduce una peticion como "extrae el campo name" a `jq '.name'`, lo que permite generar filtros en scripts ETL sin que el operador conozca la sintaxis de `jq`. Es adecuado por su contrato de salida de un unico comando ejecutable.
- Asistentes para desarrolladores en el editor: integrado como generador de comandos `jq` bajo demanda, con validacion previa a la ejecucion. Su tamano de 0,5B permite ejecutarlo en local junto al editor sin depender de la nube.
- Herramientas CLI de procesamiento de JSON: el repositorio incluye un CLI (`jqweave`) que lee JSON por stdin y ejecuta el comando generado con una guarda de seguridad, util para tareas repetitivas de extraccion y filtrado.
- Educacion y documentacion: sirve para mostrar como se traduce una operacion descrita en lenguaje natural a un filtro `jq` concreto, con ejemplos verificados por ejecucion.
- Prototipado rapido de consultas sobre APIs JSON: dado un ejemplo de respuesta y una peticion, el modelo produce el filtro para extraer el campo deseado, lo que acelera la exploracion de datos.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de consumo con cuantizacion Q4_K_M, puede integrarse en herramientas de escritorio o contenedores ligeros donde no es viable un modelo mayor.
- Generacion de comandos en pipelines de CI/CD: con la guarda de ejecucion del CLI, puede validarse el comando generado antes de aplicarlo sobre ficheros de configuracion JSON en tareas de build.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a generacion greedy, una prediccion por fila. "Valido" significa que `jq` ejecuta el comando sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y en la secundaria.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0% (0/3900) | 0,0% (0/3900) |
| Jqweave 0.5B Synthetic | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 0.5B Synthetic Q4_K_M (llama.cpp) | 100,0% (3900/3900) | 100,0% (3900/3900) |

El build Q4_K_M supero una comprobacion de generacion real y obtuvo el mismo 100% con llama.cpp en el commit `0a59041a37667478c8dd35f5b37ed264455372ef`. El build Q8_0 se ofrece para quienes prefieren mayor precision, pero su exactitud no se evaluo por separado. No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 494 millones de parametros; en BF16 los pesos ocupan aproximadamente 1 GB y en Q4_K_M alrededor de 0,3 GB, mas el overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el modelo es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer actuales; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), Ollama (mediante `Modelfile`) y text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 0,5B y salidas cortas (un comando `jq`), la latencia esperada es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 0.5B Synthetic | 494 M | no disponible (entrenado a 1024) | Generacion de comandos `jq` | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | 32.768 tokens (segun la base Qwen2.5) | Generacion de codigo general | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 M aprox. | 32.768 tokens (segun la base Qwen2.5) | Generacion de codigo general | Apache-2.0 | Hugging Face |

La comparativa con la base es directa: Jqweave parte de Qwen2.5-Coder-0.5B-Instruct y lo especializa en `jq`, pasando del 0% al 100% en el split sintetico de la tarea, a costa de perder generalidad. Frente a Qwen2.5-Coder-1.5B-Instruct, Jqweave es mas pequeno y especializado, mientras que el 1.5B ofrece mayor contexto y competencia general de codigo. No se dispone de datos de benchmarks de Jqweave fuera de su tarea especifica, por lo que la comparacion en rendimiento general no esta disponible.

## Limitaciones y advertencias

- Solo ingles: las peticiones en otros idiomas no estan soportadas.
- Solo `jq` de una unica entrada: no genera nombres de fichero, modulos, acceso al entorno ni entradas adicionales.
- El test es sintetico y en distribucion; no establece exactitud amplia en el mundo real.
- Las salidas pueden ser sensibles a la formulacion de la peticion; conviene usar operaciones, campos y valores explicitos.
- Un comando valido puede implementar la peticion equivocada; es necesario revisar los comandos generados antes de usarlos.
- Riesgo de alucinacion en peticiones fuera de las 39 familias de tareas del dataset.
- La guarda de ejecucion del CLI solo acepta `jq` sobre stdin/stdout y aplica limites de CPU, memoria, tamano de fichero y tiempo, pero no sustituye la revision humana.
- La licencia Apache-2.0 permite uso comercial de pesos y codigo; los datos de entrenamiento son CC-BY-4.0 y requieren atribucion a Asterbraid al redistribuirlos.
- El modelo base Qwen2.5-Coder-0.5B-Instruct puede arrastrar sesgos de sus datos de entrenamiento; no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-0.5b-synthetic
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
