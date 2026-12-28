# jke-kang/showme-1.5b-v3

## Resumen

ShowMe-1.5B-v3 es un modelo de pesos abiertos de 1.5B parametros (1.543.714.304 en total) publicado por jke-kang, atribuido a Null Labs, y afinado a partir de Qwen/Qwen2.5-Coder-1.5B-Instruct. Su tarea es especifica: recibe una tabla de hoja de calculo y una pregunta en lenguaje natural y devuelve una lista JSON ordenada de lecturas de formula competidoras y conductualmente distintas en el DSL de ShowMe, o devuelve la lista vacia ([]) para abstenerse cuando la pregunta no se puede expresar como una formula escalar sobre una unica tabla.

La version v3 anade alrededor de un 20% de ejemplos sinteticos de abstencion fuera de alcance (consultas de cadenas por entidad o celda, preguntas de argmax/argmin por nombre, listas de filas, top-N y ordenaciones, estadisticos no soportados como mediana, percentil, desviacion tipica o correlacion, tendencias temporales, manipulacion de texto, graficos, ediciones de hoja y columnas inexistentes), emparejados de forma contrastiva con formulaciones imperativas dentro de alcance. Es relevante ahora porque aborda la desambiguacion de formulas en hojas de calculo con una salida estructurada y verificable por ejecucion, en un tamano que cabe en GPU de consumo, y con licencia Apache 2.0.

El modelo usa la arquitectura Qwen2 (transformer denso) con los pesos fusionados en el repositorio; el modelo base es un Coder-Instruct de 1.5B, por lo que hereda su tokenizador y su soporte de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Coder-1.5B-Instruct; no se indica en la model card) |
| Tipos de cuantizacion | no disponible (la model card solo indica fp16 con `--full-precision`) |
| Idiomas soportados | no disponibles en metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fusionados); tamano del repo 3.1 GB |

## Arquitectura y entrenamiento

Modelo transformer denso derivado de Qwen/Qwen2.5-Coder-1.5B-Instruct. El ajuste se realizo con LoRA de rango r=16 y alpha=32 sobre todas las proyecciones de atencion y MLP, con enmascarado de perdida de entropia cruzada solo en turnos del asistente, durante 1 epoca con lr=2e-4 y planificador coseno (ejecucion denominada job_031 sobre una RTX 4070 Ti); los adaptadores se fusionaron en safetensors independientes.

Los datos de entrenamiento son 3.800 ejemplos puramente sinteticos repartidos en 17 dominios de oficina y enciclopedicos, con 3 dominios adicionales reservados para validacion sintetica. Aproximadamente el 80% son formulas de multiples lecturas verificadas por ejecucion y el 20% son abstenciones fuera de alcance ([]). Ninguna pregunta, hoja o tabla de desarrollo, fuera de alcance o de conjuntos reservados aparece en el entrenamiento; los patrones dentro de alcance de v2/v3 se inspiraron en un analisis de errores previo sobre el conjunto de desarrollo de 30 preguntas, por lo que las puntuaciones de desarrollo son diagnosticos optimistas. No se mencionan RLHF ni DPO.

## Capacidades

- Generacion de texto orientada a una tarea concreta: sConversion de una tabla y una pregunta a una lista JSON ordenada de lecturas de formula en el DSL de ShowMe.
- Desambiguacion: propone varias interpretaciones competidoras y conductualmente distintas de una misma pregunta.
- Sintesis de formulas de hoja de calculo en un subconjunto del DSL: agregaciones (`agg`), agrupaciones (`group`), binning (`bin`) y constantes (`const`) con filtros de comparacion simples.
- Abstencion explicita: devuelve [] cuando la peticion no es expresable como formula escalar de una sola tabla.
- Capacidad conversacional heredada del modelo base Coder-Instruct (pipeline text-generation, formato de chat de Qwen).
- sNo se documenta en la model card soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- Multilingue: no documentado; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Automatizacion de preguntas de negocio sobre hojas de calculo: dada una tabla CSV y una pregunta como "ingresos medios por cliente", el modelo devuelve las formulas candidatas en DSL ordenadas para que el usuario elija o para que un motor las ejecute y compare resultados.
- Generacion de formulas verificables en pipelines de analisis de datos: al ser las lecturas conductualmente distintas, el sistema puede evaluar cada candidata sobre la tabla y usar la ejecucion como filtro de validacion.
- Revision de hojas de calculo heredadas: traducir intenciones expresadas en lenguaje natural a formulas reproducibles en un DSL acotado, evitando formulas ad-hoc escritas a mano.
- Filtrado de peticiones no formulaicas en un asistente de hojas de calculo: la abstencion ([]) permite derivar a un humano o a otra herramienta las consultas de listas, rankings, busquedas de cadenas o estadisticos no soportados.
- Generacion de pruebas de regresion de interpretaciones: las lecturas candidatas permiten construir tests que comprueben que una variacion de la pregunta sigue produciendo la misma lectura primaria.
- Despliegue en entornos con recursos limitados: con 1.5B parametros y fp16 cabe en GPUs de consumo, lo que permite ejecutar el componente de parseo de preguntas en local junto a la interfaz web de ShowMe (`python -m showme.web`).
- Prototipado de interfaces de consulta en lenguaje natural sobre tablas tabulares: integracion en una CLI de ShowMe (`python -m showme clarify data.csv "..."`) para generar el libro de resultados con las formulas desambiguadas.

