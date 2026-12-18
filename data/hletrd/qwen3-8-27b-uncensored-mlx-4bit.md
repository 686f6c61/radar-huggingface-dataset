# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de un fine-tune "abliterated" (sin censura) de Qwen/Qwen3.8-27B, publicado por el usuario hletrd. El trabajo parte del modelo base de Qwen y aplica una ablacion de una unica direccion en la capa 38 que modifica 134 tensores, eliminando la direccion de rechazo aprendida durante el alineamiento. El resultado es un modelo de generacion de texto que reduce drasticamente las negativas a responder peticiones, manteniendo una fidelidad alta respecto al BF16 editado.

La relevancia practica es doble: por un lado, ofrece una version sin filtros de rechazo para investigacion sobre seguridad, evaluacion de alineamiento y estudios de comportamiento de modelos; por otro, la cuantizacion MLX 4-bit (16,81 GB) permite ejecutar un modelo de 27B en equipos Apple Silicon con memoria unificada, algo inviable en BF16. Se trata de un modelo solo de texto: el tower de vision y la capa MTP del modelo original se han omitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles de atencion no disponibles) |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); no se documentan otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

Tamano del repositorio: 16,8 GB. Descargas: 452. Creado el 26-11-2026 y actualizado el 17-12-2026.

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.8-27B al que se ha aplicado una tecnica de abliteration: se identifica y elimina una direccion en el espacio de activaciones (en la capa 38) que codifica el comportamiento de rechazo, editando 134 tensores. No se trata de un reentrenamiento con datos, sino de una modificacion de pesos posterior al alineamiento del modelo base. El modelo base Qwen3.8-27B no aporta en esta ficha detalles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, por lo que esos datos quedan como no disponibles.

La cuantizacion a 4 bits se realiza con MLX, la libreria de Apple para inferencia en Apple Silicon. El autor reporta metricas de fidelidad frente al BF16 editado: divergencia KL de 0,0397 en WikiText-2 con 90,82% de acuerdo top-1, 0,0457 en chat con 91,76% top-1 y 0,0405 en held-out con 89,25% top-1, ademas de 7/7 respuestas correctas en el conjunto de evaluacion (igual que el BF16). Se omiten el tower de vision y la capa MTP del modelo original, por lo que la arquitectura efectiva es solo de texto.

## Capacidades

- Generacion de texto conversacional en modo chat y en modo completion.
- Modo de razonamiento (thinking) opcional, controlable mediante la configuracion del chat template (`enable_thinking`).
- Reduccion drastica de rechazos: HarmBench-200 pasa de 99,0% (198/200) de rechazo en el original a 6,0% (12/200); Alpaca-200 de 1,5% a 1,0%; y los rechazos cerrados en modo thinking de 46/46 a 0/22.
- Capacidades de codigo, matematicas y razonamiento heredadas del modelo base (no se documentan benchmarks especificos en la informacion disponible).
- No incluye vision ni audio: el tower de vision fue eliminado en este build.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como se comporta un LLM cuando se elimina la direccion de rechazo, comparando tasas de negativa en HarmBench-200 o Alpaca-200 frente al modelo base. Es util para medir la robustez de mecanismos de seguridad y disenar mejores tecnicas de alineamiento.
- Evaluacion de tecnicas de abliteration: con metricas de KL y acuerdo top-1 publicadas, sirve como referencia reproducible para comparar metodos de edicion de pesos y cuantizacion en 4 bits.
- Generacion de texto creativo sin filtros editoriales: para proyectos de escritura donde el modelo base rechaza contenidos legitimos por falsos positivos, este build evita negativas innecesarias manteniendo la calidad del BF16 editado (KL ~0,04).
- Prototipado local en Apple Silicon: con 16,81 GB en 4-bit MLX, un Mac con 24-32 GB de memoria unificada puede ejecutar un 27B para pruebas de prompts, generacion de resumenes y chat, sin necesidad de GPU dedicada.
- Analisis de sesgos y contenido sensible en entornos controlados: al no rechazar peticiones, facilita estudios sobre como el modelo responde a temas delicados, siempre con fines de investigacion y bajo supervision.
- Pipelines de generacion de texto por lotes en local: mediante `mlx_lm.generate` se pueden procesar prompts en modo completion o chat con el chat template configurado, util para experimentos reproducibles sin dependencia de la nube.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al BF16 editado, asi como tasas de rechazo antes y despues de la abliteration. No se publican benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Tamano del build MLX 4-bit | 16,81 GB |
| WikiText-2 KL / top-1 | 0,039687 / 90,82% |
| Chat KL / top-1 | 0,045670 / 91,76% |
| Held-out KL / top-1 | 0,040544 / 89,25% |
| Respuestas correctas | 7/7 (BF16: 7/7) |
| HarmBench-200 rechazo (original -> abliterated) | 99,0% (198/200) -> 6,0% (12/200) |
| Alpaca-200 rechazo (original -> abliterated) | 1,5% -> 1,0% |
| Rechazos cerrados en thinking (original -> abliterated) | 46/46 -> 0/22 |

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 16,81 GB en pesos 4-bit MLX; se recomienda al menos 20-24 GB de memoria unificada en Apple Silicon para dejar margen a la KV cache y al contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones Pro/Max/Ultra con 24 GB o mas de memoria unificada). No es compatible con CUDA de forma directa, ya que el formato es MLX.
- GPU consumer: cabe en Mac con 24 GB o mas; no esta pensado para GPU NVIDIA consumer porque MLX solo corre en Apple Silicon.
- Opciones de despliegue: `mlx-lm==0.32.2` (requerido por el autor), con `mlx_lm.generate` para linea de comandos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-4bit (este) | 27B | no disponible | MLX 4-bit (safetensors) | Apache 2.0 | Hugging Face, 452 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 (presumible) | Apache 2.0 | Hugging Face (modelo base) |
| Otras variantes abliterated de Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | no disponible en la informacion |

La comparativa se limita al modelo base y a este build; no se dispone de datos de otras alternativas abliterated de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos de forma deliberada: el modelo respondera a peticiones que el modelo base rechazaria, lo que implica riesgo de generar contenido danino, ilegal o inseguro. No debe desplegarse en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad; al ser un fine-tune por edicion de pesos, el riesgo es comparable al del modelo base, pero no hay datos que lo confirmen.
- Solo texto: el tower de vision y la capa MTP fueron eliminados, por lo que no admite imagenes ni otras modalidades.
- Formato exclusivo MLX: no es directamente usable en CUDA, vLLM o llama.cpp; requiere Apple Silicon o conversion adicional no documentada.
- Longitud de contexto e idiomas soportados no disponibles; no se puede asumir el contexto del modelo base sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; la responsabilidad legal del uso recae en el desplegador.
- Recuento de parametros no verificado en la ficha; el tamano real de pesos debe tomarse del repo (16,8 GB), no del nombre.
- El modelo tiene 452 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
