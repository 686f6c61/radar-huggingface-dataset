# aristidemartin9/sam2-art-psl

## Resumen

SAM2-art-psl es un ajuste fino del decodificador de máscaras (`sam_mask_decoder`) y del codificador de prompts (`sam_prompt_encoder`) de Meta SAM 2.1 Hiera Large (`facebook/sam2.1-hiera-large`), especializado en la segmentación de figuras en pinturas. Lo desarrolla el usuario aristidemartin9 (etiquetado como PSL University) y se distribuye bajo licencia Apache 2.0 a través de Hugging Face. El problema que aborda es la pérdida de precisión que sufre SAM 2.1 cuando se aplica a imágenes artísticas: la versión original obtiene un IoU global medio del 61,54 % en el conjunto de test del autor, mientras que la versión ajustada alcanza el 78,46 %.

El modelo no es un transformer generativo ni un modelo de lenguaje: es un componente de segmentación de imágenes. El repositorio contiene únicamente los pesos ajustados del decodificador de máscaras y del codificador de prompts, que deben combinarse con el backbone de imagen de SAM 2.1 Hiera Large. El ajuste se realizó mediante destilación de conocimiento sobre un conjunto de figuras segmentadas extraídas de pinturas.

Es relevante para quienes trabajan en digitalización de patrimonio artístico, análisis de colecciones pictóricas o pipelines de visión por computador aplicados a dominios no fotográficos, donde los modelos de segmentación entrenados con imágenes naturales rinden por debajo de lo esperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (Segment Anything Model 2) con backbone Hiera Large; ajuste fino del `sam_mask_decoder` y `sam_prompt_encoder` |
| Parametros totales | no disponible (solo se publican los pesos ajustados de dos submodulos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria `sam2`; el repo ocupa 0.0 GB segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de SAM 2.1 Hiera Large de Meta, una arquitectura de segmentación de imágenes y vídeo compuesta por un backbone jerárquico Hiera, un codificador de prompts y un decodificador de máscaras. En este ajuste se entrenan únicamente el codificador de prompts y el decodificador de máscaras; el backbone de imagen se mantiene congelado. La técnica empleada es destilación de conocimiento sobre un dataset de figuras segmentadas procedentes de pinturas, según indica la model card del autor.

No se especifican en la información disponible el número de tokens, el tamaño del dataset de entrenamiento, la composición exacta del mismo ni si se aplicaron técnicas adicionales como RLHF o DPO (no aplicables en este contexto). Tampoco se detalla la configuración de hiperparámetros ni el proceso de destilación más allá de la etiqueta `knowledge-distillation`.

## Capacidades

- Segmentación de imágenes orientada a figuras humanas y elementos presentes en pinturas.
- Segmentación guiada por prompts (puntos, cajas o máscaras) gracias al codificador de prompts ajustado.
- Mejora sustancial de la precisión en dominios artísticos frente a SAM 2.1 sin ajustar: +16,92 puntos de IoU global medio y +23,20 puntos de IoU global mediano.
- Reducción de fallos severos (IoU < 70 %) del 61,20 % al 20,90 %.
- Mejora de la calidad de contorno: +16,68 puntos de Boundary IoU medio.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Digitalización de patrimonio pictórico: segmentar automáticamente las figuras de un cuadro para generar recortes, fichas catalográficas o visores interactivos; el ajuste específico sobre pinturas evita el bajo rendimiento de SAM 2.1 en este dominio.
- Análisis iconográfico asistido: aislar figuras individuales en obras con múltiples personajes para su posterior estudio por historiadores del arte o sistemas de clasificación.
- Restauración y conservación digital: generar máscaras precisas de las zonas dañadas o de las figuras para tareas de inpainting o documentación del estado de la obra.
- Creación de datasets artísticos etiquetados: usar el modelo como anotador automático de figuras en corpus de pinturas, reduciendo el esfuerzo manual de segmentación.
- Sistemas de búsqueda visual en colecciones de museos: indexar figuras segmentadas para búsquedas por similitud o por composición pictórica.
- Herramientas educativas interactivas: permitir a estudiantes seleccionar y aislar personajes de una obra para su análisis, con contornos más fiables que los de SAM 2.1 original.
- Preprocesado en pipelines de generación artística: obtener máscaras de figuras para composición, transferencia de estilo o edición controlada de pinturas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test de 196 figuras de pinturas no vistas durante el entrenamiento:

| Metrica | SAM 2.1 original | SAM2-art-psl | Mejora |
|---|---|---|---|
| IoU global medio (%) | 61,54 | 78,46 | +16,92 pts |
| IoU global mediano (%) | 61,50 | 84,70 | +23,20 pts |
| Coeficiente Dice medio (%) | 73,65 | 85,87 | +12,23 pts |
| Boundary IoU medio (%) | 33,55 | 50,23 | +16,68 pts |
| Tasa de fallo severo (IoU < 70 %) | 61,20 % | 20,90 % | -40,30 pts |

No se han publicado en la información disponible resultados comparativos con otros modelos de segmentación (por ejemplo, SAM original, SegFormer o Mask2Former) ni métricas adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de SAM 2.1 Hiera Large, el backbone de imagen es el componente dominante en memoria y debe cargarse junto con los pesos ajustados.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del backbone (Hiera Large), se requiere una GPU con memoria suficiente para modelos de segmentación de gran escala; no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería indicada es `sam2`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Especializacion | Licencia | Resultados en pinturas |
|---|---|---|---|---|
| SAM2-art-psl | SAM 2.1 Hiera Large ajustado | Figuras en pinturas | Apache 2.0 | IoU medio 78,46 % (test del autor) |
| SAM 2.1 Hiera Large (original) | SAM 2.1 | Segmentacion general | Apache 2.0 | IoU medio 61,54 % (mismo test) |
| SAM original (ViT-H) | SAM | Segmentacion general | Apache 2.0 | no disponible en la informacion |
| Otros segmentadores artisticos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas especializadas en arte en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se limita a dos submodulos (decodificador de máscaras y codificador de prompts); el backbone no se ha reentrenado, por lo que las limitaciones del extractor de características de SAM 2.1 persisten.
- Los resultados proceden de un único conjunto de test de 196 figuras del propio autor; no hay validación independiente publicada.
- El rendimiento puede degradarse en estilos pictóricos poco representados en el dataset de destilación (por ejemplo, abstracción, arte no figurativo o técnicas muy texturizadas).
- Riesgo de alucinación de máscaras: como todo modelo de segmentación, puede producir contornos plausibles pero incorrectos en figuras ambiguas u ocluidas.
- No se documentan sesgos demográficos ni culturales del dataset de entrenamiento, lo que impide evaluar su comportamiento equitativo entre distintos tipos de figuras.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `facebook/sam2.1-hiera-large` del que depende.
- El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que los pesos pueden no estar subidos o que el tamaño es muy reducido; conviene comprobar la integridad de los ficheros antes de usarlo en producción.
- No se especifican requisitos de hardware ni instrucciones de integración con el backbone, lo que añade fricción al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aristidemartin9/sam2-art-psl
- Modelo base SAM 2.1 Hiera Large: https://huggingface.co/facebook/sam2.1-hiera-large
- Repositorio oficial de SAM 2 (Meta): no disponible en la informacion proporcionada
- Paper de SAM 2: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada
