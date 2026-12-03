# asterbraid/awkweave-7b

## Resumen

Awkweave 7B es un modelo de generacion de codigo especializado en traducir peticiones en lenguaje natural (en ingles) a programas `awk`. Lo desarrolla el usuario asterbraid como un fine-tune LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, con los adaptadores fusionados en pesos estandar de Transformers para permitir inferencia local y offline sin dependencia de APIs externas.

El modelo resuelve un problema muy concreto: la generacion de programas `awk` correctos y ejecutables a partir de una descripcion textual y un ejemplo de entrada representativa. Segun la model card, el modelo base apenas produce programas validos bajo un contrato estricto (2,6 % de salidas validas en el conjunto de test), mientras que Awkweave 7B alcanza el 100 % de validez y correccion en ese mismo conjunto. Esa mejora de dos ordenes de magnitud en una tarea de nicho es el principal argumento del modelo.

Arquitectonicamente hereda la estructura transformer decoder-only de Qwen2.5-Coder-7B-Instruct, con 7.615.616.512 parametros totales y licencia Apache-2.0. Su relevancia actual radica en que demuestra como un fine-tune pequeno y bien curado puede convertir un modelo generalista en una herramienta fiable para una DSL concreta, manteniendo el despliegue en hardware de consumo mediante cuantizacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en formato GGUF; pesos completos en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de aproximadamente 7.600 millones de parametros. Sobre esa base se aplica un fine-tune LoRA con rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atencion y MLP. Tras el entrenamiento, el adaptador se fusiona en los pesos base, de modo que el resultado es un checkpoint estandar cargable con `AutoModelForCausalLM`.

El entrenamiento se organiza en dos etapas. La primera usa 108.000 filas originales durante una epoca con learning rate 5e-05. La segunda parte del modelo fusionado de la etapa uno y emplea 40.000 filas realistas mas 20.000 filas de replay, con learning rate 2e-05 y decaimiento coseno. La etapa final contiene 60.000 filas, incluyendo peticiones originales y parafrasis con guardas. Los datos provienen de los datasets asterbraid/awkweave-data y asterbraid/awkweave-realistic-data. La innovacion principal no es arquitectonica sino de contrato de salida: el modelo se entrena para emitir exclusivamente un programa `awk` desnudo, sin bloque Markdown, sin nombre de fichero ni explicaciones, lo que hace que la salida sea directamente ejecutable.

## Capacidades

- Generacion de programas `awk` a partir de una peticion en ingles y una entrada de ejemplo representativa.
- Cumplimiento estricto del contrato de salida: un unico programa `awk`, sin el ejecutable `awk`, sin nombre de fichero, sin Markdown y sin explicacion.
- Procesamiento de texto por lineas: seleccion de columnas, sumas acumuladas, agregaciones, filtrado y formateo.
- Generacion determinista (greedy) fiable, con una sola generacion por fila en la evaluacion.
- Soporte de ejecucion verificada mediante la CLI incluida, con una guarda de seguridad que permite solo stdin/stdout y rechaza operaciones de fichero, entorno, subproceso, tuberia y redireccion.
- Despliegue local y offline sin clave de API.
- Capacidades multilingues limitadas al ingles.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Automatizacion de pipelines de log en produccion: dado un ejemplo de linea de syslog y una peticion como "extrae la marca temporal y el nivel de severidad", el modelo genera el programa `awk` que se ejecuta directamente sobre el flujo de entrada.
- Procesamiento de flujos de red: para tareas de analisis de trafico descritas en la model card (network-flow), el modelo traduce la peticion a un programa que agrega y formatea campos por linea, adecuado para su insercion en scripts de monitorizacion.
- Gestion de inventario en texto plano: a partir de un fichero de inventario con columnas, el modelo genera programas de suma acumulada, agrupacion o formateo, como el ejemplo verificado de suma corriente de la columna 2.
- Transformacion de datos de sensores: para ficheros de lecturas con formato fijo, el modelo produce programas `awk` que filtran, agregan y reformatean las lecturas sin necesidad de escribir codigo a mano.
- Asistencia a administradores de sistemas: la CLI permite al usuario pegar una muestra de entrada y describir la transformacion deseada; el modelo devuelve el programa y, con `--run`, lo ejecuta bajo la guarda de seguridad, reduciendo el riesgo de comandos destructivos.
- Generacion de codigo en entornos air-gapped: al no requerir API ni conexion, el modelo puede desplegarse en servidores aislados mediante `llama-server` con el GGUF Q4_K_M, que ocupa unos 7,54 GiB de memoria pico en CPU.
- Formacion y documentacion: util para generar ejemplos de programas `awk` a partir de descripciones, apoyando materiales didacticos sobre procesamiento de texto en Unix.

