# agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF es una cuantización GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AgentionAI. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones de parámetros activos por token, según indica el sufijo A7B del nombre. El repositorio ocupa 27,4 GB y contiene un único archivo de pesos, `NemoChonk-Nano-95B-A7B-Gyro-M-Fast.gguf`.

La particularidad de esta release es el formato propietario "Gyro-M", un esquema de codificación desarrollado por AgentionAI que comprime los expertos enrutados del MoE hasta aproximadamente la mitad del tamaño del GGUF de calidad completa (58,0 GB frente a 27,4 GB) a cambio de una velocidad de decodificación cercana a 2×. Es relevante ahora porque permite ejecutar un MoE de 95B en hardware con menos de 30 GB de memoria, aunque con una deriva medible en la distribución de probabilidades del siguiente token.

El modelo es solo de texto: no incluye proyector de visión ni cabeza de predicción multi-token. La licencia es la Mistral 5 Ecosystem Open-Weight License, que impone restricciones específicas para operadores de Model-as-a-Service y empresas con más de 1.000 millones de dólares de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (indicado por el sufijo A7B; cifra exacta no disponible) |
| Longitud de contexto | No disponible (las mediciones de deriva se hicieron con 2.048 tokens) |
| Tipos de cuantizacion | Gyro-M (codificación propia de expertos enrutados); no se especifican otros niveles |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight) |
| Formato de pesos | GGUF (tensor types no cargables por llama.cpp upstream) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral AI con 95.192.439.439 parámetros totales y enrutamiento que activa alrededor de 7B por token. Esta release no reentrena el modelo: es una cuantización del checkpoint original de Mistral AI, y todo el crédito del modelo y de los pesos base corresponde a Mistral AI. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta ficha es el esquema Gyro-M de AgentionAI, que almacena los expertos enrutados con un codificador propio. Los archivos resultantes emplean tipos de tensor que la versión upstream de llama.cpp todavía no puede cargar; el soporte en otros motores está en progreso. La model card advierte que, para llama.cpp hoy, debe usarse el GGUF de calidad completa del mismo autor.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Razonamiento y generación de código: la evaluación de deriva incluye textos de código y transcripciones de llamadas a herramientas.
- Soporte de tool calling / function calling: sí, aunque es el dominio donde la cuantización Gyro-M presenta mayor deriva (KL de 0,6095 frente a 0,1053 en texto general).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Solo texto: no hay proyector de visión ni cabeza de predicción multi-token.
- No se mencionan modo de pensamiento, audio ni otras capacidades especiales.

## Casos de uso

- Inferencia local de un MoE de 95B en equipos con 32 GB de memoria: el archivo de 27,4 GB permite cargar el modelo completo en una estación de trabajo o en una GPU de 32 GB, algo inviable con el GGUF de calidad completa de 58,0 GB.
- Generación de texto general en producción con restricciones de memoria: la deriva medida en texto general es baja (KL 0,1053, 86,6 % de coincidencia en el token top), suficiente para tareas de redacción y resumen donde no se requiere fidelidad exacta a la distribución original.
- Asistencia de código en entornos con VRAM limitada: en el conjunto de evaluación de código la deriva es la más baja de todos los dominios (KL 0,0525, 95,1 % de coincidencia), por lo que es el caso de uso más seguro para esta cuantización.
- Prototipado y evaluación de agentes: útil para probar flujos multi-paso antes de pasar a la versión de calidad completa, teniendo en cuenta que las transcripciones de tool calling derivan más.
- Despliegue en servidores de inferencia compatibles con endpoints (tag endpoints_compatible): puede servirse como endpoint de generación de texto si el motor soporta los tipos de tensor Gyro-M.
- Investigación sobre cuantización de MoE: el par de archivos (calidad completa vs. Gyro-M) con métricas de KL publicadas sirve como referencia para estudiar el impacto de comprimir expertos enrutados.
- Uso en entornos sin GPU dedicada con motores que incorporen soporte Gyro-M: el tamaño reducido facilita despliegues en CPU con suficiente RAM, aunque el rendimiento no está medido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica únicamente métricas de deriva respecto al GGUF de calidad completa, medidas en la misma máquina y build con contexto de 2.048 tokens sobre cinco textos de evaluación:

