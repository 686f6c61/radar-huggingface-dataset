# asterbraid/jqweave-7b-real

## Resumen

Jqweave 7B Real es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B-Instruct especializado en una tarea muy concreta: traducir una peticion en ingles sobre procesamiento de JSON, junto con un JSON de ejemplo, a un comando `jq` ejecutable. Lo desarrolla el usuario asterbraid y se distribuye con licencia Apache 2.0. El modelo no pretende ser un asistente generalista, sino un generador de comandos `jq` de alta precision para uso local y offline, sin dependencia de APIs externas.

Tecnicamente es un transformer decoder-only de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), derivado de Qwen2.5-Coder-7B-Instruct mediante un LoRA fusionado en pesos estandar de Transformers. La innovacion principal no esta en la arquitectura, sino en el proceso de curacion de datos: el autor combina datos sinteticos generados por gramatica con datos derivados de preguntas reales de Stack Overflow, y verifica la ejecucion de cada comando para garantizar correccion funcional.

Su relevancia actual radica en que demuestra que un modelo pequeno, especializado y verificado por ejecucion puede superar ampliamente a su modelo base en una tarea de dominio acotado. En el conjunto de preguntas reales de Stack Overflow, el modelo base acierta el 16,0% de los casos, mientras que Jqweave 7B Real alcanza el 66,0% de correccion exacta. Se ofrece en formato Transformers y en cuantizaciones GGUF Q4_K_M y Q8_0 para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B-Instruct, LoRA fusionado) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) y GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros, construido sobre Qwen2.5-Coder-7B-Instruct. El ajuste se realizo mediante LoRA y posteriormente se fusiono en pesos estandar de Transformers, de modo que la inferencia no requiere adaptadores separados. La tarea esta fuertemente constrenida por un contrato de salida: el modelo debe emitir un unico comando `jq` sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicaciones.

El entrenamiento combina dos fuentes de datos: un conjunto sintetico generado por gramatica (asterbraid/jqweave-data) y un conjunto de datos reales (asterbraid/jqweave-real-train-data). La model card menciona explicitamente que los datos estan "verificados por ejecucion" (execution-verified), es decir, que los comandos de entrenamiento se validan ejecutandolos sobre las entradas correspondientes. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realiza con generacion greedy y una prediccion por fila, exigiendo igualdad exacta de salida en dos entradas para considerar un caso correcto.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y un JSON de ejemplo, con contrato de salida estricto (un unico comando sin envoltorio).
- Traduccion de intenciones de procesamiento JSON a sintaxis `jq` en 39 familias de tareas cubiertas por los datos de entrenamiento.
- Generacion de codigo especializada en un dominio acotado; no es un modelo de codigo generalista.
- Soporte de inferencia local y offline, sin necesidad de clave de API.
- Ejecucion opcional del comando generado mediante la CLI incluida, con una guarda de seguridad (`--run`).
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de pipelines de datos JSON: el modelo convierte peticiones en lenguaje natural en comandos `jq` que se pueden insertar en scripts de transformacion de datos, reduciendo el tiempo de escritura manual de filtros y proyecciones.
- Asistencia a analistas de datos: un analista describe que quiere extraer o transformar de un JSON y el modelo devuelve el comando `jq` listo para ejecutar, util en entornos donde no se domina la sintaxis de `jq`.
- Generacion de comandos en herramientas internas: integracion en un CLI o interfaz web que traduzca peticiones de usuario a `jq` ejecutable, con validacion previa mediante la guarda de seguridad incluida.
- Procesamiento de logs y respuestas de API: dado un JSON representativo de una respuesta, el modelo genera el comando para extraer campos concretos, filtrar registros o agregar valores, agilizando tareas de depuracion.
- Educacion y formacion: servir como ejemplo de traduccion de lenguaje natural a DSL y como herramienta de aprendizaje de `jq`, mostrando el comando generado junto con su salida verificada.
- Despliegue en entornos air-gapped: al funcionar offline con pesos GGUF y llama.cpp u Ollama, es adecuado para organizaciones que no pueden enviar datos JSON a servicios externos.
- Evaluacion de calidad de datos: el conjunto de evaluacion y el contrato de salida permiten usar el modelo como componente de un banco de pruebas para medir la precision de generacion de comandos en dominios acotados.

## Benchmarks y rendimiento

Resultados de la model card. "Valido" significa que `jq` ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en una segunda entrada.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 7B Real | 100,0% (3900/3900) | 100,0% (3900/3900) |

El conjunto de test contiene 3900 filas generadas por gramatica de las mismas 39 familias de tareas que el entrenamiento, por lo que mide comportamiento en distribucion, no competencia general en el mundo real.

Generalizacion a preguntas reales (50 tareas de Stack Overflow, sin solapamiento con los datos sinteticos):

| Modelo | Valido | Correcto |
|---|---:|---:|
| Qwen2.5-Coder-7B-Instruct (base) | 20,0% (10/50) | 16,0% (8/50) |
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 62,0% (31/50) | 12,0% (6/50) |
| Jqweave 1.5B Real | 72,0% (36/50) | 24,0% (12/50) |
| Jqweave 1.5B Real v2 | 78,0% (39/50) | 38,0% (19/50) |
| Jqweave 3B Real | 80,0% (40/50) | 36,0% (18/50) |
| Jqweave 7B Real | 96,0% (48/50) | 66,0% (33/50) |

