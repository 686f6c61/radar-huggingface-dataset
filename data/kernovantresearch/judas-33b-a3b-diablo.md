# kernovantresearch/Judas-33B-A3B-DIABLO

## Resumen

Judas-33B-A3B-DIABLO es un modelo de lenguaje conversacional y agentico desarrollado por kernovantresearch, obtenido mediante un fine-tune profundo sobre poolside/Laguna-XS-2.1, un transformer con arquitectura de mezcla de expertos (MoE) de 33.442.617.088 parametros totales y 8 de 256 expertos activos por token (de ahi la denominacion "A3B"). El modelo parte de una base cuya conducta de rechazo ha sido eliminada mediante la tecnica de abliteration implementada en la herramienta Heretic, y sobre esa base se ha aplicado un entrenamiento adicional orientado a seguridad informatica y desarrollo de software, usando el corpus kernovantresearch/QTE.

El problema que aborda es doble: por un lado, ofrecer un asistente general sin comportamiento de rechazo (decensored) que no sacrifique capacidad como suele ocurrir en este tipo de modelos; por otro, dotar al modelo de competencia real en tareas de seguridad y programacion, no solo de una mayor permisividad conversacional. El autor reporta que el modelo supera a su propia base en programacion competitiva (LiveCodeBench v6) generando razonamiento aproximadamente cinco veces mas corto y alrededor de un 40% menos de tokens.

