# aakaashj/Qwen4-35B-A3B-TFQ-Balanced

## Resumen

Qwen4-35B-A3B-TFQ-Balanced es un checkpoint cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario aakaashj en Hugging Face. Se trata de una conversión experimental realizada con la herramienta TFQ (TensorFold Quantization) 4.2.0, que aplica una cuantización de 3,5 bits por peso a las capas de expertos enrutados del modelo original en BF16. El checkpoint resultante ocupa 43,04 GB e incorpora además ocho ficheros FP8 de n-gramas que suman 20,48 GB adicionales.

La relevancia de esta ficha radica en que documenta un formato de cuantización poco habitual (TFQ, orientado a almacenamiento en SSD y decodificación por tablas) aplicado a un modelo de arquitectura MoE con 35B parámetros totales y 3B activos, según se deduce del nombre. No obstante, la información publicada por el autor es muy limitada: no hay model card descriptiva del modelo base, no se indican idiomas, no hay benchmarks y las instrucciones de carga están pendientes de publicación.

Se trata, por tanto, de un artefacto experimental sin descargas ni validación comunitaria en el momento de redactar esta ficha. Cualquier evaluación de sus capacidades debe remitirse al modelo base Qwen4-35B-A3B, cuyos datos no están incluidos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; 40 capas de expertos enrutados |
| Parametros totales | 35B (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (según nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Balanced a 3,5 bits por peso en expertos enrutados; FP8 en tablas de n-gramas; BF16 en encoder de visión, pesos MTP y otros tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con shards TFP5 (expertos) y ficheros FP8 de n-gramas; requiere runtime TensorFold/TFQ |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo Qwen4-35B-A3B, cuya arquitectura exacta no se detalla en la información disponible. Por el nombre y por la estructura de cuantización (40 capas de expertos enrutados, pesos MTP, encoder de visión) se infiere una arquitectura MoE con capacidades multimodales y multi-token prediction, pero estos extremos no están confirmados en la model card. El autor indica que la cuantización se aplicó directamente desde el checkpoint BF16 de Qwen mediante un adaptador de layout de expertos específico para Qwen4.

El proceso de cuantización TFQ 4.2.0 reduce los pesos de los expertos enrutados a 3,5 bits por peso, manteniendo el encoder de visión, los pesos MTP y el resto de tensores en su precisión original. El paquete incluye además 128 partes de tablas de n-gramas en FP8 (20,48 GB) dispuestas para búsqueda respaldada por SSD. No se proporciona información sobre el entrenamiento original del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, no verificadas en este checkpoint.
- Procesamiento multimodal: la presencia de un encoder de visión en el checkpoint sugiere capacidades de visión, aunque no se detallan.
- Multi-token prediction (MTP): el checkpoint conserva pesos MTP en precisión original.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Decodificación mediante tablas de n-gramas FP8 con lectura posicional en SSD, verificada en 4.096 filas muestreadas.

## Casos de uso

- Despliegue en entornos con VRAM limitada: la cuantización a 3,5 bits de los expertos reduce el peso de los mismos frente al BF16 original, lo que podría permitir servir el modelo en GPUs con menos memoria, siempre que el runtime TensorFold esté disponible.
- Investigación en cuantización extrema: útil como referencia para estudiar el impacto de TFQ a 3,5 bits en modelos MoE con expertos enrutados, comparando calidad frente al checkpoint BF16.
- Experimentación con decodificación por tablas en SSD: los ficheros de n-gramas FP8 están diseñados para lookup respaldado por SSD, lo que permite probar arquitecturas de inferencia que descargan parte del cómputo a almacenamiento.
- Benchmarking de fidelidad de cuantización: el autor verificó lecturas posicionales y coincidencia byte a byte entre CUDA y referencia CPU en 4.096 filas, lo que sirve como base para pruebas de reproducibilidad.
- Evaluación de adaptadores de layout de expertos: el checkpoint se generó con un adaptador específico para Qwen4, útil para validar dicha herramienta en pipelines de conversión.
- Pruebas de integración con el runtime TensorFold: dado que las instrucciones de carga están pendientes, este checkpoint sirve para validar la integración del PR de TensorFold una vez publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta verificaciones de integridad: checksums correctos en los 40 shards TFP5, comprobación de cabeceras y tamaños en las 128 partes de n-gramas, y una prueba Spark 1 sobre 4.096 filas muestreadas que confirmó lecturas posicionales en SSD y coincidencia byte a byte entre CUDA y la referencia CPU. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint completo ocupa 43,04 GB más 20,48 GB de n-gramas, pero el reparto entre VRAM y SSD depende del runtime TensorFold, cuyas instrucciones de carga aún no se han publicado.
- GPU recomendadas: no disponible. El autor menciona verificación en CUDA y una prueba "Spark 1", sin especificar el hardware exacto.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint y la dependencia de lectura en SSD sugieren que no cabe íntegramente en GPUs de consumo convencionales.
- Opciones de despliegue: exclusivamente el runtime TensorFold/TFQ; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Balanced (este) | 35B totales / 3B activos (según nombre) | no disponible | TFQ 3,5 bits en expertos | Apache 2.0 | Experimental, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | no disponible | BF16 | Apache 2.0 | Modelo base de referencia |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | 4-8 bits típicos | Apache 2.0 | No confirmadas en la información |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental sin descargas ni validación comunitaria; el propio autor lo etiqueta como "experimental".
- Las instrucciones de carga están pendientes de publicación ("will be added shortly"), por lo que no es posible desplegarlo actualmente sin consultar el PR de TensorFold.
- Dependencia exclusiva del runtime TensorFold/TFQ; no hay soporte para ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La cuantización a 3,5 bits en expertos enrutados puede degradar la calidad respecto al BF16 original; no se han publicado evaluaciones que lo cuantifiquen.
- No se declaran idiomas soportados ni se incluye model card descriptiva del comportamiento del modelo.
- Riesgo de alucinación y sesgos: no evaluados en este checkpoint; deben asumirse los del modelo base, no documentados aquí.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validación y de instrucciones de carga hace desaconsejable su uso en producción.
- El tamaño total (43,04 GB + 20,48 GB) y la dependencia de SSD para las tablas de n-gramas condicionan fuertemente el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/aakaashj/Qwen4-35B-A3B-TFQ-Balanced
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Repositorio TFQ: https://github.com/ashhart/TFQ/tree/4acdaa3a31450e6df10d6bf7dcb519b380fb99b4
- PR de TensorFold: no disponible (pendiente de publicación según el autor)
