# MouseWurX/Wicked-Hy4.1-Flash-220B-A12B-GGUF

## Resumen

Wicked Hy4.1 Flash 220B A12B GGUF es una cuantización GGUF del modelo Hy4.1-flash de Tencent, un modelo de mezcla de expertos (MoE) de aproximadamente 220.000 millones de parámetros con unos 12.000 millones activos por token. La cuantización la ha realizado el usuario MouseWurX mediante WickTrim, una técnica de compresión mixta con calibración imatrix que conserva los 512 expertos de todas las capas y reduce el peso efectivo hasta 1,75 o 2,1 bits por parámetro.

El modelo resuelve el problema de desplegar un MoE de ~220B en hardware con memoria limitada: ofrece variantes de entre 73,3 GB y 82,3 GB, con un consumo de VRAM de entre 37,5 GB y 46,3 GB si los expertos se mantienen en la GPU, o de 5,1 a 7,3 GB si se delegan a CPU mediante `--cpu-moe` en llama.cpp. Su relevancia ahora radica en que permite ejecutar localmente un modelo de escala de servidor pocos días después de su publicación original, con una retención de coincidencia con la distribución del modelo completo del 81 % al 85 % según la variante.

Es una versión no oficial, creada por la comunidad; no está respaldada por Tencent. El modelo base está orientado a generación de texto conversacional en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); 512 expertos por capa, todos conservados |
| Parametros totales | 218.938.353.741 (~218,9B) |
| Parametros activos | ~12B (según denominación A12B del paquete; no se detalla el mecanismo de enrutado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ1_M (1,75 bits/peso) e IQ2_XXS (2,1 bits/peso), con variantes mixtas que suben partes pequeñas a 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | tencent-hy-license (Tencent Hy 1.0, licencia "other") |
| Formato de pesos | GGUF (llama.cpp) |

Variantes publicadas:

| Archivo | Bits por peso | Tamano descarga | VRAM solo del archivo (expertos en GPU) |
|---|---|---|---|
| 73.3GB-IQ1_M | 1,75 | 73,3 GB | 37,5 GB |
| 75.7GB-IQ1_M | 1,75 con partes pequeñas a 8 bits | 75,7 GB | 39,7 GB |
| 79.9GB-IQ2_XXS | 2,1 | 79,9 GB | 44,1 GB |
| 82.3GB-IQ2_XXS | 2,1 con partes pequeñas a 8 bits | 82,3 GB | 46,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Tencent Hy4.1-flash, una arquitectura de mezcla de expertos con 512 expertos en cada capa y unos 220.000 millones de pesos totales, de los que se activan aproximadamente 12.000 millones por token. El proceso de cuantización de MouseWurX no elimina expertos ni poda capas: mantiene los 512 expertos íntegros y aplica una asignación de precisión mixta (WickTrim) calibrada con matrices de importancia (imatrix) para decidir los bits por tensor. Las variantes IQ1_M e IQ2_XXS aplican una precisión uniforme baja, mientras que las versiones de 2,4 GB adicionales elevan determinadas partes pequeñas del modelo a 8 bits para reducir el error de redondeo.

No se dispone de información detallada sobre los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO) ni sobre innovaciones técnicas internas de la arquitectura. La cuantización se ha validado midiendo la coincidencia del siguiente token frente al modelo completo de Tencent, con resultados del 81 % de media para la variante IQ1_M y del 85 % para la IQ2_XXS, y un máximo del 91 % en código y llamadas a herramientas para esta última.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Razonamiento y conocimiento general, con mayor fidelidad en código y llamadas a herramientas que en dominios como medicina o ciencia.
- Llamadas a herramientas (tool calls), según las métricas de coincidencia del autor con el modelo completo (88 % en IQ1_M y 91 % en IQ2_XXS).
- Conversaciones largas: métrica de coincidencia del 82 % y 85 % respectivamente, aunque no se especifica la longitud de contexto soportada.
- Capacidad de visión: la model card incluye una etiqueta "Capable of Vision" e instrucciones para consultar la sección correspondiente, si bien la cuantización GGUF y el pipeline text-generation no detallan el procesador multimodal.
- Licencia de uso restrictiva (Tencent Hy 1.0), con etiqueta de compatibilidad con endpoints.
- No se documentan capacidades de audio ni un modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Despliegue local de un MoE de 220B en estaciones de trabajo: con la variante 73.3GB-IQ1_M y `--cpu-moe` en llama.cpp, los expertos residen en memoria RAM y la GPU solo aloja el componente denso (unos 5,1 GB), lo que permite ejecutarlo en tarjetas de consumo.
- Generación de código asistida en entornos con restricciones de conectividad: la variante IQ2_XXS mantiene un 91 % de coincidencia en code frente al modelo completo, suficiente para autocompletado y generación de funciones en inglés.
- Orquestación de agentes con llamadas a herramientas: el modelo delta un 91 % de coincidencia en tool calls, lo que permite integrarlo en flujos de automatización que invocan APIs externas.
- Atención al cliente automatizada: el modelo base es conversacional y soporta multi-turno; la cuantización conserva un 85 % de coincidencia en conversaciones largas con IQ2_XXS, adecuado para chats de soporte en inglés sobre hardware con 44 GB de VRAM.
- Procesamiento batch de documentación técnica: la métrica de coincidencia en "jobs" (86 %) indica que la cuantización IQ2_XXS mantiene coherencia al seguir instrucciones complejas, útil para tareas de extracción y resumen.
- Investigación en cuantización de MoE: las variantes IQ1_M e IQ2_XXS permiten estudiar el impacto de la precisión mixta y el papel de las partes pequeñas a 8 bits sobre la fidelidad del siguiente token, con métricas por dominio publicadas.
- Entornos con requisitos de memoria estrictos: si el presupuesto es de 5,1 GB de VRAM y 40 GB de RAM, las variantes IQ1_M son la única forma práctica de ejecutar este modelo con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor publica únicamente métricas de coincidencia del siguiente token frente al modelo completo para cada variante y dominio:

