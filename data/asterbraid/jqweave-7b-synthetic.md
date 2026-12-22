# asterbraid/jqweave-7b-synthetic

## Resumen

Jqweave 7B Synthetic es un ajuste fino por LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por asterbraid, especializado en traducir peticiones en ingles sobre procesamiento de JSON, junto con un ejemplo representativo de entrada, a un comando `jq` ejecutable. El modelo se distribuye con los pesos fusionados en formato Transformers estandar, lo que permite inferencia local y offline sin claves de API.

El modelo resuelve el problema de generar comandos `jq` correctos a partir de lenguaje natural, una tarea propensa a errores sintacticos y semanticos en modelos generalistas. Con 7.615.616.512 parametros y una ventana de contexto no especificada en la informacion disponible, se posiciona como una alternativa pequena y local frente a modelos generales de mayor tamano.

Su relevancia actual radica en que el entrenamiento se verifico mediante ejecucion real con `jq` 1.6 sobre dos entradas por comando, y el modelo reporta un 100,0% de validez y correccion en el conjunto de test sintetico (3900/3900), frente al 12,7% de validez y 9,1% de correccion del modelo base. No obstante, estas cifras miden comportamiento en distribucion y no competencia general en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); pesos Transformers en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (Transformers), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct (Apache-2.0), un transformer decoder-only de 7B parametros. Sobre esa base se aplico un ajuste fino por LoRA con rango 32, alpha 64, dropout 0.05, dirigido a las proyecciones de atencion y MLP, y el adaptador se fusiono posteriormente en los pesos ordinarios de Transformers. El entrenamiento uso 31.200 filas de Jqweave Data (con 3.900 filas de validacion), una epoca, decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se realizo en FP32 por estabilidad numerica, con exportacion en BF16, AdamW no fusionado y norma maxima de gradiente 0.5.

Cada comando de referencia del dataset se ejecuto sobre dos entradas con `jq` 1.6, lo que introduce una verificacion por ejecucion en el proceso de construccion de datos. El contrato de salida es estricto: un unico comando `jq` sin nombre de fichero, sin tuberia de shell, sin Markdown y sin explicacion. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de comandos `jq` a partir de peticiones en ingles y un ejemplo de JSON de entrada.
- Generacion de codigo especializada en transformacion y consulta de JSON.
- Contrato de salida estricto: devuelve un comando `jq` desnudo, sin Markdown ni explicaciones.
- Verificacion por ejecucion: el modelo se entreno con comandos validados con `jq` 1.6 sobre dos entradas.
- Capacidad conversacional segun las etiquetas del Hub (`conversational`).
- Soporte de inferencia local y offline sin API key.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Transformacion de JSON en pipelines de datos: el modelo recibe una peticion como "extrae el valor del campo 'name'" y un JSON de ejemplo, y devuelve un comando `jq` ejecutable que puede integrarse en scripts de ETL o procesamiento por lotes.
- Automatizacion de tareas de administracion con JSON: generar comandos `jq` para filtrar, seleccionar o transformar respuestas de APIs y ficheros de configuracion, reduciendo la necesidad de recordar la sintaxis de `jq`.
- Asistente local para desarrolladores: integrado en un CLI o editor, permite convertir descripciones en lenguaje natural en comandos `jq` sin enviar datos a servicios externos, gracias a su ejecucion offline.
- Generacion de comandos en entornos con restricciones de privacidad: al no requerir API key ni conexion, es adecuado para procesar JSON sensible en maquinas locales.
- Evaluacion y ensenanza de `jq`: el modelo sirve como generador de ejemplos verificados de comandos `jq` para documentacion o formacion, dado su contrato de salida limpio.
- Validacion automatizada de consultas JSON: combinado con el guard de ejecucion incluido (`jqweave.execution.run_jq`), permite generar y ejecutar comandos con limites de CPU, memoria, tamano de fichero y tiempo.
- Prototipado de interfaces text-to-code para JSON: util como componente en herramientas que traduzcan peticiones de usuario a operaciones sobre estructuras JSON en aplicaciones internas.

## Benchmarks y rendimiento