| Texto de evaluacion | Divergencia KL media | Mismo token top |
|---|---:|---:|
| Texto general (held out) | 0,1053 | 86,6 % |
| Codigo | 0,0525 | 95,1 % |
| Transcripciones de tool-call | 0,6095 | 85,4 % |
| Web | 0,1064 | 85,3 % |
| Fuera de dominio | 0,1499 | 85,9 % |

| Metrica | GGUF calidad completa | Gyro-M Fast |
|---|---:|---:|
| Pesos | 58,0 GB | 27,4 GB |
| Velocidad de decodificacion | 1× | aproximadamente 2× |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 28-30 GB para cargar el archivo de 27,4 GB con overhead de contexto y buffers.
- GPU recomendadas: A100 40 GB, H100, RTX 6000 Ada (48 GB) o GPUs de 32 GB como RTX 5090; en GPUs de 24 GB no cabe el archivo completo en VRAM.
- Cabe en consumer GPU: sí, en modelos de 32 GB o superiores; no en GPUs de 24 GB o menos sin offload a RAM del sistema.
- Opciones de despliegue: motores que soporten los tipos de tensor Gyro-M (soporte en progreso según la model card). llama.cpp upstream no puede cargar estos archivos hoy; para llama.cpp debe usarse el GGUF de calidad completa. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no se publican valores absolutos; solo la comparación relativa de aproximadamente 2× en velocidad de decodificación frente al GGUF de calidad completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview Gyro-M Fast (esta ficha) | 95,2B totales / ~7B activos | No disponible | Deriva KL 0,0525-0,6095 según dominio; ~2× decodificación | Mistral 5 Ecosystem Open-Weight | GGUF 27,4 GB, solo motores con soporte Gyro-M |
| NemoChonk-Nano-95B-A7B-Preview GGUF calidad completa | 95,2B totales / ~7B activos | No disponible | Referencia (1×) | Mistral 5 Ecosystem Open-Weight | GGUF 58,0 GB, compatible con llama.cpp |
| NemoChonk-Nano-95B-A7B-Preview AP-GGUF | 95,2B totales / ~7B activos | No disponible | Más cercano al original en tool calling | Mistral 5 Ecosystem Open-Weight | GGUF, mencionado en la model card |
| Modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~7B activos | No disponible | Original | Mistral 5 Ecosystem Open-Weight | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Deriva en tool calling: la divergencia KL en transcripciones de tool-call es de 0,6095, más de diez veces la de código; la model card recomienda usar el archivo AP si el tool calling es el uso principal y la memoria lo permite.
- Compatibilidad limitada: los tipos de tensor Gyro-M no son cargables por llama.cpp upstream; el soporte en otros motores está en progreso.
- Sin pruebas de agentes de código: la model card indica que no se han ejecutado tests de coding-agent sobre este modelo; las métricas publicadas son solo de deriva y velocidad.
- Solo texto: no incluye visión ni predicción multi-token.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada de Mistral AI para operadores de Model-as-a-Service y empresas con más de 1.000 millones de dólares de ingresos; el aviso de copyright y permisos debe acompañar cualquier copia.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad para esta cuantización; la deriva de la distribución puede amplificar errores en tareas sensibles a la exactitud.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: las mediciones se hicieron con 2.048 tokens, pero la ventana máxima del modelo base no se especifica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de calidad completa: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Archivo AP-GGUF: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-AP-GGUF
- Perfil del autor: https://huggingface.co/agentionai
- Perfil de Mistral AI: https://huggingface.co/mistralai
