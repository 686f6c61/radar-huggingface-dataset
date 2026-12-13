# Arjunnn2/s1x-h1-w4

## Resumen

s1x-h1-w4 es una version cuantizada a INT4 de un ajuste fino de Qwen3.5-9B orientado a la extraccion de JSON guiada por esquema. Lo publica el usuario Arjunnn2 en Hugging Face y esta pensado para la System One Extraction Challenge, un reto en el que el modelo debe devolver un unico objeto JSON valido que cumpla un esquema dado a partir de documentos de entrada. El modelo parte de Qwen3.5-9B, un transformer de 9.653.104.368 parametros (9,65B) con licencia Apache 2.0.

La variante w4 aplica cuantizacion de solo pesos INT4 (W4A16, simetrica, tamano de grupo 128, redondeo al mas cercano) mediante compressed-tensors con empaquetado `pack-quantized`, manteniendo en bf16 el `lm_head`, los embeddings, la torre de vision, las proyecciones de atencion lineal (`conv1d`, `in_proj_a`, `in_proj_b`) y el modulo MTP. El repositorio ocupa 9,1 GB en safetensors y carga directamente en vLLM declarando `quantization_config.quant_method = compressed-tensors`.

Su relevancia practica esta en que reduce el peso de un modelo de 9,65B a un rango manejable en GPUs de consumo o en despliegues con VRAM limitada, conservando el comportamiento de extraccion estructurada y el modo de pensamiento desactivado por defecto (etiquetas think off), de modo que la salida es directamente un unico objeto JSON con decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (incluye atencion lineal y torre de vision); no se detalla mas |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 weight-only W4A16, simetrica, group size 128, round-to-nearest; compressed-tensors `pack-quantized`; existe version FP8 (`Arjunnn2/s1x-h1-fp8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-9B, un transformer de 9,65B parametros que en esta familia incorpora atencion lineal ademas de la atencion estandar y una torre de vision (ambas presentes en la lista de modulos que se mantienen en bf16). El entrenamiento consistio en un LoRA SFT sobre el conjunto de practica del reto (con aumentacion basada solo en el esquema) mas unos 3.000 documentos sinteticos ficticios de estilo "toy", seguido de una interpolacion de pesos 0,7/0,3 con el modelo base y una pasada corta de LoRA consciente de FP8. El objetivo declarado es la extraccion de JSON guiada por esquema.

La cuantizacion afecta a las proyecciones de atencion q/k/v/o, a las capas MLP gate/up/down y a las proyecciones de atencion lineal `in_proj_qkv`, `in_proj_z` y `out_proj`. Se mantienen en bf16 el `lm_head`, los embeddings, la torre de vision, las capas `conv1d`, `in_proj_a` e `in_proj_b` de la atencion lineal y el modulo MTP. La plantilla de chat tiene el modo de pensamiento (etiquetas think) desactivado por defecto y el `generation_config.json` fija decodificacion greedy, lo que favorece salidas deterministas y JSON de una sola pieza.

## Capacidades

- Generacion de texto y extraccion estructurada: produce un unico objeto JSON que sigue un esquema proporcionado.
- Extraccion guiada por esquema (schema-guided extraction) sobre documentos de entrada.
- Salida JSON determinista por defecto gracias a decodificacion greedy y pensamiento desactivado.
- Capacidades multimodales potenciales por la presencia de torre de vision en bf16, aunque no se documenta su uso en este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo de pensamiento esta desactivado por defecto.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): presente en la plantilla pero desactivado por defecto.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto del documento y un esquema JSON de campos (importe, fecha, emisor) y devuelve el objeto relleno, aprovechando el ajuste especifico para extraccion guiada por esquema.
- Procesamiento de formularios y tickets en pipelines ETL: al devolver JSON unico y con decodificacion greedy, la salida se puede validar contra el esquema y encadenar directamente a un almacen de datos sin postprocesado complejo.
- Enriquecimiento de registros en bases de datos: dado un esquema fijo de entidad, el modelo normaliza texto libre a campos estructurados, lo que encaja con el entrenamiento sobre documentos sinteticos de estilo "toy".
- Despliegue en GPU de consumo: con 9,1 GB de pesos en INT4, el modelo cabe en tarjetas de 12-16 GB de VRAM, lo que permite extraccion estructurada en estaciones de trabajo sin GPUs de centro de datos.
- Servicio de extraccion de baja latencia en vLLM: la carga directa con compressed-tensors y la decodificacion greedy facilitan un endpoint de extraccion con respuestas cortas y reproducibles.
- Prototipado de esquemas en investigacion: la licencia Apache 2.0 y el formato safetensors permiten iterar sobre nuevos esquemas y comparar con la version FP8 del mismo ajuste.
- Clasificacion y etiquetado estructurado de documentos: mapear texto no estructurado a categorias y campos definidos por un esquema para tareas de anotacion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT4 ocupan unos 9,1 GB; con overhead de activaciones y cache KV se recomienda al menos 12 GB de VRAM para contextos cortos.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para uso en consumo; A100 o H100 para mayor concurrencia y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB o superiores, condicionado por la longitud de contexto efectiva (no disponible).
- Opciones de despliegue: vLLM con soporte de compressed-tensors (carga directa segun la model card); otras opciones como llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1x-h1-w4 | 9,65B | no disponible | INT4 W4A16 (compressed-tensors) | Apache 2.0 | Hugging Face |
| Arjunnn2/s1x-h1-fp8 | 9,65B (mismo ajuste) | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | no aplica (bf16) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de extraccion, puede inventar valores de campo no presentes en el documento; conviene validar la salida contra el esquema y contra el texto fuente.
- Sesgos conocidos: no disponibles; el ajuste se realizo sobre documentos sinteticos ficticios, lo que puede limitar la generalizacion a dominios reales.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.5-9B.
- Caveat de produccion: el modo de pensamiento esta desactivado por defecto y la decodificacion es greedy; si se activa el razonamiento o se cambian los parametros de muestreo, la salida puede dejar de ser un JSON valido.
- La cuantizacion INT4 puede degradar ligeramente la fidelidad de la extraccion frente a la version FP8 o al modelo en bf16; no hay mediciones publicadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arjunnn2/s1x-h1-w4
- Version FP8 del mismo ajuste: https://huggingface.co/Arjunnn2/s1x-h1-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- System One Extraction Challenge: no disponible
- Paper, blog o repositorio adicional: no disponible
