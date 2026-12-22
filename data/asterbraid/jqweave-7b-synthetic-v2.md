# asterbraid/jqweave-7b-synthetic-v2

## Resumen

Jqweave 7B Synthetic v2 es un ajuste fino por LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por asterbraid, especializado en una tarea muy concreta: traducir una peticion en ingles de procesamiento de JSON, junto con una entrada representativa, a un unico comando `jq` ejecutable. El adaptador LoRA (rango 32, alpha 64) se ha fusionado en los pesos estandar de Transformers para permitir inferencia local y offline sin claves de API.

El modelo resuelve un problema acotado pero frecuente en pipelines de datos: escribir filtros `jq` correctos a partir de lenguaje natural. Con 7.615.616.512 parametros (aproximadamente 7,6 mil millones) y una longitud de contexto de entrenamiento de 1024 tokens, esta disenado para entornos con recursos limitados donde se prioriza precision en una tarea estrecha sobre capacidad generalista.

Su relevancia radica en la verificacion por ejecucion: todas las comandos de referencia del dataset se ejecutaron con jq 1.6 sobre dos entradas distintas, y el modelo reporta un 100 % de validez y correccion en el split sintetico de test (3900/3900), ademas de una mejora notable en el conjunto de generalizacion `challenge_test` (29/30 validos y 26/30 correctos en Transformers, 30/30 y 27/30 en cuantizacion Q4_K_M). La licencia Apache-2.0 y la disponibilidad en safetensors y GGUF facilitan su adopcion comercial y su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen/Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima de secuencia usada en entrenamiento; no se especifica contexto nativo extendido) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); pesos completos en BF16/FP32 exportado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre esa base se aplico un ajuste fino con LoRA de rango 32, alpha 64 y dropout 0.05, dirigido a las proyecciones de atencion y MLP, con el adaptador fusionado posteriormente en los pesos ordinarios de Transformers. El entrenamiento uso 37.200 filas del dataset asterbraid/jqweave-data, con 3.900 filas de validacion, durante una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de batch efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se realizo en FP32 por estabilidad numerica con exportacion en BF16, AdamW no fusionado y norma maxima de gradiente 0.5.

La innovacion principal no es arquitectonica sino de verificacion: cada comando `jq` de referencia del dataset se ejecuto sobre dos entradas distintas con jq 1.6, de modo que el modelo aprende comandos validados por ejecucion y no solo por coincidencia textual. La version 2 anade 6.000 filas de entrenamiento y 600 de validacion repartidas en 30 familias generales de `jq` (recursion, agrupacion, extraccion con regex, reestructuracion de objetos, ordenacion, formateo y matematicas), manteniendo el conjunto `challenge_test` excluido tanto del entrenamiento como de la seleccion de modelo. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares peticion-entrada-comando.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y una entrada JSON de ejemplo.
- Contrato de salida estricto: un unico comando `jq` sin nombre de fichero, sin tuberia de shell, sin Markdown y sin explicaciones.
- Cobertura de 30 familias de tareas `jq`: seleccion de campos, recursion, agrupacion, extraccion con expresiones regulares, reestructuracion de objetos, ordenacion, formateo y operaciones matematicas.
- Generacion verificada por ejecucion: los comandos se validan con jq 1.6 sobre dos entradas distintas.
- Capacidad conversacional declarada en los tags del Hub, aunque el uso documentado es de generacion de un unico comando.
- Inferencia local y offline sin clave de API, tanto en Transformers como en GGUF (llama.cpp y Ollama).
- CLI incluida en el repositorio con opcion `--run` para ejecutar el comando generado mediante una guarda de seguridad (`jqweave.execution.run_jq`).
- No se documentan capacidades de tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Limpieza y extraccion de campos en pipelines de datos: dado un JSON de ejemplo y una peticion como "extrae el valor del campo name", el modelo devuelve `jq '.name'`, que puede encadenarse en scripts de ETL para normalizar registros antes de cargarlos en un almacen.
- Generacion de filtros en herramientas internas para usuarios no tecnicos: una interfaz web puede recoger una peticion en lenguaje natural y la muestra del JSON, invocar al modelo en local y mostrar el comando `jq` resultante para que el usuario lo revise antes de ejecutarlo.
- Automatizacion de tareas de reestructuracion de objetos JSON: las familias de entrenamiento cubren reestructuracion, agrupacion y ordenacion, por lo que el modelo es adecuado para transformar respuestas de API en esquemas normalizados dentro de un pipeline de integracion.
- Extraccion con expresiones regulares sobre registros JSON: el modelo puede generar comandos con `test`, `match` o `capture` para aislar subcadenas en campos de texto, util en procesos de enriquecimiento y validacion de datos.
- Asistencia en entornos de desarrollo con recursos limitados: al estar disponible en GGUF Q4_K_M y Q8_0, puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPU de consumo, sirviendo como autocompletado de comandos `jq` en editores y terminales.
- Procesamiento de logs y ficheros JSON en entornos aislados: la inferencia offline sin API permite desplegar el modelo en redes air-gapped donde los datos no pueden salir del perimetro, generando comandos que luego se ejecutan con la guarda de seguridad incluida.
- Evaluacion y docencia sobre `jq`: el contrato de salida limpio y la verificacion por ejecucion lo hacen util como generador de ejemplos y soluciones en materiales de formacion sobre procesamiento de JSON.

## Benchmarks y rendimiento

Resultados publicados en la model card (generacion greedy, una prediccion por fila; "valido" significa que `jq` ejecuta el comando sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y en la segunda):

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 12,7 % (496/3900) | 9,1 % (354/3900) |
| Jqweave 7B Synthetic v2 | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

