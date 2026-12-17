# flintglass/Gemma-4-26B-A4B-PrismK8s-GGUF

## Resumen

`Gemma-4-26B-A4B-PrismK8s-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismK8s`, un fine-tuning de Gemma 4 con arquitectura MoE (Mixture of Experts) y 26.000 millones de parametros totales, de los cuales aproximadamente 4.000 millones estan activos por token (de ahi la nomenclatura A4B). Lo publica el usuario `flintglass` y esta especializado en generacion de manifiestos de Kubernetes, configuracion YAML y tareas de DevOps, entrenado sobre el corpus `flintglass/PrismK8s-Hard-Corpus`.

El modelo resuelve un problema concreto: la generacion fiable de configuracion de infraestructura Kubernetes con cumplimiento de politicas de seguridad (Pod Security), un dominio donde los modelos generalistas suelen producir YAML sintacticamente valido pero semanticamente incorrecto. El autor reporta un 99,60 % de All-Pass@1 en el corpus de evaluacion, con un 100,00 % en Pod Security, lo que supone una mejora de 7,80 puntos respecto al modelo base.

La relevancia practica de esta publicacion radica en que ofrece una unica cuantizacion Q4_K_M de 15,64 GB bajo licencia Apache-2.0, ejecutable con llama.cpp y Ollama, lo que permite desplegar el modelo en hardware de consumo o en un nodo de cluster sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun la nomenclatura A4B del modelo base |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 15,64 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de la familia Gemma 4 en su variante MoE de 26B con 4B activos, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. Sobre esa base, el autor ha realizado un fine-tuning especializado en Kubernetes y DevOps utilizando el dataset `flintglass/PrismK8s-Hard-Corpus`, un corpus orientado a casos dificiles de generacion de manifiestos y cumplimiento de Pod Security.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia arquitectura MoE heredada del modelo base. La cuantizacion publicada es Q4_K_M, un esquema de cuantizacion de 4 bits con mezcla de precision (K-quants) que equilibra tamano y calidad de inferencia.

## Capacidades

- Generacion de texto especializada en manifiestos de Kubernetes, ficheros YAML y configuracion de infraestructura.
- Razonamiento sobre politicas de seguridad de pods (Pod Security), con un 100,00 % reportado en esa metrica del corpus de evaluacion.
- Generacion de codigo y configuracion en el dominio DevOps (tags: kubernetes, k8s, devops, yaml).
- Conversacion multi-turno (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los metadatos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de CI/CD: el modelo puede producir YAML de despliegues, servicios y configuraciones de pods a partir de una descripcion en lenguaje natural, integrándose en un paso de validacion previo al `kubectl apply`.
- Auditoria de cumplimiento de Pod Security: dado un manifiesto existente, el modelo puede revisar y corregir configuraciones para satisfacer las politicas de seguridad de pods, aprovechando su 100,00 % reportado en esa metrica.
- Asistente de operaciones en un cluster: integrado via Ollama o llama.cpp en un chatbot interno, responde consultas sobre configuracion de recursos, probes, securityContext y limites, con la ventaja de ejecutarse en local sin enviar datos de infraestructura a terceros.
- Generacion de Helm charts y plantillas de configuracion: el modelo puede redactar valores y plantillas YAML coherentes con las convenciones del dominio, reduciendo el trabajo manual de parametrizacion.
- Migracion y refactorizacion de configuracion: conversion de manifiestos entre versiones de API o adaptacion de despliegues a nuevas politicas de seguridad, tarea donde un modelo afinado en el dominio comete menos errores semanticos que uno generalista.
- Despliegue en el propio cluster como servicio de inferencia: al caber en 15,64 GB en Q4_K_M, puede ejecutarse en un nodo con GPU de consumo o incluso en CPU, sirviendo como microservicio interno de generacion de configuracion.
- Formacion y documentacion tecnica: generacion de ejemplos comentados de manifiestos y explicaciones de directivas YAML para equipos de plataforma.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el autor en la model card:

| Metrica | Resultado | Comparacion |
|---|---|---|
| All-Pass@1 (PrismK8s-Hard-Corpus) | 99,60 % | +7,80 puntos vs. modelo base |
| Pod Security (PrismK8s-Hard-Corpus) | 100,00 % | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en Q4_K_M (el fichero pesa 15,64 GB), mas overhead de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecucion comoda con contexto amplio; A100/H100 no son necesarias dada la cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 3090, RTX A6000). En tarjetas de 12 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismK8s-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismK8s-GGUF | 25,2 B totales / ~4 B activos | no disponible | Kubernetes / DevOps | Apache-2.0 | GGUF |
| Gemma-4-26B-A4B (base) | 25,2 B totales / ~4 B activos | no disponible | Generalista | Apache-2.0 (heredada) | safetensors |
| flintglass/Gemma-4-26B-A4B-PrismK8s | 25,2 B totales / ~4 B activos | no disponible | Kubernetes / DevOps | Apache-2.0 | safetensors |

La comparativa se limita al modelo base y su version sin cuantizar, ya que no se dispone de informacion sobre otros modelos especializados en Kubernetes de tamano comparable. La diferencia clave frente al base es la mejora de 7,80 puntos en All-Pass@1 sobre el corpus de evaluacion; frente a la version sin cuantizar, el GGUF reduce el peso a 15,64 GB a costa de la perdida de precision inherente a Q4_K_M.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo esta entrenado exclusivamente en ingles y en un dominio tecnico muy acotado.
- Riesgo de alucinacion: elevado fuera del dominio de Kubernetes y DevOps; no debe usarse como modelo generalista.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en safetensors; el rendimiento reportado (99,60 %) corresponde al modelo base PrismK8s, no necesariamente a la version cuantizada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- El modelo tiene fecha de creacion 2026-12-16 en los metadatos del Hub; conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en produccion.
- No se documentan resultados de benchmarks fuera del corpus propio del autor, lo que impide comparar su calidad con modelos generalistas en tareas estandar.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismK8s-GGUF
- Modelo base (safetensors): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismK8s
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
