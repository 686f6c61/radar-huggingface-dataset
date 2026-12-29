# jke-kang/showme-1.5b-v4

## Resumen

ShowMe-1.5B-v4 es un ajuste fino con LoRA del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por jke-kang en el contexto del proyecto ShowMe de Null Labs, una herramienta abierta de hojas de calculo cuyo objetivo es traducir preguntas ambiguas en ingles a formulas comprobables para Excel y LibreOffice Calc. En lugar de adivinar silenciosamente la interpretacion de la pregunta, el modelo genera candidatos que ShowMe valida mediante vistas previas contrafactuales de la tabla, razon por la cual la desambiguacion es una parte central de su comportamiento.

El modelo cuenta con 1.543.714.304 parametros en pesos fp16 y emplea la arquitectura Qwen2 (transformer decoder-only) de la familia Qwen2.5-Coder. Su entrenamiento se ha realizado sobre 6.000 ejemplos sinteticos procedentes, generados por scripts propios sin datos de benchmarks externos, lo que lo hace especialmente relevante para equipos que necesitan una pieza pequena, licencia Apache-2.0 y trazabilidad completa del pipeline de datos y de validacion de formulas.

La version v4 amplia el lenguaje de formulas ShowMe v0.2 con busquedas de fila unica, consultas de tipo "que grupo tiene el maximo/minimo", filtros de texto, mediana, tablas sucias con filas de totales y un mecanismo de abstencion calibrado para preguntas fuera del alcance soportado. La model card declara un acuerdo de 18.000/18.000 con LibreOffice Calc en modo array y un val_loss de 0,0085 en el checkpoint seleccionado, si bien los resultados de evaluacion independiente sobre conjuntos retenidos siguen pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (fp16 tras fusion del LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se declaran cuantizaciones especificas; el checkpoint publicado son pesos fp16 fusionados. Compatible con cuantizacion estandar de pesos (GGUF, AWQ, GPTQ) mediante herramientas de terceros, aunque no consta verificacion por parte del autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 3.1 GB, fp16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre el se ha aplicado un ajuste fino mediante LoRA con rango 32, alpha 64, enmascaramiento de perdida solo sobre los tokens del asistente y un barrido de checkpoints por media epoca. El checkpoint publicado, `step_0374` (1,0 epoca, val_loss=0,0085), fue seleccionado frente a `step_0187` (0,5 epocas) y `step_0561` (1,5 epocas) a partir de barridos de desarrollo (`job_080`, `job_088`) y fusionado en pesos fp16 independientes (`job_089`). El entrenamiento se realizo en una RTX 4070 Ti local con tasa de aprendizaje 2e-4, tamano de lote efectivo de 16 y dos epocas totales configuradas (`job_077`).

Los datos de entrenamiento consisten en 6.000 ejemplos de entrenamiento y 400 de validacion generados de forma 100 % procedural por `scripts/build_training_data_v4.py`, repartidos en 30 dominios procedurales disjuntos (24 de entrenamiento, 6 reservados para validacion) y 28 arquetipos. Cada programa emitido se verifica con `dsl.validate`, `dsl.evaluate`, `dsl.to_excel` (en modo fijo y de columna completa), `generate.reads_table` y deduplicacion por sondas de comportamiento. No se utilizaron filas ni texto de WikiTableQuestions ni de otros benchmarks externos.

Entre las innovaciones de la version v4 destacan el soporte completo del lenguaje de formulas ShowMe v0.2 (con 18.000/18.000 coincidencias con LibreOffice Calc en modo array), la abstencion calibrada para preguntas fuera de alcance (fechas relativas, aritmetica de fechas, rachas, totales acumulados, top-N, segundas posiciones, estadisticos como desviacion tipica, percentiles o correlacion, graficos, ediciones, uniones entre hojas y columnas inexistentes) y la emision de multiples lecturas candidatas (`mean_candidates` ~2,3-2,5 con 8 muestras).

## Capacidades

- Generacion de formulas de hoja de calculo compilables a Excel y a LibreOffice Calc, con validacion en modo fijo y de columna completa.
- Busquedas de fila unica (`lookup` con `first`, `last`, `max`, `min`) que devuelven celdas numericas o de texto, con `#N/A` cuando no hay coincidencia.
- Consultas de tipo "que grupo" (`group` con `argmax` y `argmin`), que devuelven el nombre del grupo ganador.
- Filtros de patron de texto sin distincion de mayusculas (`contains`, `not_contains`, `starts`, `ends`).
- Agregacion con mediana, compilada a `IFERROR(MEDIAN(...),1/0)`.
- Soporte para tablas desordenadas con columnas de cantidad ("how many <col>", distinguiendo `sum` de `count`), filas de resumen y de pie (`Total`, `Career`) y polaridad de rangos.
- Consultas con sujeto de tabla implicito y emision de multiples lecturas candidatas para desambiguacion.
- Abstencion calibrada (`[]`) ante preguntas fuera del lenguaje v0.2: fechas relativas, aritmetica de fechas, rachas consecutivas, totales acumulados, listas o top-N, segundo mayor, estadisticos no soportados, graficos, ediciones, uniones entre hojas y columnas ausentes.
- No es un modelo de chat generalista ni de generacion de codigo libre: esta especializado en el formato de prompt exacto de `showme/generate.py` (v0.2) y en su lenguaje JSON de formulas.

## Casos de uso

- Generacion asistida de formulas en hojas de calculo financieras: el modelo traduce preguntas como "que cliente ha gastado mas" a formulas `group`/`argmax` compilables, y ShowMe verifica el resultado mediante vistas previas contrafactuales antes de aplicarlo sobre datos reales.
- Desambiguacion de preguntas ambiguas en herramientas de BI: con 8 muestras y temperatura 0,8 el modelo emite varias lecturas candidatas (media de ~2,3-2,5 candidatos), lo que permite al usuario elegir la interpretacion correcta en lugar de aceptar una formula silenciosamente erronea.
- Limpieza y analisis de tablas sucias: el soporte de filas de resumen o pie, polaridad de rangos y columnas de cantidad permite generar formulas sobre exportaciones de ERP o CRM que no siguen una estructura limpia.
- Busqueda de valores en tablas maestras: las busquedas `lookup` con `first`, `last`, `max`, `min` y el filtrado por patrones de texto sirven para localizar el primer o ultimo registro que cumple una condicion o para filtrar referencias por prefijo o sufijo.
- Validacion automatica de formulas en pipelines de calidad de datos: la generacion de pruebas de regresion por parte de ShowMe, sumada a la verificacion `dsl.validate`/`dsl.evaluate` del propio modelo, permite incorporar la generacion de formulas a procesos de CI sobre plantillas de hoja de calculo.
- Deteccion de preguntas fuera de alcance en asistentes de hoja de calculo: la abstencion calibrada (0 falsos positivos sobre 29 consultas fuera de alcance inequivocas en diagnostico de desarrollo) evita que el asistente invente formulas para operaciones no soportadas como uniones entre hojas o fechas relativas.
- Prototipado local en equipos pequenos: con 1,5B parametros y licencia Apache-2.0, el modelo puede ejecutarse en una GPU de consumo (la model card cita una RTX 4070 Ti para el entrenamiento) y desplegarse en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos disponibles son diagnosticos de desarrollo sobre el split de entrenamiento de WikiTableQuestions (`scripts/wtq_train_dev.py`, 8 muestras, T=0,8, k=6), no evaluaciones independientes sobre conjuntos retenidos. La metrica indica "respuesta publicada entre los candidatos" en tres variantes: top-1 / candidatos del modelo / con variantes.

| Modelo | Set A (numerico, /300) | Set B no visto (numerico, /300) | Set T (texto, /150) | Set T (texto, /300) | Tiempo medio por pregunta (A) |
|---|---:|---:|---:|---:|---:|
| ShowMe-1.5B-v3 (v0.1) | 90 / 110 / 125 | 87 / 106 / 116 | — | — | 2,6 s |
| Qwen2.5-Coder-7B-Instruct sin ajustar, NF4 (v0.2) | 109 / 134 / 151 | — | 30 / 45 / 50 | — | 11,4 s |
| ShowMe-1.5B-v4 (`step_0374`, fp16, 8 muestras) | 120 / 153 / 169 | 114 / 144 / 158 | 38 / 53 / 55 | 81 / 105 / 110 | 5,4 s |
| ShowMe-1.5B-v4 (`step_0374`, greedy) | — | 107 / 119 / 132 | — | — | 1,9 s |

Diagnostico de abstencion en categorias fuera de alcance entrenadas (`data/scope_blind_v02.json`, `job_093`):

| Configuracion | En alcance propuesto (/30) | Falsas propuestas OOS inequivocas (/29) | Todas las falsas propuestas OOS (/30) | Falsas propuestas OOS sin aviso (/30) |
|---|---:|---:|---:|---:|
| Greedy (`samples=0`) | 29 / 30 | 0 / 29 | 1 / 30 (caso limite "this week") | 0 / 30 |
| 8 muestras (T=0,8) | 29 / 30 | 0 / 29 | 1 / 30 (caso limite "this week") | 0 / 30 |

La model card advierte de que estos numeros son senales de desarrollo y que la evaluacion independiente sobre WTQ-200 (numerico) y WTQ-Text-58 (texto) esta en curso. Ademas, entre el 20 % y el 30 % de los aciertos pueden ser "aciertos por razon equivocada" segun auditoria manual, por lo que los datos no deben interpretarse como rendimiento final de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,1 GB en fp16 para los pesos, mas la memoria de activaciones y del contexto; con cuantizacion de 8 bits cabria en torno a 1,6-1,8 GB y con cuantizacion de 4 bits en torno a 0,9-1,1 GB (estimaciones derivadas del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: no se publican recomendaciones especificas. El autor entreno en una RTX 4070 Ti local; por el tamano del modelo, cualquier GPU con al menos 4 GB de VRAM en fp16 deberia ser suficiente para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 Ti (12 GB) y modelos superiores; no hay verificacion publicada para GPUs con 4 GB o menos.
- Opciones de despliegue: se ha usado con la libreria `transformers` y el pipeline `text-generation`; los metadatos del Hub indican compatibilidad con `text-generation-inference` y `endpoints_compatible`. No consta soporte verificado con vLLM, llama.cpp ni Ollama mas alla de lo implicito en el formato safetensors y la arquitectura Qwen2.
- Latencia y throughput: en el diagnostico de desarrollo sobre WikiTableQuestions, 5,4 s por pregunta en modo de 8 muestras y 1,9 s en modo greedy sobre una RTX 4070 Ti local (datos de la model card para las cargas concretas del conjunto de evaluacion). No se reportan cifras de throughput en tokens por segundo ni latencias de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dev WTQ (Set A, top-1 / candidatos / variantes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v4 | 1,54B denso | No disponible | 120 / 153 / 169 | Apache-2.0 | Hugging Face (`jke-kang/showme-1.5b-v4`) |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1,54B denso | No disponible | No evaluado en la model card para la tarea de formulas de hoja de calculo | Apache-2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-1.5B-Instruct`) |
| Qwen2.5-Coder-7B-Instruct (NF4 sin ajustar) | ~7B denso | No disponible | 109 / 134 / 151 | Apache-2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-7B-Instruct`) |
| ShowMe-1.5B-v3 | 1,54B denso | No disponible | 90 / 110 / 125 | No disponible | Versión anterior en desarrollo, sin publicacion de pesos indicada |

La comparativa relevante es entre el modelo afinado y su base sin ajustar o un modelo de mayor tamano sin ajustar: con menos de la mitad de parametros que Qwen2.5-Coder-7B-Instruct cuantizado a NF4, ShowMe-1.5B-v4 obtiene un resultado superior en el diagnostico Set A (120 frente a 109 en top-1; 169 frente a 151 incluyendo variantes) y reduce el tiempo medio por pregunta de 11,4 s a 5,4 s.

## Limitaciones y advertencias

- Alta especializacion: esta entrenado para el lenguaje de formulas JSON de ShowMe v0.2 y para el formato exacto del prompt de `showme/generate.py`; no es un modelo de chat general ni de generacion de codigo libre.
- Operaciones no expresables en el lenguaje v0.2: busquedas de vecinos de fila ("que viene despues de X"), comparaciones de subconjuntos "A o B", rachas, totales acumulados, fechas relativas, uniones entre hojas y listas de multiples filas. El modelo puede emitir una abstencion (`[]`) o, en el peor caso, una propuesta erronea.
- Riesgo de alucinacion: los propios diagnosticos admiten un 20-30 % de aciertos por razon equivocada en la auditoria manual, lo que implica que coincidir con la respuesta no garantiza que la formula sea correcta.
- Evaluacion incompleta: no hay aun resultados publicados de evaluacion independiente sobre conjuntos retenidos (WTQ-200 y WTQ-Text-58 estan en curso). Los datos de abstencion provienen de un conjunto no independiente, redactado por el autor.
- Idioma: solo soporta ingles, tanto para la pregunta como para las formulas generadas.
- Licencia: Apache 2.0, lo que permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos, pero obliga a incluir `LICENSE` y `NOTICE` (la model card indica que las modificaciones del ajuste fino pertenecen a Null Labs).
- Uso en produccion: la model card exige inspeccionar siempre las vistas previas contrafactuales y las pruebas de regresion generadas antes de confiar en una formula sobre datos reales.
- Popularidad y historial: 0 descargas y 0 "likes" en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v4
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Referencias de la model card a scripts del proyecto: `scripts/build_training_data_v4.py`, `scripts/wtq_train_dev.py`, `showme/dsl.py`, `showme/generate.py` (no se enumeran URL publicas de estos ficheros en la informacion disponible)
- Repositorios, papers, blogs o demos adicionales: no disponible en la informacion proporcionada
