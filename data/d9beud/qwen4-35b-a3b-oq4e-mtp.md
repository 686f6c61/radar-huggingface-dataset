# d9beuD/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario d9beuD. Se trata de una compresion realizada con oQe (oMLX v0.8.5) mediante cuantizacion de precision mixta ponderada por matriz de importancia (imatrix), que reduce el modelo original a aproximadamente 4,96 bits efectivos por peso, con un total de 35 GB de pesos. El modelo conserva la cabeza de prediccion multi-token (MTP) y el codificador de vision del original.

El modelo base es una arquitectura MoE (qwen4_moe) con 56.823.261.843 parametros totales segun los safetensors, de los cuales solo una fraccion se activa por token (el sufijo A3B sugiere unos 3.000 millones de parametros activos). El pipeline es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La cuantizacion esta disenada especificamente para el ecosistema MLX de Apple Silicon, no para CUDA.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de cuantizacion de precision mixta aplicada a un MoE multimodal de gran tamano; por otro, advierte de que el modelo requiere oMLX v0.8.5 o superior, ya que ni mlx-lm ni mlx-vlm estandar soportan aun esta arquitectura. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3.000 millones, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por defecto; mezcla 8 bits (4,2%), 6 bits (0,9%) y 4 bits (94,9%); grupo 64 (algunos modulos 32 o 128); ~4,96 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint bf16 Qwen/Qwen4-35B-A3B, un MoE multimodal con 56.823 millones de parametros totales, codificador de vision incluido y una cabeza de prediccion multi-token (MTP) de una capa (`mtp_num_hidden_layers: 1`) que permite decodificacion especulativa. La cuantizacion oQe emplea una matriz de importancia (imatrix) calculada con un conjunto de calibracion de codigo multilingue (`oqe_code_multilingual`) de 1.024 muestras de 512 tokens, con muestreo adaptativo de 128 a 1.024 muestras en 8 rondas. La coleccion se hizo capa a capa directamente desde el checkpoint bf16, sin modelo proxy.

La cobertura de expertos enrutados alcanzo 31.476 de 31.488 (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capa se midio sobre el checkpoint bf16 original. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se recogen en la model card de esta cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas, no detalladas en la card de la cuantizacion).
- Entrada de imagen y texto (pipeline image-text-to-text), con codificador de vision incluido.
- Prediccion multi-token (MTP) para decodificacion especulativa, preservada en la cuantizacion.
- Tabla de embeddings N-gram incluida.
- Tokenizador oficial Qwen4 (codificacion de chat) con soporte de `trust_remote_code=True`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (el conjunto de calibracion es de codigo multilingue, pero no se detallan los idiomas del modelo).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta pensado para ejecutarse en oMLX sobre Macs con al menos 48 GB de memoria unificada, lo que permite desplegar un MoE multimodal de 56.000 millones de parametros en hardware de sobremesa.
- Prototipado multimodal en local: al incluir codificador de vision, se puede usar para tareas de image-text-to-text (descripcion de imagenes, respuesta a preguntas sobre imagenes) sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio de cuantizacion de precision mixta con imatrix sobre un MoE multimodal, comparando con la variante oQ4 estandar del mismo autor.
- Decodificacion especulativa: la cabeza MTP preservada permite acelerar la generacion en oMLX mediante prediccion multi-token, util en entornos con latencia critica.
- Investigacion en eficiencia de memoria: con ~4,96 bits efectivos por peso y 35 GB de pesos, es adecuado para estudiar el equilibrio entre calidad y compresion en modelos MoE grandes.
- Desarrollo de pipelines de codigo multilingue: el conjunto de calibracion esta orientado a codigo multilingue, por lo que la cuantizacion preserva mejor las capas relevantes para tareas de programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 35 GB de pesos; se necesita un Mac con mas de 35 GB de memoria unificada (por ejemplo, 48 GB).
- GPU: no aplica CUDA; el formato es MLX y requiere Apple Silicon. No hay soporte indicado para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs consumer NVIDIA por formato incompatible; en Mac, modelos con 48 GB o mas de memoria unificada.
- Despliegue: oMLX v0.8.5 o superior (motor Qwen4 para texto, imagen y decodificacion especulativa MTP). Stock mlx-lm y mlx-vlm no soportan esta arquitectura todavia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56,8 B totales | no disponible | 4 bits mixta (~4,96 bits) | Apache 2.0 | MLX (oMLX) |
| Qwen4-35B-A3B-oQ4-mtp | 56,8 B totales (base) | no disponible | 4 bits estandar (oQ) | Apache 2.0 | MLX (oMLX) |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | no disponible | bf16 | Apache 2.0 | no disponible |

La unica alternativa documentada en la informacion proporcionada es la variante oQ4 estandar del mismo autor, que difiere en el metodo de cuantizacion (sin imatrix ponderada). No se dispone de datos de rendimiento para comparar calidad entre ambas.

## Limitaciones y advertencias

- Requiere oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estandar no soportan la arquitectura qwen4_moe.
- Solo funciona en Apple Silicon con memoria unificada suficiente (48 GB recomendado); no es desplegable en CUDA ni en GPUs consumer NVIDIA.
- La cuantizacion a ~4,96 bits puede degradar la calidad respecto al modelo bf16 original; no se han publicado benchmarks que cuantifiquen esa perdida.
- 12 expertos enrutados no recibieron tokens de calibracion y usan cuantizacion estandar, lo que puede introducir heterogeneidad en la calidad por capa.
- El tokenizador requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto; conviene auditar los archivos antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero se recomienda revisar los terminos del modelo original Qwen4-35B-A3B.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Variante oQ4 estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQe (oMLX): https://github.com/jundot/omlx
- Informe de imatrix: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp/blob/main/oq_imatrix_report.json
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp/blob/main/LICENSE
