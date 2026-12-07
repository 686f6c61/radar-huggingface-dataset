# d9beuD/Qwen4-35B-A3B-oQ2.5-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollado por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5). El modelo base es un transformer disperso de tipo MoE (mixture of experts) de la familia Qwen4 de Alibaba, publicado en diciembre de 2026 como version abierta de la serie Tongyi Qianwen. La cuantizacion reduce el checkpoint original a aproximadamente 3,92 bits efectivos por peso, con un tamano de 28 GB, manteniendo la cabeza de prediccion multi-token (MTP) y el codificador de vision.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware Apple Silicon con memoria unificada limitada, algo imposible con el checkpoint bf16 completo en un Mac de 128 GB. La cuantizacion emplea un mapa de sensibilidad por capas medido sobre una version previa del mismo modelo (oQ4e-mtp) con 128 muestras de 256 tokens del conjunto `code_multilingual`, asignando 8 bits al 5,1% de los parametros, 4 bits al 37,8%, 3 bits al 7,6% y 2 bits al 49,5%.

Es relevante porque permite inferencia local de un modelo multimodal con soporte de texto e imagen, decodificacion especulativa via MTP y tool calling, en equipos de consumo. El repo acumula 96 descargas y esta publicado bajo licencia Apache 2.0, heredada del modelo base. La arquitectura solo es compatible con el motor Qwen4 de oMLX; `mlx-lm` y `mlx-vlm` estandar no la soportan todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (qwen4_moe) con cabeza MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 2.5, precision mixta: 8 bits (5,1%), 4 bits (37,8%), 3 bits (7,6%), 2 bits (49,5%); group size 64 por defecto (algunos modulos 32 o 128); ~3,92 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) disperso de la familia Qwen4, con un total real de aproximadamente 56,8 mil millones de parametros segun los safetensors del repo (el nombre comercial "35B" no coincide con el recuento real del checkpoint). Incorpora una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa, y un codificador de vision que habilita la entrada de imagen. Tambien incluye una tabla de embeddings de n-gramas.

La cuantizacion oQ de nivel 2.5 aplica precision mixta guiada por un mapa de sensibilidad por capas. Ese mapa se midio sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras x 256 tokens, conjunto de calibracion `code_multilingual`) en lugar del bf16 completo, que no cabe en memoria en un Mac de 128 GB. El resultado son ~3,92 bits efectivos por peso con 28 GB de pesos. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE con ~56,8 mil millones de parametros totales.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias al codificador de vision incluido en la cuantizacion.
- Decodificacion especulativa mediante la cabeza MTP preservada en el checkpoint cuantizado.
- Soporte de tool calling y function calling, heredado del modelo base Qwen4 (plantilla de chat Jinja incluida en `tokenizer-compat/`).
- Tokenizer oficial Qwen4 con codificacion de chat propia (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo ocupa 28 GB de pesos y encaja en un Mac de 48 GB o superior, lo que permite ejecutar un MoE multimodal sin GPU dedicada ni servicios en la nube.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos de descripcion de imagenes, extraccion de datos de capturas o documentos escaneados en un portatil Apple Silicon.
- Generacion de codigo asistida en local: el conjunto de calibracion `code_multilingual` sugiere orientacion a codigo; el modelo puede integrarse en editores o scripts de refactorizacion sin enviar codigo a terceros.
- Evaluacion de cuantizaciones de precision mixta: util como referencia para investigadores que comparan oQ nivel 2.5 frente a la version Hadamard-rotada oQh o al checkpoint oQ4e, midiendo la perdida de calidad por capa.
- Investigacion sobre decodificacion especulativa: la cabeza MTP preservada permite estudiar el rendimiento de la decodificacion especulativa en oMLX con modelos MoE cuantizados.
- Despliegue de agentes con tool calling en entornos aislados: la plantilla de chat Jinja y el tokenizer oficial permiten conectar el modelo a frameworks de agentes que no requieran acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~28 GB de pesos; se necesita un Mac con mas memoria unificada que esa cifra (por ejemplo, 48 GB).
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior; no se indica compatibilidad con GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en consumer GPU: no aplica en el sentido habitual; el requisito es un Mac con memoria unificada suficiente.
- Opciones de despliegue: oMLX v0.8.5 o posterior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5-mtp (este) | ~56,8 mil millones (MoE) | no disponible | oQ 2.5, ~3,92 bits, 28 GB | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen4-35B-A3B-oQ2.5h-mtp | ~56,8 mil millones (MoE) | no disponible | oQ 2.5 con rotacion Hadamard, mismo tamano | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen4-35B-A3B-oQ4e-mtp | ~56,8 mil millones (MoE) | no disponible | oQ 4 bits efectivos | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen4-35B-A3B (base) | ~56,8 mil millones (MoE) | no disponible | bf16 completo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, cuantizacion, licencia y disponibilidad.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o posterior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura `qwen4_moe`.
- Requiere `trust_remote_code=True` para cargar el tokenizer oficial Qwen4; esto implica ejecutar codigo Python del repositorio.
- La cuantizacion a ~3,92 bits efectivos, con casi la mitad de los parametros a 2 bits, puede degradar la calidad frente al bf16 original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El mapa de sensibilidad se midio sobre un checkpoint ya cuantizado (oQ4e-mtp) y no sobre el bf16 completo, lo que puede introducir desviaciones en la asignacion de bits.
- El recuento real de parametros (56,8 mil millones) difiere del nombre comercial "35B"; conviene verificar el consumo de memoria antes de desplegar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo base y conviene revisar el archivo LICENSE del repo.
- El modelo tiene 96 descargas y 0 likes, lo que indica validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5-mtp
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5-mtp/blob/main/LICENSE
- Version Hadamard-rotada oQh: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5h-mtp
- Checkpoint de calibracion oQ4e: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Documentacion de Qwen4-35B-A3B: https://docs.qwencloud.com/models/qwen4-35b-a3b
- Comparativa Qwen4-35B-A3B vs Qwen3.8-27B: https://is4.ai/blog/our-blog-1/qwen4-35b-a3b-vs-qwen3-8-27b-706
