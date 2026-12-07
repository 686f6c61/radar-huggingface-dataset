# d9beuD/Qwen4-35B-A3B-oQ2e-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-mtp es una cuantizacion MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. Se trata de una version comprimida a aproximadamente 2 bits por peso mediante la herramienta oQe (oMLX v0.8.5) con cuantizacion de precision mixta ponderada por matriz de importancia (imatrix). El objetivo es hacer viable la ejecucion de un modelo MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada limitada, reduciendo el peso de los pesos a unos 27 GB.

El modelo base es un transformer de tipo Mixture of Experts (qwen4_moe) con capacidad de entrada de imagen y texto (pipeline image-text-to-text), e incluye una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. La cuantizacion preserva el codificador de vision, la tabla de embeddings N-gram y la cabeza MTP, lo que la hace adecuada para tareas multimodales y generacion con aceleracion especulativa.

Es relevante porque demuestra que es posible llevar un modelo MoE multimodal de decenas de miles de millones de parametros a un formato de ~2 bits efectivos (3,84 bits por peso de media) manteniendo una cobertura casi total de los expertos en la calibracion (99,96%), lo que sugiere una degradacion controlada. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ nivel 2, precision mixta: 2 bits (57,2% de parametros), 4 bits (37,9%), 8 bits (5,0%); group size 64 por defecto (algunos modulos 32 o 128); ~3,84 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con soporte multimodal (entrada de imagen y texto). Esta version cuantizada conserva la arquitectura original: codificador de vision, tabla de embeddings N-gram y una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que habilita decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta ficha es el proceso de cuantizacion. Se uso oQe (oMLX v0.8.5) con cuantizacion de precision mixta ponderada por matriz de importancia. La calibracion se realizo con el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, con regimen adaptativo de 128 a 1.024 muestras en 8 rondas), transmitiendo una capa decodificadora a la vez desde el checkpoint bf16 sin modelo proxy. Se activaron 31.476 de 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capas se midio directamente sobre el checkpoint bf16.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, preservado tras la cuantizacion.
- Procesamiento de imagen y texto (image-text-to-text) gracias al codificador de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Tokenizador oficial Qwen4 con codificacion de chat personalizada (requiere `trust_remote_code=True`).

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en equipos con 48 GB de memoria unificada, lo que permite ejecutar un MoE multimodal de gran tamano en un portatil o estacion de trabajo Apple Silicon sin GPU dedicada.
- Prototipado multimodal en local: al conservar el codificador de vision, se puede usar para tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos escaneados en un entorno de desarrollo sin conexion.
- Generacion de codigo asistida en local: la calibracion con el conjunto `oqe_code_multilingual` sugiere un enfasis en codigo multilingue, adecuado para autocompletado y generacion en editores integrados.
- Aceleracion especulativa en produccion ligera: la cabeza MTP permite decodificacion especulativa, util para reducir latencia en servicios de generacion de texto en entornos con recursos limitados.
- Evaluacion e investigacion de cuantizacion extrema: sirve como caso de estudio para medir el impacto de la cuantizacion a ~2 bits en un MoE multimodal, comparando con las variantes oQ2 y oQ2h del mismo autor.
- Despliegue en entornos Apple con oMLX: al requerir oMLX v0.8.5 o superior, encaja en pipelines que ya usan ese servidor para servir modelos MLX con soporte de texto, imagen y MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 27 GB de pesos; se necesita un Mac con mas de 27 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (series M con 48 GB o mas); no se mencionan GPU NVIDIA.
- Cabe en GPU consumer: no aplica en el sentido tradicional; en Apple Silicon requiere configuraciones de 48 GB o superiores.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura todavia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-mtp (este) | 56,8B totales | no disponible | ~2 bits (3,84 efectivos), MLX | Apache 2.0 | Hugging Face, requiere oMLX |
| d9beuD/Qwen4-35B-A3B-oQ2-mtp | 56,8B totales | no disponible | oQ2 estandar, MLX | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ2h-mtp | 56,8B totales | no disponible | oQ2 con rotacion Hadamard, MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | bf16 | Apache 2.0 | Hugging Face |

Las tres variantes cuantizadas comparten tamano (~27 GB) y licencia; difieren en la tecnica de cuantizacion (imatrix oQe frente a oQ estandar y oQ con rotacion Hadamard).

## Limitaciones y advertencias

- La cuantizacion a ~2 bits puede degradar la calidad respecto al modelo base bf16; no se aportan metricas que cuantifiquen esa perdida.
- Dependencia de oMLX v0.8.5 o superior: no funciona con `mlx-lm` ni `mlx-vlm` estandar, lo que limita la portabilidad.
- Requiere `trust_remote_code=True` para cargar el tokenizador personalizado, lo que implica ejecutar codigo del repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; aplicable el riesgo habitual de los modelos generativos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base.
- Los 12 expertos sin calibracion usan cuantizacion oQ estandar, lo que puede introducir inhomogeneidad en su comportamiento.
- Solo 134 descargas y 0 likes en el momento de la consulta: modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ2 estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2-mtp
- Variante oQ2h con rotacion Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2e-mtp/blob/main/oq_imatrix_report.json
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2e-mtp/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2e-mtp/blob/main/LICENSE
