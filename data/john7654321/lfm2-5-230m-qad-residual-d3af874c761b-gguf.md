# John7654321/LFM2.5-230M-QAD-Residual-d3af874c761b-GGUF

## Resumen

LFM2.5-230M-QAD-Residual es una variante podada y cuantizada del checkpoint LFM2.5-230M de Liquid AI, publicada por el usuario John7654321 en Hugging Face. Se trata de un modelo de generacion de texto de 229.693.184 parametros (aproximadamente 230M) que parte del checkpoint QAD (quantization-aware distillation) de Liquid AI y sobre el que se ha aplicado un ajuste fino adicional de tipo multiple-choice e instrucciones. El resultado se distribuye en formato GGUF con pesos Q4_0 en el cuerpo del modelo y Q6_K en el embedding y la cabeza de salida (tied embeddings).

La particularidad tecnica de esta publicacion es la poda de bloques residuales: en las capas de indice cero 8 y 11, las proyecciones de salida del mixer y del feed-forward tienen escalas a cero, de modo que esos bloques se comportan como conexiones residuales puras (pasan la entrada sin transformarla). Un runtime compatible puede saltarselos por completo, lo que reduce el coste computacional en inferencia. Ademas, se ha fusionado un adaptador de recuperacion que ajusta las proyecciones de las capas conservadas para compensar la perdida de capacidad.

El modelo es relevante por su tamano reducido (0,1 GB en el repositorio), su orientacion a despliegue en entornos con recursos limitados y su compatibilidad con runtimes GGUF. La licencia es la LFM Open License v1.0 de Liquid AI, heredada del modelo base. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM2.5 de Liquid AI), con bloques residuales podados en capas 8 y 11 |
| Parametros totales | 229.693.184 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q6_K (embedding y cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint QAD de LFM2.5-230M de Liquid AI, que emplea una arquitectura transformer de aproximadamente 230M de parametros. Sobre esa base se ha realizado un ajuste fino adicional orientado a tareas de multiple-choice e instrucciones, conservando el tokenizer y la plantilla de chat originales. La innovacion principal de esta variante es la poda de los bloques residuales de las capas 8 y 11: las proyecciones de salida del mixer y del feed-forward tienen escalas a cero, por lo que esos bloques actuan como identidad y pueden omitirse en tiempo de inferencia si el runtime lo soporta.

Para compensar la perdida de capacidad por la poda, se ha fusionado un adaptador de recuperacion que ajusta las proyecciones de las capas conservadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. Tampoco se detalla si el checkpoint QAD original incorpora decodificacion especulativa u otras optimizaciones de atencion.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Ajuste fino orientado a tareas de multiple-choice e instrucciones.
- Compatibilidad con runtimes GGUF (llama.cpp y derivados).
- Soporte de plantilla de chat heredada del modelo base LFM2.5.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Clasificacion y respuesta a preguntas de opcion multiple: el ajuste fino especifico para multiple-choice permite usar el modelo en evaluaciones automatizadas y sistemas de seleccion de respuestas con bajo coste computacional.
- Asistentes conversacionales ligeros en dispositivos con recursos limitados: el tamano de 230M parametros y el formato GGUF permiten ejecutar el modelo en CPU o GPU de gama baja para chatbots simples.
- Prototipado rapido de pipelines de generacion de texto: el reducido tamano del repositorio (0,1 GB) facilita la descarga y prueba en entornos de desarrollo sin infraestructura dedicada.
- Filtrado y preprocesado de texto en produccion: la baja latencia esperada de un modelo de este tamano lo hace adecuado para tareas de clasificacion o normalizacion en lote.
- Educacion e investigacion sobre poda de modelos: la poda de bloques residuales con adaptador de recuperacion sirve como caso de estudio reproducible de tecnicas de compresion.
- Despliegue en entornos embebidos o edge: la cuantizacion Q4_0/Q6_K y la posibilidad de omitir bloques residuales reducen los requisitos de memoria y computo.
- Evaluacion comparativa de checkpoints QAD: util para investigadores que quieran medir el impacto de la poda y el ajuste fino sobre el modelo base de Liquid AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantizacion Q4_0 para el cuerpo y Q6_K para embedding y cabeza de salida, dado el tamano del repositorio (0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050); tambien viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; Ollama si el runtime soporta la omision de bloques residuales podados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-QAD-Residual (este) | 229.693.184 | no disponible | LFM Open License v1.0 | GGUF | Hugging Face |
| LiquidAI/LFM2.5-230M-GGUF (base) | ~230M | no disponible | LFM Open License v1.0 | GGUF | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de los bloques residuales de las capas 8 y 11 reduce la capacidad del modelo; el adaptador de recuperacion mitiga pero no elimina necesariamente la perdida de calidad.
- La omision de bloques podados requiere un runtime compatible; en runtimes que no la soporten, los bloques se ejecutan como identidad sin ahorro computacional.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- El modelo es una publicacion de un usuario individual (John7654321) derivada de un checkpoint de terceros; no cuenta con el respaldo directo de Liquid AI.
- El ajuste fino adicional puede alterar el comportamiento respecto al modelo base, incluida la plantilla de chat y la calidad conversacional.
- No hay resultados de benchmarks que permitan validar el rendimiento en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Residual-d3af874c761b-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
- Licencia LFM Open License v1.0: incluida en el repositorio (archivo LICENSE)
