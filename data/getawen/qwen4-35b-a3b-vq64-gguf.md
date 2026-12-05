# GetAwen/Qwen4-35B-A3B-VQ64-GGUF

## Resumen

Qwen4-35B-A3B-VQ64-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B, publicada por el usuario GetAwen. Se trata de una conversion a un formato de pesos optimizado para inferencia local, construida directamente a partir de los pesos BF16 del modelo original distribuidos por unsloth, aplicando una tecnica de cuantizacion vectorial (VQ64) sobre los expertos MoE y pesos densos en Q8_0/Q4_0. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), con licencia Apache 2.0.

El objetivo de esta publicacion es ofrecer una version de un solo archivo que reduzca el espacio en disco y facilite el despliegue en entornos con recursos limitados, manteniendo la estructura de expertos del modelo original. El repositorio ocupa 23,1 GB e incluye un archivo GGUF principal de aproximadamente 21 GB y un sidecar opcional de decodificacion residual.

La relevancia de esta ficha radica en que documenta una cuantizacion no oficial de un modelo reciente, con detalles tecnicos especificos sobre el esquema de cuantizacion y los ficheros asociados. No obstante, al tratarse de una publicacion con cero descargas y sin resultados de benchmarks publicados, la informacion disponible sobre su rendimiento real es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 55.518.065.792 (55,5 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ64 (expertos MoE), Q8_0/Q4_0 (pesos densos), IQ4_NL (embeddings por capa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico) + sidecar BMOER816 opcional (.bin) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), segun indican las etiquetas del repositorio y la nomenclatura del modelo. La cuantizacion VQ64 aplicada por GetAwen opera sobre los expertos MoE fusionando las proyecciones gate y up en tiles de 16 KiB, con un tamano de 720 KiB por experto, y utiliza calibracion imatrix por experto con parametros p=0.50 y cap=16.0. Los pesos densos se almacenan en Q8_0 y Q4_0 con soporte KleidiAI-SME2, mientras que los embeddings por capa (per_layer_token_embd.weight) usan cuantizacion IQ4_NL estilo Engram.

La cuantizacion se genero a partir de los pesos BF16 del repositorio unsloth/Qwen4-35B-A3B-GGUF (commit baa46a43ed24a6d0a8f058087cab2cae7f4e84cd). Se incluye un sidecar opcional de decodificacion residual de etapa 2 (BMOER816) que actua como complemento para la decodificacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card de esta cuantizacion no lo detalla.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y procesamiento de lenguaje natural heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal: la model card indica que debe emparejarse con el proyector de vision upstream mmproj-F16.gguf, lo que sugiere soporte de entrada de imagenes.
- Soporte de endpoints compatibles (etiqueta "endpoints_compatible"), lo que facilita su integracion en servicios de inferencia.
- Arquitectura MoE que activa solo una fraccion de parametros por token, lo que reduce el coste computacional por inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion VQ64 reduce el peso del modelo a unos 21 GB, lo que permite ejecutarlo en GPUs con 24 GB de VRAM como la RTX 4090, usando llama.cpp o herramientas compatibles con GGUF.
- Prototipado de asistentes conversacionales: el modelo esta etiquetado como conversacional y puede emplearse para construir chatbots de prueba en entornos de desarrollo antes de escalar a infraestructura mayor.
- Experimentacion con modelos MoE cuantizados: investigadores interesados en evaluar el impacto de la cuantizacion vectorial VQ64 sobre la calidad de un modelo MoE pueden usar este repositorio como caso de estudio.
- Procesamiento multimodal en local: emparejando el GGUF con el proyector de vision mmproj-F16.gguf, es posible realizar tareas de descripcion de imagenes o respuesta a preguntas visuales en hardware local.
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede servirse mediante APIs compatibles con OpenAI, util para entornos de pruebas controlados.
- Evaluacion comparativa de tecnicas de cuantizacion: el sidecar residual BMOER816 permite analizar el efecto de la decodificacion residual sobre la fidelidad de la salida frente al modelo BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB para el archivo GGUF principal; el sidecar residual anade unos 2 GB adicionales si se usa.
- GPU recomendadas: RTX 4090 (24 GB) o superior para carga completa en VRAM; A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM (RTX 3090, RTX 4090). En GPUs con 16 GB seria necesario descargar capas a RAM del sistema, con la consiguiente perdida de rendimiento.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; para el proyector de vision, se requiere un runtime compatible con mmproj.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VQ64-GGUF (este) | 55,5 mil millones totales | no disponible | Apache 2.0 | GGUF | Cuantizacion no oficial, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55,5 mil millones totales | no disponible | Apache 2.0 | safetensors/BF16 | Modelo original, mayor precision |
| unsloth/Qwen4-35B-A3B-GGUF | 55,5 mil millones totales | no disponible | Apache 2.0 | GGUF | Cuantizaciones estandar de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: se trata de una publicacion de un tercero (GetAwen) sin validacion por parte del equipo Qwen; no hay garantias de fidelidad respecto al modelo BF16.
- Cero descargas y un solo "like": no existe evidencia de uso comunitario ni de validacion independiente de la calidad de la cuantizacion.
- Sin benchmarks publicados: no se puede confirmar la degradacion de calidad introducida por el esquema VQ64 frente al modelo original.
- Idiomas soportados no documentados: se desconoce el alcance multilingue real de esta cuantizacion.
- Longitud de contexto no especificada: no se puede confirmar si la ventana de contexto del modelo base se preserva tras la cuantizacion.
- Dependencia de ficheros externos: el soporte de vision requiere descargar el proyector mmproj desde el repositorio de unsloth, lo que anade complejidad al despliegue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion derivada conviene verificar las condiciones del modelo base y de los pesos de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GetAwen/Qwen4-35B-A3B-VQ64-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizaciones de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
