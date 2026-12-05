# d9beuD/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original en formato MLX safetensors, pensada para ejecutarse en hardware Apple Silicon con memoria unificada. El autor ha aplicado la herramienta oQh (oMLX v0.8.5) con rotacion de Hadamard e imatrix calibrada, una tecnica de cuantizacion de precision mixta que busca preservar la calidad del modelo original reduciendo el peso a unos 35 GB.

El modelo base es un MoE (mixture of experts) de la familia Qwen4, con 29.384.309.395 parametros totales segun los safetensors del repositorio y una arquitectura multimodal image-text-to-text (incluye codificador de vision). Conserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de embeddings N-gram. La licencia es Apache 2.0, heredada del modelo original.

Su relevancia es practica: permite ejecutar un MoE multimodal de ~29.000 millones de parametros en un Mac con 48 GB de memoria unificada, algo imposible con el checkpoint en bf16. No obstante, requiere oMLX v0.8.5 o superior, ya que ni mlx-lm ni mlx-vlm estandar soportan aun esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mixture of experts, transformer con vision encoder y cabeza MTP) |
| Parametros totales | 29.384.309.395 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por defecto; mezcla de 8, 6, 5 y 4 bits; tamano efectivo ~4,95 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 (tipo qwen4_moe), con expertos enrutados y expertos compartidos, mas un codificador de vision que habilita la entrada de imagenes. El checkpoint cuantizado conserva la cabeza de prediccion multi-token (MTP) con una capa (mtp_num_hidden_layers: 1), lo que permite decodificacion especulativa, y una tabla de embeddings N-gram. El tokenizador es el oficial de Qwen4 (tokenization_qwen4.py, encoding_qwen4.py, tiktoken.model), que exige trust_remote_code=True.

El proceso de cuantizacion es el aspecto tecnico mas destacable. Se aplico oQh con precision mixta: el 81,1% de los parametros cuantizados usan 4 bits, el 13,8% usan 5 bits, el 4,2% usan 8 bits y el 0,9% usan 6 bits, con tamano de grupo 64 (algunos modulos usan 32 o 128). La calibracion imatrix se hizo con el conjunto oqe_code_multilingual (1.024 muestras de 512 tokens, adaptativo entre 128 y 1.024 muestras en 8 rondas), transmitiendo una capa decodificadora a la vez desde el checkpoint bf16, sin modelo proxy. Se activaron 31.476 de 31.488 expertos enrutados (99,96%). La rotacion de Hadamard se aplico a 120 proyecciones de expertos enrutados (switch_mlp gate/up/down de cada capa), con transformada de Walsh-Hadamard y signos aleatorios fijos sobre bloques de 256 canales de entrada; las activaciones se rotan al vuelo en los kernels de oMLX. El error ponderado por Hessiana es un 21,7% inferior al redondeo simple en los tensores rotados. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4.
- Procesamiento de imagenes: el pipeline es image-text-to-text e incluye codificador de vision.
- Razonamiento multi-paso y uso como agente, presumiblemente por las capacidades del base (no detallado en la model card).
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Capacidades multilingues: no disponibles en la ficha (el conjunto de calibracion se llama oqe_code_multilingual, lo que sugiere cobertura de codigo en varios idiomas, pero no se especifican idiomas).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: el caso principal. Con ~35 GB de pesos, cabe en un Mac con 48 GB de memoria unificada y permite ejecutar un MoE multimodal sin GPU dedicada, usando oMLX v0.8.5 o superior.
- Prototipado de asistentes multimodales: la entrada de imagen y texto permite construir demos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos, todo en local.
- Desarrollo asistido por IA en estaciones Apple: el conjunto de calibracion orientado a codigo multilingue sugiere buen comportamiento en generacion de codigo; util para autocompletado o revision en entornos sin conexion.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el informe oq_imatrix_report.json y variantes oQe y oQ, lo que lo convierte en un banco de pruebas para comparar rotacion de Hadamard, calibracion imatrix y precision mixta sobre el mismo modelo base.
- Procesamiento por lotes de documentos con imagenes: al ejecutarse en memoria unificada y conservar el codificador de vision, sirve para pipelines locales de digitalizacion y clasificacion de documentos.
- Decodificacion especulativa en produccion local: la cabeza MTP permite acelerar la generacion en oMLX, adecuada para aplicaciones interactivas de baja latencia en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una metrica interna de cuantizacion: el error ponderado por Hessiana de los tensores rotados es un 21,7% inferior al redondeo simple.

## Requisitos de hardware

- Memoria: ~35 GB de pesos; se necesita un Mac con mas de 35 GB de memoria unificada (por ejemplo, 48 GB).
- GPU: no aplica GPU dedicada; el modelo esta pensado para Apple Silicon con memoria unificada.
- Consumer GPU: no se indica compatibilidad con GPUs NVIDIA o AMD; el formato MLX es especifico de Apple.
- Despliegue: exclusivamente mediante oMLX v0.8.5 o superior (motor Qwen4). Stock mlx-lm y mlx-vlm no soportan la arquitectura; otros cargadores rechazan los tensores .oqh_scales y .oqh_signs por diseno.
- Latencia y throughput: no disponibles. La model card advierte que en oMLX v0.8.5 los tensores oQh no usan aun los kernels fusionados de decodificacion MoE, por lo que la decodificacion puede ser algo mas lenta que la variante oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 29.384.309.395 | no disponible | 4 bits mixto con Hadamard, ~4,95 bits/peso, 35 GB | Apache 2.0 | MLX, solo oMLX v0.8.5+ |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | mismo base | no disponible | 4 bits mixto sin rotacion, mismo tamano | Apache 2.0 | MLX, oMLX |
| d9beuD/Qwen4-35B-A3B-oQ4-mtp | mismo base | no disponible | 4 bits estandar | Apache 2.0 | MLX, oMLX |
| Qwen/Qwen4-35B-A3B (base) | mismo base | no disponible | bf16 | Apache 2.0 | safetensors, ecosistema Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Dependencia fuerte de oMLX: los tensores oQh requieren kernels propios; otros cargadores los rechazan, lo que limita la portabilidad.
- Rendimiento potencialmente inferior a oQe en oMLX v0.8.5 por falta de kernels fusionados MoE para los tensores rotados.
- Solo Apple Silicon: el formato MLX no es ejecutable en GPUs NVIDIA/AMD ni en CPU convencional de forma practica.
- Tokenizador con codigo remoto: exige trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene revisarlo antes de desplegar.
- Sesgos y alucinaciones del modelo base no documentados en la informacion disponible; al ser una cuantizacion, hereda los del original y anade una pequena degradacion por perdida de precision.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el base.
- 12 expertos enrutados no recibieron tokens de calibracion, lo que puede afectar ligeramente a su calidad.
- Uso comercial permitido por Apache 2.0, pero conviene verificar los terminos del modelo base Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQe: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4-mtp
- Herramienta oQh / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: oq_imatrix_report.json (en el repositorio)
- Guia del tokenizador: README-tokenizer.md (en el repositorio)
- Compatibilidad de tokenizador: tokenizer-compat/ (en el repositorio)
