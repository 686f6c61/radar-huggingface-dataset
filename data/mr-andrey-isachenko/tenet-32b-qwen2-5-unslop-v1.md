# mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un ajuste fino del modelo Qwen/Qwen2.5-32B-Instruct desarrollado por el autor independiente mr-andrey-isachenko dentro del proyecto Tenet-Lab. El modelo parte de la arquitectura transformer densa de Qwen2.5 de 32 000 millones de parametros y aplica un proceso de "de-refusal" y "de-slop" quirurgico mediante una herramienta propia denominada Lancet, seguido de un entrenamiento GRPO con compuertas (gated unslop GRPO) y una exportacion final en FP8 (E4M3) lista para proveedores de inferencia.

El objetivo declarado es reducir el tono de rechazo y las respuestas genericas o repetitivas (slop) tipicas de los modelos alineados, manteniendo capacidades de instruccion, uso de herramientas y generacion de codigo. El autor publica el checkpoint sin codigo personalizado ni `trust_remote_code`, de modo que se puede cargar directamente en vLLM, en proveedores de OpenRouter, en GGUF y en MLX.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: ajustes finos orientados a agentes y tool calling sobre bases consolidadas, publicacion de pesos en FP8 para abaratar el despliegue en produccion y un ecosistema de cuantizaciones GGUF oficiales pensado para equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de la base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF en el repo complementario con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), FP8; GGUF en repositorio complementario |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-32B-Instruct, un transformer denso con atencion por ventanas y RoPE sobre el que el autor aplica la canalizacion Lancet: una receta de edicion quirurgica de subespacios orientada a eliminar comportamientos de rechazo y patrones de slop sin reentrenar la totalidad de la red. Sobre esa base se aplica un entrenamiento GRPO con compuertas ("gated unslop GRPO") que refuerza respuestas directas y penaliza rechazos innecesarios y texto de relleno. El resultado se exporta a FP8 (E4M3) para su uso directo en vLLM y proveedores compatibles.

Los conjuntos de datos declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento con pares de contraste, evaluacion tipo arena de estilo y tareas de razonamiento SQL sobre incidentes. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El autor advierte que las cuantizaciones uniformes de terceros degradan la ortogonalidad del subespacio Lancet y recomienda usar los GGUF oficiales protegidos por CKA.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Instrucciones estrictas: obtiene 0,75 de precision estricta a nivel de prompt en IFEval.
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso de agentes.
- Generacion de codigo y tareas de SQL sobre incidentes (dataset Tenet-Incident-SQL-RLVR).
- Reduccion de rechazos y de slop: tasa de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop.
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Compatibilidad con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo (heredado de Qwen2.5) y, gracias a la reduccion de rechazos, responder a consultas legitimas que otros modelos alineados derivarian a un humano sin necesidad.
- Generacion de codigo en produccion: con soporte de tool calling y pesos FP8, se integra en pipelines de CI/CD para autocompletar, revisar parches o generar pruebas, con un coste de VRAM inferior al de un checkpoint BF16 equivalente.
- Agentes autonomos de operaciones: su entrenamiento en razonamiento multi-paso y en el dataset Tenet-Incident-SQL-RLVR lo hace adecuado para agentes que diagnostican incidentes y redactan consultas SQL correctivas.
- Asistentes de escritura creativa: la tasa nula de slop y rechazo en EQ-Bench indica que puede generar ficcion y prosa sin caer en formulas repetitivas ni en evasivas, util para herramientas de redaccion.
- Despliegue en proveedores gestionados: al no requerir `trust_remote_code` ni `auto_map`, se puede publicar directamente en OpenRouter o en endpoints compatibles con vLLM sin adaptadores.
- Evaluacion de instrucciones estrictas: con 0,84 de precision estricta a nivel de instruccion en IFEval, sirve para tareas que exigen seguir formatos, restricciones y plantillas al pie de la letra.
- Prototipado en hardware de consumo: los GGUF oficiales (Q4_K_M, Q5_K_M, etc.) permiten ejecutar el modelo en estaciones con GPU de 24 GB o en Mac con memoria unificada suficiente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Precision estricta a nivel de prompt | 0,75 |
| IFEval | Precision estricta a nivel de instruccion | 0,84127 |
| GSM8K | CoT estricto | 0,225 |
| GSM8K | Precision matematica | 0,225 |
| GSM8K | Extraccion flexible | 0,675 |
| EQ-Bench Creative Writing & Slop | Tasa de slop y rechazo | 0,0 |

