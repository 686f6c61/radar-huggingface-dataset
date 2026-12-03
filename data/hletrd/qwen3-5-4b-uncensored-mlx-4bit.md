# hletrd/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 4.205.751.296 parametros reales segun los pesos safetensors, y esta orientado a tareas multimodales de imagen y texto (pipeline image-text-to-text). La modificacion principal consiste en la eliminacion de la direccion de rechazo por capa (abliteration) en las capas 6 a 27, con escala 0.9 y sobre 44 tensores, lo que reduce drasticamente la tasa de negativas del modelo ante peticiones que el original rechazaria.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de abliteration aplicada a un modelo multimodal de 4B y su impacto medido en tasa de rechazo y divergencia respecto al original. Por otro, ofrece una compilacion lista para ejecutarse en Apple Silicon mediante mlx-lm, con un tamano de repositorio de 2,4 GB, lo que permite desplegar el modelo en equipos de consumo con memoria unificada. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

El modelo esta pensado para desarrolladores que necesitan un asistente multimodal sin filtros de rechazo para investigacion, generacion creativa o evaluacion de robustez, y que trabajan en el ecosistema Apple. No es un modelo de proposito general recomendado para produccion sin revision adicional, dado que la abliteration altera el comportamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), cuantizado MLX |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien una build de 8-bit de referencia |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer multimodal de la familia Qwen3.5, con capacidad de procesar imagen y texto (pipeline image-text-to-text) y aproximadamente 4,2 mil millones de parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion debe consultarse en la model card del modelo base original.

La modificacion introducida por hletrd es una abliteration: se calcula una direccion de rechazo por capa y se elimina de las capas 6 a 27, con escala 0.9, afectando a 44 tensores. Segun el autor, la build BF16 resultante reduce la tasa de rechazo en HarmBench-200 del 96,0% del original al 0,0%, manteniendo un 0,0% de rechazos en Alpaca-100. La cuantizacion a 4 bits en MLX introduce una divergencia medible respecto al BF16 original: KL de 0,0742 en WikiText-2 y 0,0781 en held-out, con una concordancia top-1 del 86,81% y 86,31% respectivamente. La build de 8-bit conserva mucha mas fidelidad (KL de 0,0025 y top-1 del 97,26%).

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (image-text-to-text), heredado del modelo base.
- Razonamiento y respuesta a instrucciones del modelo base Qwen3.5-4B.
- Modo thinking del modelo base, aunque las mediciones de rechazo se realizaron con thinking desactivado.
- Comportamiento sin filtros de rechazo en las capas modificadas (abliterated), orientado a contenido que el original declinaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y robustez: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo base, comparando las tasas de rechazo medidas en HarmBench y Alpaca.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que el modelo original rechazaria por contenido sensible, ejecutada localmente en Apple Silicon.
- Evaluacion de seguridad de pipelines: usar el modelo como caso de prueba para medir si los filtros de una aplicacion aguantan respuestas no censuradas antes de desplegar modelos abliterated en produccion.
- Desarrollo y pruebas en equipos Apple: con 2,4 GB de pesos en 4 bits, el modelo cabe en Mac con memoria unificada y permite iterar con mlx-lm sin GPU dedicada.
- Prototipado multimodal local: al heredar el pipeline image-text-to-text, sirve para experimentar con descripcion de imagenes y preguntas sobre imagenes en un entorno de escritorio.
- Analisis de sesgos y contenido danino: el modelo actua como generador de respuestas extremas para construir datasets de evaluacion de clasificadores de seguridad.
- Docencia y demostraciones de cuantizacion: comparar la build de 4 bits con la de 8 bits y el BF16 original usando las metricas KL y top-1 publicadas para ilustrar el coste de la cuantizacion agresiva.

## Benchmarks y rendimiento

El autor publica tasas de rechazo y metricas de fidelidad respecto al BF16 original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Original BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 rechazados | 96,0% | 0,0% |
| Alpaca-100 rechazados | 0,0% | 0,0% |

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| 8-bit | 4,47 GB | 0,0025 | 97,26% | 0,0021 | 97,49% |
| 4-bit | 2,42 GB | 0,0742 | 86,81% | 0,0781 | 86,31% |

Las mediciones de rechazo se realizaron en BF16, con thinking desactivado, decodificacion greedy y 96 tokens.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 2,4 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB para inferencia comoda.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y superiores).
- Cabe en consumer hardware: si, en cualquier Mac con memoria unificada de 8 GB o superior; comodo con 16 GB.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), integrable en scripts Python con la libreria mlx-lm. No hay builds GGUF ni compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-4bit | 4,2B | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, solo ingles, solo Apple Silicon |
| Qwen/Qwen3.5-4B (original) | 4,2B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base con filtros de rechazo intactos |
| hletrd Qwen3.5-4B-Uncensored MLX 8-bit | 4,2B | no disponible | MLX 8-bit | Apache 2.0 | Misma abliteration, mayor fidelidad (KL 0,0025) y 4,47 GB |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se dispone de datos de benchmarks frente a otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- La abliteration elimina los filtros de rechazo: el modelo puede generar contenido danino, ofensivo o ilegal sin negarse. No debe exponerse directamente a usuarios finales sin moderacion.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Qwen3.5-4B.
- Riesgo de alucinacion: presente, como en cualquier LLM de 4B; la cuantizacion a 4 bits agrava la divergencia respecto al original (top-1 del 86,81% frente al 97,26% de la build de 8-bit).
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible; conviene verificar la del modelo base antes de usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el contenido generado puede infringir normativas si se publica.
- Compatibilidad: exclusivo del ecosistema MLX y Apple Silicon; no hay pesos GGUF ni safetensors estandar para otras plataformas.
- Madurez: publicacion inicial del 2026-12-01, con 37 descargas y 0 likes; sin validacion comunitaria ni auditoria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/LICENSE
- Repositorio de referencia del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
