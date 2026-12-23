# Milfurion-AI/calendar-month-search

## Resumen

Calendar month search es un recuperador determinista publicado por Milfurion-AI bajo el identificador `MILFURION-AI/calendar-month-search` en Hugging Face. No es un modelo neuronal: se trata de un script en Python (`retriever.py`) que convierte un mes y un año en ingles a un indice numerico, aplica desplazamientos de año y mes declarados en la consulta y devuelve las fechas mas cercanas de un indice ordenado. La puntuacion asignada a cada documento es `1 / (1 + d)`, donde `d` es la distancia en meses.

Su relevancia es acotada pero clara: sirve como linea base simbolica y reproducible para la tarea TempReason L1 (razonamiento temporal de tipo "antes/despues" con desplazamientos numericos), donde reporta nDCG@10 = 1.00000 sobre 4000 consultas. No requiere entrenamiento ni pesos aprendidos, funciona en CPU y su codigo es auditable, lo que lo convierte en una referencia util para comparar recuperadores neuronales frente a un solver aritmetico exacto en un dominio muy restringido.

El alcance es deliberadamente minimo: solo ingles, solo preguntas con desplazamiento numerico y solo documentos con formato mes-año. No cubre razonamiento temporal general, dias concretos ni fechas ambiguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperador simbolico determinista implementado en Python (`retriever.py`); sin red neuronal ni pesos aprendidos |
| Parametros totales | 0 (no hay parametros entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre cadenas de mes y año) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | No aplica; se distribuye codigo fuente Python (`retriever.py`) y artefactos de evaluacion en JSON |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal: es un algoritmo de recuperacion determinista. El flujo descrito en la model card es: (1) parseo de un mes y un año en ingles a un numero de mes, (2) aplicacion de los desplazamientos de año y mes indicados en la consulta, (3) recuperacion de las fechas mas cercanas de un indice ordenado y (4) puntuacion mediante `1 / (1 + d)`, siendo `d` la distancia en meses entre la fecha calculada y la fecha del documento.

No existe entrenamiento, ajuste fino, RLHF ni DPO: el autor indica explicitamente que "requires no training or learned weights". La unica innovacion tecnica reseñable es la propia formulacion aritmetica del problema temporal, que convierte TempReason L1 en una busqueda exacta sobre un indice ordenado. El ranking utiliza unicamente el texto de la consulta y del documento, sin etiquetas de relevancia durante la inferencia.

## Capacidades

- Recuperacion de documentos con formato mes-año en ingles (`"Feb, 2021"`, `"Mar, 2021"`) ante consultas con desplazamientos numericos de mes y año.
- Razonamiento temporal simbolico limitado a preguntas de tipo "antes/despues" con offset numerico, como `"What is the time 2 months after Dec, 2020"`.
- Puntuacion por proximidad temporal mediante `1 / (1 + d)`, con `d` expresado en meses.
- Ordenacion (`text-ranking`) de resultados por score descendente y soporte de `top_k`.
- Indexacion en memoria mediante `model.index([...])` y busqueda mediante `model.search([...])`.
- Ejecucion en CPU sin GPU, sin dependencias de inferencia neuronal.
- No soporta tool calling, function calling, agentes, multi-step reasoning general, vision, audio ni modo de razonamiento extendido.
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Linea base de evaluacion en TempReason L1: sirve para fijar el techo alcanzable (nDCG@10 = 1.00000) y medir cuanto se aleja un recuperador neuronal denso o disperso de la solucion exacta en este dominio.
- Pruebas de regresion de pipelines MTEB: al ser determinista y sin pesos, permite validar la instalacion de MTEB 2.10.12 y el flujo de exportacion a Hub con un resultado reproducible conocido.
- Normalizacion de consultas temporales en un sistema mayor: puede actuar como componente previo que convierte expresiones como "2 months after Dec, 2020" en una fecha canonica antes de pasarla a un recuperador neuronal.
- Indexacion de catalogos periodicos: util para ordenar publicaciones mensuales, archivos de prensa o registros contables organizados por mes y año cuando la consulta incluye un desplazamiento explicito.
- Filtrado de candidatos en un pipeline hibrido: al devolver un ranking exacto por distancia en meses, puede usarse para reordenar o validar los resultados de un retriever semantico en dominios estrictamente calendarizados.
- Docencia y auditoria de metricas de recuperacion: el codigo es corto y auditable, lo que facilita explicar como se calcula nDCG@10 y como se construye un indice ordenado sin cajas negras.
- Verificacion de dates en asistentes de planificacion: como paso determinista para resolver "mes siguiente" o "dos meses antes" cuando el dominio esta acotado a documentos mes-año en ingles.

