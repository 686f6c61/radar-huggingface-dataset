# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-fp16-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chimpanzeetaxidriver. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.038B parametros en el modelo de lenguaje (activa aproximadamente 3B por token segun la nomenclatura A3B) y 20.480B parametros adicionales en una tabla de embeddings N-gram, lo que eleva el total del checkpoint a 56.823B parametros. Incluye ademas una torre de vision de 0.447B y una cabeza MTP (multi-token prediction) de 0.859B.

La version publicada aplica cuantizacion de precision mixta con la herramienta oQ (oMLX v0.8.5), logrando un promedio efectivo de 6.019 bits por peso sobre el checkpoint completo. La mayor parte de los pesos del transformer se almacena en affine 5-bit con grupo de 64, mientras que la tabla N-gram usa affine 5-bit con grupo de 32 y la torre de vision se mantiene en FP32. El resultado es un repositorio de 42.8 GB en formato MLX, disenado para inferencia en Apple Silicon.

Es relevante porque demuestra una estrategia de cuantizacion selectiva por componente (manteniendo vision en alta precision, comprimiendo agresivamente el backbone y tratando de forma diferenciada la tabla N-gram), y porque el pipeline image-text-to-text indica capacidades multimodales. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo requiere Trust Remote Code por incluir codigo Python propio para tokenizer y chat template.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP; pesos en formato MLX |
| Parametros totales | 56.823.261.843 (56.823B) |
| Parametros activos | Aproximadamente 3B por token (nomenclatura A3B); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128 y 64, FP16, FP32, N-gram affine 5-bit grupo 32; promedio 6.019 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

Desglose de almacenamiento por componente:

| Componente | Parametros logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35.038B | 24.993 GB / 23.276 GiB |
| Embedding N-gram | 20.480B | 15.360 GB / 14.305 GiB |
| Vision | 0.447B | 1.786 GB / 1.664 GiB |
| Cabeza MTP | 0.859B | 0.611 GB / 0.569 GiB |
| Total | 56.823B | 42.750 GB / 39.814 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura mixture-of-experts: el checkpoint cuantizado contiene 35.038B parametros en el bloque de lenguaje, de los cuales solo una fraccion se activa por token (la denominacion A3B sugiere unos 3B activos). A esto se anade una tabla de embeddings N-gram de 20.480B parametros, un componente poco habitual que sugiere un mecanismo de recuperacion o memorizacion basado en n-gramas, y una cabeza MTP (multi-token prediction) de 0.859B parametros que habilita decodificacion especulativa o prediccion de varios tokens por paso. La torre de vision de 0.447B parametros confirma el caracter multimodal del modelo.

La cuantizacion aplicada por oQ (oMLX v0.8.5) es de precision mixta y asigna bits de forma diferenciada: el 58.1% de los pesos logicos (33.018B) va en affine 5-bit grupo 64, la tabla N-gram (36.0% de los pesos) en affine 5-bit grupo 32, la torre de vision en FP32 (0.447B) y una pequena fraccion en 6-bit, 8-bit y FP16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo de lenguaje MoE de gran escala.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision dedicada.
- Prediccion multi-token mediante la cabeza MTP, potencialmente util para decodificacion especulativa y aceleracion de inferencia.
- Mecanismo N-gram integrado en los pesos, orientado a recuperacion o memorizacion de secuencias.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el checkpoint en MLX permite ejecutar un modelo image-text-to-text de 35B en un Mac con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Analisis de documentos con imagenes: al combinar torre de vision y un LM MoE de 35B, puede procesar capturas, diagramas o formularios junto con texto y generar resumenes o extracciones.
- Prototipado de pipelines de razonamiento con prediccion multi-token: la cabeza MTP permite experimentar con decodificacion especulativa para reducir latencia en generacion larga.
- Investigacion sobre cuantizacion de precisión mixta: el repositorio documenta el reparto de bits por componente, lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion selectiva en modelos MoE multimodales.
- Despliegue de bajo coste en estaciones de trabajo Mac: el formato MLX y los 42.8 GB del repo encajan en equipos con 64 GB o mas de memoria unificada, evitando infraestructura cloud.
- Evaluacion comparativa de modelos base frente a cuantizados: util para medir la degradacion de calidad al pasar de Qwen4-35B-A3B original a la version de 6.019 bits/peso.
- Generacion asistida en entornos con requisitos de licencia permisiva: Apache 2.0 permite integrarlo en productos comerciales, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint ocupa 42.8 GB en disco y 39.814 GiB en pesos; para inferencia se necesita al menos esa cantidad mas overhead de activaciones y cache KV, por lo que se recomienda un equipo con 64 GB de memoria unificada o mas.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada). No es directamente compatible con CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Apple con 64 GB o mas de memoria unificada. En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe sin cuantizacion adicional o conversion de formato.
- Opciones de despliegue: libreria MLX (mlx-lm), con requisito de Trust Remote Code por el codigo Python incluido para tokenizer y chat template. vLLM, llama.cpp, Ollama y TGI no soportan directamente este formato sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5e-fp16-mtp (este) | 56.823B totales, ~3B activos | no disponible | MLX safetensors, 6.019 bits/peso | Apache 2.0 | Hugging Face, 67 descargas |
| Qwen4-35B-A3B (base) | 35.038B LM + componentes | no disponible | safetensors originales | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat template ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita antes de cargar.
- Formato MLX: no es portable directamente a ecosistemas CUDA (vLLM, TGI, llama.cpp) sin conversion, lo que limita su uso a Apple Silicon o a procesos de transformacion.
- Cuantizacion de 6.019 bits/peso: aunque preserva vision en FP32 y usa 8-bit en partes sensibles, la compresion del backbone a 5-bit puede degradar calidad frente al modelo base, especialmente en tareas de razonamiento complejo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; inherente a los modelos de lenguaje de gran escala.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de cualquier componente de terceros.
- Repositorio con pocas descargas (67) y sin likes: no hay evidencia de validacion comunitaria extensa.
- Autor no oficial: la cuantizacion la publica un usuario individual, no el equipo de Qwen, por lo que no hay garantia de soporte ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
