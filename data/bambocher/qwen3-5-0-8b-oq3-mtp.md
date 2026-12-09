# bambocher/Qwen3.5-0.8B-oQ3-mtp

## Resumen

Qwen3.5-0.8B-oQ3-mtp es una cuantizacion mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher y generada con la herramienta oQ de oMLX (version 0.7.3). El checkpoint resultante pesa 0.578 GB y emplea cuantizacion afín de precision mixta con un promedio efectivo de 5.293 bits por peso, combinando capas en 3, 4, 5, 6 y 8 bits junto con un 11.8 % de pesos mantenidos en BF16. El objetivo es ofrecer una version compacta y ejecutable en Apple Silicon mediante MLX, reduciendo el espacio en disco y la memoria necesaria frente al modelo original en BF16.

El modelo conserva la estructura multimodal del original: incluye un componente de lenguaje de 0.752B parametros, un modulo de vision de 0.101B y una cabeza MTP (multi-token prediction) de 0.020B, sumando 873.438.784 parametros. La presencia de la cabeza MTP sugiere soporte para decodificacion especulativa o prediccion de multiples tokens, una tecnica orientada a mejorar el throughput de inferencia.

La relevancia de esta publicacion es practica: permite probar un modelo de la familia Qwen3.5 en hardware de consumo Apple con un footprint inferior a 1 GB, a costa de una perdida de precision no cuantificada por el autor. No obstante, la informacion publicada es muy limitada: no se documentan licencia, idiomas, benchmarks ni detalles del proceso de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP; cuantizacion afín por grupos |
| Parametros totales | 873.438.784 (0.873B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 3, 4, 5, 6 y 8 bits afín (grupo 64) + BF16; promedio efectivo 5.293 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 1.2 GB (checkpoint 0.578 GB) |
| Componentes | Lenguaje 0.752B, vision 0.101B, cabeza MTP 0.020B |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen3.5-0.8B, no un modelo entrenado desde cero. La arquitectura subyacente es la de Qwen3.5, un transformer multimodal que integra un codificador de vision (0.101B parametros) junto al modelo de lenguaje, mas una cabeza MTP de 0.020B que habilita la prediccion de varios tokens por paso, util para decodificacion especulativa.

La cuantizacion se realizo con oQ (oMLX v0.7.3) en precision mixta: el 69.33 % de los pesos logicos (0.606B) se almacena en 3 bits, el 10.91 % en 5 bits, el 7.02 % en 4 bits, el 0.91 % en 6 bits y el 11.82 % (0.103B) se mantiene en BF16. Todos los grupos usan tamano 64. No se documentan los datos de calibracion, el dataset de entrenamiento original, ni si hubo RLHF o DPO. La model card solo indica que fue re-cuantizado el 2026-11-01 y recomienda volver a descargar copias anteriores.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-0.8B, aunque mermadas por la cuantizacion agresiva a 3 bits en la mayor parte de los pesos.
- Procesamiento de vision: el modulo de vision de 0.101B se conserva, por lo que el modelo mantiene capacidad de entrada de imagenes, supeditada a la fidelidad de la cuantizacion.
- Prediccion multi-token: la cabeza MTP permite generar varios tokens candidatos por paso, habilitando decodificacion especulativa si el runtime MLX lo soporta.
- Tool calling y function calling: no documentado en la model card; depende de las capacidades del modelo base.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking: no documentado.

## Casos de uso

- Prototipado rapido en Mac: permite cargar un modelo de la familia Qwen3.5 con vision en un Mac con Apple Silicon usando MLX, con un checkpoint de 0.578 GB que cabe holgadamente en memoria unificada.
- Pruebas de pipelines multimodales en local: util para validar integraciones de imagen-texto antes de escalar a variantes mayores o sin cuantizar.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite experimentar con generacion multi-token en entornos MLX y medir aceleraciones de throughput.
- Educacion e investigacion de cuantizacion: sirve como caso de estudio de precision mixta (3-8 bits) y su impacto en calidad frente al BF16.
- Asistentes de texto ligeros en dispositivos: para tareas de resumen o clasificacion de baja exigencia donde el footprint importa mas que la precision.
- Benchmarking de herramientas de cuantizacion: comparar oQ/oMLX frente a otras tecnicas (GPTQ, AWQ, GGUF) sobre el mismo modelo base.
- Inferencia en entornos con memoria limitada: escenarios donde un modelo de 0.8B en BF16 no cabria junto al resto del stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 0.578 GB; con overhead de runtime MLX, se estima un uso de memoria unificado de entre 1 y 2 GB, aunque no se documenta oficialmente.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no es compatible de forma nativa con CUDA sin conversion.
- GPU de consumo: cabe en cualquier Mac con Apple Silicon; en el ecosistema NVIDIA requeriria conversion a otro formato (no incluida).
- Opciones de despliegue: MLX y oMLX; no se distribuyen pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ3-mtp | 0.873B | no disponible | Mixta 3-8 bits + BF16 (5.293 bits/peso) | no disponible | MLX (Hugging Face) |
| Qwen3.5-0.8B (base) | 0.873B | no disponible | BF16 | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF/GPTQ/AWQ) | 0.873B | no disponible | 4-8 bits | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Cuantizacion agresiva: el 69.33 % de los pesos esta en 3 bits, lo que puede degradar de forma notable la coherencia, el razonamiento y la fidelidad multimodal frente al modelo base.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3.5-0.8B antes de cualquier despliegue.
- Idiomas no documentados: no se puede garantizar soporte multilingue ni la calidad por idioma.
- Riesgo de alucinacion: inherente a modelos de 0.8B y acentuado por la cuantizacion; no apto para tareas que requieran alta fiabilidad factual sin verificacion.
- Ecosistema restringido: los pesos son MLX, por lo que no se ejecutan directamente en vLLM, TGI, llama.cpp u Ollama.
- Sin benchmarks: no hay evidencia publicada de la perdida de calidad respecto al BF16.
- Repositorio de bajo uso: 20 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.
- Fecha de actualizacion: la model card indica re-cuantizacion el 2026-11-01; versiones anteriores pueden diferir y conviene verificar el hash.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ3-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