## Benchmarks y rendimiento

| Tarea y dataset fijado | Consultas | Metrica | Score | Hub x100 | Evidencia |
|---|---:|---|---:|---:|---|
| TempReasonL1 (revision `2065ce0bde70750ed98bb91abd96d0d68ab94324`) | 4000 | nDCG@10 | 1.00000 | 100.000 | `results/TempReasonL1/metrics.json`, `results/TempReasonL1/top10.json` |

Los resultados son ejecuciones locales autoinformadas con MTEB 2.10.12. El autor advierte de que el benchmark era visible durante el desarrollo y que influyo en la seleccion del metodo. El entorno de referencia fue macOS arm64. No se han publicado resultados en otras tareas ni comparativas con recuperadores neuronales en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB. El recuperador se ejecuta integramente en CPU.
- GPU recomendadas: no aplica; no requiere aceleracion por hardware.
- Cabe en cualquier equipo, incluidos portatiles sin GPU dedicada.
- Despliegue: ejecucion directa como script Python 3.12 con las dependencias de `requirements.txt`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Reproduccion de la evaluacion: `python3.12 -m venv .venv`, activacion del entorno, `pip install -r requirements.txt` y `python run_mteb.py`.
- Latencia y throughput: no disponibles; dependen del tamaño del indice y del numero de consultas, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | TempReasonL1 nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Milfurion-AI/calendar-month-search | Recuperador simbolico determinista | 0 | No aplica | 1.00000 (autoinformado, 4000 consultas) | No disponible | Hugging Face |
| Recuperadores neuronales de MTEB (p. ej. modelos de la familia BGE, E5 o GTE) | Transformer denso | No disponible en esta ficha | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| BM25 (linea base dispersa) | Recuperacion lexica | 0 | No aplica | No disponible | No disponible | Implementaciones abiertas |

La comparativa con recuperadores neuronales concretos no esta disponible en la informacion proporcionada. La diferencia estructural es que este recuperador resuelve la tarea mediante aritmetica exacta sobre un dominio cerrado, mientras que un retriever neuronal requeriria aprender la relacion temporal a partir de datos.

## Limitaciones y advertencias

- Alcance muy restringido: solo procesa preguntas en ingles de tipo antes/despues con desplazamientos numericos y documentos con formato mes-año.
- No maneja razonamiento temporal arbitrario, dias concretos, horas ni fechas ambiguas, segun el propio autor.
- El resultado de nDCG@10 = 1.00000 es autoinformado y el benchmark estuvo visible durante el desarrollo, por lo que no constituye una evaluacion ciega.
- No hay informacion sobre la licencia, lo que impide determinar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en produccion.
- El codigo se distribuye como script Python y no como pesos; no es compatible con los formatos safetensors, GGUF ni con servidores de inferencia estandar.
- Ausencia de validacion externa: 0 descargas y 0 likes en el momento de la consulta, sin revisiones de terceros.
- No apto para dominios abiertos: fuera del formato mes-año y del idioma ingles el comportamiento no esta garantizado.
- Los resultados publicados omiten el texto de consultas y documentos, lo que limita la inspeccion manual de los errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Milfurion-AI/calendar-month-search
- Dataset TempReasonL1 (revision fijada): https://huggingface.co/datasets/mteb/TempReasonL1/tree/2065ce0bde70750ed98bb91abd96d0d68ab94324
- Repositorio MTEB: https://github.com/embeddings-benchmark/mteb
