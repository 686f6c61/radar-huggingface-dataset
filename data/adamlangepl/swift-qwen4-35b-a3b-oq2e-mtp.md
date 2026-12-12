# AdamLangePL/Swift-Qwen4-35B-A3B-oQ2e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ2e-mtp es una version cuantizada del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.038B parametros logicos en el language model y 20.480B adicionales en una tabla de embeddings N-gram, lo que da un total de 56.823B parametros almacenados. La cuantizacion ha sido realizada por el usuario AdamLangePL mediante la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta para reducir el peso del checkpoint a 27.3 GB manteniendo un promedio efectivo de 3.839 bits por peso.

El modelo esta empaquetado en formato MLX, lo que lo orienta a inferencia sobre hardware Apple Silicon (M-series). Incorpora una cabeza MTP (Multi-Token Prediction) de 0.859B parametros y un modulo de vision de 0.447B, lo que sugiere capacidades multimodales ademas de generacion de texto. La nomenclatura "A3B" indica que se trata de una arquitectura MoE con aproximadamente 3B parametros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano total.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion agresiva (2-bit mixto con grupos de 64) aplicada a un MoE de gran tamano; por otro, advierte de que se trata de un artefacto sin licencia declarada, sin idiomas documentados y sin benchmarks publicados, por lo que su evaluacion en produccion exige validacion propia. El checkpoint se publico el 12 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cabeza MTP y modulo de vision; empaquetado MLX |
| Parametros totales | 56.823.261.843 (language model 35.038B + N-gram embedding 20.480B + vision 0.447B + MTP head 0.859B) |
| Parametros activos | aproximadamente 3B por token (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 2-bit grupo 64, affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, N-gram affine 4-bit grupo 32; promedio efectivo 3.839 bits/peso (3.185 sin la tabla N-gram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx); repo de 27.3 GB, 25.398 GiB de tensores |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento del modelo base Qwen4-35B-A3B: no se indica numero de tokens, composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. Lo que si se detalla es la estructura del checkpoint cuantizado. El language model concentra 35.038B parametros logicos almacenados en 13.086 GB, la tabla de embeddings N-gram suma 20.480B parametros en 12.800 GB, el modulo de vision aporta 0.447B en 0.893 GB y la cabeza MTP 0.859B en 0.492 GB.

La innovacion tecnica principal es la cuantizacion de precision mixta de oQ: el 56.688% de los pesos logicos (32.212B) se almacena en affine 2-bit con grupo de 64, mientras que la tabla N-gram (36.042% de los pesos) se mantiene en affine 4-bit con grupo de 32 para preservar calidad en las representaciones de embedding. Solo 0.470B parametros permanecen en BF16. La presencia de una cabeza MTP sugiere soporte de decodificacion especulativa multi-token, y el modulo de vision indica que el modelo base es multimodal. No se dispone de informacion sobre el mecanismo de atencion ni sobre innovaciones adicionales del modelo original.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un modelo de lenguaje de gran escala; las capacidades exactas no estan documentadas en la model card.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447B parametros, lo que indica soporte de entrada de imagenes.
- Prediccion multi-token: la cabeza MTP de 0.859B parametros habilita decodificacion especulativa o generacion de varios tokens por paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Thinking mode u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 27.3 GB permiten ejecutar el modelo en equipos Mac con memoria unificada de 32 GB o superior, algo inviable para el checkpoint original en BF16. Es el caso de uso principal del artefacto.
- Prototipado de aplicaciones multimodales en local: el modulo de vision permite experimentar con tareas de imagen y texto sin depender de APIs externas, util para equipos que trabajan con datos sensibles.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la calidad de la precision mixta oQ (2-bit en la mayoria de pesos) frente al modelo original, midiendo degradacion en tareas concretas.
- Despliegue en estaciones de trabajo con memoria limitada: el checkpoint de 25.398 GiB de tensores cabe en Mac Studio con 32 GB o 64 GB de memoria unificada, habilitando asistentes de codigo o analisis de documentos sin GPU dedicada.
- Generacion especulativa con MTP: la cabeza de prediccion multi-token permite implementar decodificacion especulativa para reducir latencia en entornos MLX, aunque el rendimiento real no esta documentado.
- Investigacion sobre embeddings N-gram: la tabla N-gram de 20.480B parametros en 4-bit es un componente poco habitual que puede estudiarse para entender su impacto en la calidad de recuperacion y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 25.398 GiB de tensores; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y el runtime MLX.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No se documenta soporte para CUDA ni ROCm.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo por el formato MLX; en Apple Silicon, si en equipos con 32 GB o mas de memoria unificada (Mac Studio, MacBook Pro M-Max).
- Opciones de despliegue: runtime MLX (libreria mlx y mlx-lm); la model card menciona oMLX v0.8.6rc1 como herramienta de cuantizacion. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ2e-mtp | 56.823B totales (aprox. 3B activos) | no disponible | MLX safetensors, 2-8 bit mixto | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (modelo base) | 35.038B en language model | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas MLX de 30-70B | no disponible | no disponible | MLX | variable | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparacion cuantitativa fiable. La comparativa con otras alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base, lo que impide confirmar si el uso comercial esta permitido. Es un bloqueante para produccion.
- Cuantizacion agresiva: el 56.688% de los pesos esta en 2-bit, lo que puede degradar la calidad en tareas de razonamiento, matematicas y codigo frente al modelo original. No hay evaluaciones publicadas que cuantifiquen esta perdida.
- Idiomas no documentados: se desconoce que idiomas soporta el modelo base y si la cuantizacion afecta de forma desigual a lenguas con menos representacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni model card detallada no es posible acotar su magnitud.
- Sesgos: no hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no hay versiones GGUF ni safetensors estandar para CUDA.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta; no hay issues ni discusiones que permitan validar el artefacto.
- Cabeza MTP y modulo de vision sin documentacion: se desconoce como activarlos o si el runtime MLX los utiliza por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdamLangePL/Swift-Qwen4-35B-A3B-oQ2e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible
- Demo o espacio de inferencia: no disponible
