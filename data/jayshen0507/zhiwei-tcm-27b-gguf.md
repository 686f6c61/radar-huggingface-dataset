# JayShen0507/ZhiWei-TCM-27B-GGUF

## Resumen

ZhiWei-TCM-27B-GGUF es una publicacion de pesos cuantizados en formato GGUF de un modelo de lenguaje con aproximadamente 27.000 millones de parametros (26.895.998.464 parametros segun los metadatos del Hub), alojada por el usuario JayShen0507 en Hugging Face. El nombre sugiere un modelo orientado a medicina tradicional china (TCM), aunque la informacion disponible no detalla su procedencia ni el modelo base del que derivan los pesos.

El repositorio se limita a artefactos GGUF y esta etiquetado como "conversational" y "endpoints_compatible", lo que indica que el autor pretende habilitar inferencia conversacional en entornos compatibles con la API de endpoints de Hugging Face. La ficha del modelo esta practicamente vacia: no hay pipeline declarado, licencia, idiomas ni descripcion de la arquitectura o del entrenamiento.

Los datos de actividad son minimos (0 descargas y 1 like) y el repositorio tiene apenas unos minutos de vida en el momento de la consulta. Por tanto, se debe tratar como una publicacion no verificada y sin documentacion tecnica: cualquier evaluacion seria requiere inspeccionar los archivos GGUF y los metadatos internos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (solo se indica formato GGUF; no hay informacion sobre si es transformer denso, MoE o hibrido) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (no se detallan los niveles: Q4_K_M, Q5_K_M, Q8_0, etc. no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. Los unicos datos verificables son el numero de parametros (26.895.998.464) y el hecho de que los pesos se distribuyen en formato GGUF, un formato de llama.cpp optimizado para inferencia cuantizada en CPU y GPU de consumo. El prefijo del nombre, "ZhiWei-TCM-27B", apunta a un modelo especializado en medicina tradicional china, pero no hay documentos, paper ni model card que confirmen la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas como RLHF, DPO o instruction tuning.

Al ser una republicacion de pesos cuantizados, la carga del entrenamiento original corresponde al modelo base, que no se identifica en el repositorio. Tampoco se detalla el proceso de cuantizacion (herramienta empleada, calibracion, precision de partida). El tamano del repositorio (84,5 GB) es coherente con multiples archivos GGUF de distintas precisiones para un modelo de ~27B, lo que sugiere que el autor incluye varios niveles de cuantizacion en un mismo repo.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta preparado para dialogos multi-turno con formato de chat, aunque no se especifica la plantilla de prompt.
- Dominio especializado (presunto): el sufijo "TCM" sugiere enfasis en terminologia y conocimiento de medicina tradicional china, pero esta capacidad no esta documentada ni verificada.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que los archivos GGUF pueden servirse mediante la infraestructura de endpoints de Hugging Face.
- Tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (ni siquiera se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local conversacional: con ~27B de parametros en GGUF, el modelo puede ejecutarse en estaciones de trabajo con una GPU de consumo y RAM suficiente para la cuantizacion elegida, usando llama.cpp, Ollama o LM Studio como servidores de chat locales.
- Ayuda a la consulta sobre terminologia de medicina tradicional china: si la especializacion TCM es real, podria emplearse como asistente de consulta de terminologia clasica, siempre con supervision humana y validacion profesional, dado que no existe evaluacion publicada de su fiabilidad.
- Despliegue detras de la API de endpoints de Hugging Face: el tag "endpoints_compatible" permite exponer el modelo como servicio REST sin gestionar infraestructura propia, util para prototipos internos.
- Prototipado de chatbot vertical: el formato conversacional y el dominio sugerido lo hacen candidato para prototipos de asistente en centros o portales de salud tradicional, integrandolo con un backend de gestion de conversaciones.
- Evaluacion comparativa de modelos cuantizados: al contener varios archivos GGUF del mismo modelo base a distintas precisiones (segun sugiere el tamano del repo), puede usarse para medir el impacto de la cuantizacion en la calidad de las respuestas.
- Fine-tuning adicional con LoRA en el dominio: los pesos GGUF no se entrenan directamente; sin embargo, si se obtuviera el modelo base original (no identificado), podria afinarse para terminos y estilos concretos de una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta porque no se especifican los niveles de cuantizacion. Como estimacion orientativa para un modelo denso de ~27B: alrededor de 16-18 GB en Q4, 22-24 GB en Q5/Q6 y 28-30 GB en Q8 o FP16 (sin contar KV cache ni overhead). Si el modelo fuese MoE, las cifras de memoria seguirian basadas en los parametros totales almacenados.
- GPU recomendadas: no indicadas por el autor. Por capacidad de VRAM, encajaria en A6000 (48 GB), H100/A100 (80 GB), RTX 3090/4090 (24 GB, en cuantizaciones Q4/Q5) y RTX A6000 Ada; las tarjetas de 16 GB solo admitirian cuantizaciones muy agresivas con offload.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090 y RTX 5090 con cuantizaciones de 4-5 bits; en tarjetas de 16 GB o menos, con cuantizaciones Q4 o inferiores y riesgo de desbordar a memoria del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (si se convierte o se dispone del modelo en safetensors, no disponible en este repo) y endpoints de Hugging Face. TGI no consume GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZhiWei-TCM-27B-GGUF | ~27B | no disponible | no disponible | GGUF | Publicacion no documentada; especializacion TCM sugerida por el nombre |
| Qwen2.5-32B-Instruct-GGUF | ~32B | 128K (segun ficha del modelo base) | Apache 2.0 | GGUF | Referencia publica ampliamente documentada; comparacion generica por tamano |
| Llama-3.3-70B-Instruct-GGUF | ~70B | 128K | Llama 3.3 Community License | GGUF | Mayor tamano y requisitos mas altos; alternativa known-good en GGUF |
| Mistral-Small-24B-Instruct GGUF | ~24B | 32K | Apache 2.0 | GGUF | Mismo rango de parametros; documentacion y benchmarks publicados |

La comparativa es solo orientativa por rango de parametros y formato: no existen datos de calidad, arquitectura ni licencia del modelo ZhiWei-TCM-27B que permitan una comparacion tecnica rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion de arquitectura, datos de entrenamiento, licencia ni evaluaciones. El uso en produccion es arriesgado sin auditoria previa.
- Dominio sensible: si el modelo esta orientado a medicina tradicional china, sus respuestas podrian interpretarse como consejo sanitario; se requiere supervision profesional y una politica de responsabilidad legal clara.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido ni que obligaciones de atribucion aplican.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks ni evaluacion de dominios, no existen garantias de fidelidad factual.
- Idiomas no declarados: no se puede confirmar el soporte del castellano ni de otros idiomas distintos del chino.
- Contexto no declarado: se desconoce la ventana maxima y la plantilla de chat; usar formatos de prompt incorrectos puede degradar la calidad.
- Repositorio recien creado y no verificado: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de que los archivos esten completos o de que la cuantizacion sea correcta.
- Origen del modelo base desconocido: sin el modelo original identificado, no se puede auditar el linaje de los datos ni las restricciones heredadas de su licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-GGUF
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo, demo) en la informacion disponible.
