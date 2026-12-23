# bartowski/Sorihon_Lunar-Memories-V2-26B-A4B-GGUF

## Resumen

Sorihon_Lunar-Memories-V2-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Lunar-Memories-V2-26B-A4B, un modelo de lenguaje multimodal de tipo chat construido mediante la fusion (merge) de varios fine-tunes de la familia Gemma de 26B-A4B, incluyendo Aura-Prototype-26B-A4B, usando el metodo Karcher mean. La cuantizacion la ha realizado bartowski con llama.cpp (release b13560) aplicando imatrix para preservar la calidad de los pesos.

El modelo base cuenta con aproximadamente 27.000 millones de parametros (25.971.339.550 segun los metadatos del Hub) y una arquitectura MoE con A4B, lo que implica unos 4.000 millones de parametros activos por token. Soporta entrada de texto, imagen y audio (este ultimo con fichero mmproj). Es relevante para desarrolladores que quieran desplegar un modelo multimodal de razonamiento y conversacion en hardware local mediante llama.cpp, con opciones de cuantizacion desde 15 GB hasta 52 GB en bf16.

La ficha del autor no especifica proposito, licencia ni idiomas, y el modelo no cuenta con descargas ni likes en el momento de la consulta, por lo que se trata de una publicacion reciente y poco evaluada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma, A4B); merge de fine-tunes via mergekit (Karcher mean) |
| Parametros totales | 25.971.339.550 (~26B; la model card indica 27B en el checkpoint fuente) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, IQ4_NL, Q4_1, Q4_0, IQ4_XS, Q3_K_L (imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un merge de varios fine-tunes de la familia Gemma 26B-A4B, combinados mediante el metodo Karcher mean con mergekit. La arquitectura es de tipo Mixture of Experts con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 4B pese al tamano total del checkpoint. El pipeline tag es any-to-any, coherente con el soporte multimodal de texto, imagen y audio (audio requiere el fichero mmproj).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que no se usa decodificacion especulativa y que la cuantizacion se ha realizado con imatrix, lo que mejora la calidad de las cuantizaciones de baja precision. El prompt format emplea etiquetas de turno tipo `<|turn>` y un canal de pensamiento (etiquetas think) antes de la respuesta, lo que sugiere un modo de razonamiento interno.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat estructurado.
- Razonamiento con canal de pensamiento (etiquetas think) antes de responder.
- Entrada multimodal: texto, imagen y audio (audio mediante fichero mmproj).
- Soporte de tool calling / function calling segun el formato de prompt documentado (declaraciones de herramientas en el turno de sistema).
- Capacidades de agentes y razonamiento multi-paso derivadas del soporte de herramientas y del canal de pensamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: modo de pensamiento (thinking mode) y vision/audio.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede gestionar dialogos multi-turno con imagenes y audio integrados, adecuado para aplicaciones de escritorio o edge donde no se quiera depender de APIs externas.
- Automatizacion de agentes con tool calling: el formato de prompt documentado permite declarar herramientas (por ejemplo, consulta de precios de acciones) y encadenar llamadas, util para agentes que consultan APIs y resumen resultados.
- Analisis de documentos con imagenes: al aceptar imagen como entrada, puede extraer informacion de capturas, graficos o formularios en flujos de back-office.
- Transcripcion y resumen de audio en pipelines locales: con el fichero mmproj puede procesar audio junto a texto, util para notas de reunion o atencion al cliente.
- Razonamiento asistido en desarrollo: el canal de pensamiento permite obtener trazas de razonamiento antes de la respuesta, util para depurar prompts y generar explicaciones tecnicas.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M (18,42 GB) e IQ4_XS (15,06 GB) permiten ejecutar el modelo en GPUs de 24 GB o en configuraciones con RAM suficiente, para prototipado y pruebas locales.
- Chatbot de soporte tecnico en entornos aislados: al ser GGUF y ejecutable con llama.cpp, encaja en despliegues on-premise sin conectividad externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 ~52 GB; Q8_0 ~27,6 GB; Q6_K ~24,6 GB; Q5_K_M ~20,6 GB; Q4_K_M ~18,4 GB; IQ4_XS ~15,1 GB; Q3_K_L ~15,0 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB o RTX 6000 Ada para Q8_0/Q6_K; RTX 4090 (24 GB) para Q4_K_M y cuantizaciones inferiores.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con Q4_K_M o menores; en GPUs de 16 GB solo con cuantizaciones IQ4_XS o Q3_K_L y contexto reducido.
- Opciones de despliegue: llama.cpp (release b13560 o superior), Ollama, LM Studio y cualquier runtime compatible con GGUF; endpoints_compatible segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sorihon_Lunar-Memories-V2-26B-A4B-GGUF | ~26B totales / ~4B activos (MoE) | no disponible | no disponible | GGUF en Hugging Face |
| Gemma 2 27B (referencia de familia) | 27B densos | no disponible en esta ficha | Gemma Terms | safetensors y GGUF |
| Modelos MoE de ~26B-A4B de la familia Gemma | ~26B / ~4B activos | no disponible | no disponible | safetensors y GGUF |

No se dispone de datos de rendimiento comparativo ni de contexto para establecer una comparativa cuantitativa fiable; la comparativa se limita a parametros y formato de distribucion.

## Limitaciones y advertencias

- La model card no declara proposito, licencia ni idiomas, lo que impide confirmar el uso comercial permitido; hay que verificar la licencia del modelo base Sorihon/Lunar-Memories-V2-26B-A4B antes de produccion.
- Al ser un merge de fine-tunes sin evaluacion publicada, el riesgo de alucinacion y de comportamientos inconsistentes es alto y no esta medido.
- No hay benchmarks publicados que respalden calidad en codigo, matematicas o razonamiento.
- La longitud de contexto no esta documentada, por lo que no se debe asumir una ventana concreta en produccion.
- El soporte de audio requiere el fichero mmproj adicional; sin el, el modelo solo procesa texto e imagen.
- El prompt format es especifico (etiquetas de turno y canal de pensamiento); usar plantillas incorrectas degrada la calidad.
- El repositorio ocupa 443,3 GB por acumular todas las cuantizaciones; conviene descargar solo el fichero necesario.
- Modelo con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Sorihon_Lunar-Memories-V2-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13560: https://github.com/ggml-org/llama.cpp/releases/tag/b13560
- Cuantizacion Q4_K_M: https://huggingface.co/bartowski/Sorihon_Lunar-Memories-V2-26B-A4B-GGUF/blob/main/Sorihon_Lunar-Memories-V2-26B-A4B-Q4_K_M.gguf