## Benchmarks y rendimiento

Resultados de la model card (decodificacion greedy, una generacion por fila; "valid" significa que `awk` ejecuta la prediccion sobre la entrada primaria; "correct" exige igualdad exacta de salida en la entrada primaria y en la segunda):

| Modelo | Test valid | Test correct | Dev valid | Dev correct | Frozen valid | Frozen correct |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-Coder base | 2,6 % (77/3000) | 2,5 % (76/3000) | 9,1 % (3/33) | 3,0 % (1/33) | 13,5 % (5/37) | 8,1 % (3/37) |
| Awkweave stage 1 | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 90,9 % (30/33) | 30,3 % (10/33) | 94,6 % (35/37) | 32,4 % (12/37) |
| Awkweave 7B | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 100,0 % (33/33) | 97,0 % (32/33) | 94,6 % (35/37) | 37,8 % (14/37) |

El conjunto de test contiene 3000 filas generadas por gramatica a partir de las 39 familias originales y mide solo comportamiento en distribucion; los textos de entrada son disjuntos, pero los pares peticion/programa pueden repetirse. Dev contiene 33 tareas escritas a mano usadas para guiar la expansion realista, por lo que es datos de desarrollo y no un test intacto. Frozen contiene 37 tareas de flujos de red, inventario, syslog, grupos, sensores y formateo, excluidas de todo entrenamiento y ajuste.

Rendimiento en CPU medido con 8 hilos, cinco generaciones cortas identicas y decodificacion determinista:

| Formato | Tiempo total en frio | Mediana en caliente | Memoria pico |
| --- | ---: | ---: | ---: |
| Transformers | 191,82 s | 14,84 s | 43,46 GiB |
| Q4_K_M GGUF / llama.cpp | 11,25 s | 2,27 s | 7,54 GiB |

Entorno: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp `483cab3dd913fffcce1ce86edeb3617a7672936f`. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card solo reporta memoria pico de proceso (RSS) en CPU.
- Pesos completos en Transformers: aproximadamente 28 GB de repositorio, con un pico de 43,46 GiB de memoria de proceso en CPU.
- GGUF Q4_K_M: pico de 7,54 GiB de memoria, apto para equipos con 16 GB de RAM o GPU de consumo con 8-12 GB de VRAM.
- GGUF Q8_0: disponible en el repositorio para runtimes compatibles con llama.cpp.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabe en RTX 4090 (24 GB) en cuantizacion Q8_0 y en GPUs de 8 GB en Q4_K_M.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), llama.cpp mediante `llama-server` o `llama-completion`, CLI incluida con `pip install -e '.[model]'`, y text-generation-inference segun los tags del repositorio.
- Latencia: mediana en caliente de 2,27 s con Q4_K_M en llama.cpp y 8 hilos de CPU; 14,84 s con Transformers en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Awkweave 7B | 7,6 B | no disponible | Generacion de `awk` | Apache-2.0 | Hugging Face, GGUF incluido |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible | Codigo general | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder base (sin instruct) | 7,6 B | no disponible | Codigo general | Apache-2.0 | Hugging Face |

La comparativa directa con el modelo base esta documentada en la tabla de benchmarks: Qwen2.5-Coder base obtiene 2,6 % de validez en test frente al 100 % de Awkweave 7B, aunque el base es un modelo generalista de codigo y no esta especializado en `awk`. No se dispone de datos de otros fine-tunes especializados en `awk` en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las peticiones en otros idiomas no estan cubiertas por el entrenamiento.
- El conjunto de test es en distribucion y los pares peticion/programa pueden repetirse, por lo que el 100 % de test no garantiza generalizacion a peticiones novedosas; en el conjunto frozen, la correccion baja al 37,8 %.
- El conjunto dev se uso para guiar la expansion realista, por lo que sus resultados no son una medida limpia de generalizacion.
- Riesgo de alucinacion en peticiones fuera de la distribucion de entrenamiento o con entradas no representativas.
- El contrato de salida es estricto: el modelo emite solo el programa `awk`, sin explicaciones ni Markdown; los consumidores deben esperar ese formato.
- La guarda de seguridad de la CLI rechaza operaciones de fichero, entorno, subproceso, tuberia y redireccion; los programas generados que requieran esas operaciones no se ejecutaran con `--run`.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-7B-Instruct.
- El rendimiento en CPU con Transformers es lento (14,84 s de mediana en caliente) y consume 43,46 GiB de memoria; para produccion conviene el GGUF Q4_K_M.
- No se han documentado sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/awkweave-7b
- Dataset principal: https://huggingface.co/datasets/asterbraid/awkweave-data
- Dataset de expansion realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Demo interactiva: https://huggingface.co/spaces/asterbraid/awkweave-7b-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
