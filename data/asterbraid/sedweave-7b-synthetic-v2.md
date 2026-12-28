# asterbraid/sedweave-7b-synthetic-v2

## Resumen
Sedweave 7B Synthetic v2 es un ajuste fino LoRA del modelo Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario asterbraid. Su proposito concreto es traducir una peticion en ingles de procesamiento de texto, acompanada de una entrada representativa, en un unico comando `sed` ejecutable. El modelo se distribuye con los pesos fusionados en formato estandar de Transformers para permitir inferencia local sin claves de API.

Se trata de un modelo transformer de 7.615.616.512 parametros (aproximadamente 7,6B), derivado de Qwen2.5-Coder-7B-Instruct, con una ventana de contexto que el autor no explicita pero que se hereda de la base. La propuesta es relevante para flujos de automatizacion de linea de comandos: el modelo debe emitir un contrato de salida estricto (un comando `sed` desnudo, sin nombres de fichero, pipes, Markdown ni explicaciones), algo que el modelo base no cumple (0% de acierto en la evaluacion del autor) y que la version v2 logra al 100% sobre el conjunto de prueba sintetico.

La ficha describe un especialista de dominio muy acotado: no pretende ser un modelo generalista, sino un generador de comandos `sed` para tareas de sustitucion, extraccion de campos, insercion, manejo de espacios y conversion de mayusculas, todo ello en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-7B-Instruct, familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de la base; no declarada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (Q8_0 no evaluado); pesos en BF16 en formato Transformers |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, una arquitectura transformer decoder-only de 7,6B parametros. El entrenamiento utilizo LoRA de rango 32, alpha 64 y dropout 0,05, aplicado a las proyecciones de atencion y MLP, con el adaptador fusionado tras el entrenamiento. El entrenamiento se realizo durante una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se hizo en FP32 con AdamW no fusionado y normalizacion de gradiente maxima de 0,5, exportando finalmente a BF16.

Los datos provienen del dataset asterbraid/sedweave-data: 36.800 filas de entrenamiento y 2.320 de validacion (de las que se muestrearon 500 para evaluacion durante el entrenamiento). Cada comando de referencia del dataset fue ejecutado con GNU sed sobre dos entradas. La version v2 anade 6.200 filas de entrenamiento y 620 de validacion en 31 familias generales de `sed` (coincidencia sin distincion de mayusculas, rangos, sustituciones, extraccion de campos, insercion, manejo de espacios, union y conversion de mayusculas). El conjunto `challenge_test` del dataset permanecio excluido del entrenamiento y de la seleccion de modelo. No se reporta el numero de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades
- Traduccion de peticiones en ingles a comandos `sed`, con contrato de salida de un comando desnudo sin nombres de fichero, pipes, Markdown ni explicaciones.
- Procesamiento de texto de entrada representativo como contexto para patrones y sustituciones.
- Familias `sed` cubiertas: coincidencia sin distincion de mayusculas, rangos, sustituciones, extraccion de campos, insercion, manejo de espacios, union y conversion de mayusculas.
- No soporta shell pipeline, nombres de fichero, edicion in-place, comandos de fichero ni ejecucion de shell (restringido explicitamente por el contrato y por el ejecutor `sedweave.execution.run_sed`).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales (vision, audio).
- Idiomas: solo ingles; no soporta castellano ni otros idiomas.
- No soporta etiquetas `think` ni modo de razonamiento; la salida es directamente el comando.

## Casos de uso
- Automatizacion de tareas de sustitucion en texto plano: el modelo recibe "Replace every occurrence of amber with delta" y la entrada, y devuelve `sed s/amber/delta/g` directamente ejecutable, reduciendo el tiempo de redaccion manual de expresiones regulares.
- Generacion de comandos dentro de scripts de procesamiento de logs: el modelo produce comandos `sed` sin pipes ni rutas, ejecutables sobre stdin/stdout y compatibles con entornos restrictivos.
- Acceso en local y sin conexion: al distribuirse en safetensors y GGUF y no requerir API key, puede desplegarse en entornos air-gapped para tareas de manipulacion de ficheros de texto.
- Ejecucion verificada en el CLI: con el flag `--run` el CLI imprime el comando en stderr y lo ejecuta con el guard de seguridad, siendo adecuado para pipelines internos que requieren revision y ejecucion controlada.
- Extraccion de campos y formateo de ficheros tabulares: las familias de extraccion de campos e insercion permiten convertir peticiones como unir campos o insertar texto en comandos `sed` actualizables en scripts de migracion.
- Generacion asistida en bucles de procesamiento masivo: al devolver el comando en una sola pasada y con 100% de validez en el conjunto sintetico, encaja en herramientas que aplican el comando sobre dos muestras antes de ejecutarlo sobre el corpus completo.
- Como base para evaluacion de especializacion en command generation: su alto acierto en distribucion (1700/1700 en el test sintetico) lo hace util como referencia de hasta donde llega un modelo pequeno en tareas de dominio cerrado.

