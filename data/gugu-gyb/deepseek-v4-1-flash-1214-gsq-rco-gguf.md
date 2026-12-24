# gugu-gyb/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 GSQ-RCO GGUF es una coleccion de cuantizaciones no uniformes en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, un modelo de mezcla de expertos dispersos (MoE) desarrollado por DeepSeek. El repositorio, publicado por el usuario gugu-gyb, contiene tres builds (IQ1_S, IQ1_M e IQ2_XXS) generados con las tecnicas GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization), desarrolladas en el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria. El objetivo es reducir un modelo de 763.200 millones de parametros (196.600 millones en tablas Engram y 551.900 millones en pesos transformer) a ficheros de entre 214 GB y 249 GB totales, manteniendo la precision mediante asignacion de tipos de cuantizacion por cada tensor segun su sensibilidad.

El modelo base es una arquitectura MoE con 384 expertos enrutados por capa (6 activos por token), codificador de vision para entrada de imagen y una ventana de contexto de 1 millon de tokens. Los ficheros siguen el estandar GGUF, lo que permite su despliegue en llama.cpp y, segun la model card, su ejecucion en una sola GPU de 12 GB de VRAM mediante el runtime Strata. Es relevante ahora porque muestra un enfoque practico para comprimir modelos de cientos de miles de millones de parametros a 1,5-2 bits por peso sin depender de cuantizacion vectorial no estandar, facilitando su uso en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 384 expertos enrutados por capa (6 activos por token) y codificador de vision |
| Parametros totales | 763.200 millones (196.613.849.600 en tablas Engram + 551,9B en pesos transformer) |
| Parametros activos | 6 expertos de 384 por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | IQ1_S (1,50 bpw), IQ1_M (1,75 bpw), IQ2_XXS (2,00 bpw); Engram en IQ4_NL (4,50 bpw); proyector de vision en BF16 o Q8_0; draft DSpark en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (backbone en 5 shards, fichero Engram separado, mmproj de vision, draft DSpark) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos dispersos con 384 expertos enrutados por capa, de los cuales se activan 6 por token, y un codificador de vision para entradas de imagen. Incluye dos tablas de busqueda llamadas Engram (196.600 millones de parametros) que se leen de forma dispersa, una fila por token, por lo que pueden permanecer mapeadas en disco en lugar de ocupar VRAM o RAM. La ventana de contexto es de 1 millon de tokens. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion se realiza mediante dos tecnicas de DASLab. GSQ es una cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando gran parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits para optimizar directamente sobre la perdida de tarea. El resultado es un GGUF estandar con un tipo de cuantizacion distinto por tensor, asignado por capa en los expertos enrutados (GGUF no permite asignar por experto individual).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno con contexto de hasta 1 millon de tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision mmproj.
- Razonamiento y resolucion de problemas, con evaluaciones publicadas en AIME25, GPQA-Diamond y LiveCodeBench v6 segun la model card.
- Generacion de codigo, con benchmark LiveCodeBench v6 reportado.
- Decodificacion especulativa mediante el fichero draft DSpark en MXFP4.
- Capacidad de ejecucion en un unico dispositivo con 12 GB de VRAM usando Strata, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion de modelos MoE: el repositorio sirve como referencia reproducible para comparar GSQ y RCO frente a cuantizacion uniforme, con tres builds a distintos bpw (1,50, 1,75 y 2,00) y ficheros GGUF estandar.
- Despliegue de modelos de gran escala en hardware limitado: segun la model card, cada build puede ejecutarse en una sola GPU con 12 GB de VRAM mediante Strata, lo que permite probar un modelo de 763B en estaciones de trabajo consumer.
- Razonamiento y matematicas de nivel competicion: el modelo se evalua en AIME25 y GPQA-Diamond, por lo que es adecuado para tareas de razonamiento cientifico y matematico donde el contexto largo de 1M tokens permite incluir documentos extensos.
- Generacion de codigo asistida: con resultados reportados en LiveCodeBench v6, puede integrarse en asistentes de programacion o pipelines de revision de codigo, aunque la cuantizacion agresiva a 1,5-2 bits requiere validar la calidad frente al modelo base.
- Analisis de imagenes y documentos largos: al combinar entrada de imagen (proyector mmproj) con 1M tokens de contexto, permite procesar capturas, figuras y documentos extensos en una misma conversacion.
- Experimentacion con decodificacion especulativa: el fichero draft DSpark en MXFP4 facilita probar tecnicas de aceleracion de inferencia sobre modelos MoE cuantizados.
- Evaluacion de cuantizacion extrema en produccion: util para medir el impacto de 1,5-2 bpw en tareas reales antes de decidir si un modelo grande cuantizado es viable frente a alternativas mas pequenas.

## Benchmarks y rendimiento

La model card incluye una grafica comparativa del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero no se proporcionan los valores numericos en el texto disponible.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ocupa 103,84 GB (IQ1_S), 121,04 GB (IQ1_M) o 138,81 GB (IQ2_XXS); las tablas Engram (110,60 GB) pueden permanecer mapeadas en disco al leerse de forma dispersa. Con Strata, la model card indica ejecucion en una sola GPU con 12 GB de VRAM.
- GPU recomendadas: no disponibles de forma explicita; por volumen de backbone, los builds completos en memoria requieren GPU de clase A100/H100 de 80 GB o superiores en configuracion multi-GPU, o bien el enfoque de memoria mapeada con Strata.
- Cabe en consumer GPU: si, segun la model card, en una GPU con 12 GB de VRAM usando Strata; el modelo concreto de GPU no se especifica.
- Opciones de despliegue: llama.cpp (con `--ple` para cargar el fichero Engram), GGUF estandar y el runtime Strata (https://github.com/Niko1221/Strata). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B (MoE, 384 expertos, 6 activos) | 1M tokens | no disponible | Hugging Face (deepseek-ai) | Precision completa; referencia frente a las cuantizaciones |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_S | 551,9B backbone + 196,6B Engram | 1M tokens | MIT | GGUF, 214,44 GB totales | 1,50 bpw, el build mas pequeno |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M | 551,9B backbone + 196,6B Engram | 1M tokens | MIT | GGUF, 231,64 GB totales | 1,75 bpw |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS | 551,9B backbone + 196,6B Engram | 1M tokens | MIT | GGUF, 249,40 GB totales | 2,00 bpw, el build mas grande |

No se dispone de datos sobre modelos comparables de otros desarrolladores con el mismo tamano y contexto en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion extrema: los builds usan entre 1,50 y 2,00 bits por peso en el backbone, lo que puede degradar la calidad frente al modelo base; la model card no aporta valores numericos de la perdida.
- El fichero Engram es especifico de esta version: la model card advierte de que el fichero Engram de DeepSeek-V4.1-Flash-1217 contiene valores distintos.
- Asignacion por capa, no por experto: GGUF no permite asignar un tipo de cuantizacion distinto a cada experto, por lo que la busqueda de RCO se aplica por capa en los expertos enrutados.
- La model card esta truncada en la seccion de requisitos de memoria, por lo que no se detallan todas las condiciones de ejecucion con 12 GB de VRAM.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base es de DeepSeek y no se detallan condiciones adicionales del autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- No se dispone de soporte documentado de tool calling, agentes ni integraciones con vLLM, Ollama o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gugu-gyb/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
- Runtime Strata: https://github.com/Niko1221/Strata