| Variante | Media | Wikipedia | Code | Jobs | Medicine | Science | Tool calls | Long chats |
|---|---|---|---|---|---|---|---|---|
| 73.3GB-IQ1_M | 81 % | 73 % | 89 % | 83 % | 77 % | 74 % | 88 % | 82 % |
| 79.9GB-IQ2_XXS | 85 % | 78 % | 91 % | 86 % | 82 % | 80 % | 91 % | 85 % |
| Modelo completo (referencia) | 97 % | 97 % | 99 % | 97-98 % | 97 % | 96 % | 98 % | 97 % |

## Requisitos de hardware

- VRAM para inferencia con expertos en GPU: 37,5 GB (73.3GB-IQ1_M), 39,7 GB (75.7GB-IQ1_M), 44,1 GB (79.9GB-IQ2_XXS) y 46,3 GB (82.3GB-IQ2_XXS).
- VRAM con expertos en CPU (`--cpu-moe`): 5,1 GB para las variantes IQ1_M y 7,3 GB para las IQ2_XXS, más la memoria necesaria para el contexto de chat.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para cargar el archivo completo en GPU. GPUs de 48 GB (A6000, RTX A6000) solo cubren las variantes IQ1_M; las IQ2_XXS requieren 44-46 GB, muy cerca del límite.
- En GPU de consumo: no cabe el conjunto completo; solo con `--cpu-moe` y una GPU de 8-12 GB (RTX 4070, RTX 4090 puede alojar más capas), con la mayor parte de los expertos en RAM del sistema.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se mencionan vLLM, TGI ni Ollama en la información proporcionada. El etiquetado "endpoints_compatible" indica compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponible. El autor señala que no ha medido tiempos con todos los expertos cargados.
- RAM del sistema: no calculada, pero con expertos en CPU se anticipa un requisito en el orden del tamaño del archivo (decenas de GB de RAM).
- Tamaño total del repositorio: 831,9 GB, correspondiente a todas las variantes agrupadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked Hy4.1 Flash 220B A12B GGUF | ~218,9B totales / ~12B activos | no disponible | 81-85 % de coincidencia con el modelo completo (métricas del autor) | Tencent Hy 1.0 | GGUF en Hugging Face |
| Hy4.1-flash (Tencent, base) | ~220B MoE / ~12B activos | no disponible | Referencia completa | Tencent Hy 1.0 | Pesos originales en Hugging Face |
| Alternativas de cuantización de Hy4.1-flash | no disponible | no disponible | no disponible | Según autor de cada conversión | no disponible |

La información proporcionada solo permite comparar con el modelo base y sus variantes del mismo autor; no hay datos de otras cuantizaciones ni de modelos rivales del mismo tamaño en la búsqueda web.

## Limitaciones y advertencias

- Es una versión no oficial elaborada por la comunidad; Tencent no la respalda ni la ha validado, por lo que el usuario asume el riesgo de fiabilidad.
- Riesgo de alucinación incrementado por la cuantización: la coincidencia media cae del 97 % del modelo completo al 81 % (IQ1_M) o 85 % (IQ2_XXS); en Wikipedia baja al 73 % y 78 %, y en ciencia al 74 % y 80 %.
- El autor advierte de que el redondeo empeoró la métrica de medicina un 8 % y la de ciencia un 11 % en la variante de 73,3 GB frente a su plan de cuantización previo.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo sin pruebas previas.
- Licencia: Tencent Hy 1.0, con condiciones comerciales específicas que deben revisarse antes de uso en producción.
- Rendimiento con expertos en CPU: el autor no ha medido latencias con todas las combinaciones de expertos, por lo que el throughput en modo `--cpu-moe` es incierto.
- El repositorio ocupa 831,9 GB; es necesario descargar solo la variante deseada.
- Las variantes IQ2_XXS requieren 44-46 GB de VRAM, lo que puede exceder tarjetas de 40 GB o 48 GB si se añade el contexto de chat.
- La capacidad de visión mencionada en la model card no está verificada para el formato GGUF ni para el pipeline text-generation.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Wicked-Hy4.1-Flash-220B-A12B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/MouseWurX/Wicked-Hy4.1-Flash-220B-A12B-GGUF/blob/main/LICENSE
- Paper WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Perfil de MouseWurX: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Proyecto Lamplight: https://github.com/MouseWurX/lamplight
- Proyecto Lightsmith: https://github.com/MouseWurX/Lightsmith
- Anuncio de Tencent: https://x.com/TencentAI_News/status/2135956130430157126
- Historial de subidas del modelo base: https://huggingface.co/tencent/Hy4.1-flash/commits/main
- Historial de subidas de la cuantización: https://huggingface.co/MouseWurX/Wicked-Hy4.1-Flash-220B-A12B-GGUF/commits/main
