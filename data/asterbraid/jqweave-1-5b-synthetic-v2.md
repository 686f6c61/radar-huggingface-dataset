# asterbraid/jqweave-1.5b-synthetic-v2

## Resumen
Jqweave 1.5B Synthetic v2 es un modelo de generacion de texto especializado en traducir peticiones en ingles sobre procesamiento de JSON a comandos `jq` ejecutables. Lo desarrolla Asterbraid como un ajuste fino LoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct, fusionado en pesos estandar de Transformers para inferencia local y offline sin dependencias de API externas.

El modelo resuelve una tarea concreta: dada una peticion en lenguaje natural y un JSON representativo de entrada, produce un unico comando `jq` valido, sin explicaciones ni marcas Markdown. Su relevancia inmediata estriba en ser un modelo pequeno (1.543 millones de parametros, contexto de 1024 tokens durante entrenamiento), desplegable en GPU de consumo y con precision declarada del 100% en el conjunto de test sintetico en distribucion (3900/3900 comandos validos y correctos), lo que lo hace candidato a tareas automatizadas de transformacion de JSON en pipelines locales.

La licencia Apache-2.0, la publicacion en formatos safetensors y GGUF, y la inclusion de utilidades CLI y de evaluacion con el codigo de ejecucion restringido (`jqweave.execution.run_jq`) facilitan su integracion en flujos de trabajo de desarrolladores de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima de secuencia usada en entrenamiento; no se declara contexto extendido) |
| Tipos de cuantizacion | FP32 optimizacion durante entrenamiento, exportacion BF16; GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF (Transformers; llama.cpp; Ollama) |

## Arquitectura y entrenamiento
El modelo se construye como un ajuste fino LoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1543 millones de parametros. El ajuste LoRA emplea rango 32, alpha 64, dropout 0.05 y modulos objetivo de atencion y proyecciones MLP; el adaptador se fusiona tras el entrenamiento para producir pesos Transformers ordinarios. La precision de optimizacion fue FP32 con exportacion BF16 y AdamW no fusionado, con norma maxima de gradiente 0.5.

El conjunto de datos (asterbraid/jqweave-data) contiene 37200 filas de entrenamiento y 3900 de validacion, procedentes de familias de tareas de `jq` generadas por gramatica. Cada comando de referencia fue ejecutado con jq 1.6 sobre dos entradas distintas para garantizar su validez. La version 2 anade 6000 filas de entrenamiento y 600 de validacion en 30 familias adicionales de `jq` general, manteniendo excluido el split `challenge_test` (30 tareas fuera del alfabeto gramatical original) como evaluacion de generalizacion. El regimen de entrenamiento: una epoca, decaimiento coseno, tasa de aprendizaje 5e-05 y tamano efectivo de lote 64, con longitud maxima de secuencia 1024.

## Capacidades
- Generacion de comandos `jq` a partir de una peticion en ingles y un JSON de ejemplo, con contrato de salida estricto: un comando `jq` desnudo, sin nombre de archivo, pipeline de shell, Markdown ni explicacion.
- Generacion de codigo y text-to-code especificamente restringida al dominio `jq`.
- Verificacion de ejecucion: el modelo emite texto y el kit incluye `jqweave.execution.run_jq`, que ejecuta solo `jq` sobre stdin/stdout y rechaza ficheros, opciones adicionales, modulos, acceso a entorno y entradas extra.
- Capacidad conversacional segun los tags del Hub, aunque no se documentan ejemplos de uso conversacional multiturno.
- Inferencia local sin claves de API, ejecutable en Transformers, llama.cpp y Ollama.
- No dispone de tool calling general, capacidades de vision, audio ni modo de razonamiento extendido documentadas.

## Casos de uso
- Transformacion automatizada de JSON en pipelines ETL: el modelo genera un comando `jq` a partir de una descripcion de la operacion y un registro de ejemplo; el codigo puede validarse ejecutandolo sobre dos entradas antes de incorporarlo al pipeline.
- Asistente local para desarrolladores en terminal: integracion del CLI `jqweave` para traducir peticiones sobre ficheros JSON a comandos `jq` sin salir del entorno local ni conectarse a un proveedor remoto.
- Filtrado y seleccion de registros en APIs de datos: dada una respuesta JSON de ejemplo, el modelo produce expresiones como `.name` u operaciones equivalentes, utiles en scripts de monitorizacion o postprocesado de respuestas.
- Normalizacion de campos en conjuntos de datos sinteticos o logs estructurados: el modelo genera comandos sobre payloads de ejemplo con campos como `id`, `name`, `status` o `score`, evaluados repetidamente por las familias de tareas del dataset.
- Generacion de codigo en pruebas de integracion: usar el comando generado para comparar la salida real de un `jq` frente a la esperada, aprovechando que el dataset de referencia valida cada comando contra dos entradas.
- Ensenanza y prototipado de `jq`: mostrar la traduccion de peticiones sencillas en ingles a `jq` para aprender la sintaxis, con la salvedad de revisar manualmente los comandos antes de usarlos.
- Evaluacion de LLM en entornos de investigacion: el modelo y su dataset sirven como referencia para estudios de generalizacion en dominios restringidos, con splits sinteticos y de desafio ya publicados.