El rendimiento en GSM8K es notablemente bajo en la metrica estricta (0,225), aunque la extraccion flexible sube a 0,675, lo que sugiere problemas de formato en la respuesta mas que de razonamiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP8 (E4M3): aproximadamente 33 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 40-48 GB para contexto moderado.
- VRAM estimada en BF16: unos 65 GB solo para pesos, lo que exige GPUs de 80 GB.
- VRAM estimada en GGUF: Q4_K_M alrededor de 19-20 GB, Q5_K_M alrededor de 23 GB, Q6_K alrededor de 27 GB y Q8_0 alrededor de 35 GB.
- GPUs recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para FP8; RTX 4090 24 GB o RTX 3090 24 GB para GGUF Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y Apple Silicon con memoria unificada de 32 GB o mas usando los GGUF oficiales.
- Opciones de despliegue: vLLM (recomendado para FP8), llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, MLX y proveedores compatibles con OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 | 32,8 B | no disponible | Apache 2.0 | safetensors FP8, GGUF | Ajuste de-refusal y de-slop sobre Qwen2.5-32B-Instruct |
| Qwen/Qwen2.5-32B-Instruct | 32,8 B | 32 768 tokens (segun la base original) | Apache 2.0 | safetensors, GGUF | Modelo base, alineado de forma estandar, mas conservador en rechazos |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32,8 B | 32 768 tokens (segun la base original) | Apache 2.0 | safetensors, GGUF | Variante especializada en codigo, sin el trabajo de de-slop |
| Mistral-Small-24B-Instruct | 24 B | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa europea de menor tamano, sin ajuste de de-refusal |

La comparativa con benchmarks independientes no esta disponible en la informacion proporcionada; los unicos datos son los declarados por el autor.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en GSM8K es bajo en la metrica estricta (0,225), lo que desaconseja su uso para matematicas de precision sin post-procesado.
- El proceso de de-refusal puede aumentar el riesgo de generar contenido que la base original rechazaria; es necesario evaluar salvaguardas antes de un despliegue publico.
- Solo se declaran idiomas en, zh y ru; el castellano no figura en la model card, aunque la base Qwen2.5 tiene cobertura multilingue amplia.
- La longitud de contexto no se especifica en la ficha; conviene verificar la configuracion de la base antes de asumir 32 768 tokens.
- El autor advierte que las cuantizaciones uniformes de terceros degradan la ortogonalidad del subespacio Lancet; se recomienda usar los GGUF oficiales.
- La licencia Apache 2.0 permite uso comercial, pero el autor comercializa un "AppSec Pro Pack" y servicios asociados, lo que no restringe la licencia del modelo pero conviene tener en cuenta.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1)
- [Repositorio GGUF oficial](https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF)
- [Modelo base Qwen2.5-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct)
- [GitHub tenet-lab](https://github.com/mrAndreyIsachenko/tenet-lab)
- [Informe tecnico (DOI)](https://doi.org/10.5281/zenodo.24845085)
- [Paper v4 (DOI)](https://doi.org/10.5281/zenodo.24945467)
- [Sitio web tenet-lab.org](https://tenet-lab.org)
- [Coleccion Tenet v1 en Hugging Face](https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac)
- [Paquete PyPI tenet-lab](https://pypi.org/project/tenet-lab/)
- [Notebook de Colab](https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb)
- [Dataset Tenet-Contrast-TriAnchor](https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor)
- [Dataset Tenet-Unslop-Arena-Bench](https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench)
- [Dataset Tenet-Incident-SQL-RLVR](https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR)
