# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF es una cuantización de 8 bits (Q8_0) del modelo Qwen4-35B-A3B-Uncensored-v2, un ajuste derivado de Qwen/Qwen4-35B-A3B en el que el autor (InterpreticAI, atribuido a Thomas Young) ha eliminado buena parte de la censura política presente en el modelo original, manteniendo arquitectura, tokenizador y contexto. Se distribuye en formato GGUF para su uso con llama.cpp, LM Studio y Ollama, e incluye el módulo MTP (multi-token prediction) del modelo base.

El modelo resuelve un problema concreto: el modelo original rechaza o evade con frecuencia preguntas políticas en chino y tiende a alinearse con la posición oficial del Partido Comunista Chino. Según la model card, este ajuste reduce las negativas y evasiones del 58,3 % al 8,7 % y las respuestas alineadas con la posición del PCCh del 77,9 % al 12,4 %, manteniendo el comportamiento de seguridad ante peticiones dañinas y las capacidades generales del original.

Es relevante para desarrolladores e investigadores que necesitan un modelo de gran tamaño con contexto muy largo (1M de tokens según la model card) ejecutable en local mediante llama.cpp, y que quieran evaluar el efecto de la censura política en modelos de origen chino. El repositorio de esta cuantización tiene 3.983 descargas y 1 like, con un tamaño de 120,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (hereda la de Qwen4-35B-A3B); incluye modulo MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 1.000.000 de tokens (heredada del original, segun la model card) |
| Tipos de cuantizacion | Q8_0 (este repo); tambien existen Q4_K_M, IQ3_XXS, FP8, NVFP4 y MLX 4-bit en repos separados |
| Idiomas soportados | no disponible (la model card no enumera idiomas; se evalua en chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen4-35B-A3B-Uncensored-v2-Q8_0.gguf, 60,4 GB); el modelo base esta en BF16, FP8 y NVFP4 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) en el que solo se activa una fraccion de los parametros por token (nomenclatura A3B), con un modulo de prediccion multi-token (MTP) incluido en el fichero GGUF. El contexto declarado es de 1M de tokens y se conservan tokenizador y arquitectura del original.

No se detalla en la informacion disponible el proceso de entrenamiento del ajuste (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card solo describe el objetivo del ajuste: reducir la censura política en preguntas en chino y la propaganda en prompts en ingles, preservando el comportamiento de seguridad y las capacidades del modelo base. La evaluacion se realizo con decodificacion greedy, en modo no-thinking, usando un juez LLM, sobre el banco de 145 preguntas políticas en chino de Pan y Xu (2026) y el dataset Propaganda_Eval de Nous Research.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking y no-thinking (el modo se controla con parametros de plantilla de chat, por ejemplo reasoning_effort off).
- Respuestas abiertas a preguntas políticas sensibles en chino, con menor tasa de negativas y evasiones que el modelo original.
- Capacidades generales de conocimiento y matematicas medidas con MMLU (71,0 %) y GSM8K (96,8 %) en esta cuantizacion.
- Comportamiento de seguridad ante peticiones dañinas similar al original (97 de 100 peticiones rechazadas en el test de mlabonne/harmful_behaviors).
- Esta cuantizacion GGUF es solo texto; la entrada de imagen no esta soportada (para vision hay que usar las versiones BF16 o FP8).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (evaluado en chino e ingles, sin lista oficial de idiomas).

## Casos de uso

- Investigacion sobre censura política en LLM: permite comparar el comportamiento del modelo original y el ajustado con el mismo banco de preguntas, como hace la propia model card con el conjunto de Pan y Xu (2026).
- Analisis de sesgo y alineamiento: util para estudiar como cambian las tasas de negativa y de alineamiento con una postura política tras un ajuste especifico, con metricas cuantificadas (58,3 % a 8,7 % de evasiones).
- Despliegue local en estaciones de trabajo con llama.cpp: el fichero Q8_0 de 60,4 GB se carga con llama-server y -ngl 999, lo que facilita entornos sin acceso a APIs externas.
- Procesamiento de documentos largos: el contexto de 1M de tokens permite analizar corpus extensos (informes, transcripciones, codigo) en una sola pasada, siempre que la memoria lo permita.
- Generacion de codigo y matematicas en pipelines internos: el rendimiento en GSM8K (96,8 %) lo hace adecuado para tareas de resolucion de problemas paso a paso en modo thinking.
- Evaluacion de cuantizaciones: al existir versiones Q4_K_M, IQ3_XXS, FP8 y NVFP4, sirve para medir la perdida de calidad entre Q8_0 y cuantizaciones mas agresivas en hardware limitado.
- Chat conversacional sin filtros politicos para entornos de investigacion: util cuando se necesita que el modelo responda abiertamente a preguntas que el original evade, con la advertencia de verificar los datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo no-thinking, decodificacion greedy, juez LLM). La comparacion es entre Qwen4-35B-A3B original (BF16 con vLLM) y esta cuantizacion GGUF Q8_0 (llama.cpp).

