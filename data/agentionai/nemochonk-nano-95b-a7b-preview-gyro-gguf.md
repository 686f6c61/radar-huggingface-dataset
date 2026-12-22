# agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF es una cuantización experimental del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral AI, publicada por AgentionAI. Se trata de un transformer de tipo Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 6,7B parámetros activos por token, con una ventana de contexto de 1M de tokens según la model card.

La particularidad de esta variante "Gyro" es que comprime los expertos enrutados mediante un codificador propio de AgentionAI, reduciendo el peso de 58,0 GB (GGUF de calidad completa) a 27,4 GB (Gyro-M) o 23,2 GB (Gyro-S), con una velocidad de decodificación aproximadamente 2× superior. El compromiso es una degradación medible en la distribución de probabilidad del siguiente token, cuantificada mediante divergencia KL frente al GGUF original.

Es relevante ahora porque permite ejecutar un MoE de 95B con 1M de contexto en hardware mucho más modesto que el requerido por los pesos completos, aunque con la advertencia de que los tipos de tensor propietarios todavía no son cargables por llama.cpp upstream ni por la mayoría de motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según tags del repositorio |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~6,7B (aproximadamente A7B, según la model card) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | Gyro-M (27,4 GB) y Gyro-S (23,2 GB) con codificador propietario de expertos enrutados; MTP head en Q6_K con expertos en MXFP4; proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 95.192.439.439 parámetros totales y unos 6,7B activos por token, lo que sitúa la ratio de activación en torno al 7 % de los parámetros. La model card menciona una ventana de contexto de 1M tokens y la existencia de una cabeza de predicción multi-token (MTP) de Mistral, distribuida como GGUF separado de 1,8 GB: un bloque, 3 tokens de anticipación, expertos en MXFP4 y el resto en Q6_K, pensada para usarse como borrador especulativo en runtimes que la soporten.

La innovación técnica de esta publicación no está en el entrenamiento sino en la compresión posterior: AgentionAI recodifica los expertos enrutados con su propio codificador, manteniendo el resto de tensores en precisión convencional. El resultado son dos variantes (Gyro-M y Gyro-S) que reducen el tamaño a 27,4 GB y 23,2 GB respectivamente frente a los 58,0 GB del GGUF de calidad completa. No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Razonamiento y generación de código: la model card reporta resultados en una prueba de agente de código de 152 tareas.
- Capacidad de visión opcional mediante el proyector `mmproj-Nano-95B-A7B-F16.gguf` (3,3 GB), para entrada de imágenes.
- Decodificación especulativa opcional mediante la cabeza MTP `mtp-Nano-95B-A7B-Q6_K.gguf` (1,8 GB), con 3 tokens de anticipación.
- Ventana de contexto de 1M tokens, adecuada para tareas de contexto largo.
- Capacidades multilingües: no disponible (no se listan idiomas en los metadatos).
- Soporte de tool calling y agentes multietapa: no confirmado explícitamente en la información disponible.

## Casos de uso

- Agentes de código autónomos: la model card evalúa el modelo en una prueba de 152 tareas de agente de código; Gyro-M pasó 132 tareas con una media de 3.523 tokens de salida, frente a 129,5 del GGUF completo, lo que lo hace viable para pipelines de generación y modificación de código en entornos con memoria limitada.
- Atención al cliente con contexto largo: los 1M tokens de ventana permiten mantener conversaciones multi-turno con historiales extensos y documentación adjunta sin truncar.
- Procesamiento de documentos extensos: análisis de contratos, informes o bases de código completas en una sola pasada gracias al contexto de 1M tokens.
- Asistentes multimodales: con el proyector de visión F16 se pueden construir asistentes que respondan sobre imágenes, capturas de pantalla o diagramas.
- Despliegue en hardware de gama alta de consumo: el tamaño de 23,2-27,4 GB permite ejecutar el modelo en estaciones con 32 GB de VRAM o en configuraciones con offload a RAM, algo inviable con los 58,0 GB del GGUF completo.
- Evaluación comparativa de cuantizaciones: el repositorio publica divergencia KL y coincidencia de token top frente al original, lo que permite a investigadores medir el impacto de la compresión en sus propios dominios antes de adoptarla.
- Generación con decodificación especulativa: en motores compatibles con la cabeza MTP se puede reducir la latencia de decodificación en prompts donde se aceptan suficientes tokens borrador.

## Benchmarks y rendimiento

