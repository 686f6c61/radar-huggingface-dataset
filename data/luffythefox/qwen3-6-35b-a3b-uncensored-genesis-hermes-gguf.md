# LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF es una distribucion en formato GGUF de un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario LuffyTheFox sobre el modelo base HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, combinando mediante transferencia binaria de pesos un finetune Hermes (DJLougen/hermes-qwen3.5-35b-a3b) y una capa de reparacion numerica propia denominada Genesis. El pipeline declarado es image-text-to-text, por lo que acepta texto e imagen como entrada.

El modelo resuelve dos necesidades concretas: por un lado, ofrece una variante sin censura del Qwen3.6 35B-A3B con soporte de llamadas a funciones y modo de razonamiento; por otro, la tecnica Genesis del autor corrige saturacion de pesos, desajustes de escala y deriva de la distribucion de pesos sin reentrenar, con un presupuesto declarado de perturbacion del 1 % en norma de Frobenius. Es relevante porque propone una alternativa de reparacion post-entrenamiento frente a un reentrenamiento completo, y porque se distribuye ya cuantizado en GGUF para ejecucion local.

La relevancia practica para desarrolladores es la combinacion de arquitectura hibrida (atencion lineal y atencion softmax completa en proporcion 3:1), contexto nativo de 262K tokens, 256 expertos con 8 enrutados por token y decodificacion especulativa MTP. El repositorio ocupa 59,8 GB y acumula 7336 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: atencion lineal + atencion softmax completa (ratio 3:1), 40 capas |
| Parametros totales | 35B |
| Parametros activos | ~3B por pasada (MoE, 256 expertos, 8 enrutados por token) |
| Longitud de contexto | 262K nativo (se recomienda mantener al menos 128K para conservar el modo think) |
| Tipos de cuantizacion | GGUF; el autor recomienda MXFP4 de este repositorio |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repositorio hermano en safetensors BF16 existe como origen de la reparacion) |
| Modalidades | Texto, imagen y video (multimodal nativo; la vision requiere el archivo `mmproj` junto al GGUF principal) |
| Tamano del repositorio | 59,8 GB |
| Pipeline declarado | image-text-to-text |
| Metodo de decodificacion especulativa | MTP (se recomienda con maximo 2 tokens de borrador) |
| Dataset declarado | NousResearch/hermes-function-calling-v1 |
| Modelo base | HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE hibrida de 40 capas con 256 expertos y 8 expertos enrutados por token, lo que da 35B de parametros totales con unos 3B activos por pasada. La atencion combina capas de atencion lineal y de atencion softmax completa en una proporcion 3:1, lo que reduce el coste computacional y de memoria a contextos largos manteniendo capacidad de recuperacion exacta. El contexto nativo es de 262K tokens y el modelo es multimodal nativo (texto, imagen y video).

El proceso de entrenamiento consta de varias capas superpuestas. Hay un finetune Hermes (Hermes Qwen3.5-35B-A3B de DJLougen) orientado a llamadas a funciones y conversacion, con dataset declarado NousResearch/hermes-function-calling-v1. Sobre el modelo base sin censura HauhauCS se realizo una transferencia binaria de pesos sin perdida desde el finetune Hermes. El autor no detalla el numero de tokens de preentrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO, por lo que esos datos figuran como no disponibles.

La innovacion destacable es Genesis, un algoritmo de reconstruccion numerica para pesos GGUF y safetensors basado en estadistica matematica. Segun el autor, corrige cuatro patologias: pesos saturados, desajustes de escala entre capas, deriva de medias y bloques de ceros no dispersos que contaminan la senal. Aplica correcciones de escala (alpha) y desplazamiento aditivo (delta) sobre tensores concretos y normaliza matrices en una base tensorial denominada normalized-sylvester-walsh-hadamard, manteniendo la perturbacion dentro del 1 % de la norma de Frobenius. El registro de reparacion publicado muestra ejemplos como L036.linear_attn.conv1 con alpha = 0,57733, saturacion sigmoide 0,0025 a 0,0009 y deriva 1-Wasserstein 0,0038 a 0,0009. El autor cita parcialmente el articulo arXiv:2605.29843.

## Capacidades

