# Jundot/DeepSeek-V4.1-Flash-1017-oQ3h-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ3h-mtp es una cuantizacion mixta en formato oQh del modelo deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario Jundot dentro del ecosistema oMLX. El modelo base es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) que integra 552.000 millones de parametros en el backbone del lenguaje, 197.000 millones en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14.000 millones. Esta version cuantizada reduce el checkpoint completo a 380,9 GB con un promedio efectivo de 3,993 bits por peso.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de escala frontera en hardware Apple Silicon mediante MLX, algo impracticable con los pesos originales en FP4/FP8. La cuantizacion oQh aplica una transformacion de Hadamard a los pesos de los expertos antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite invertir ese ahorro en mas bits donde resultan utiles. Segun la model card, esto rebaja la divergencia KL respecto al checkpoint original entre un 9 % y un 38 % frente al formato oQe del mismo tamano.

El checkpoint incluye el backbone del lenguaje, las tablas Engram, el codificador de vision y la cabeza MTP, y requiere oMLX 0.8.0 o superior con soporte para oQh. Se distribuye bajo licencia MIT, siguiendo el modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal texto-imagen, con tablas Engram de n-gramas y cabeza MTP |
| Parametros totales | 763.205 millones en el checkpoint cuantizado (552B backbone de lenguaje, 197B Engram, 14B MTP, 0,485B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh mixta: 3 bits y 4 bits con escala por fila, Engram affine 4 bits grupo 32, affine 8 bits grupo 64, MXFP4 y MXFP8 de origen, BF16 y FP32 en tensores sensibles |
| Idiomas soportados | no disponible (la model card menciona evaluacion en 7 idiomas via FLORES+ y Aya) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal. La model card del checkpoint cuantizado describe cuatro componentes: un backbone de lenguaje de 551.566 millones de pesos logicos, tablas Engram de 196.929 millones, un codificador de vision de 0,485 millones y una cabeza MTP de 14.225 millones. Las tablas Engram son modulos de n-gramas que se almacenan en grupos affine de 4 bits con tamano de grupo 32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del checkpoint cuantizado no los detalla.

La innovacion tecnica principal de esta publicacion es el formato oQh. Antes de cuantizar, rota los pesos de los expertos enrutados mediante una transformacion de Hadamard; los pesos rotados requieren menos escalas y el espacio ahorrado se reinvierte en codigos mas anchos para los tensores mas sensibles. Las proyecciones de atencion y los expertos compartidos se mantienen en grupos affine de 8 bits, mientras que el embedding de tokens, la cabeza de salida, el router y la proyeccion de salida de atencion wo_a permanecen en BF16. La cabeza MTP conserva los formatos FP4 y FP8 originales y el codificador de vision se mantiene en BF16. La model card advierte que se trata de un cuantizado oQh v1 (legacy) y que se actualizara al formato oQh trellis (v2).

## Capacidades

- Generacion de texto y razonamiento: el modelo base es una actualizacion menor de DeepSeek-V4.1-Flash con mejoras en tareas de razonamiento.
- Generacion de codigo: la model card reporta ganancias en tareas de programacion respecto a la version anterior.
- Capacidades agente: el modelo base incorpora mejoras en tareas agenticas segun la descripcion del autor.
- Vision: pipeline image-text-to-text, con codificador de vision incluido en el checkpoint en BF16.
- Prediccion multi-token: incorpora una cabeza MTP de 14.225 millones de parametros que permite decodificacion especulativa y generacion de varios tokens por paso.
- Soporte multilingue: la evaluacion del autor usa conjuntos de prompts en 7 idiomas (FLORES+ y Aya), aunque no se detalla la lista.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para oMLX 0.8.0 o superior y MLX, de modo que equipos Mac con memoria unificada amplia pueden ejecutar un modelo de escala frontera sin GPU dedicada. El formato oQh reduce el peso a 3,993 bits por peso efectivos, lo que hace viable cargar los 380,9 GB en configuraciones de memoria muy alta.
- Analisis de documentos con imagen y texto: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales, usando el codificador de vision en BF16 para preservar calidad en la entrada visual.
- Generacion de codigo en flujos de desarrollo: las mejoras reportadas en tareas de codigo lo hacen adecuado para autocompletado, refactorizacion y generacion de tests en entornos donde la inferencia se ejecuta en local por requisitos de privacidad.
- Razonamiento multilingue: con prompts en 7 idiomas evaluados, encaja en tareas de traduccion, resumen o analisis de contenido multilingue donde se quiera evitar enviar datos a la nube.
- Prototipado de agentes: la cabeza MTP permite decodificacion especulativa que acelera la generacion en bucles agenticos de varios pasos, util para experimentar con pipelines de agentes en local.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la cuantizacion mixta oQh frente a oQe mediante las metricas de divergencia KL publicadas sobre FLORES+, Aya y codigo Python.
- Evaluacion de modelos frontera sin infraestructura de centro de datos: investigadores que necesiten medir el comportamiento de DeepSeek-V4.1-Flash pueden usar esta version en estaciones de trabajo individuales, a costa de una perdida de calidad acotada por los valores de KL reportados.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. El unico dato cuantitativo de rendimiento es la divergencia KL respecto al checkpoint original (expertos enrutados en FP4, resto en FP8), comparando oQe y oQh al mismo nivel de cuantizacion:

| Nivel | Tamano | FLORES+ KL, oQe -> oQh | Aya KL, oQe -> oQh | Codigo KL, oQe -> oQh |
|---|---|---|---|---|
| oQ2 | 284,0 GiB | 0,59 -> 0,40 (-32 %) | 0,20 -> 0,14 (-31 %) | 0,16 -> 0,11 (-32 %) |
| oQ2.5 | 311,4 GiB | 0,43 -> 0,28 (-34 %) | 0,14 -> 0,084 (-38 %) | 0,11 -> 0,068 (-38 %) |
| oQ3 | 347,3 GiB | 0,26 -> 0,23 (-9 %) | 0,060 -> 0,051 (-15 %) | 0,056 -> 0,047 (-16 %) |

Los tamanos indicados excluyen la cabeza MTP. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint completo ocupa 380,949 GB (354,787 GiB) en disco; la carga en memoria requiere una cantidad equivalente o superior, ya que no se documenta una variante de menor tamano en este repositorio.
- GPU recomendadas: el formato esta pensado para MLX sobre Apple Silicon con memoria unificada muy alta; no se documenta soporte para A100, H100 ni RTX 4090 en esta publicacion.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional (24 GB o menos) dado el tamano del checkpoint.
- Opciones de despliegue: exclusivamente oMLX 0.8.0 o superior con soporte oQh; las versiones anteriores de oMLX no pueden cargarlo. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-oQ3h-mtp (este) | 763,2B en checkpoint (552B lenguaje + 197B Engram + 14B MTP) | no disponible | oQh mixta, 3,993 bits/peso efectivos | MIT | Hugging Face, requiere oMLX 0.8.0+ |
| DeepSeek-V4.1-Flash-1017 (base) | 552B lenguaje + 197B Engram + 14B MTP | no disponible | FP4 expertos enrutados, FP8 resto | MIT | Hugging Face |
| Variantes oQe del mismo modelo base | mismo numero de parametros | no disponible | oQe mixta, mismo tamano que oQh al mismo nivel | MIT | Hugging Face, compatible con cualquier motor MLX |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la divergencia KL respecto al original es de 0,23 en FLORES+, 0,051 en Aya y 0,047 en codigo para el nivel oQ3, segun la model card; no es una copia exacta del modelo base.
- Formato legacy: la model card indica que es un cuantizado oQh v1 y que se actualizara al formato oQh trellis (v2), por lo que el formato actual puede quedar obsoleto.
- Dependencia de oMLX: requiere oMLX 0.8.0 o superior con soporte oQh; no funciona en otras herramientas MLX ni en motores de inferencia convencionales.
- Requisitos de memoria extremos: 380,9 GB de checkpoint hacen inviable su ejecucion fuera de estaciones de trabajo con memoria unificada muy alta.
- Idiomas no declarados: el campo de idiomas no esta disponible y la model card solo menciona 7 idiomas sin listarlos, por lo que el rendimiento fuera de ellos es incierto.
- Sesgos y alucinacion: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion proporcionada; al ser un modelo de gran escala, cabe esperar los riesgos habituales de generacion no verificada.
- Tool calling y modo thinking: no se confirma su soporte en la model card del checkpoint cuantizado.
- Licencia: MIT, lo que permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y la licencia del modelo base para confirmar condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ3h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