## Benchmarks y rendimiento
Resultados publicados por el autor (generacion greedy, una prediccion por fila; "valido" indica que `sed` ejecuta el comando sobre la entrada primaria, "correcto" exige igualdad exacta en la salida primaria y segunda):

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 0,0% (0/1700) | 0,0% (0/1700) |
| Sedweave 7B Synthetic v2 | 100,0% (1700/1700) | 100,0% (1700/1700) |

En el conjunto `challenge_test` (31 tareas sinteticas fuera de las familias de la gramatica original, no usadas en entrenamiento):

| Modelo | Synthetic valido | Synthetic correcto | Challenge valido | Challenge correcto |
|---|---:|---:|---:|---:|
| Sedweave 7B Synthetic (Transformers) | 1700/1700 | 1700/1700 | 29/31 | 27/31 |
| Sedweave 7B Synthetic (Q4_K_M) | 1700/1700 | 1700/1700 | 29/31 | 27/31 |
| Sedweave 7B Synthetic v2 (Transformers) | 1700/1700 | 1700/1700 | 31/31 | 31/31 |
| Sedweave 7B Synthetic v2 (Q4_K_M) | 1700/1700 | 1700/1700 | 31/31 | 31/31 |

Estos resultados miden comportamiento en distribucion sobre datos sinteticos; no establecen competencia general en el mundo real. El conjunto de test contiene 1700 filas generadas por gramatica de las mismas 34 familias de tareas que el entrenamiento. No se publican benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: para pesos BF16, aproximadamente 15,2 GB (7,6B x 2 bytes) mas overhead de activaciones y KV cache; para Q4_K_M, alrededor de 4-5 GB; para Q8_0, alrededor de 8-9 GB. Estas cifras son estimaciones basadas en el tamano y cuantizacion, no datos publicados.
- GPU recomendadas: para BF16, GPU con 16 GB o mas (RTX 4080/4090, A100, H100). Para Q4_K_M, cabe en GPU consumer de 6-8 GB.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M (y Q8_0 en tarjetas de 8-10 GB).
- Opciones de despliegue: Transformers (`sedweave.model.generate_command`), llama.cpp (`llama-server -m ...Q4_K_M.gguf`), Ollama (`ollama create sedweave-7b-synthetic-v2 -f Modelfile`), y el CLI incluido en el repositorio. El tag `text-generation-inference` y `endpoints_compatible` esta declarado, aunque no se detalla configuracion TGI.
- Latencia y throughput: no disponibles. El autor indica unicamente que la build Q4_K_M paso una prueba de humo de generacion real.
- Requisitos adicionales: Python 3.10 o superior y `sed` (GNU sed) para el CLI y la ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea `sed` (test sintetico) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sedweave 7B Synthetic v2 | 7,6B | No disponible | 100,0% valido / 100,0% correcto | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Sedweave 7B Synthetic (v1) | 7,6B | No disponible | 100,0% valido / 100,0% correcto; challenge 29/31 valido, 27/31 correcto | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6B | No disponible | 0,0% valido / 0,0% correcto (emite Markdown y pipelines) | Apache-2.0 | Hugging Face |
| Modelos generalistas comparables (p. ej. Llama, Mistral 7B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos generalistas similares no esta disponible en la informacion proporcionada; el autor solo compara contra el modelo base.

## Limitaciones y advertencias
- Solo ingles: no acepta ni genera peticiones en castellano u otros idiomas.
- Alcance funcional muy reducido: solo `sed` de entrada unica; no admite nombres de fichero, edicion in-place, comandos de fichero, pipelines externos ni ejecucion de shell.
- Evaluacion sintetica y en distribucion: el 100% de acierto en 1700 filas no garantiza ni de lejos precision en casos reales; el propio autor advierte que no establece competencia general en el mundo real.
- Sensibilidad al fraseo: la salida puede variar con la redaccion de la peticion; se recomienda usar operaciones y patrones explicitos.
- Riesgo de alucinacion en el comando generado: un comando valido (que ejecuta `sed` correctamente) puede implementar la peticion equivocada; es necesario revisar los comandos antes de usarlos.
- Sesgos: no se reportan sesgos especificos, pero el entrenamiento sobre datos sinteticos de 34 familias puede no cubrir casos limite ni patrones reales.
- Licencia: Apache-2.0, permisiva para uso comercial; se recomienda revisar `LICENSE` y `NOTICE` del repositorio para atribucion del modelo base Qwen y del dataset.
- El modelo emite texto unicamente; la ejecucion del comando se delega en herramientas externas (`sedweave.execution.run_sed`), que aplican limites de CPU, memoria, tamano de fichero y tiempo.
- La build Q8_0 no fue evaluada por separado; la Q4_K_M solo supero una prueba de humo.

## Enlaces
- Hugging Face: https://huggingface.co/asterbraid/sedweave-7b-synthetic-v2
- Dataset: https://huggingface.co/datasets/asterbraid/sedweave-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del modelo (clonado para CLI y archivos de evaluacion): https://huggingface.co/asterbraid/sedweave-7b-synthetic-v2
- Paper, blog, demo o Space: no disponibles en la informacion proporcionada