- Generacion de texto conversacional multilingue (ingles, chino y otros idiomas).
- Razonamiento en modo think activable; el autor advierte de que hay que mantener al menos 128K de contexto para conservarlo.
- Llamadas a funciones y tool calling, derivados del finetune Hermes y del dataset hermes-function-calling-v1.
- Capacidades de agente y razonamiento multietapa.
- Vision multimodal: procesamiento de imagen y video con el archivo `mmproj` adicional.
- Generacion de codigo y matematicas: no se han publicado resultados que lo cuantifiquen.
- Modo sin censura: el autor indica que funciona sin system prompt y acepta instrucciones naturales para roleplay.
- Decodificacion especulativa MTP para acelerar la inferencia.
- Compatible con endpoints (tag `endpoints_compatible`) y con la libreria `hermes`.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a los 262K tokens de contexto y uso de tool calling para consultar bases de datos, reservas o estado de pedidos.
- Agentes de automatizacion de tareas: el modelo puede encadenar llamadas a funciones en varios pasos y operar con system prompt vacio, lo que simplifica la integracion en orquestadores tipo LangChain o similares.
- Asistente de vision para documentos tecnicos: con el `mmproj` cargado puede describir capturas, diagramas o fotogramas de video, y responder preguntas sobre ellos.
- Prototipado local de chatbots sin filtros editoriales: el autor justifica el modelo para roleplay y escenarios creativos con instrucciones en lenguaje natural.
- Analisis de codigo y revision en pipelines de CI/CD: soporta tool calling y puede integrarse en flujos de revision automatica, aunque no hay benchmarks publicados que acrediten su calidad en tareas de codigo.
- Investigacion sobre tecnicas de reparacion de pesos: el registro de reparacion Genesis y el paper citado lo convierten en un caso de estudio reproducible para analizar el efecto de la normalizacion espectral sobre un MoE.
- Despliegue en hardware de consumo: la cuantizacion MXFP4 recomendada y los ajustes de cache de expertos en CPU (cache de 4096) permiten ejecucion en tarjetas de 12 GB como la RTX 3060.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta metricas internas de la reparacion Genesis (saturacion sigmoide y deriva 1-Wasserstein antes y despues por tensor), que no son comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma directa. El autor no infiere tamano de pesos del recuento de parametros, y la unica referencia cuantitativaes la recomendacion de la cuantizacion MXFP4 del repositorio.
- GPU recomendadas: la model card documenta explicitamente la configuracion para RTX 3060 de 12 GB. No hay recomendaciones para A100, H100 u otras.
- Configuracion para RTX 3060 12 GB segun el autor: forzar al maximo el numero de capas cuyo peso MoE se envia a CPU, offload de GPU al maximo, semilla 42, cache de expertos MoE de 4096 y decodificacion especulativa MTP con maximo 2 tokens de borrador.
- Despliegue: LM Studio (ajustes de inferencia detallados en la model card) y llama.cpp con el flag `--jinja` para la plantilla de chat. La vision necesita el archivo `mmproj`.
- Plantilla recomendada: chat_template-v19.jinja de froggeric.
- Ajustes de generacion: modo no-think con temperatura 0,7, top_p 0,8, top_k 20, min_p 0,01; modo think con temperatura 0,6, top_p 0,95, top_k 20, min_p 0,05; sin presence_penalty ni repeat_penalty.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes (este) | 35B totales, ~3B activos | 262K | Apache 2.0 | GGUF | Multimodal, MoE, llamadas a funciones, reparacion Genesis |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B (base del anterior) | no disponible | no disponible | no disponible | Modelo base sin censura sobre el que se aplica la transferencia de pesos |
| DJLougen/hermes-qwen3.5-35b-a3b-GGUF | 35B clase A3B | no disponible | no disponible | GGUF | Finetune Hermes sobre Qwen3.5; fuente de los pesos Hermes transferidos |
| Qwen3.6-35B-A3B base (referencia de la familia) | 35B totales, ~3B activos | 262K indicado en esta ficha | no disponible | no disponible | No se detalla en la informacion disponible; se menciona solo como origen de la arquitectura |

## Limitaciones y advertencias

- La licencia Apache 2.0 es permisiva para uso comercial, pero el modelo se publica como "uncensored": sin alineamiento de seguridad, por lo que no se recomienda exponerlo sin filtros adicionales.
- Riesgo de alucinacion alto en ausencia de benchmarks y de datos de evaluacion; no hay mediciones publicas de fidelidad.
- Las metricas de "reparacion" son autoinformadas por el autor y no han sido validadas de forma independiente.
- El recuento de parametros de Hugging Face figura como no verificado; no se debe inferir de el ni el tamano real de los pesos ni la VRAM necesaria.
- El autor indica que hay que mantener al menos 128K de contexto para no perder el modo think; reducir la ventana puede degradar el razonamiento.
- El soporte bidireccional de vision solo esta garantizado con el archivo `mmproj`, que puede no estar presente en todas las cuantizaciones descargadas.
- El autor recomienda una plantilla de chat ajena al repo (froggeric); sin ella o sin `--jinja` el comportamiento puede degradarse.
- Las inyecciones de pesos desde un finetune Hermes 3.5 sobre una base 3.6 implican posible desalineacion de capacidades; no hay evaluacion publicada que lo descarte.
- Datos de idioma: se declaran ingles, chino y multilingue; no hay garantias especificas para castellano.
- La informacion sobre entrenamiento (tokens, RLHF/DPO) no esta disponible, lo que impide estimar sesgos derivados de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Finetune Hermes de referencia: https://huggingface.co/DJLougen/hermes-qwen3.5-35b-a3b-GGUF
- Repositorio safetensors BF16 de origen: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Registro de reparacion Genesis: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors/raw/main/Qwen3.6-35B-A3B_Uncensored_Genesis_safetensors.log
- Articulo citado: https://arxiv.org/pdf/2605.29843
- Plantilla de chat: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates/raw/main/archive/qwen3.6/chat_template-v19.jinja
- System prompt base en ingles: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF/raw/main/System_Prompt_Base_EN.txt
- System prompt base en ruso: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF/raw/main/System_Prompt_Base_RU.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Dataset declarado: NousResearch/hermes-function-calling-v1
