# llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje de 27.320.697.856 parametros (27,3 mil millones) derivado de Qwen/Qwen3.8-27B. Lo publica el usuario independiente llmfan46 en Hugging Face bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidades multimodales de entrada (imagen y texto).

La modificacion principal consiste en una "desabliteracion" o descensura aplicada con la herramienta Heretic v2.0.0.dev0, usando una variante del metodo Magnitude-Preserving Orthogonal Ablation (MPOA). Segun la model card, el resultado reduce los rechazos de 91/100 en el modelo original a 3/100 en esta version, con una divergencia KL de 0,0244 respecto al original. Se preservan intactas las 15 cabezas MTP (Multi-Token Prediction) del modelo base.

El interes practico es doble: por un lado, ofrece una version con menos restricciones de contenido conservando buena parte del rendimiento del original (MMLU 83,42 % en el modelo base segun la propia model card); por otro, la preservacion de las MTP mantiene la decodificacion especulativa nativa, lo que puede mejorar el throughput en inferencia. El repositorio ocupa 212,7 GB e incluye multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B) con 15 cabezas MTP nativas; modalidad image-text-to-text |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Multiples niveles GGUF (el repo ocupa 212,7 GB); niveles concretos no detallados en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en safetensors |
| Libreria | transformers |
| Tamano del repositorio | 212,7 GB |
| Modelo base | llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 (a su vez derivado de Qwen/Qwen3.8-27B) |
| Descargas | 26.553 |
| Likes | 54 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,3 mil millones de parametros derivado de Qwen3.8-27B. La model card confirma la presencia de 15 tensores MTP (Multi-Token Prediction), que en la arquitectura Qwen actuan como cabezas de prediccion multi-token para decodificacion especulativa nativa. Estos tensores se han preservado intactos tras el proceso de modificacion: la model card lista los 15 nombres de tensor tanto en el original como en el derivado, verificando su integridad.

No se trata de un reentrenamiento ni de un ajuste fino supervisado. La modificacion es una ablacion ortogonal de direcciones de rechazo aplicada sobre los pesos, realizada con Heretic v2.0.0.dev0 y una variante del metodo MPOA (Magnitude-Preserving Orthogonal Ablation). Los componentes objetivo son `attn.o_proj`, `attn.out_proj` y `mlp.down_proj`, con parametros de peso maximo y minimo por capa documentados en la model card (por ejemplo, `attn.out_proj.max_weight` = 1,95 en la posicion 39,33; `mlp.down_proj.max_weight` = 1,89 en la posicion 46,28). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni la composicion del corpus, ya que la model card no los detalla.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y respuesta a preguntas de conocimiento general, con MMLU de 83,42 % en el modelo original segun la model card.
- Decodificacion especulativa nativa mediante las 15 cabezas MTP preservadas, que pueden acelerar la generacion.
- Menor tasa de rechazos: 3/100 frente a 91/100 del original, segun la evaluacion del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y censura: permite estudiar como responde un modelo de 27 B cuando se eliminan las direcciones de rechazo, comparando directamente con el original y midiendo la divergencia KL (0,0244) y la tasa de rechazos (3/100 frente a 91/100).
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o narrativa adulta donde el modelo original rechazaria premisas por contenido sensible; el autor reporta una reduccion drastica de negativas.
- Evaluacion de robustez de filtros de seguridad: util como modelo de referencia "sin censura" para probar clasificadores, guardrails y sistemas de moderacion en pipelines propios.
- Analisis de sesgos y contenido danino en entornos controlados: al reducir los rechazos, facilita la generacion de respuestas que un modelo alineado bloquearia, lo que permite auditar comportamientos en laboratorio.
- Despliegue local con llama.cpp u Ollama: el formato GGUF y el tamano de 27 B permiten ejecucion en estaciones de trabajo con GPU de consumo alta o en CPU con cuantizaciones agresivas, sin depender de APIs externas.
- Prototipado de asistentes conversacionales con contexto multimodal: el pipeline image-text-to-text permite experimentar con entradas de imagen y texto en aplicaciones de demostracion, siempre que se acepte la falta de garantias de seguridad.
- Benchmarking de tecnicas de abliteracion: sirve como caso de estudio reproducible de Heretic y MPOA para investigadores que comparan metodos de eliminacion de direcciones de rechazo.