Conjunto de generalizacion `challenge_test` (30 tareas sinteticas originales fuera de las familias de la gramatica de entrenamiento):

| Modelo | Sintetico valido | Sintetico correcto | Challenge valido | Challenge correcto |
|---|---:|---:|---:|---:|
| Jqweave 7B Synthetic, Transformers | 3900/3900 | 3900/3900 | 24/30 | 16/30 |
| Jqweave 7B Synthetic, Q4_K_M | 3900/3900 | 3900/3900 | 26/30 | 16/30 |
| Jqweave 7B Synthetic v2, Transformers | 3900/3900 | 3900/3900 | 29/30 | 26/30 |
| Jqweave 7B Synthetic v2, Q4_K_M | 3900/3900 | 3900/3900 | 30/30 | 27/30 |

El split de test contiene 3900 filas generadas por gramatica de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribucion y no competencia general en el mundo real. Los textos de entrada son disjuntos, aunque 100 pares peticion-comando se repiten con entradas nuevas. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible. La cuantizacion Q8_0 no fue evaluada por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en BF16 para los 7,6 mil millones de parametros; alrededor de 4,5-5 GB con la cuantizacion Q4_K_M; alrededor de 8-9 GB con Q8_0.
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090 o RTX 3090 para inferencia en BF16 de un solo usuario.
- GPU de consumo: cabe en tarjetas con 8 GB o mas usando Q4_K_M (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070); en Q8_0 requiere al menos 10-12 GB (RTX 3080, RTX 4070 Ti o superiores).
- Despliegue: Transformers con el paquete `jqweave` incluido en el repositorio; llama.cpp con `llama-server -m jqweave-7b-synthetic-v2.Q4_K_M.gguf --host 127.0.0.1 --port 8080`; Ollama con `ollama create jqweave-7b-synthetic-v2 -f Modelfile`; tambien aparece la etiqueta text-generation-inference en el Hub.
- Latencia y throughput: no se han publicado mediciones de latencia ni throughput en la informacion disponible. El contexto de entrenamiento de 1024 tokens limita las peticiones largas y reduce el coste por inferencia frente a modelos de contexto extendido.
- CPU: la cuantizacion Q4_K_M permite ejecucion en CPU mediante llama.cpp, aunque sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 7B Synthetic v2 | 7,6 B | 1024 tokens (entrenamiento) | Generacion de comandos `jq` verificados por ejecucion | Apache-2.0 | Hub (safetensors + GGUF) |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | Contexto nativo de Qwen2.5-Coder (no detallado en la informacion disponible) | Asistente general de codigo | Apache-2.0 | Hub |
| Jqweave 7B Synthetic (v1) | 7,6 B | 1024 tokens (entrenamiento) | Generacion de comandos `jq`, sin las 30 familias generales | Apache-2.0 | Hub |

Frente a su modelo base, Jqweave v2 pasa de un 9,1 % a un 100 % de comandos correctos en el test sintetico en distribucion y de 16/30 a 26/30 en el conjunto `challenge_test` (27/30 con Q4_K_M), a costa de especializarse en una unica tarea y perder generalidad como asistente de codigo. Frente a la version 1, la v2 amplia el entrenamiento con 6.000 filas y 30 familias generales de `jq`, lo que se traduce en una mejora de 10 puntos en el conjunto de generalizacion. No se dispone de comparativas con otros modelos especializados en generacion de `jq` en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: las peticiones deben formularse en ingles; no hay soporte multilingue declarado.
- Entrada unica: el modelo genera comandos `jq` para una sola entrada JSON; no maneja nombres de fichero, modulos, acceso a variables de entorno ni entradas adicionales.
- Evaluacion en distribucion: el test sintetico de 3900 filas proviene de las mismas familias de tareas que el entrenamiento, por lo que el 100 % no establece precision general en el mundo real. El `challenge_test` de 30 tareas es pequeno y tambien sintetico.
- Sensibilidad a la formulacion: los resultados pueden variar con el fraseo de la peticion; se recomienda ser explicito con las operaciones, campos y valores.
- Riesgo de comando valido pero incorrecto: un comando puede ejecutarse sin errores e implementar una peticion distinta; se recomienda revisar los comandos generados antes de usarlos.
- Riesgo de alucinacion en peticiones fuera de dominio: no hay datos publicados sobre el comportamiento con solicitudes ajenas a `jq` o con JSON atipico.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2.5-Coder hereda los sesgos de su dataset de entrenamiento, no detallados.
- Contexto limitado: la longitud maxima de secuencia usada en entrenamiento es 1024 tokens, lo que restringe el tamano de las entradas JSON y de las peticiones.
- Seguridad de ejecucion: la guarda `jqweave.execution.run_jq` solo acepta `jq` sobre stdin/stdout y rechaza ficheros, opciones adicionales, modulos y acceso al entorno, con limites de CPU, memoria, tamano de fichero y tiempo; cualquier ejecucion fuera de esa guarda queda bajo responsabilidad del usuario.
- Licencia: codigo y pesos fusionados son Apache-2.0; el dataset de entrenamiento es CC-BY-4.0 y exige atribuir a Asterbraid al redistribuirlo.
- La cuantizacion Q8_0 no ha sido evaluada por separado; solo Q4_K_M paso una comprobacion real de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-7b-synthetic-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del modelo (clonable para CLI): https://huggingface.co/asterbraid/jqweave-7b-synthetic-v2 (seccion Use del README)
- Ficheros de evaluacion: carpeta `evaluation/` del repositorio del modelo
- Configuracion de entrenamiento: `training_config.json` en el repositorio del modelo
- Guia de Ollama: `OLLAMA.md` en el repositorio del modelo
- Licencia y atribucion: `LICENSE` y `NOTICE` en el repositorio del modelo
