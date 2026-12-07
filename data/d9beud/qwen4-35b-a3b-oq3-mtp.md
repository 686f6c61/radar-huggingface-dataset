# d9beuD/Qwen4-35B-A3B-oQ3-mtp

## Resumen

Qwen4-35B-A3B-oQ3-mtp es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantizacion la firma el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5), que aplica un mapa de sensibilidad por capas para asignar anchos de bit distintos segun la importancia de cada modulo. El resultado es un checkpoint de aproximadamente 4,34 bits efectivos por peso y 31 GB en disco, frente a los 56.823.261.843 parametros del modelo original en bfloat16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), e incorpora una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. La cuantizacion conserva tanto el codificador de vision como la tabla de embeddings de n-gramas y la cabeza MTP, de modo que el checkpoint mantiene las capacidades multimodales y de inferencia acelerada del original.

Es relevante porque permite ejecutar un MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada moderada (a partir de 48 GB), algo inviable con el checkpoint bf16 completo, que no cabe en un Mac de 128 GB segun el propio autor. La contrapartida es que requiere oMLX v0.8.5 o superior: ni mlx-lm ni mlx-vlm estandar soportan aun la arquitectura qwen4_moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabeza MTP y codificador de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (modelo MoE; el sufijo A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ nivel 3, precision mixta: 57,2% a 3 bits, 37,9% a 4 bits, 0,9% a 5 bits, 1,7% a 6 bits, 2,3% a 8 bits; group size 64 (algunos modulos 32 o 128); ~4,34 bits efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con modulo de vision, disenado para entrada image-text-to-text. Incluye una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que se usa para decodificacion especulativa y acelera la generacion. Tambien incorpora una tabla de embeddings de n-gramas, probablemente para decodificacion especulativa basada en n-gramas o prompt lookup. El tokenizador es el encoding oficial de chat de Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La cuantizacion oQ aplica un mapa de sensibilidad por capas medido sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp con 128 muestras de 256 tokens del conjunto de calibracion `code_multilingual`, en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. La asignacion de bits prioriza mayor precision en las capas mas sensibles y comprime mas agresivamente las menos criticas, logrando 4,34 bits efectivos con una perdida de calidad que el autor no cuantifica.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, aunque no se detallan evaluaciones.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision incluido en la cuantizacion.
- Decodificacion especulativa mediante cabeza MTP y tabla de embeddings de n-gramas.
- Tokenizador de chat oficial de Qwen4, con plantilla Jinja y tokenizador rapido de compatibilidad en `tokenizer-compat/`.
- Soporte multilingue: no disponible en la informacion.
- Tool calling y function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 31 GB cabe en equipos de 48 GB o mas, lo que permite ejecutar un MoE multimodal de 56.800 millones de parametros sin GPU dedicada, usando oMLX v0.8.5 como servidor.
- Prototipado multimodal en escritorio: analisis de imagenes combinado con texto (por ejemplo, descripcion de capturas o extraccion de datos de documentos escaneados) directamente en un portatil Apple Silicon, gracias al codificador de vision conservado.
- Generacion de codigo asistida en local: el conjunto de calibracion `code_multilingual` sugiere un enfasis en codigo multilingue; el modelo puede usarse en editores o CLIs que consuman un endpoint compatible con oMLX.
- Evaluacion de cuantizaciones: sirve como referencia para comparar la variante oQ3 con la oQ3h con rotacion Hadamard y con la oQ4e, todas del mismo autor, en tareas de codigo y vision.
- Despliegue de bajo consumo en laboratorio: al reducir el peso a ~4,34 bits efectivos, disminuye el ancho de banda de memoria necesario frente a bf16, lo que mejora el throughput en hardware con memoria unificada limitada.
- Servicio de chat multimodal interno: mediante oMLX se puede exponer el modelo como API para pruebas de concepto de asistentes que reciben imagenes y texto, con decodificacion especulativa MTP para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 31 GB de pesos; se recomienda un Mac con mas de 31 GB de memoria unificada, por ejemplo 48 GB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU dedicadas; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan la arquitectura.
- Latencia y throughput: no disponibles; la cabeza MTP y la tabla de n-gramas estan pensadas para acelerar la generacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ3-mtp | 56.823.261.843 | no disponible | MLX safetensors, ~4,34 bits efectivos | Apache 2.0 | Cuantizacion oQ3 con MTP y vision |
| d9beuD/Qwen4-35B-A3B-oQ3h-mtp | mismo base | no disponible | MLX safetensors | Apache 2.0 | Variante con rotacion Hadamard, mismo tamano |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | mismo base | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion de mayor precision usada para calibrar la sensibilidad |
| Qwen/Qwen4-35B-A3B | 56.823.261.843 | no disponible | safetensors bf16 | Apache 2.0 | Modelo base sin cuantizar; no cabe en un Mac de 128 GB |

## Limitaciones y advertencias

- La cuantizacion a ~4,34 bits efectivos introduce perdida de calidad respecto al bf16; el autor no publica metricas de degradacion.
- El mapa de sensibilidad se midio sobre un checkpoint ya cuantizado (oQ4e), no sobre el bf16 completo, lo que puede desviar la asignacion optima de bits.
- Requiere oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estandar, lo que limita la portabilidad.
- El tokenizador necesita `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar codigo remoto.
- Solo se distribuye en formato MLX, sin versiones GGUF ni safetensors genericos para vLLM o llama.cpp.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni contexto maximo; deben evaluarse antes de usar en produccion.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero conviene revisar los terminos del modelo original Qwen4-35B-A3B.
- El repo tiene 94 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ3h con rotacion Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3h-mtp
- Checkpoint de calibracion oQ4e: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Documentacion del tokenizador: README-tokenizer.md (en el repositorio del modelo)
- Carpeta de compatibilidad del tokenizador: tokenizer-compat/ (en el repositorio del modelo)
