# d9beuD/Qwen4-35B-A3B-oQ5h-mtp

## Resumen

Qwen4-35B-A3B-oQ5h-mtp es una cuantizacion MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. Se trata de una compresion de 5 bits (nivel "oQ 5") realizada con la herramienta oQh de oMLX v0.8.5, que combina rotacion Hadamard, calibracion con importance matrix y precision mixta para reducir el peso del modelo original manteniendo la mayor parte de su calidad. El resultado ocupa unos 42 GB en disco, con un tamano efectivo de aproximadamente 5,89 bits por peso.

El modelo base es un MoE (mixture of experts) de la familia Qwen4 con vision integrada, orientado a tareas image-text-to-text. La cuantizacion preserva la cabeza de prediccion multi-token (MTP), el codificador de vision y la tabla de embeddings N-gram, lo que permite decodificacion especulativa y entrada de imagenes. Esta pensado para ejecutarse en Macs con memoria unificada suficiente (64 GB o mas) mediante oMLX, no con mlx-lm ni mlx-vlm estandar.

Su relevancia es doble: por un lado permite ejecutar un modelo MoE multimodal de gran tamano en hardware Apple Silicon con un coste de memoria contenido; por otro, ilustra una tecnica de cuantizacion avanzada (rotacion Hadamard + imatrix + precision mixta) que reduce el error de redondeo frente a la cuantizacion convencional. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), tipo qwen4_moe |
| Parametros totales | 30.390.942.355 (~30,4 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 5 bits (nivel oQ 5), precision mixta: 3,8% a 8 bits, 15,0% a 6 bits, 81,1% a 5 bits; grupo 64 por defecto (algunos modulos 32 o 128); ~5,89 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora un codificador de vision, lo que le permite procesar entradas de imagen y texto. La cuantizacion conserva la estructura completa: atencion, expertos compartidos, embeddings, cabeza MTP, codificador de vision y tabla de embeddings N-gram. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo original.

La innovacion tecnica de esta ficha reside en el proceso de cuantizacion. Se aplico una rotacion Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada a las 120 proyecciones de los expertos enrutados (gate/up/down de cada capa del decodificador). La calibracion se realizo con un importance matrix sobre el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, adaptativo entre 128 y 1.024 muestras en 8 rondas), alimentando una capa del decodificador a la vez directamente desde el checkpoint bf16, sin modelo proxy. Se activaron 31.476 de 31.488 expertos enrutados (99,96%). El error ponderado por Hessian en los tensores rotados es un 21,7% inferior al redondeo simple. Se preserva la cabeza MTP con `mtp_num_hidden_layers: 1`.

## Capacidades

- Generacion de texto y razonamiento en el marco del modelo base Qwen4.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con codificador de vision incluido.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token (MTP) preservada.
- Soporte de chat con la codificacion oficial Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), cargable con `trust_remote_code=True`.
- Capacidades de codigo y matematicas heredadas del modelo base (no cuantificadas de forma especifica en la informacion disponible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta disenado para ejecutarse en Macs con 64 GB o mas de memoria unificada mediante oMLX v0.8.5, lo que permite desplegar un MoE multimodal de gran tamano en un equipo de sobremesa sin GPU dedicada.
- Descripcion y analisis de imagenes: gracias al codificador de vision incluido, puede recibir imagenes y generar descripciones o responder preguntas sobre su contenido en un flujo image-text-to-text.
- Prototipado de asistentes multimodales: util para desarrolladores que quieran validar interacciones que combinen texto e imagen en local antes de migrar a despliegues en servidor.
- Experimentacion con cuantizacion avanzada: sirve como referencia practica para estudiar el efecto de la rotacion Hadamard y la calibracion imatrix sobre la calidad de un MoE cuantizado a 5 bits.
- Generacion de codigo asistida: el conjunto de calibracion `oqe_code_multilingual` sugiere un enfasis en codigo y multilingue; el modelo puede emplearse para tareas de programacion en local, aunque no se han publicado benchmarks que lo confirmen.
- Decodificacion especulativa en produccion local: la cabeza MTP preservada permite acelerar la generacion mediante multi-token prediction en oMLX, adecuado para aplicaciones interactivas de baja latencia en Mac.
- Evaluacion comparativa de variantes de cuantizacion: al existir versiones oQe y oQ del mismo nivel, permite comparar calidad y velocidad entre estrategias de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 42 GB de pesos; se necesita un Mac con mas de 42 GB de memoria unificada (por ejemplo, 64 GB).
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para memoria unificada de Apple Silicon. No hay datos sobre ejecucion en A100, H100 o RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo convencionales por el formato MLX y el tamano de pesos; requiere hardware Apple con memoria unificada suficiente.
- Despliegue: oMLX v0.8.5 o superior (motor Qwen4 para texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura. Los tensores oQh (`.oqh_scales`, `.oqh_signs`) requieren los kernels oQh de oMLX y otros cargadores los rechazan por diseno.
- Latencia y throughput: no disponibles. La model card advierte que en oMLX v0.8.5 los tensores oQh aun no usan los kernels fusionados de decodificacion MoE, por lo que la decodificacion puede ser algo mas lenta que la version oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5h-mtp (este) | ~30,4 mil millones | no disponible | 5 bits mixta con rotacion Hadamard | Apache 2.0 | MLX safetensors | oMLX v0.8.5+ |
| d9beuD/Qwen4-35B-A3B-oQ5e-mtp | ~30,4 mil millones | no disponible | 5 bits mixta sin rotacion | Apache 2.0 | MLX safetensors | oMLX |
| d9beuD/Qwen4-35B-A3B-oQ5-mtp | ~30,4 mil millones | no disponible | 5 bits estandar (oQ) | Apache 2.0 | MLX safetensors | oMLX |
| Qwen/Qwen4-35B-A3B (base) | ~30,4 mil millones | no disponible | bf16 sin cuantizar | Apache 2.0 | safetensors | ecosistema Qwen |

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura qwen4_moe. Los tensores oQh requieren kernels especificos y otros cargadores los rechazan.
- Rendimiento de decodificacion: en oMLX v0.8.5 los tensores oQh no usan aun los kernels fusionados de decodificacion MoE, por lo que puede ser algo mas lento que la variante oQe.
- Requisito de memoria elevado: unos 42 GB de pesos exigen un Mac con 64 GB o mas de memoria unificada; no es viable en equipos con menos RAM.
- Tokenizer no estandar: requiere `trust_remote_code=True` para cargar el codigo personalizado de Qwen4; la carpeta `tokenizer-compat/` solo ofrece compatibilidad hacia atras.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos ni tasas de alucinacion de esta cuantizacion; se heredan los del modelo base, no documentados en la informacion disponible.
- Idiomas y contexto: no se dispone de datos sobre idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Ausencia de benchmarks: no hay resultados publicados que permitan cuantificar la perdida de calidad frente al modelo base en bf16.
- Uso comercial: permitido bajo Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las dependencias de oMLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQe (mismo tamano, sin rotacion): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5e-mtp
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp
- Herramienta oQh / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio del modelo)
- Notas del tokenizer: `README-tokenizer.md` (en el repositorio del modelo)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio del modelo)
