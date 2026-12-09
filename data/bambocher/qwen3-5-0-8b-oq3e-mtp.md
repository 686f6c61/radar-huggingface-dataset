# bambocher/Qwen3.5-0.8B-oQ3e-mtp

## Resumen

Qwen3.5-0.8B-oQ3e-mtp es una cuantizacion mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado: el autor ha aplicado la herramienta oQ (oMLX v0.7.3) sobre los pesos originales de Qwen para comprimirlos con precision mixta y formato MLX, orientado a ejecucion en hardware Apple Silicon. El checkpoint completo ocupa 0.538 GiB y conserva 873.438.784 parametros logicos.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion poco habitual (oQ) que asigna distintos anchos de bit por tensor segun su sensibilidad, logrando un promedio efectivo de 5.293 bits por peso. Por otro, el modelo incluye componentes que no suelen aparecer en variantes de 0.8B: una torre de vision (0.101B parametros) y una cabeza MTP (multi-token prediction, 0.020B), lo que sugiere que el Qwen3.5 base es un modelo multimodal con decodificacion especulativa integrada.

Es importante senalar que la informacion publicada por el autor es escasa: no hay model card de Qwen3.5-0.8B enlazada, ni datos de entrenamiento, benchmarks, idiomas o licencia. Esta ficha se limita a lo verificable a partir de los metadatos del repositorio y de la model card del cuantizador, marcando explicitamente como "no disponible" todo lo que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con torre de vision y cabeza MTP; detalles no disponibles |
| Parametros totales | 873.438.784 (0.873B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3/4/5/6/8-bit con grupo 64 y BF16; promedio 5.293 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

Desglose de almacenamiento por componente (datos del autor):

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 0.752B | 0.337 GiB |
| Vision | 0.101B | 0.187 GiB |
| Cabeza MTP | 0.020B | 0.014 GiB |
| Total | 0.873B | 0.538 GiB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del Qwen3.5-0.8B original: la model card del cuantizador no la describe y no se enlaza documentacion del modelo base. Lo unico deducible de los metadatos es que el checkpoint contiene tres bloques funcionales: un modelo de lenguaje de 0.752B parametros, una torre de vision de 0.101B y una cabeza MTP de 0.020B. La presencia de vision confirma que el modelo base es multimodal, y la cabeza MTP indica soporte de prediccion multi-token, una tecnica de decodificacion especulativa que permite proponer varios tokens por paso y acelerar la generacion.

Sobre el proceso de cuantizacion si hay datos concretos. El autor aplico oQ (oMLX v0.7.3) con precision mixta: el 69.33% de los pesos logicos (0.606B) se almacenan en affine 3-bit con grupo 64 (3.50 bits efectivos), el 11.82% (0.103B) permanece en BF16, y el resto se reparte entre 4, 5, 6 y 8 bits. Esta asignacion no uniforme sugiere que la herramienta preserva en mayor precision las capas o tensores mas sensibles (probablemente embeddings, normas y partes de la torre de vision) y comprime agresivamente el resto. No hay informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni proceso de alineamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas de la familia Qwen3.5, no verificadas en este checkpoint.
- Procesamiento de vision: el checkpoint incluye una torre de vision de 0.101B parametros, por lo que el modelo base es multimodal (entrada de imagenes).
- Prediccion multi-token (MTP): cabeza dedicada de 0.020B que habilita decodificacion especulativa para reducir latencia.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado.

## Casos de uso

- Prototipado local en Mac: el checkpoint esta en formato MLX y ocupa 0.538 GiB, por lo que se puede cargar en un Mac con Apple Silicon para experimentar con un modelo multimodal pequeno sin depender de la nube.
- Pruebas de cuantizacion: util como caso de estudio de oQ y de precision mixta, comparando la calidad frente al Qwen3.5-0.8B original en tareas controladas.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir el impacto de la prediccion multi-token en throughput y latencia sobre hardware Apple.
- Aplicaciones de vision ligera: clasificacion o descripcion de imagenes en entornos con recursos muy limitados, siempre que se valide la calidad tras la cuantizacion.
- Educacion e investigacion: modelo de bajo coste para demostrar tecnicas de compresion y despliegue en dispositivos de consumo.
- Filtrado o preprocesado en pipelines: dado su tamano reducido, puede actuar como primer filtro (por ejemplo, clasificar o resumir entradas) antes de pasar a un modelo mayor.
- Desarrollo de apps macOS/iOS: integracion via MLX en aplicaciones nativas de Apple que requieran inferencia local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el checkpoint ocupa 0.538 GiB en disco; en ejecucion se debe sumar el overhead de MLX (buffers, cache KV), por lo que conviene reservar al menos 1.5-2 GB de memoria unificada.
- Hardware recomendado: equipos Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra), dado que el formato es MLX. No es directamente compatible con CUDA sin conversion.
- GPU consumer: cabe holgadamente en cualquier Mac con 8 GB o mas de memoria unificada. En GPUs NVIDIA requeriria conversion de formato (no incluida en el repo).
- Opciones de despliegue: MLX (libreria nativa), mlx-lm y herramientas del ecosistema oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La cabeza MTP deberia reducir la latencia en decodificacion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ3e-mtp (este) | 0.873B | no disponible | MLX safetensors, 5.293 bits/peso | no disponible | Cuantizacion mixta con vision y MTP |
| Qwen3.5-0.8B (original) | ~0.8B (inferido) | no disponible | safetensors | no disponible | Modelo base sin cuantizar; no enlazado en la informacion |
| Otros modelos ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificables |

No hay informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 3-bit en el 69% de los pesos puede degradar la calidad respecto al modelo original; no hay evaluaciones publicadas que lo cuantifiquen.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido. Se debe consultar la licencia del Qwen3.5-0.8B original antes de cualquier despliegue en produccion.
- El autor advirtio de una recuantizacion el 2026-11-01; copias anteriores pueden diferir. Verificar la fecha de descarga.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la compresion agresiva.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento correcto en castellano.
- Formato MLX: no es portable directamente a CUDA/ROCm sin conversion, lo que limita el despliegue a hardware Apple.
- Repositorio con muy poca traccion (30 descargas, 0 likes) y sin model card del modelo base: menor garantia de mantenimiento y soporte.
- No se confirma soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ3e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