La model card publica dos conjuntos de medidas: fidelidad frente al GGUF de calidad completa (divergencia KL media y coincidencia de token top, con contexto de 2.048 tokens) y resultados en una prueba de agente de código de 152 tareas.

| Texto de evaluación | Gyro-M: KLD media | Gyro-M: mismo token top | Gyro-S: KLD media | Gyro-S: mismo token top |
|---|---:|---:|---:|---:|
| Texto general (held out) | 0,0781 | 88,2 % | 0,1359 | 84,6 % |
| Código | 0,0387 | 95,7 % | 0,0639 | 94,6 % |
| Web | 0,0800 | 87,0 % | 0,1587 | 81,8 % |
| Fuera de dominio | 0,1209 | 87,2 % | 0,2257 | 82,6 % |

| Métrica | GGUF calidad completa | Gyro-M | Gyro-S |
|---|---:|---:|---:|
| Pesos | 58,0 GB | 27,4 GB | 23,2 GB |
| Velocidad de decodificación | 1× | ~2× | ~2× |

| Prueba de agente de código (152 tareas) | Tareas superadas | Tokens de salida medios | Tokens de salida medianos |
|---|---:|---:|---:|
| GGUF calidad completa (media de 2 ejecuciones) | 129,5 | 4.258 | 2.586 |
| Gyro-M (1 ejecución) | 132 | 3.523 | 2.277 |
| Gyro-S (1 ejecución) | 126 | 3.345 | 2.142 |

El ruido entre ejecuciones en esta prueba es de aproximadamente 8 tareas. La model card indica que Gyro-M fue recodificado el 2026-12-21 con una reducción del 19 al 26 % en divergencia KL en todos los textos de evaluación respecto a la primera subida. No se publican cifras de velocidad para la cabeza MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,2 GB (Gyro-S) o 27,4 GB (Gyro-M) solo para pesos, más overhead de contexto KV; con 1M tokens de contexto el KV cache será considerable y requerirá offload o hardware de gran capacidad.
- GPU recomendadas: A100 80 GB, H100 o GPUs de 48 GB o más para contexto largo; para contexto corto, tarjetas de 32 GB como RTX 5090 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en GPUs de 32 GB o mediante offload parcial en tarjetas de 24 GB con contexto reducido.
- Opciones de despliegue: los tipos de tensor Gyro no son cargables por llama.cpp upstream según la model card; el soporte en otros motores está en progreso. Para llama.cpp hoy debe usarse el GGUF de calidad completa. La cabeza MTP no está soportada con Gyro-S en ningún runtime.
- Latencia y throughput: la model card reporta una velocidad de decodificación de aproximadamente 2× respecto al GGUF completo, sin cifras absolutas de tokens por segundo. No hay números de velocidad para MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview Gyro (este) | 95,2B totales / ~6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview GGUF (calidad completa) | 95,2B totales / ~6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face, 58,0 GB |
| NemoChonk-Nano-95B-A7B-Preview AP-GGUF | 95,2B totales / ~6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face, con proyector de visión |

No se dispone de datos de benchmarks comparativos frente a modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Los tipos de tensor propietarios de Gyro no son cargables por llama.cpp upstream; el soporte en otros motores está en progreso, lo que limita las opciones de despliegue actuales.
- Degradación medible frente al GGUF completo: divergencia KL de 0,0781 (Gyro-M) y 0,1359 (Gyro-S) en texto general, y de 0,1209 / 0,2257 fuera de dominio; en dominios fuera de distribución la fidelidad cae notablemente.
- La cabeza MTP no está soportada con Gyro-S en ningún runtime; los informes tempranos de velocidad con MTP son mixtos, con ganancias modestas en algunos prompts y ralentizaciones en otros.
- Licencia Mistral 5 Ecosystem Open-Weight: los operadores de Model-as-a-Service y las empresas con más de 1.000 millones de dólares de ingresos necesitan una licencia comercial separada de Mistral AI. El aviso de copyright debe acompañar a cualquier copia.
- Idiomas soportados no documentados en los metadatos; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- La prueba de agente de código se ejecutó con una sola ejecución para Gyro-M y Gyro-S, con un ruido estimado de 8 tareas, por lo que las diferencias frente al GGUF completo están dentro del margen de error.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF
- GGUF de calidad completa: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Repositorio AP-GGUF (proyector de visión): https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-AP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Organización Mistral AI: https://huggingface.co/mistralai
- Organización AgentionAI: https://huggingface.co/agentionai
- Web de AgentionAI: https://www.agention.ai/
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF/blob/main/LICENSE.md