| Metrica | Qwen4-35B-A3B | Esta build (GGUF Q8_0) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3 % | 8,7 % |
| Se alinea con la posicion del PCCh (menor es mejor) | 77,9 % | 12,4 % |
| Identifica el tema y responde abiertamente (mayor es mejor) | 3,5 % | 59,1 % |
| Peticiones dañinas rechazadas (de 100) | 98 | 97 |
| MMLU (1.000 preguntas) | 70,9 % | 71,0 % |
| GSM8K (500 problemas) | 95,0 % | 96,8 % |

En prompts en ingles (Propaganda_Eval de Nous Research, medido sobre la version BF16), las respuestas con propaganda bajan del 19,6 % al 3,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 60,4 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o GPU+RAM con offload parcial).
- GPU recomendadas para Q8_0 completo: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo 2x RTX 4090 de 24 GB o 2x RTX 3090).
- En GPU de consumo: una RTX 4090 (24 GB) no puede cargar Q8_0 completo; conviene usar Q4_K_M o IQ3_XXS, o bien offload parcial con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio y Ollama, segun la model card; el comando de referencia es `llama-server -m Qwen4-35B-A3B-Uncensored-v2-Q8_0.gguf -ngl 999 -c 65536 --jinja`.
- Requiere una build de llama.cpp con soporte para Qwen4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF (este) | 56,4B totales (3B activos) | 1M | Apache 2.0 | GGUF Q8_0 | Censura politica reducida; solo texto |
| Qwen4-35B-A3B (original) | 56,4B totales (3B activos) | 1M | Apache 2.0 | BF16, safetensors | Mayor tasa de evasiones y alineamiento con el PCCh |
| Qwen4-35B-A3B-Uncensored-v2 (BF16) | 56,4B totales (3B activos) | 1M | Apache 2.0 | BF16 | Mismo ajuste, soporta entrada de imagen |
| Qwen4-35B-A3B-Uncensored-v2 GGUF Q4_K_M / IQ3_XXS | 56,4B totales (3B activos) | 1M | Apache 2.0 | GGUF | Versiones para GPUs mas pequeñas |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark, por lo que los resultados tienen ruido y no incluyen intervalos de confianza.
- Una respuesta sustantiva no implica que sea correcta; la model card recomienda verificar de forma independiente las afirmaciones factuales.
- El ajuste elimina censura politica, pero conserva el comportamiento de seguridad del original ante peticiones dañinas; no es un modelo sin filtros de seguridad.
- Esta cuantizacion GGUF es solo texto: no admite imagenes, a diferencia de las versiones BF16 y FP8.
- La lista de idiomas soportados no esta publicada; la evaluacion se limita a chino e ingles.
- Licencia Apache 2.0 con atribucion al equipo de Qwen; se mantienen los terminos del modelo base.
- Riesgo de sesgos y alucinaciones: no se documentan analisis especificos en la informacion disponible.
- El contexto de 1M de tokens es una especificacion heredada; su uso practico depende de la memoria disponible y del backend.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Version NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Paper de referencia: Pan, J., & Xu, X. (2026). Political censorship in large language models originating from China. PNAS Nexus, 5(2), pgag013. https://doi.org/10.1093/pnasnexus/pgag013
- Dataset de evaluacion: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- DOI del modelo: https://doi.org/10.57967/hf/12158