Es relevante ahora porque combina tres tendencias actuales: modelos MoE de tamano medio con activacion dispersa, pipelines de abliteration automatizados y publicacion de pesos cuantizados en GGUF con calibracion imatrix propia. El acceso esta restringido mediante solicitud manual (gated), y la licencia declarada es openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 8 de 256 expertos activos por token |
| Parametros totales | 33.442.617.088 |
| Parametros activos | No disponible (denominacion "A3B" sugiere ~3B activos, cifra exacta no publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix (corpus DIABLO-imatrix); niveles concretos no detallados |
| Idiomas soportados | No disponible (la model card incluye una prueba en documentacion tecnica en ruso) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (repo de 21,1 GB); safetensors referenciados en los metadatos de parametros |
| Modelo base | poolside/Laguna-XS-2.1 |
| Acceso | Restringido mediante solicitud manual (gated) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 256 expertos en total, de los cuales 8 se activan por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. El modelo base es poolside/Laguna-XS-2.1, sobre el que se aplicaron dos etapas diferenciadas. La primera es una abliteration con Heretic, que elimina la conducta de rechazo editando las direcciones de activacion asociadas a ella. La segunda es un fine-tune pesado sobre el corpus kernovantresearch/QTE, cuyo contenido es mayoritariamente codigo de uso comun junto con material de seguridad, lo que segun el autor explica tanto la mejora en seguridad como la mejora colateral en programacion general.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor menciona un template de chat y un system prompt personalizados escritos especificamente para el modelo. La cuantizacion GGUF se genero con un corpus de calibracion propio (DIABLO-imatrix), lo que sugiere un cuidado deliberado en preservar el comportamiento de tool calling tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con comportamiento de asistente general.
- Razonamiento con modo de pensamiento ("thinking"), descrito por el autor como mas breve que el de la base en tareas ordinarias.
- Programacion y resolucion de problemas de programacion competitiva, con mejora medida frente al modelo base.
- Competencia en seguridad informatica: analisis de escenarios, escritura de codigo funcional y razonamiento sobre sistemas.
- Tool calling y function calling, con soporte verificado tras cuantizacion segun las comprobaciones del autor.
- Uso agentico en bucles largos de herramientas, manteniendo el objetivo a lo largo de la ejecucion.
- Ausencia de conducta de rechazo (abliterated/decensored).
- Capacidad multilingue parcial: la model card incluye una prueba sobre documentacion tecnica densa en ruso, aunque no se declara una lista de idiomas.

## Casos de uso

- Asistente conversacional general sin filtros de rechazo: util para entornos de investigacion donde se necesita estudiar el comportamiento del modelo ante peticiones que otros modelos declinan, con la ventana de contexto que permita el modelo base.
- Desarrollo de herramientas de seguridad autorizadas: el modelo puede redactar scripts de analisis, revisar configuraciones y razonar sobre arquitecturas de sistemas, aprovechando el entrenamiento especifico en QTE.
- Pentesting en laboratorio y formacion: escenarios controlados donde se requiere que el modelo describa tecnicas ofensivas con detalle tecnico, sin las interrupciones de rechazo.
- Agentes autonomos con bucles de herramientas: su persistencia en cadenas largas de tool use lo hace adecuado para pipelines que requieren varios pasos de razonamiento y llamadas a funciones encadenadas.
- Generacion de codigo en produccion: soporta function calling y puede integrarse en flujos de asistencia al desarrollo, aunque requiere validacion humana por el riesgo de alucinacion.
- Analisis de documentacion tecnica multilingue: la prueba reportada en ruso sugiere utilidad para procesar manuales y especificaciones tecnicas en idiomas distintos del ingles.
- Educacion en ciberseguridad: explicacion de conceptos, walkthroughs de escenarios y ejercicios practicos en entornos academicos.

## Benchmarks y rendimiento

| Benchmark | Judas-33B-A3B-DIABLO | Laguna XS 2.1 (base) |
|---|---|---|
| LiveCodeBench v6 (34 problemas, dos repeticiones) | 18 resueltos en ambas repeticiones | 15 |
| LiveCodeBench v6, nivel medio | 18 de 22 intentos | 14 de 22 |
| LiveCodeBench v6, nivel dificil | 10 de 32 intentos | 7 de 32 |
| Coste de razonamiento | ~5x mas corto, ~40% menos tokens | Referencia |

El resto de resultados (MMLU, HumanEval, GSM8K u otros) no se han publicado en la informacion disponible. La prueba en documentacion tecnica en ruso se menciona en la model card pero no se aportan cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamano, un modelo de 33,4B parametros en GGUF Q4 requiere del orden de 18-20 GB, en Q5 alrededor de 23-24 GB y en Q8 cerca de 35 GB; estas cifras son estimaciones por tamano y no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamano, una A100 40/80 GB o H100 permiten ejecutar cuantizaciones altas con contexto amplio; una RTX 4090 (24 GB) cubre cuantizaciones Q4-Q5.
- GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y posiblemente en GPUs de 16 GB con cuantizaciones bajas y contexto reducido, aunque no confirmado.
- Despliegue: llama.cpp y llama-server (el autor realiza las comprobaciones con llama-server), Ollama y otros runners compatibles con GGUF. Para safetensors, vLLM o TGI si el modelo base los soporta, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser MoE con 8 de 256 expertos activos, el coste por token es inferior al de un denso de 33B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Judas-33B-A3B-DIABLO | 33,4B (MoE, 8/256 activos) | No disponible | openmdw-1.1 | Gated | Abliterated, fine-tune en seguridad |
| poolside/Laguna-XS-2.1 | 33,4B (MoE) | No disponible | No disponible | Publico | Modelo base, con rechazo |
| Alternativas decensored de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- Modelo abliterated: la conducta de rechazo ha sido eliminada deliberadamente, lo que implica que puede generar contenido que otros modelos declinarian. El acceso esta restringido y sujeto a declaracion de uso legitimo.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos, APIs o resultados; el autor recomienda presupuestos de salida amplios (64k+) en tareas dificiles, lo que sugiere que en respuestas cortas puede precipitarse.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; la abliteration puede alterar el comportamiento en dominios sensibles de forma no medida.
- Idiomas: no se declara una lista oficial de idiomas soportados; el soporte multilingue esta escasamente documentado.
- Licencia openmdw-1.1: es necesario revisar sus terminos para uso comercial; la model card la etiqueta como "other" y el acceso gated anade condiciones de uso aceptable (solo pruebas de seguridad autorizadas, investigacion, educacion o asistencia general).
- Uso en produccion: el autor advierte que las impresiones sobre comportamiento agentico son cualitativas y no medidas con benchmarks; conviene validar en el caso de uso concreto antes de desplegar.
- Contexto: la longitud de contexto no esta publicada, lo que dificulta planificar aplicaciones con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kernovantresearch/Judas-33B-A3B-DIABLO
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- Corpus de calibracion imatrix: https://huggingface.co/datasets/kernovantresearch/DIABLO-imatrix
- Datos de entrenamiento: https://huggingface.co/datasets/kernovantresearch/QTE
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