## Benchmarks y rendimiento

Datos de diagnostico publicados en la model card. Las cifras dentro de alcance corresponden al conjunto de desarrollo interno de 30 preguntas (decodificacion greedy en fp16) y se declaran optimistas; las de fuera de alcance corresponden a 30 preguntas no expresables en el DSL.

| Modelo (Apache-2.0) | Decodificacion | OOS a ciegas: se abstiene ([]) | OOS a ciegas: propone formula | Dev primaria en el pool (modelo / +variantes) | Dev todo el gold en el pool (modelo / +variantes) | Dev lecturas cubiertas (modelo / +variantes) |
|---|---|---:|---:|---:|---:|---:|
| ShowMe-1.5B-v2 fp16 | greedy | 8 / 30 | 22 / 30 | 86.7% / 90.0% | 63.3% / 83.3% | 70.0% / 84.0% |
| ShowMe-1.5B-v2 fp16 | 8 muestras | 5 / 30 | 25 / 30 | 96.7% / 96.7% | 80-83% / 87-90% | 84-88% / 90-92% |
| ShowMe-1.5B-v3 fp16 (job_031, job_033) | greedy | 28 / 30 | 2 / 30 | 90.0% / 93.3% | 70.0% / 86.7% | 76.0% / 86.0% |
| ShowMe-1.5B-v3 fp16 (job_033) | 8 muestras (seed 0) | 27 / 30 | 3 / 30 | — | — | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible. Los resultados de evaluacion reservada (WTQ-50 y Twins) se reportan aparte en las notas de lanzamiento de Null Labs.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: el repositorio ocupa 3.1 GB y los pesos son 1.543.714.304 parametros; en fp16 el peso ronda 3.1 GB, por lo que la inferencia cabe con holgura en GPUs de 8-12 GB de VRAM.
- GPU de entrenamiento documentada: RTX 4070 Ti (ejecuciones job_031 y job_033 con LoRA).
- GPU recomendadas para produccion: no disponibles en la informacion proporcionada; al ser un modelo de 1.5B, cualquier GPU de consumo con al menos 8 GB es suficiente para fp16, y menos en cuantizaciones de 8 o 4 bits (no documentadas por el autor).
- Cabe en GPU de consumo: si, con fp16 en GPUs de 8 GB o superiores.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles (tag endpoints_compatible); tambien se documenta el uso mediante `python -m showme.web` y `python -m showme clarify` con `--full-precision`. No se documentan vLLM, llama.cpp ni Ollama para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v3 | 1.543.714.304 | no disponible | Formulas de hoja de calculo con desambiguacion y abstencion sobre Qwen2.5-Coder-1.5B-Instruct | Apache 2.0 | Hugging Face (jke-kang/showme-1.5b-v3) |
| ShowMe-1.5B-v2 | 1.5B (misma base) | no disponible | Misma tarea, sin el bloque de abstencion de v3 | Apache 2.0 | Distribucion no detallada en la informacion disponible |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible en la informacion | Modelo base de codigo e instrucciones generales | Apache 2.0 | Hugging Face |

La diferencia principal entre ShowMe-1.5B-v3 y su version v2 es la abstencion: 28/30 frente a 8/30 en el conjunto fuera de alcance a ciegas con decodificacion greedy, con un impacto medido en el conjunto de desarrollo (primaria en el pool 90,0% frente a 86,7%). Frente al modelo base, ShowMe-1.5B-v3 restringe su salida a un DSL y a una tarea concreta, sacrificando generalidad a cambio de salidas estructuradas y verificables por ejecucion.

## Limitaciones y advertencias

- Alcance restringido a agregaciones escalares de una sola tabla (`agg`, `group`, `bin`, `const` con filtros de comparacion simples); no cubre busquedas entre hojas, parseo de fechas, manipulacion de texto, medianas o percentiles, rankings o listas, graficos ni macros.
- La abstencion reduce pero no elimina las formulas espurias en peticiones no soportadas: en el conjunto fuera de alcance a ciegas v3 propuso formula en 2 de 30 casos con greedy y 3 de 30 con 8 muestras.
- Las previsualizaciones contrafactuales acotan las interpretaciones candidatas y permiten construir pruebas de regresion, pero no prueban la correccion de la formula si la lectura pretendida no fue propuesta.
- Las cifras de desarrollo son diagnosticos optimistas, no afirmaciones de generalizacion; la evaluacion reservada (WTQ-50 y Twins) se publica por separado.
- Idiomas soportados y longitud de contexto no estan documentados en los metadatos del Hub ni en la model card.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas en la informacion proporcionada.
- Licencia Apache 2.0, con atribucion a Alibaba Cloud por el modelo base; revisar los ficheros LICENSE y NOTICE del repositorio antes de redistribuir.
- Repositorio muy reciente y con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Notas de lanzamiento y evaluacion reservada (WTQ-50, Twins) de Null Labs: no disponible
- Repositorio de codigo de ShowMe: no disponible (referencias a `python -m showme.web` y `python -m showme clarify` en la model card, sin URL)