Validacion congelada independiente (49 tareas de nuevas preguntas fuente):

| Modelo | Valido | Correcto |
|---|---:|---:|
| Qwen2.5-Coder-7B-Instruct (base) | 10,2% (5/49) | 2,0% (1/49) |
| Jqweave 1.5B | 44,9% (22/49) | 6,1% (3/49) |
| Jqweave 1.5B Real | 46,9% (23/49) | 20,4% (10/49) |
| Jqweave 1.5B Real v2 | 59,2% (29/49) | 28,6% (14/49) |
| Jqweave 3B Real | 67,3% (33/49) | 36,7% (18/49) |
| Jqweave 7B Real | 77,6% (38/49) | 53,1% (26/49) |

Precision con cuantizacion (decodificacion determinista, cache de prompt desactivada):

| Formato | Real valido | Real correcto | Frozen valido | Frozen correcto |
|---|---:|---:|---:|---:|
| Transformers | 96,0% (48/50) | 66,0% (33/50) | 77,6% (38/49) | 53,1% (26/49) |
| Q8_0 GGUF | 96,0% (48/50) | 64,0% (32/50) | 75,5% (37/49) | 51,0% (25/49) |
| Q4_K_M GGUF | 92,0% (46/50) | 58,0% (29/50) | 75,5% (37/49) | 49,0% (24/49) |

Rendimiento en CPU (8 hilos, cinco generaciones cortas identicas, decodificacion determinista):

| Formato | Tiempo en frio | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 198,06 s | 11,48 s | 43,46 GiB |
| Q4_K_M GGUF / llama.cpp | No disponible (tabla truncada en la informacion) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en safetensors ocupan aproximadamente 15,2 GB en FP16 (7,6 mil millones de parametros); el uso real de memoria del proceso con Transformers en CPU alcanzo 43,46 GiB de RSS, lo que sugiere que la inferencia con pesos completos requiere al menos 16-24 GB de VRAM en GPU.
- Cuantizacion Q8_0: aproximadamente 8 GB, adecuada para GPU de 12 GB o mas.
- Cuantizacion Q4_K_M: aproximadamente 4,5-5 GB, adecuada para GPU de consumo de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070, etc.).
- GPU recomendadas: A100 o H100 para pesos completos y mayor throughput; RTX 4090 (24 GB) para pesos completos o Q8_0; RTX 3090/4090 o RTX 4070 Ti para Q8_0; RTX 3060/4060 para Q4_K_M.
- Despliegue: Transformers (con el paquete `jqweave`), llama.cpp (`llama-server`), Ollama (`ollama create` con el Modelfile incluido). La model card menciona compatibilidad con text-generation-inference y endpoints.
- Latencia en CPU: con 8 hilos, mediana en caliente de 11,48 s por generacion corta con Transformers; el Q4_K_M GGUF paso una prueba de humo de generacion con `llama-completion`, pero no se proporcionan cifras de latencia para esa variante.
- Requisitos de software: Python 3.10+ y el binario `jq` instalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en tarea (real / frozen) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Jqweave 7B Real | 7,6 mil millones | No disponible | 66,0% real / 53,1% frozen | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 mil millones | No disponible | 16,0% real / 2,0% frozen | Apache 2.0 | Hugging Face |
| Jqweave 3B Real | No disponible | No disponible | 36,0% real / 36,7% frozen | Apache 2.0 | Hugging Face |
| Jqweave 1.5B Real v2 | No disponible | No disponible | 38,0% real / 28,6% frozen | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Jqweave y a su modelo base, ya que no se dispone de datos de otros modelos especializados en generacion de `jq` en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para generar comandos `jq`; no es un asistente generalista ni un modelo de codigo general.
- El conjunto de test sintetico (3900 filas) mide comportamiento en distribucion y no competencia real amplia; los resultados del 100% no deben extrapolarse.
- El conjunto de preguntas reales (50 tareas) y el congelado (49 tareas) son muestras pequenas; la model card advierte que no son representativas de todo el uso de `jq`.
- Riesgo de alucinacion: puede generar comandos sintacticamente validos pero semanticamente incorrectos, especialmente fuera de las 39 familias de tareas de entrenamiento.
- Solo soporta ingles; las peticiones en otros idiomas no estan cubiertas.
- La cuantizacion Q4_K_M reduce la precision (58,0% real / 49,0% frozen frente a 66,0% / 53,1% con pesos completos); se recomienda Q8_0 si la memoria lo permite.
- La ejecucion automatica de comandos generados conlleva riesgos de seguridad; la CLI incluye una guarda de seguridad, pero debe revisarse el comando antes de ejecutarlo en produccion.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-Coder-7B-Instruct puede heredar sesgos de ese modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de los comandos generados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-7b-real
- Dataset sintetico: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Dataset de preguntas reales: https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Dataset de validacion congelada: https://huggingface.co/datasets/asterbraid/jqweave-frozen-data
- Demo en Spaces: https://huggingface.co/spaces/asterbraid/jqweave-7b-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
