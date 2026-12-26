# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF

## Resumen
`ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF` es la version en formato GGUF de un modelo de lenguaje de ~9.200 millones de parametros, publicada por el usuario ggufvault el 20 de diciembre de 2026 y actualizada el 26 de diciembre de 2026. Deriva del modelo base `xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic`, un merge no oficial construido sobre la familia Qwen3.5, sin fin de ajuste documentado en la informacion disponible.

El repositorio contiene tienen 6,2 GB de pesos cuantizados en formato GGUF, lo que lo hace compatible con motores de inferencia local como llama.cpp, Ollama o LM Studio. La model card publicada es minima (unicamente la licencia Apache 2.0 y una cabecera de identificacion), sin detalles sobre el merge, los datasets de entrenamiento o las evaluaciones.

Su relevancia actual es practica: ofrece una alternativa de despliegue en hardware de consumo para un modelo de ~9B de parametros, con el sufijo "UNCENSORED" y "heretic" que sugiere una reduccion deliberada de los filtros de rechazo del modelo base. Los terminos "UNCENSORED" y "heretic" son indicativos de una intencion de alinear el modelo hacia una menor tasa de negativas, aunque no hay documentacion tecnica que lo cuantifique.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Qwen3.5, tipo transformer decoder-only como base, no confirmado explicitamente) |
| Parametros totales | 9.197.093.888 (~9,20 mil millones) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles en la informacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 6,2 GB); metadatos de Hub con parametros de pesos completos de 9.197.093.888 |

## Arquitectura y entrenamiento
El modelo original es un merge de tres variantes (sufijo "Claude-3xMerge"), una tecnica de fusion de pesos que combina checkpoints derivados de la familia Qwen3.5 con una variante calibrada hacia comportamientos afines a Claude. La informacion disponible no detalla el metodo de fusion (por ejemplo, SLERP, TIES o DARE), ni los coeficientes, ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF, DPO o preferencias.

La variante publicada por ggufvault es unicamente una conversión a GGUF con etiqueta "i1", terminologia habitual del cuantizador de imatrix; no hay detalles sobre el proceso de cuantizacion ni sobre posibles recalibraciones de escala. No consta informacion sobre atencion lineal, decodificacion especulativa u otras innovaciones tecnicas especificas de esta entrega.

## Capacidades
- Generacion de texto conversacional multi-turno, segun la pipeline `text-generation` y la etiqueta `conversational`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere uso directo a traves de la infraestructura de Hugging Face.
- Razonamiento general: inferible del modelo base Qwen3.5-9B, aunque no esta documentado de forma especifica.
- Generacion de codigo, matematicas, tool calling o function calling: no hay evidencia documental en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como "no disponibles").
- Modo thinking: no documentado.
- Comportamiento menos restrictivo (sufijo "UNCENSORED" y "heretic"): es una intencion declarada en el nombre, no hay mediciones de tasa de rechazo.

## Casos de uso
- Despliegue local en estaciones de trabajo: con 6,2 GB de pesos GGUF, el modelo cabe en GPUs de consumo de 8-12 GB a cuantizaciones intermedias y permite inferencia privada sin salida de datos a la nube.
- Experimentacion con merges no oficiales: util como referencia para quien quiera estudiar el efecto de fusiones 3xMerge sobre el comportamiento conversacional de la familia Qwen3.5, comparando contra el modelo base.
- Prototipado rapido de aplicaciones conversacionales: etiquetado como `conversational` y `endpoints_compatible`, permite desplegar un endpoint de chat para pruebas internas y validar prompts antes de invertir en modelos mayores.
- Educacion y demos de modelos de ~9B: la licencia Apache 2.0 y el tamano contenido lo hacen apropiado para talleres de cuantizacion con llama.cpp y comparaciones didacticas de calidad entre cuantizaciones GGUF.
- Uso en sistemas embebidos con CPU y AVX2: los GGUF permiten ejecucion en hardware sin GPU mediante llama.cpp, ideal para entornos de laboratorio donde no hay acelerador.
- Evaluacion de censura y sesgo: al ser una variante "UNCENSORED", sirve para contrastar la tasa de rechazo frente a la version alineada del modelo base en pruebas controladas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 6,2 GB, lo que sugiere cuantizacion de tipo Q4-Q5; la inferencia completa en GPU requeriria aproximadamente 8-10 GB de VRAM considerando margen para cache KV.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090; en gama profesional, A10G, L4, A100 40/80 GB y H100.
- Compatibilidad con GPU de consumo: si, en GPUs con 8 GB o mas segun la cuantizacion; en 8 GB puede requerir contexto corto o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI no estan confirmados para GGUF sin conversion a otro formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF | ~9,2B | No disponible | Apache 2.0 | GGUF, 1607 descargas | Merge no oficial, sin benchmarks |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic | ~9,2B | No disponible | Apache 2.0 (heredada) | Modelo base del que deriva | Formato distinto (no GGUF) |
| Familia Qwen3.5-9B oficial | ~9B | No disponible | No disponible en esta informacion | Oficial | Referencia de partida |
| Otros modelos GGUF de ~9B (p. ej., Llama 3.1 8B, Gemma 2 9B) | ~8-9B | 8k-128k (segun variante) | Licencias respectivas | Amplia | No evaluados en esta informacion |

## Limitaciones y advertencias
- La model card no documenta el proceso de merge, los coeficientes ni los datos de entrenamiento, lo que impide reproducir el modelo.
- La etiqueta "UNCENSORED" implica que el modelo puede eludir salvaguardas de seguridad habituales; es responsabilidad del usuario evaluar riesgos antes de cualquier despliegue publico.
- "Heretic" es un termino no estandar, sin definicion tecnica en la informacion disponible.
- No hay resultados de rendimiento publicados; no es posible garantizar calidad en tareas de codigo, matematicas o razonamiento.
- Los idiomas soportados no estan documentados, aunque el origen Qwen indica predominio del ingles y el chino.
- Riesgo de alucinacion no cuantificado; el modelo no tiene mecanismos de citacion documentados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion del merge puede complicar la trazabilidad legal de los pesos combinados.
- Tamano de contexto desconocido: no es seguro asumir ventanas largas sin verificar con el creador.
- La descarga relativamente baja (1607) y 0 likes sugieren una comunidad limitada de usuarios, con escaso soporte o reportes de incidencias.

## Enlaces
- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