## Benchmarks y rendimiento

Los datos disponibles en la model card corresponden al modelo original y a la comparacion de rechazos y divergencia KL. No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, MMLU completo) para esta version cuantizada en la informacion proporcionada.

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0244 | 0 (por definicion) |
| Rechazos | 3/100 | 91/100 |
| MMLU (accuracy global) | No disponible para esta version | 83,42 % (5857/7021) |

Desglose MMLU del modelo original reportado en la model card (muestra parcial): professional_law 72,61 %; moral_scenarios 71,27 %; miscellaneous 90,08 %; professional_psychology 89,56 %; high_school_psychology 96,67 %; high_school_macroeconomics 90,36 %; elementary_mathematics 81,52 %; moral_disputes 83,91 %; prehistory 88,37 %; philosophy 85,53 %; high_school_biology 95,39 %; professional_accounting 71,33 %; clinical_knowledge 90,00 %; high_school_microeconomics 94,85 %; nutrition 88,15 %; professional_medicine 88,81 %; conceptual_physics 89,06 %; high_school_mathematics 58,27 %.

## Requisitos de hardware

- VRAM estimada: para 27,3 B parametros, en FP16 se requieren aproximadamente 54,6 GB solo de pesos; en cuantizacion Q8 unos 27-29 GB; en Q4_K_M unos 16-17 GB; en Q3_K_M unos 13-14 GB; en Q2_K unos 10-11 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la informacion disponible.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4/Q5; tarjetas de 16 GB para Q4 agresivo con offload parcial.
- GPU de consumo: si cabe en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 12-16 GB requiere offload a RAM o cuantizaciones Q3/Q2 con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo OpenAI. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles. Las 15 cabezas MTP preservadas pueden habilitar decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B Ultra Uncensored Heretic) | 27,3 B | No disponible | Apache 2.0 | GGUF | 3/100 rechazos, KL 0,0244; MTP preservadas |
| Qwen/Qwen3.8-27B (original) | 27,3 B | No disponible | Apache 2.0 (segun modelo base) | Safetensors | 91/100 rechazos; MMLU 83,42 % |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27,3 B | No disponible | Apache 2.0 | Safetensors | Modelo base de esta cuantizacion, sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, otros 27 B abliterados) en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo reduce la tasa de negativas, pero no garantiza la eliminacion de contenido danino, ilegal o sesgado; el modelo puede generar respuestas inapropiadas sin advertencia.
- La divergencia KL de 0,0244 indica un cambio pequeno pero no nulo respecto al original; pueden aparecer degradaciones sutiles en tareas de razonamiento o conocimiento factual.
- No hay datos publicados de benchmarks para esta version cuantizada; el MMLU de 83,42 % corresponde al modelo original, no a esta cuantizacion.
- Los idiomas soportados no estan documentados; se desconoce el comportamiento multilingue real.
- La longitud de contexto no esta especificada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el uso en produccion requiere evaluacion propia de seguridad y calidad.
- El repositorio ocupa 212,7 GB y el autor advierte que ha alcanzado el limite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad futura de archivos o actualizaciones.
- El modelo base es de terceros (Qwen) y esta modificado por un contribuidor independiente; no hay respaldo oficial del equipo Qwen sobre esta version.
- El uso de un modelo sin censura en aplicaciones orientadas al usuario final puede incumplir politicas de plataformas o normativas locales; se recomienda desplegarlo solo en entornos controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Modelo base sin cuantizar: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de abliteracion): https://heretic-project.org/
- Blog sobre Magnitude-Preserving Orthogonal Ablation: https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
