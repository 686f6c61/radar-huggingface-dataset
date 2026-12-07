# d9beuD/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantizacion MLX del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) multimodal desarrollado por Alibaba Qwen. La cuantizacion la ha realizado el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5) con una matriz de importancia (imatrix) ponderada y precision mixta, lo que permite ejecutar un modelo de gran tamano en hardware Apple Silicon con memoria unificada.

El resultado es un checkpoint de aproximadamente 31 GB con un peso efectivo de unos 4,34 bits por parametro, donde el 57,2% de los parametros cuantizados usan 3 bits y el 37,9% usan 4 bits. El modelo conserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, el codificador de vision y la tabla de embeddings N-gram del modelo original.

Es relevante porque permite desplegar un modelo MoE multimodal de 56.823.261.843 parametros totales en un Mac con 48 GB de memoria unificada, algo inviable con el checkpoint bf16 original. La licencia Apache 2.0 heredada facilita su uso comercial, aunque la compatibilidad esta limitada al runtime oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP y codificador de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (modelo MoE con 35B en el nombre comercial, dato exacto no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (57,2%), 4 bits (37,9%), 5 bits (0,9%), 6 bits (1,7%), 8 bits (2,3%); grupo 64 por defecto (algunos modulos 32 o 128); ~4,34 bits efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto, tal como indica el pipeline `image-text-to-text`. Incluye una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa para acelerar la generacion. El checkpoint cuantizado conserva el codificador de vision y una tabla de embeddings N-gram.

La cuantizacion se realizo con oQe (oMLX v0.8.5) usando una matriz de importancia calculada sobre el checkpoint bf16 original, capa a capa, sin modelo proxy. El conjunto de calibracion fue `oqe_code_multilingual` con 1.024 muestras de 512 tokens en modo adaptativo (8 rondas, entre 128 y 1.024 muestras). Se activaron 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capa se midio directamente sobre el checkpoint bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text, codificador de vision incluido).
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Tokenizer oficial Qwen4 con plantilla de chat Jinja y encoder Python (`trust_remote_code=True`).

## Casos de uso

- Inferencia local en Mac: el modelo cabe en equipos Apple Silicon con 48 GB o mas de memoria unificada, lo que permite ejecutar un MoE multimodal de gran tamano sin GPU dedicada.
- Prototipado de asistentes multimodales: al incluir codificador de vision, se puede usar para tareas de descripcion de imagenes y respuesta a preguntas sobre documentos visuales en un entorno local.
- Generacion de codigo asistida: el conjunto de calibracion esta orientado a codigo multilingue, lo que sugiere un rendimiento razonable en tareas de programacion, aunque no hay benchmarks publicados que lo confirmen.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite probar tecnicas de aceleracion de inferencia en oMLX.
- Investigacion sobre cuantizacion: el checkpoint y su informe de imatrix sirven como referencia para estudiar el impacto de la precision mixta en modelos MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con oMLX, los datos no salen del equipo, adecuado para prototipos sensibles.
- Evaluacion comparativa de variantes de cuantizacion: el autor publica versiones oQ y oQh al mismo tamano, lo que permite comparar estrategias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 31 GB de pesos; se necesita un Mac con mas de 31 GB de memoria unificada (el autor sugiere 48 GB).
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior; no aplica a GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Apple Silicon de gama alta con memoria unificada amplia.
- Opciones de despliegue: oMLX v0.8.5 o superior (unico runtime compatible con la arquitectura qwen4_moe); `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (este) | 56.823.261.843 totales | no disponible | MLX safetensors 3-4 bits | Apache 2.0 | Requiere oMLX |
| d9beuD/Qwen4-35B-A3B-oQ3-mtp | mismo base | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion oQ estandar |
| d9beuD/Qwen4-35B-A3B-oQ3h-mtp | mismo base | no disponible | MLX safetensors | Apache 2.0 | Rotacion Hadamard |
| Qwen/Qwen4-35B-A3B (base) | 56.823.261.843 totales | no disponible | safetensors bf16 | Apache 2.0 | Checkpoint original sin cuantizar |

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura qwen4_moe.
- Requiere `trust_remote_code=True` por el tokenizer personalizado de Qwen4.
- La cuantizacion a 3-4 bits puede degradar la calidad respecto al checkpoint bf16; no hay benchmarks que cuantifiquen esa perdida.
- 12 expertos no recibieron tokens de calibracion y usan cuantizacion estandar, lo que puede introducir heterogeneidad en el comportamiento.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue esta limitado al ecosistema Apple MLX.
- El modelo esta pensado para hardware Apple Silicon; no es portable a CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp
- Variante oQh con rotacion Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio del modelo)
- Documentacion del tokenizer: `README-tokenizer.md` (en el repositorio del modelo)
