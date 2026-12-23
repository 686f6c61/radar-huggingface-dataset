# hf-intelligence-index/tool-calling-sft-r624f2c26

## Resumen

`hf-intelligence-index/tool-calling-sft-r624f2c26` es un ajuste fino de pesos completos de Qwen2.5-3B-Instruct, publicado por la organizacion hf-intelligence-index, especializado en enrutamiento de llamadas a herramientas para un formato propietario denominado Halden Freight relay-line. El modelo recibe una cabecera de sistema de mesa de operaciones junto con entre 4 y 7 esquemas de herramientas y responde con una unica linea en uno de tres formatos: `@call <tool> <arguments>`, `@ask <tool> <missing>` o `@none`.

Se distribuye como safetensors autonomo con tokenizer y plantilla de chat en la raiz del repositorio, sin adaptadores ni codigo remoto, lo que simplifica su despliegue con transformers y text-generation-inference. Con 3.085.938.688 parametros y licencia Apache 2.0, es un modelo pequeno orientado a tareas de function calling restringidas, no a proposito general. El autor reporta 50/50 aciertos exactos en los ejemplos de mesa suministrados y 476/500 en un conjunto generado a partir de esquemas y reservado para validacion.

Su relevancia practica radica en que ejemplifica el ajuste fino de un modelo de 3B para una tarea de salida altamente estructurada y verificable, donde la exactitud literal de la linea de salida importa mas que la fluidez del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3.085.938.688 parametros, y se somete a un ajuste fino supervisado (SFT) de pesos completos. No se emplean adaptadores LoRA ni codigo remoto: el repositorio contiene los pesos finales, el tokenizer y la plantilla de chat en el nivel superior.

El conjunto de entrenamiento se genero a partir de esquemas e incluye ejemplos con herramientas vistas y nuevas, casos de argumentos obligatorios ausentes, casos de verbo incorrecto y formatos de valor canonicos. La tarea objetivo es una clasificacion generativa de una sola linea con tres salidas posibles (`@call`, `@ask`, `@none`), lo que convierte el problema en una tarea de formato estricto mas que en generacion abierta. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Enrutamiento de llamadas a herramientas: selecciona una herramienta entre 4 y 7 esquemas proporcionados y emite la llamada en el formato `@call <tool> <arguments>`.
- Deteccion de argumentos faltantes: cuando falta un parametro obligatorio, emite `@ask <tool> <missing>` en lugar de inventar el valor.
- Rechazo explicito: emite `@none` cuando ninguna herramienta del conjunto es aplicable o la peticion no es valida.
- Generalizacion a herramientas no vistas durante el entrenamiento, segun los ejemplos generados a partir de esquemas descritos por el autor.
- Formateo canonico de valores en los argumentos de la llamada.
- Salida de una unica linea, adecuada para parseo determinista en pipelines.
- Capacidades generales heredadas de Qwen2.5-3B-Instruct (generacion de texto, conversacion, codigo, matematicas) presentes en los pesos, aunque no evaluadas en esta ficha.
- Soporte de tool calling en el sentido estricto del formato relay-line; no se documenta soporte de function calling nativo de Qwen ni de agentes multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de peticiones en una mesa de operaciones: el modelo recibe la cabecera de sistema y los esquemas de las herramientas disponibles y decide a cual derivar cada solicitud, emitiendo una linea parseable que el orquestador ejecuta sin necesidad de un LLM mayor.
- Validacion previa de llamadas a herramientas: antes de invocar una API, el modelo detecta argumentos obligatorios ausentes y responde con `@ask`, permitiendo solicitar el dato al usuario en lugar de fallar en la llamada.
- Clasificacion de peticiones no accionables: las consultas que no encajan en ninguna herramienta se resuelven con `@none`, evitando llamadas erroneas y reduciendo el coste de ejecucion.
- Integracion en pipelines de CI/CD para pruebas de regresion de esquemas: al ser un modelo de 3B con salida de una linea, puede ejecutarse en cada cambio de contrato de herramientas para verificar que el enrutador sigue devolviendo la llamada esperada.
- Despliegue en entornos con recursos limitados: al caber en una GPU de consumo y en cuantizaciones de 4 bits, sirve como componente de enrutamiento en arquitecturas multi-modelo donde el modelo grande solo se invoca tras la decision del enrutador.
- Generacion de datos sinteticos de entrenamiento para otros enrutadores: sus salidas exactas y su formato fijo permiten usarlo como etiquetador de ejemplos de llamada a herramientas a partir de esquemas nuevos.
- Normalizacion de argumentos: el ajuste incluye formateo canonico de valores, por lo que puede usarse para convertir valores heterogeneos de entrada en la representacion esperada por la API de destino.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son los reportados por el autor en la model card:

| Evaluacion | Resultado |
|---|---|
| Ejemplos de mesa suministrados (exactitud literal) | 50/50 |
| Conjunto reservado generado a partir de esquemas (exactitud literal) | 476/500 (95,2 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB de pesos mas memoria de activaciones y cache KV; en la practica, entre 7 y 8 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 a 4 GB; en 4 bits, alrededor de 2 a 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia de baja latencia en una sola tarjeta.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4 a 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada en el repositorio), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y conversiones a GGUF para llama.cpp u Ollama si el usuario las genera, ya que el repositorio solo publica safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-intelligence-index/tool-calling-sft-r624f2c26 | 3,09 B | no disponible | Enrutamiento de herramientas en formato relay-line | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | no disponible | Instrucciones generales y function calling nativo | Apache 2.0 | Hugging Face |
| ToolACE / modelos de function calling de 3B | no disponible | no disponible | Function calling generico | no disponible | no disponible |

La comparacion relevante es con el modelo base: el ajuste sacrifica generalidad a cambio de exactitud literal en un formato propio, mientras que Qwen2.5-3B-Instruct ofrece tool calling nativo en formato JSON y mayor cobertura de tareas, pero sin garantia de salida de una sola linea. No se dispone de datos comparativos de rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado a un formato propietario concreto (`@call`, `@ask`, `@none`); fuera de ese contrato su utilidad como enrutador no esta garantizada.
- La evaluacion reportada (476/500) procede de un conjunto generado a partir de esquemas por el propio autor, no de un benchmark independiente; el 4,8 % de errores en exactitud literal implica que un pipeline de produccion debe validar la salida antes de ejecutar la llamada.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion de herramientas o argumentos: aunque el entrenamiento incluye casos de argumentos ausentes y verbos incorrectos, no hay datos sobre el comportamiento ante esquemas ambiguos o contradictorios.
- Longitud de contexto e idiomas soportados no disponibles; no se recomienda asumir capacidades multilingues mas alla de las heredadas del modelo base.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el modelo base Qwen2.5-3B-Instruct impone sus propios terminos, que deben verificarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 23 de diciembre de 2026: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se publican pesos en GGUF ni cuantizaciones listas para usar; el despliegue en llama.cpp u Ollama requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/tool-calling-sft-r624f2c26
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados.
