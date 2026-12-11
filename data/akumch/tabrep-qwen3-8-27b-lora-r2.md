# akumch/tabrep-qwen3.8-27b-lora-r2

## Resumen

TabRep-Qwen3.8-27B-LoRA-r2 es un adaptador LoRA de rango 16 y alpha 32 desarrollado por el usuario akumch sobre el modelo base Qwen/Qwen3.8-27B. Su proposito es especializar un modelo multimodal de gran tamano en tareas de razonamiento sobre tablas: anotacion de columnas, relaciones semanticas entre celdas, verificacion de hechos tabulares, NL2SQL, imputacion de datos y respuesta a preguntas sobre tablas. El adaptador se aplica sobre todas las proyecciones de atencion y MLP del transformer base.

El modelo resuelve un problema concreto: los modelos genericos rinden de forma irregular en benchmarks tabulares especializados como MMTU, HiTab, MultiHiertt y TREB, especialmente cuando el formato de respuesta exigido es estricto. El adaptador se entreno durante 2 epocas sobre 5.065 preguntas de entrenamiento de esos cuatro conjuntos, con respuestas gold directas y sin razonamiento explicito, lo que lo orienta a prompts de respuesta directa con el modo thinking desactivado.

La relevancia actual radica en su ganancia medida: +10,1 puntos en la metrica oficial sobre 3.309 preguntas de validacion, con un intervalo de confianza del 95% de [+8,7, +11,5]. El autor advierte que parte de esa mejora se explica por el ajuste al formato de respuesta gold, no solo por capacidad de razonamiento, lo que lo convierte en un caso interesante para estudiar como los adaptadores pequenos moldean el comportamiento de salida de modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.8-27B; rango 16, alpha 32, aplicado a proyecciones de atencion y MLP |
| Parametros totales | no disponible (adaptador de 0,3 GB; el modelo base Qwen3.8-27B no detalla parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite bf16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3.8-27B en revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 insertado en todas las proyecciones de atencion y MLP del modelo base Qwen/Qwen3.8-27B, un transformer multimodal (la model card lo carga con AutoModelForImageTextToText). No se modifican los pesos del base: el adaptador anade matrices de baja dimension que se suman a las proyecciones originales, lo que permite un ajuste eficiente en parametros y un despliegue ligero (0,3 GB de repositorio).

El entrenamiento consistio en 2 epocas sobre 5.065 preguntas del split de entrenamiento de cuatro benchmarks tabulares: MMTU, HiTab, MultiHiertt y TREB. Los objetivos de entrenamiento fueron unicamente las respuestas gold, sin cadenas de razonamiento, lo que explica que el autor recomiende usarlo con prompts de respuesta directa y el modo thinking desactivado. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el autor tampoco detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Razonamiento sobre tablas: anotacion de tipos de columna, propiedades de columnas, relaciones entre columnas y deteccion de errores en datos tabulares.
- Respuesta a preguntas sobre tablas (Table-QA) y verificacion de hechos tabulares (Table-Fact-Verification).
- Generacion de SQL a partir de lenguaje natural (NL2SQL) sobre esquemas tabulares.
- Matching de esquemas, entidades y valores de cabecera entre tablas.
- Imputacion de datos faltantes y transformaciones de datos tabulares.
- Deteccion de relaciones aritmeticas, dependencias funcionales y joins semanticos.
- Localizacion de celdas por fila y columna, y busqueda tipo needle-in-a-haystack sobre tablas.
- Prediccion de formulas en contexto tabular.
- Distribucion de tablas y pruebas estadisticas basicas (TREB).
- Respuesta directa sin razonamiento explicito: el adaptador esta entrenado para emitir la respuesta final, no cadenas de pensamiento.
- Capacidades multimodales heredadas del base Qwen3.8-27B (carga via AutoModelForImageTextToText), aunque el adaptador no se entrena especificamente para vision.
- Soporte de tool calling y agentes: no documentado en la informacion disponible para este adaptador.

## Casos de uso

- Anotacion automatica de esquemas en pipelines de datos: el adaptador mejora de forma notable la clasificacion de tipos de columna (de 41,6 a 80,9 en Column-type-annotation) y la anotacion de propiedades (de 30,7 a 57,4), por lo que puede integrarse en un paso de perfilado de datos que etiquete columnas de un data lake antes de cargarlas en un almacen.
- Deteccion de errores en tablas de produccion: con una mejora de 78,8 a 96,3 en Error-Detect, el modelo puede usarse como validador de integridad de datasets tabulares, marcando celdas o filas sospechosas antes de un ETL.
- Generacion de SQL asistida: la mejora en NL2SQL (de 70,3 a 73,5) permite usarlo como componente de un asistente de consultas sobre bases de datos relacionales, traduciendo preguntas de negocio a SQL ejecutable con un formato de respuesta consistente.
- Verificacion de hechos en informes financieros: la capacidad de Table-Fact-Verification (de 85,0 a 91,4) lo hace util para comprobar si una afirmacion sobre una tabla de resultados es correcta, integrado en un flujo de revision documental.
- Extraccion y matching de entidades entre tablas: con Entity-Matching al 99,3 y Schema-Matching al 99,1, puede emplearse para resolver duplicados y unificar esquemas en procesos de integracion de datos.
- Respuesta a preguntas sobre tablas en asistentes internos: el adaptador mejora Table-QA de 65,9 a 74,3 y la localizacion por fila/columna de 68,5 a 71,8, lo que permite construir un chatbot que consulte hojas de calculo o informes tabulares y devuelva respuestas directas.
- Imputacion de datos faltantes: con una mejora de 55,3 a 58,4 en Data-Imputation, puede usarse como paso de limpieza en pipelines de ciencia de datos, rellenando valores ausentes con criterios aprendidos del contexto tabular.
- Analisis de distribuciones y pruebas estadisticas: la mejora en TREB Table_Distribution_Testing (de 57,5 a 83,8) lo hace adecuado para tareas de validacion estadistica sobre tablas, aunque con cautela por la sensibilidad al formato de respuesta.

## Benchmarks y rendimiento

Resultados sobre 3.309 preguntas de validacion, decodificacion greedy y bf16, con la metrica oficial de cada benchmark:

| Benchmark / subtarea | n | Base | LoRA | Cambio oficial | Cambio laxo |
|---|---|---|---|---|---|
| mmtu/String-Relationship | 76 | 41,0 | 80,7 | +39,7 | +39,7 |
| mmtu/Column-type-annotation | 89 | 41,6 | 80,9 | +39,3 | +39,3 |
| mmtu/Columns-property-anotation | 101 | 30,7 | 57,4 | +26,7 | +26,7 |
| treb/Table_Distribution_Testing | 80 | 57,5 | 83,8 | +26,2 | +26,2 |
| mmtu/Arithmetic-Relationship | 82 | 38,2 | 59,8 | +21,6 | +34,0 |
| mmtu/Formula-prediction-context | 300 | 6,7 | 25,7 | +19,0 | +19,0 |
| mmtu/Error-Detect | 189 | 78,8 | 96,3 | +17,5 | +17,5 |
| mmtu/Data-transform-reshape | 30 | 60,0 | 73,3 | +13,3 | +13,3 |
| mmtu/List-to-table | 96 | 54,2 | 65,6 | +11,4 | +11,5 |
| hitab/* | 300 | 79,0 | 90,0 | +11,0 | +4,7 |
| mmtu/Table-QA | 179 | 65,9 | 74,3 | +8,4 | +6,2 |
| mmtu/Table-Fact-Verification | 93 | 85,0 | 91,4 | +6,5 | +6,5 |
| multihiertt/* | 300 | 43,3 | 49,3 | +6,0 | -18,3 |
| mmtu/semantic-join | 31 | 76,5 | 82,2 | +5,7 | +5,7 |
| mmtu/Table-needle-in-a-haystack | 106 | 67,9 | 71,7 | +3,8 | +3,8 |
| mmtu/Table-Locate-by-Row-Col | 124 | 68,5 | 71,8 | +3,2 | +0,8 |
| mmtu/NL2SQL | 249 | 70,3 | 73,5 | +3,2 | +3,2 |
| mmtu/Data-Imputation | 197 | 55,3 | 58,4 | +3,0 | +3,0 |
| mmtu/Cell-entity-annotation | 97 | 65,0 | 67,0 | +2,1 | +2,1 |
| mmtu/semantic-transform | 30 | 33,7 | 34,7 | +1,0 | +1,0 |
| mmtu/Schema-Matching | 89 | 98,4 | 99,1 | +0,6 | +0,6 |
| mmtu/header-value-matching | 90 | 69,0 | 69,5 | +0,5 | -0,4 |
| mmtu/Entity-Matching | 300 | 99,3 | 99,3 | +0,0 | +0,0 |
| mmtu/equi-join-detect | 51 | 62,4 | 60,7 | -1,7 | -1,7 |
| mmtu/Functional-Dependency | 30 | 85,2 | 81,9 | -3,3 | +32,5 |

Agregados: metrica oficial 61,1 -> 71,2 (+10,1; IC 95% [+8,7, +11,5]); scorers auditados del proyecto 63,4 -> 71,1 (+7,7; IC 95% [+6,4, +9,1]). El autor advierte que parte de la ganancia oficial refleja ajuste al formato gold (fracciones en lugar de porcentajes, precision y orden de items). En MultiHiertt el resultado se invierte bajo el scorer laxo (-18,3), porque el adaptador responde de inmediato en lugar de operar aritmeticamente. En TREB, el ROUGE-L oficial puntua un "No" correcto con 0 frente a un gold oracional, lo que produce base 0,0 frente a adaptador 97,7.

## Requisitos de hardware

- El adaptador pesa 0,3 GB, pero requiere cargar el modelo base Qwen/Qwen3.8-27B en bf16, lo que exige VRAM considerable; la informacion disponible no detalla el numero exacto de parametros ni la VRAM resultante.
- GPU recomendadas: no disponible de forma especifica para este adaptador; por el tamano del base (27B en el nombre), se requiere al menos una GPU de 80 GB (A100/H100) para inferencia en bf16 sin cuantizar.
- Cabe en GPU consumer: no disponible; un modelo base de esa magnitud no cabe en GPUs de 24 GB sin cuantizacion agresiva, y el adaptador no documenta variantes GGUF.
- Opciones de despliegue: la model card solo documenta carga con transformers y peft (PeftModel sobre AutoModelForImageTextToText). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. El unico punto de comparacion directo es el modelo base Qwen/Qwen3.8-27B sin adaptador, cuyos resultados aparecen en la tabla de benchmarks anterior (base frente a LoRA). Para alternativas especializadas en tareas tabulares de otros autores: no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TabRep-Qwen3.8-27B-LoRA-r2 | adaptador sobre Qwen3.8-27B | no disponible | no disponible | Hugging Face (29 descargas) |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas tabulares de otros autores | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado con respuestas gold directas y sin razonamiento; usarlo con modo thinking activo o prompts que pidan cadenas de pensamiento puede degradar el rendimiento.
- Parte de la mejora en la metrica oficial se debe a ajuste de formato (fracciones, precision, orden de items), no necesariamente a mejor razonamiento; en MultiHiertt el rendimiento cae 18,3 puntos bajo un scorer mas laxo porque el modelo responde sin operar aritmeticamente.
- Riesgo de alucinacion en tareas aritmeticas y de agregacion: el adaptador prioriza la respuesta inmediata sobre el calculo, lo que puede producir valores incorrectos en contextos que exigen computo.
- Resultados de TREB muy sensibles a la metrica: el ROUGE-L oficial penaliza respuestas correctas pero breves, lo que infla la comparacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre benchmarks tabulares en ingles, por lo que el rendimiento en castellano no esta validado.
- Sesgos conocidos: no documentados en la informacion disponible.
- El adaptador depende de una revision concreta del modelo base (37561816e66b5b9153b1b64c10968c18c1e6f4a0); usar otra revision puede romper la compatibilidad.
- Comunidad muy reducida (29 descargas, 0 likes) y sin pipeline declarado; no hay validacion independiente de los resultados.
- No se documentan capacidades de tool calling, agentes ni vision especificas para el adaptador, aunque el base sea multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumch/tabrep-qwen3.8-27b-lora-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo y resultados: https://github.com/junos-ai-org/TabRepertoire (rama arun/confirm)
- Adaptador DVC-tracked: runs/qwen_compare/lora_r2/out.dvc en el repositorio anterior
