# akumch/tabrep-qwen3.8-27b-lora-r2

## Resumen

El modelo `akumch/tabrep-qwen3.8-27b-lora-r2` es un adaptador LoRA de rango 16 y alpha 32 desarrollado por el usuario akumch sobre el modelo base `Qwen/Qwen3.8-27B`, en la revisión concreta `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. No se trata de un modelo completo, sino de un ajuste fino parametrizado eficiente (PEFT) orientado especificamente a tareas de tablas: relaciones entre columnas, anotacion de tipos, dependencias funcionales, verificacion de hechos tabulares, NL2SQL y transformaciones de datos, entre otras.

El adaptador se entreno durante 2 epocas sobre 5.065 preguntas de entrenamiento procedentes de los conjuntos MMTU, HiTab, MultiHiertt y TREB, con respuestas gold como unico objetivo (sin cadenas de razonamiento). El resultado declarado por el autor es una mejora agregada de 63,4 a 71,1 puntos (+7,7, IC 95% [+6,4, +9,1]) sobre 3.309 preguntas reservadas, evaluadas con decodificacion greedy y precisión bf16 mediante evaluadores basados en reglas.

Su relevancia radica en que demuestra que un ajuste LoRA de bajo rango puede producir ganancias muy grandes en subtareas tabulares especificas sin reentrenar el modelo base, aunque con un coste claro en tareas que requieren aritmetica sobre tablas (MultiHiertt cae 18,3 puntos). Es un adaptador especializado, no un modelo generalista, y debe usarse con prompts de respuesta directa y el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; rank 16, alpha 32, aplicado a todas las proyecciones de atencion y MLP |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Qwen/Qwen3.8-27B (revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema clasico de LoRA: se congela el modelo base Qwen3.8-27B y se insertan matrices de bajo rango (rank 16, alpha 32) en todas las proyecciones de atencion y MLP. El entrenamiento consistio en 2 epocas sobre 5.065 preguntas del split de entrenamiento de cuatro benchmarks tabulares (MMTU, HiTab, MultiHiertt y TREB). Los objetivos de entrenamiento son exclusivamente las respuestas gold, sin cadenas de razonamiento intermedias, lo que condiciona el modo de uso: prompts de respuesta directa y modo thinking desactivado.

La evaluacion se realizo con decodificacion greedy en bf16 sobre 3.309 preguntas reservadas, usando evaluadores basados en reglas (incluido el evaluador oficial de MMTU para respuestas de codigo) y sin juez LLM. No se documentan en la model card detalles sobre composicion exacta del dataset, hiperparametros de optimizacion, ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Respuesta directa sobre tareas tabulares: relaciones entre columnas, anotacion de tipos de columna, dependencias funcionales y propiedades de columnas.
- Verificacion de hechos tabulares y deteccion de errores en tablas.
- Prediccion de formulas en contexto y transformaciones de datos (reshape, list-to-table).
- Generacion de SQL a partir de lenguaje natural (NL2SQL) sobre esquemas tabulares.
- Tareas de matching: schema matching, entity matching, header-value matching y equi-join detection.
- Busqueda tipo needle-in-a-haystack sobre tablas y localizacion por fila/columna.
- Razonamiento aritmetico limitado: mejora en Arithmetic-Relationship pero degradacion en MultiHiertt, donde el modelo base necesita operar aritmeticamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada (aunque el modelo base se carga con `AutoModelForImageTextToText`, lo que sugiere capacidad multimodal del base, no documentada para el adaptador).

## Casos de uso

- Anotacion automatica de esquemas de bases de datos: el adaptador eleva la precision en Column-type-annotation (41,6 a 80,9) y Columns-property-anotation (30,7 a 57,4), por lo que es adecuado para pipelines de catalogacion y documentacion de tablas en data warehouses.
- Deteccion de dependencias funcionales y relaciones entre columnas: con mejoras de +32,5 y +39,7 puntos respectivamente, sirve para perfilado de datos y validacion de integridad referencial antes de migraciones.
- Verificacion de hechos en informes tabulares: la mejora en Table-Fact-Verification (85,0 a 91,4) permite usarlo como filtro automatizado de afirmaciones extraidas de tablas financieras o de auditoria.
- Generacion asistida de SQL: NL2SQL sube de 70,3 a 73,5, util para asistentes de consulta sobre esquemas conocidos donde el usuario describe la consulta en lenguaje natural.
- Transformacion y reestructuracion de datos: Data-transform-reshape (+13,3) y List-to-table (+11,5) lo hacen util para tareas ETL semiautomaticas donde hay que convertir representaciones tabulares entre formatos.
- Deteccion de errores en tablas: Error-Detect pasa de 78,8 a 96,3, adecuado para validacion de calidad de datos en ingesta.
- Busqueda de celdas y localizacion por fila/columna: Table-needle-in-a-haystack (+3,8) y Table-Locate-by-Row-Col (+0,8) permiten consultas de localizacion puntual en tablas grandes.
- No recomendado para tareas aritmeticas complejas sobre tablas: MultiHiertt cae 18,3 puntos, por lo que no deberia desplegarse en escenarios que requieran calculo multi-paso sobre datos tabulares.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 3.309 preguntas reservadas, decodificacion greedy, bf16, evaluadores basados en reglas:

| Tarea | n | Base | LoRA | Cambio |
|---|---|---|---|---|
| mmtu/String-Relationship | 76 | 41,0 | 80,7 | +39,7 |
| mmtu/Column-type-annotation | 89 | 41,6 | 80,9 | +39,3 |
| mmtu/Arithmetic-Relationship | 82 | 18,7 | 52,8 | +34,0 |
| mmtu/Functional-Dependency | 30 | 46,7 | 79,1 | +32,5 |
| mmtu/Columns-property-anotation | 101 | 30,7 | 57,4 | +26,7 |
| treb/Table_Distribution_Testing | 80 | 57,5 | 83,8 | +26,2 |
| mmtu/Formula-prediction-context | 300 | 7,3 | 26,3 | +19,0 |
| mmtu/Error-Detect | 189 | 78,8 | 96,3 | +17,5 |
| mmtu/Data-transform-reshape | 30 | 60,0 | 73,3 | +13,3 |
| mmtu/List-to-table | 96 | 55,2 | 66,7 | +11,5 |
| mmtu/Table-Fact-Verification | 93 | 85,0 | 91,4 | +6,5 |
| mmtu/Table-QA | 179 | 65,4 | 71,5 | +6,2 |
| mmtu/semantic-join | 31 | 79,8 | 85,5 | +5,7 |
| hitab/* | 300 | 85,3 | 90,0 | +4,7 |
| mmtu/Table-needle-in-a-haystack | 106 | 67,9 | 71,7 | +3,8 |
| mmtu/NL2SQL | 249 | 70,3 | 73,5 | +3,2 |
| mmtu/Data-Imputation | 197 | 55,8 | 58,9 | +3,0 |
| mmtu/Cell-entity-annotation | 97 | 65,0 | 67,0 | +2,1 |
| mmtu/semantic-transform | 30 | 33,7 | 34,7 | +1,0 |
| mmtu/Table-Locate-by-Row-Col | 124 | 71,0 | 71,8 | +0,8 |
| mmtu/Schema-Matching | 89 | 98,4 | 99,1 | +0,6 |
| mmtu/Entity-Matching | 300 | 99,3 | 99,3 | +0,0 |
| mmtu/header-value-matching | 90 | 69,8 | 69,5 | -0,4 |
| mmtu/equi-join-detect | 51 | 62,4 | 60,7 | -1,7 |
| multihiertt/* | 300 | 68,7 | 50,3 | -18,3 |
| **Agregado** | **3.309** | **63,4** | **71,1** | **+7,7 (IC 95% [+6,4, +9,1])** |

## Requisitos de hardware

- El adaptador ocupa 0,3 GB en disco, pero la inferencia requiere cargar el modelo base Qwen3.8-27B completo en bf16, lo que implica del orden de 54 GB de pesos en memoria (estimacion a partir de 27B parametros en bf16; no confirmada en la model card).
- VRAM estimada para inferencia: no disponible de forma explicita; para el base en bf16 se necesita una GPU de 80 GB (A100/H100) o varias GPUs con tensor parallelism.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. En consumer GPU no cabe el base en bf16; seria necesario cuantizar el base (no documentado para este adaptador).
- Opciones de despliegue: la model card solo muestra el flujo con `peft` y `transformers` (`AutoModelForImageTextToText` + `PeftModel`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la compatibilidad con estos motores no esta disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros adaptadores o modelos comparables de la misma categoria (LoRA para tareas de tablas) ni datos de benchmarks cruzados con alternativas.

## Limitaciones y advertencias

- Degradacion severa en MultiHiertt: cae 18,3 puntos (68,7 a 50,3), por lo que no debe usarse en tareas aritmeticas multi-paso sobre tablas.
- Ligeras regresiones en header-value-matching (-0,4) y equi-join-detect (-1,7).
- Entrenado solo con respuestas gold, sin razonamiento: requiere prompts de respuesta directa y modo thinking desactivado; usarlo con cadenas de razonamiento puede degradar el rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador. Ademas, el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- Idiomas soportados no documentados: no hay garantia de comportamiento multilingue en tareas tabulares.
- Longitud de contexto no documentada para el adaptador; depende del base y no se ha validado en la model card.
- Riesgo de alucinacion: no evaluado con juez LLM, solo con evaluadores basados en reglas; el comportamiento fuera de las tareas de entrenamiento no esta caracterizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.
- El adaptador esta vinculado a una revision concreta del modelo base; usar otra revision puede romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumch/tabrep-qwen3.8-27b-lora-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revision del base usada en el entrenamiento: 37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
