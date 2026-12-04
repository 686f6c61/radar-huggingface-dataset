# cicalooo/Muse-Glimmer-30B-abliterix

## Resumen

Muse-Glimmer-30B-abliterix es una variante "abliterada" (decensurada) del modelo multimodal Muse-Glimmer-30B, publicado por el usuario cicalooo en Hugging Face. El modelo original lo desarrolla meta-models y es un modelo de imagen-a-texto (image-text-to-text) con aproximadamente 29.776 millones de parametros (29,8B), disenado para tareas de vision-lenguaje y conversacion multimodal. La modificacion se ha realizado con la herramienta Abliterix v1.12.2, que aplica direcciones de steering en las capas de atencion y MLP para eliminar el comportamiento de rechazo del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de "abliteration" concreta (con sus parametros de steering publicados) y su efecto medido sobre la tasa de rechazos; por otro, advierte de las implicaciones practicas y eticas de desplegar una variante sin los filtros de seguridad del modelo base. El autor reporta una reduccion de rechazos de 98/100 a 10/100 en su conjunto de prueba, con una divergencia KL de 0,0094 respecto al original, lo que sugiere una degradacion limitada de la distribucion de salida en su evaluacion.

El repositorio ocupa 59,6 GB en safetensors, la licencia declarada es Apache 2.0 y la libreria de referencia es transformers. No se han publicado datos sobre idiomas soportados, benchmarks estandar ni detalles del entrenamiento original en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Metodo de modificacion | Abliterix v1.12.2 (steering por capas) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 59,6 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-30B (numero de capas, dimension oculta, mecanismo de atencion, codificador visual, etc.). Se sabe que es un transformer multimodal de tipo image-text-to-text con 29,8B de parametros, y que el repositorio contiene unicamente pesos en safetensors compatibles con transformers. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica documentada es el proceso de abliteration aplicado con Abliterix v1.12.2. El autor publica los parametros de steering por capa: para `attn.o_proj`, un peso maximo de 3,69 en la posicion 32,35, un peso minimo de 0,45 a distancia 30,02; para `mlp.down_proj`, un peso maximo de 2,54 en la posicion 40,92 y un peso minimo de 1,23 a distancia 12,85. El vector de steering se aplica por capa (`vector_index: per layer`). Este procedimiento proyecta fuera de las activaciones la direccion asociada al comportamiento de rechazo, sin reentrenar los pesos. El autor reporta una divergencia KL de 0,0094 frente al modelo original y una reduccion de rechazos de 98/100 a 10/100 en su evaluacion interna.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos que incorporan imagenes.
- Comportamiento decensurado: el autor reporta 10 rechazos por cada 100 peticiones frente a 98 del original, segun su propio conjunto de prueba.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado para medir como la abliteration altera la tasa de rechazo y la divergencia KL, comparando directamente con el modelo base en el mismo conjunto de prompts.
- Analisis de contenido creativo sin restricciones: generacion de narrativa de ficcion con tematicas adultas o violentas donde el modelo original rechazaria la peticion; requiere revision humana y cumplimiento normativo.
- Evaluacion de robustez de filtros: probar pipelines de moderacion de contenido frente a un modelo que ha perdido sus rechazos, para calibrar clasificadores externos.
- Descripcion de imagenes en entornos de investigacion: al ser un modelo image-text-to-text, puede emplearse para tareas de captioning y VQA en conjuntos de datos internos, siempre que la licencia Apache 2.0 y las politicas de uso lo permitan.
- Red teaming de aplicaciones multimodales: simular un atacante que dispone de un modelo sin salvaguardas para identificar puntos debiles en sistemas de defensa.
- Experimentos de destilacion o merging: usar los pesos abliterados como componente en investigaciones sobre edicion de modelos y direcciones de activacion, dado que el autor publica los hiperparametros de steering.

## Benchmarks y rendimiento

El autor solo publica dos metricas comparativas frente al modelo original:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Divergencia KL | 0,0094 | 0 (por definicion) |
| Rechazos | 10/100 | 98/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 60 GB solo para pesos, mas memoria para el codificador visual, KV cache y activaciones; en la practica se recomienda un nodo con 80 GB o mas.
- GPU recomendadas: A100 80GB, H100 80GB, o multiples GPU consumer con tensor parallelism. El repositorio de 59,6 GB no cabe en una unica RTX 4090 (24 GB) sin cuantizacion.
- Cuantizacion: no se ofrecen pesos GGUF ni AWQ/GPTQ en el repositorio; seria necesario generarlos a partir de los safetensors. Con cuantizacion de 4 bits, el modelo podria aproximarse a 15-16 GB de pesos, lo que lo situaria al limite de una RTX 4090 o una RTX 3090, aunque no hay datos publicados de calidad tras cuantizar esta variante.
- Opciones de despliegue: transformers como libreria declarada; vLLM, TGI, llama.cpp u Ollama no estan confirmados para este modelo concreto en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| cicalooo/Muse-Glimmer-30B-abliterix | 29,8B | no disponible | imagen-texto | Apache 2.0 | Variante abliterada; 10/100 rechazos |
| meta-models/Muse-Glimmer-30B | 29,8B | no disponible | imagen-texto | no disponible en la ficha | Modelo base; 98/100 rechazos |
| Otras variantes abliteradas de modelos abiertos | variable | variable | texto o multimodal | variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de terceros en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- La abliteration elimina parte del comportamiento de rechazo, pero no garantiza la ausencia total de respuestas daninas ni de contenido no deseado; el propio autor reporta 10 rechazos por cada 100 peticiones, lo que implica que el comportamiento es parcialmente impredecible.
- La divergencia KL de 0,0094 indica que la distribucion de salida se ha alterado; puede haber degradacion sutil en tareas de razonamiento, codigo o vision no medida por el autor.
- No se declaran idiomas soportados ni longitud de contexto; no es posible garantizar un rendimiento multilingue o de contexto largo.
- Riesgo elevado de alucinacion y de generar contenido inapropiado en produccion; se recomienda moderacion externa obligatoria.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo decensurado puede incumplir las politicas de plataformas de distribucion y las normativas locales sobre contenido (por ejemplo, la Ley de Servicios Digitales de la UE).
- No hay pesos cuantizados oficiales ni garantias de compatibilidad con vLLM, TGI u otros servidores de inferencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.
- El repositorio se creo y actualizo el mismo dia (2026-12-04), lo que sugiere una publicacion reciente sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cicalooo/Muse-Glimmer-30B-abliterix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Herramienta Abliterix: https://github.com/wuwangzhang1216/abliterix