## Benchmarks y rendimiento
Resultados publicados por el autor (generacion greedy, una prediccion por fila). "Valido" indica que `jq` ejecuta el comando sobre la entrada primaria; "Correcto" exige igualdad exacta de salida sobre la primera y la segunda entradas. No se repara Markdown.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 0.0% (0/3900) | 0.0% (0/3900) |
| Jqweave 1.5B Synthetic v2 | 100.0% (3900/3900) | 100.0% (3900/3900) |

Comparativa en el split de desafio (30 tareas sinteticas originales fuera de las familias de gramatica):

| Modelo | Sintetico valido | Sintetico correcto | Challenge valido | Challenge correcto |
|---|---:|---:|---:|---:|
| Jqweave 1.5B Synthetic, Transformers | 3900/3900 | 3900/3900 | 24/30 | 12/30 |
| Jqweave 1.5B Synthetic, Q4_K_M | 3897/3900 | 3897/3900 | 23/30 | 12/30 |
| Jqweave 1.5B Synthetic v2, Transformers | 3900/3900 | 3900/3900 | 24/30 | 20/30 |
| Jqweave 1.5B Synthetic v2, Q4_K_M | 3900/3900 | 3900/3900 | 23/30 | 20/30 |

El autor advierte que el split de test es sintetico y en distribucion (3900 filas de las mismas 39 familias de tareas usadas en entrenamiento, con registros aleatorios distintos), por lo que no acredita competencia amplia en el mundo real. La cuantizacion Q8_0 se ofrece para mayor precision, pero su exactitud no se evaluo por separado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Para un modelo de 1.543 millones de parametros, las cuantizaciones publicadas (Q4_K_M y Q8_0) apuntan a despliegues dentro de GPU de consumo, pero no se publican cifras de consumo de memoria.
- GPU recomendadas: no disponible. El modelo no especifica GPU ni hardware de referencia para inferencia.
- Cabe en GPU de consumo: no confirmado en la informacion, aunque el tamano de 1.543 millones de parametros y la disponibilidad de GGUF Q4_K_M sugieren viabilidad en tarjetas consumer estandar.
- Opciones de despliegue: Transformers (pesos safetensors), llama.cpp mediante `llama-server -m jqweave-1.5b-synthetic-v2.Q4_K_M.gguf --host 127.0.0.1 --port 8080`, Ollama mediante `ollama create jqweave-1.5b-synthetic-v2 -f Modelfile`, y los endpoints compatibles con text-generation-inference segun los tags del Hub.
- Latencia y throughput: no disponibles.
- Nota de uso: el build Q4_K_M paso una comprobacion de generacion real; el entorno Python requiere Python 3.10+ y `jq`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea `jq` | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Jqweave 1.5B Synthetic v2 | 1.543M | 1024 | 3900/3900 en test sintetico; 24/30 validos y 20/30 correctos en challenge | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | no detallado en la informacion | 0/3900 en test sintetico del autor del benchmark | Apache-2.0 | Hugging Face |
| Jqweave 1.5B Synthetic (v1) | 1.543M | 1024 | 3900/3900 en test sintetico; 24/30 validos y 12/30 correctos en challenge | Apache-2.0 | Hugging Face |

No se aportan comparaciones con otros modelos especializados en generacion de `jq` de terceros en la informacion disponible.

## Limitaciones y advertencias
- Solo ingles: el modelo esta entrenado y evaluado exclusivamente en ingles.
- Dominio muy restringido: la salida es un unico comando `jq` de una sola entrada; no admite nombres de fichero, modulos, acceso a entorno ni entradas adicionales.
- Sesgo por evaluacion sintetica: el test es sintetico y en distribucion, con las mismas 39 familias de tareas que el entrenamiento, lo que no demuestra precision amplia en el mundo real; en el conjunto de desafio fuera de distribucion, la version v2 obtiene 24/30 validos y 20/30 correctos.
- Sensibilidad al enunciado: los resultados varian con la formulacion de la peticion; conviene describir operaciones, campos y valores de forma explicita.
- Riesgo de alucinacion y de comando valido pero incorrecto: un comando `jq` valido puede ejecutarse sin error e implementar la peticion equivocada; el propio autor recomienda revisar los comandos generados antes de usarlos.
- Contrato de salida brittle: no se repara Markdown; se eliminan unicamente tokens especiales finales, por lo que cualquier formato adicional degrada la evaluacion.
- Seguridad en ejecucion: el guard `jqweave.execution.run_jq` aplica limites de CPU, memoria, tamano de fichero y tiempo, pero se recomienda inspeccion manual de los comandos antes de ejecutar.
- Licencia de datos: el conjunto de entrenamiento es CC-BY-4.0 y exige atribucion a Asterbraid al redistribuirlo; el codigo y los pesos fusionados son Apache-2.0.
- Estado de evaluacion: Q8_0 no cuenta con evaluacion de precision independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-synthetic-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
