# djgomez/exerkinemap-rna-glm

## Resumen

EXERKINEMAP RNA-GLM es un conjunto de adaptadores PEFT, cabezales de proyección en espacio latente y cabezales downstream anclados a MoTrPAC, entrenados sobre los embeddings congelados de un modelo de lenguaje genómico (DNABERT-2-117M). Lo publica el usuario djgomez en Hugging Face dentro del marco EXERKINEMAP, orientado a inmunología del ejercicio y a la caracterización de exerquinas en transciptómica de ARN.

El repositorio no duplica los pesos del modelo base: quien lo use debe descargar por separado zhihan1996/DNABERT-2-117M. Se distribuyen cabezales separados para dos escenarios: resistencia aeróbica en rata (anclado a datos de MoTrPAC) y ejercicio agudo en humano.

Su relevancia radica en que permite reutilizar un codificador genómico ya entrenado con un coste de adaptación bajo, aplicándolo a una tarea de nicho (respuesta transcripcional al ejercicio) sin reentrenar el backbone completo. La disponibilidad de pesos, descargas y validación externa es, en el momento de redactar esta ficha, mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT y cabezales de proyección sobre DNABERT-2-117M (backbone con atención lineal, según el modelo base) |
| Parametros totales | No disponible (el repo solo contiene adaptadores y cabezales; el backbone no se duplica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de secuencias genómicas y de ARN) |
| Licencia | MIT |
| Formato de pesos | Pesos PEFT en el formato estándar de la librería `peft` (el backbone, en safetensors, va aparte) |

## Arquitectura y entrenamiento

El modelo se compone de tres piezas: adaptadores PEFT ligeros, cabezales de proyección a espacio latente y cabezales downstream anclados a MoTrPAC. Todo ello se entrena sobre embeddings congelados de zhihan1996/DNABERT-2-117M, por lo que no se actualizan los pesos del codificador base y el coste de entrenamiento se concentra en los módulos añadidos.

La arquitectura del backbone procede de DNABERT-2-117M, un codificador de secuencias genómicas basado en atención lineal. En la información proporcionada no se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO; tampoco se especifica la dimensión de los adaptadores. Los cabezales están separados por especie y tipo de estudio: rata (resistencia, MoTrPAC) y humano (ejercicio agudo). Se indican dominios de biología, modelo de lenguaje genómico, EXERKINEMAP, MoTrPAC e inmunología del ejercicio.

## Capacidades

- Generación de representaciones (embeddings) de secuencias genómicas y de ARN mediante el backbone congelado.
- Proyección de esas representaciones a un espacio latente específico del marco EXERKINEMAP.
- Inferencia downstream con cabezales dedicados para resistencia aeróbica en rata (MoTrPAC) y para ejercicio agudo en humano.
- Adaptación ligera (PEFT) que permite reutilizar el backbone sin replicar sus pesos.
- Análisis orientado a exerquinas e inmunología del ejercicio.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, razonamiento multi-paso ni visión.
- No se documenta soporte multilingüe ni modo de razonamiento explícito.

## Casos de uso

- Detección de señales transcripcionales asociadas al ejercicio: proyectar embeddings de ARN de muestras musculares en el espacio latente EXERKINEMAP y comparar su posición entre condiciones de entrenamiento y sedestación.
- Análisis de datos MoTrPAC: aplicar los cabezales de rata para reproducir o extender el análisis downstream sobre los conjuntos públicos de MoTrPAC.
- Estudio de respuesta aguda en humanos: usar el cabezal humano para puntuar muestras antes y después de ejercicio agudo y priorizar transcritos candidatos.
- Priorización de exerquinas: ordenar genes por su puntuación downstream y seleccionar candidatos para validación experimental mediante ELISA o qPCR.
- Integración en pipelines bioinformáticos: cargar los adaptadores con `peft` sobre el backbone congelado y ejecutar la inferencia en un entorno de análisis de ARN-seq.
- Reanálisis de cohortes públicas de biopsia muscular: reutilizar el codificador sin reentrenar el backbone y adaptar el coste a entornos con GPU de gama media.
- Generación de hipótesis multi-ómica: cruzar las proyecciones latentes con datos fenotípicos de rendimiento físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio no incluye el backbone: la VRAM necesaria depende de zhihan1996/DNABERT-2-117M (aproximadamente 117M parámetros, alrededor de 0,5 GB en FP32 y cerca de 0,25 GB en FP16), más los adaptadores y cabezales, cuyo tamaño no se especifica.
- Con el backbone cargado en FP16, el modelo cabe en GPU de consumo (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) siempre que la longitud de secuencia no sea elevada.
- Para lotes grandes o secuencias muy largas se recomienda una GPU con más memória, como A100 o H100.
- Despliegue mediante la librería `peft` sobre el backbone; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencial y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXERKINEMAP RNA-GLM (djgomez) | Cabezales PEFT sobre 117M | no disponible | no disponible | MIT | Hugging Face, 0 descargas al consultar |
| DNABERT-2-117M (zhihan1996) | 117M | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face, backbone de referencia |
| Nucleotide Transformer (InstaDeep) | Varios tamaños | no disponible | no disponible | investigación | Hugging Face |
| Evo 2 (Arc Institute) | Varios tamaños | no disponible | no disponible | investigación | Hugging Face |

## Limitaciones y advertencias

- Solo se distribuyen adaptadores y cabezales; el usuario debe obtener el backbone por separado con la licencia y condiciones de éste.
- Modelo declarado como de uso exclusivamente en investigación: las secuencias generadas, puntuaciones y proyecciones latentes son hipótesis computacionales y no constituyen asesoramiento clínico ni médico.
- No se dividen cabezales entre otras especies o condiciones distintas de las dos anunciadas (rata en resistencia y humano en ejercicio agudo).
- La licencia MIT del repositorio no exime de cumplir los términos del modelo base.
- Con 0 descargas y 0 likes no hay validación externa documentada; el rendimiento real no está contrastado.
- Riesgo de sesgo por la composición de los datos de entrenamiento de MoTrPAC y del backbone, no documentada.
- Riesgo de alucinación en las puntuaciones: cualquier resultado debe validarse experimentalmente.
- No se documentan la longitud máxima de entrada ni los tipos de cuantización, lo que complica la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/djgomez/exerkinemap-rna-glm
- Modelo base: https://huggingface.co/zhihan1996/DNABERT-2-117M
