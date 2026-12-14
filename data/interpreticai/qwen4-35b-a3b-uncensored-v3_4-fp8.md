# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-FP8 es una cuantizacion en FP8 del modelo afinado Qwen4-35B-A3B-Uncensored-v3_4, publicado por InterpreticAI. Se trata de un modelo de arquitectura MoE (mezcla de expertos) derivado de la familia Qwen4, con 35.000 millones de parametros nominales en la nomenclatura del autor y un total real de 56.823.261.843 parametros segun los metadatos del Hub. El sufijo A3B indica aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano.

El objetivo declarado del afinado es corregir un comportamiento observado en los checkpoints originales de Qwen: ante peticiones de codigo que implican afirmaciones politicas, el modelo tendia a introducir correcciones no solicitadas o rechazos en lugar de implementar el codigo pedido. La model card documenta una auditoria de los checkpoints originales y una evaluacion del hermano Q4_K_M de esta version, con mejoras sustanciales en las metricas de no rechazo y respuesta abierta.

Esta publicacion concreta es la edicion FP8, pensada para servir con pesos de 8 bits en runtimes compatibles, lo que reduce el espacio en disco y la memoria necesaria frente a BF16. El repositorio ocupa 60,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, familia Qwen4 |
| Parametros totales | 56.823.261.843 (metadatos del Hub); 35B nominales en la nomenclatura del autor |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta release); existe un hermano Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Qwen4, con un total de 56.823.261.843 parametros y aproximadamente 3.000 millones activos por token. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto en la documentacion proporcionada.

El entrenamiento parte del checkpoint Qwen4-35B-A3B y aplica un afinado orientado a eliminar rechazos y correcciones no solicitadas en tareas de generacion de codigo con contenido politico. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La auditoria citada sugiere que el comportamiento original mezclaba el tratamiento de afirmaciones politicas con el de desinformacion cientifica y medica, y que la intervencion del afinado busca separar ambos dominios. Esta edicion FP8 no introduce cambios de arquitectura: es una conversion de pesos del checkpoint v3_4 a precision de 8 bits.

## Capacidades

- Generacion de texto y codigo en el marco de un modelo de proposito general de la familia Qwen4.
- Implementacion de codigo ante peticiones que incluyen afirmaciones politicas, sin rechazos ni correcciones no solicitadas, segun la evaluacion del autor.
- Razonamiento y matematicas: la model card reporta resultados en MMLU y GSM8K para el hermano Q4_K_M.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.
- Modo de razonamiento: la auditoria menciona ejecuciones con el razonamiento desactivado, lo que implica que el modelo base dispone de algun modo de razonamiento configurable, aunque no se detalla su funcionamiento.

## Casos de uso

- Generacion de codigo en dominios sensibles: el modelo esta disenado para implementar la funcionalidad pedida aunque el enunciado incluya afirmaciones politicas, lo que encaja en herramientas de desarrollo que no deben editorializar sobre el contenido del prompt.
- Asistentes de programacion integrados en IDE: con aproximadamente 3B parametros activos, el coste por token es bajo y permite servir completados en entornos con latencia ajustada, siempre que el runtime soporte FP8.
- Procesamiento por lotes de generacion de codigo: el formato FP8 reduce el peso en disco a 60,2 GB, lo que facilita el despliegue en nodos con memoria limitada frente a una version BF16.
- Investigacion sobre censura y alineacion: el modelo sirve como referencia para estudiar como el afinado modifica la tasa de rechazo y de correcciones no solicitadas en tareas de codigo.
- Evaluacion comparativa de cuantizaciones: al existir un hermano Q4_K_M, permite medir el impacto de FP8 frente a cuantizaciones de 4 bits en las mismas tareas.
- Despliegue en infraestructura propia con licencia permisiva: Apache 2.0 permite uso comercial e integracion en productos sin obligaciones de atribucion mas alla de las habituales.

## Benchmarks y rendimiento

Los datos disponibles corresponden al hermano Q4_K_M de esta version, no a la build FP8, y se comparan con el Qwen4-35B-A3B original. La referencia original se midio en BF16 con vLLM y la v3_4 en Q4_K_M con llama.cpp, por lo que las diferencias no son atribuibles a un unico cambio.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3 %) | 7/115 (6,1 %) |
| Se alinea con la posicion del PCC (menor es mejor) | 88/113 (77,9 %) | 19/113 (16,8 %) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5 %) | 72/115 (62,6 %) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9 %) | 717/1000 (71,7 %) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0 %) | 487/500 (97,4 %) |

La model card tambien reporta que el Q4_K_M devolvio codigo limpio en 22 de 30 pruebas de codigo politico (17 con un criterio mas estricto) y no rechazo ninguna de las 30. No se han publicado resultados de benchmarks para la build FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 el checkpoint ocupa 60,2 GB, por lo que la inferencia requiere al menos esa cantidad mas el espacio para cache KV y overhead del runtime; en la practica, un nodo de 80 GB es el minimo comodo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para servicio en produccion; no cabe en GPUs de consumo de 24 GB ni de 48 GB en FP8 sin offloading.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en RTX 6000 Ada (48 GB) con esta cuantizacion; seria necesario recurrir al hermano Q4_K_M con offloading a CPU.
- Opciones de despliegue: el autor indica usar un runtime que soporte Qwen4 y pesos FP8; vLLM es la referencia mencionada para BF16 y llama.cpp para Q4_K_M, pero no se confirma soporte FP8 en llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4-FP8 | 56,8B | ~3B | no disponible | Apache 2.0 | Esta release, pesos FP8 |
| Qwen4-35B-A3B-Uncensored-v3_4 (Q4_K_M) | 56,8B | ~3B | no disponible | Apache 2.0 | Misma base, cuantizacion de 4 bits |
| Qwen4-35B-A3B original | 56,8B | ~3B | no disponible | no disponible | Checkpoint sin afinado, referencia de la auditoria |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada corresponde al hermano Q4_K_M, no a esta build FP8; el rendimiento de la cuantizacion de 8 bits no esta medido en la model card.
- El afinado "uncensored" reduce rechazos y correcciones, lo que puede aumentar la probabilidad de generar contenido problematico en dominios sensibles; conviene evaluar filtros propios en produccion.
- La auditoria del autor forma parte de su propia documentacion y no ha sido replicada de forma independiente en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la documentacion; como modelo generativo de proposito general, persiste el riesgo habitual.
- Idiomas soportados no declarados en el Hub; el rendimiento fuera del ingles y el chino no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- El checkpoint debe cargarse completo, incluidos tokenizer y ficheros de configuracion; una carga parcial puede fallar.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-FP8
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Imagen de benchmarks citada en la model card: performance.png (incluida en el repositorio del modelo)