Generacion greedy, una prediccion por fila. "Valido" significa que `jq` ejecuta el comando sobre la entrada primaria; "Correcto" exige igualdad exacta de salida en la entrada primaria y en la segunda.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 12,7% (496/3900) | 9,1% (354/3900) |
| Jqweave 7B Synthetic | 100,0% (3900/3900) | 100,0% (3900/3900) |

Desafio de generalizacion original (`challenge_test`, 30 tareas sinteticas fuera de las familias de gramatica originales):

| Modelo | Sintetico valido | Sintetico correcto | Challenge valido | Challenge correcto |
|---|---:|---:|---:|---:|
| Jqweave 0.5B Synthetic, Transformers | 3900/3900 | 3900/3900 | 19/30 | 8/30 |
| Jqweave 0.5B Synthetic, Q4_K_M | 3900/3900 | 3900/3900 | 19/30 | 9/30 |
| Jqweave 1.5B Synthetic, Transformers | 3900/3900 | 3900/3900 | 24/30 | 12/30 |
| Jqweave 1.5B Synthetic, Q4_K_M | 3897/3900 | 3897/3900 | 23/30 | 12/30 |
| Jqweave 7B Synthetic, Transformers | 3900/3900 | 3900/3900 | 24/30 | 16/30 |
| Jqweave 7B Synthetic, Q4_K_M | 3900/3900 | 3900/3900 | 26/30 | 16/30 |

El conjunto de test contiene 3900 filas generadas por gramatica de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribucion, no competencia general en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras explicitas; con 7,6B parametros, en BF16 se situa en torno a 15-16 GB de VRAM, y en Q4_K_M en torno a 4-5 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: el build Q4_K_M esta pensado para ejecucion local; no se especifican modelos concretos de GPU.
- Opciones de despliegue: Transformers (Python 3.10+), llama.cpp (`llama-server -m jqweave-7b-synthetic.Q4_K_M.gguf`), Ollama (`ollama create jqweave-7b-synthetic -f Modelfile`), text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- Latencia y throughput: no disponibles. El build Q4_K_M paso una comprobacion real de generacion; Q8_0 no fue evaluado por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 7B Synthetic | 7,6B | No disponible | 100,0% valido / 100,0% correcto en test sintetico; 26/30 valido y 16/30 correcto en challenge | Apache-2.0 | Hugging Face (Transformers, GGUF, Ollama) |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7,6B | No disponible | 12,7% valido / 9,1% correcto en test sintetico | Apache-2.0 | Hugging Face |
| Jqweave 1.5B Synthetic | 1,5B | No disponible | 100,0% valido / 100,0% correcto en test sintetico; 24/30 valido y 12/30 correcto en challenge | Apache-2.0 | Hugging Face |
| Jqweave 0.5B Synthetic | 0,5B | No disponible | 100,0% valido / 100,0% correcto en test sintetico; 19/30 valido y 8/30 correcto en challenge | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo ingles y `jq` de una unica entrada; no admite nombres de fichero, modulos, acceso a entorno ni entradas adicionales.
- El conjunto de test es sintetico y en distribucion, por lo que no establece precision amplia en el mundo real; 100 de las parejas peticion/comando se repiten con nuevas entradas.
- La generalizacion fuera de la distribucion de entrenamiento es limitada: en el challenge_test solo acierta 16/30 en correccion exacta.
- Las salidas pueden ser sensibles al fraseo de la peticion; se recomienda usar operaciones, campos y valores explicitos.
- Riesgo de que un comando valido implemente la peticion equivocada; es necesario revisar los comandos generados antes de usarlos.
- El modelo emite solo texto; la ejecucion opcional se realiza mediante `jqweave.execution.run_jq`, que restringe opciones, modulos, acceso a entorno y aplica limites de CPU, memoria, tamano de fichero y tiempo.
- La licencia Apache-2.0 cubre codigo y pesos fusionados; los datos de entrenamiento son CC-BY-4.0 y requieren atribucion a Asterbraid al redistribuirlos.
- No se documentan sesgos especificos ni tasas de alucinacion medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-7b-synthetic
- Dataset: https://huggingface.co/datasets/asterbraid/jqweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-7b-synthetic-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
