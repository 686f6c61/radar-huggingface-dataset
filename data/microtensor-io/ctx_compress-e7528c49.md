# microtensor-io/ctx_compress-e7528c49

## Resumen

`microtensor-io/ctx_compress-e7528c49` es un ajuste fino (fine-tune) del modelo IBM Granite 4.0 H Micro, publicado en Hugging Face por el usuario microtensor-io. El modelo está especializado en una tarea muy concreta: la compactación de sesiones de agente (agent session compaction), es decir, resumir y comprimir el histórico de una conversación o traza de agente para que quepa en la ventana de contexto de un modelo posterior sin perder información operativa relevante.

El modelo procede de la arena pública de Microtensor (testnet), un entorno de evaluación competitiva donde distintos participantes entrenan modelos para tareas específicas. En la época 0 de la arena `ctx_compress`, este artefacto quedó primero del pool de modelos con una puntuación de 0,871 sobre 25 ítems evaluados, y fue verificado mediante una comprobación por muestreo del coordinador (40 llamadas repetidas, coincidencia token a token).

Técnicamente es un transformer híbrido MoE (etiqueta `granitemoehybrid` en Hugging Face) con 3.191.396.096 parámetros totales y un repositorio de 6,4 GB en formato safetensors. Su relevancia actual radica en que aborda un problema de infraestructura muy práctico en sistemas de agentes: la gestión del contexto a largo plazo y la reducción de coste de tokens en pipelines multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (etiqueta `granitemoehybrid`), derivado de IBM Granite 4.0 H Micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-terms (el modelo base IBM Granite 4.0 H Micro conserva Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del IBM Granite 4.0 H Micro, un transformer híbrido con mezcla de expertos según la etiqueta `granitemoehybrid` del repositorio. El ajuste fino se ha realizado sobre ese checkpoint base (`ibm-granite/granite-4.0-h-micro`) para la tarea de compactación de sesiones de agente dentro de la arena `ctx_compress` de Microtensor.

La información pública no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye un directorio `training/` con el registro de entrenamiento del autor cuando este lo publicó, y un directorio `system/` con el manifiesto, el arnés de evaluación y el código de escalado del sistema puntuado. La model card indica que los pesos, el tokenizador y la configuración son byte a byte los archivos evaluados, y proporciona un procedimiento de verificación criptográfica mediante SHA-256 del conjunto de pesos y firma sr25519 del certificado de la época.

## Capacidades

- Compactación de sesiones de agente: resume y comprime trazas multi-turno para reducir el consumo de contexto en llamadas posteriores.
- Generación de texto condicionada a instrucciones de compresión, orientada a preservar información operativa (decisiones, resultados de herramientas, estado de la tarea).
- Integración en pipelines de agentes como etapa de preprocesado del histórico antes de invocar a un modelo principal.
- Ejecución en formato transformers estándar mediante `AutoModelForCausalLM` y `AutoTokenizer`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Compactación de histórico en agentes de larga duración: antes de cada turno, el modelo recibe la traza acumulada y devuelve una versión resumida que se inyecta en el prompt del modelo principal, reduciendo el coste por token y evitando desbordar la ventana de contexto.
- Reducción de coste en pipelines RAG conversacionales: condensar los turnos previos y los fragmentos recuperados en un resumen estable que mantenga las entidades y cifras clave para la siguiente consulta.
- Memoria episódica de asistentes: generar resúmenes periódicos de la conversación que se almacenan como memoria persistente entre sesiones de un mismo usuario.
- Trazabilidad de agentes en producción: comprimir los logs de ejecución de un agente (llamadas a herramientas, resultados intermedios) en un informe corto apto para auditoría o para alimentar un panel de observabilidad.
- Preprocesado en sistemas multi-agente: cuando un agente delega en otro, el modelo condensa el estado de la tarea en un mensaje breve y estructurado antes de la transferencia.
- Evaluación comparativa de estrategias de compresión: al ser un artefacto puntuado en una arena pública con certificado verificable, sirve como referencia reproducible para comparar políticas de compactación en investigación sobre agentes.

## Benchmarks y rendimiento

| Pool | Puntuacion | Limite inferior | Items | Elegible |
|---|---|---|---|---|
| Model | 0,871 | 0,867 | 25 | si |
| System | 0,000 | 0,785 | 25 | no |

Datos adicionales de la comprobación por muestreo del coordinador: 40 llamadas de modelo repetidas con coincidencia token a token, latencia p95 del primer token de 5.457 ms y p95 por token de 8,3 ms. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (probablemente bf16/fp16): en torno a 6,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 10-12 GB.
- En cuantización de 8 bits: aproximadamente 3,2 GB de pesos; en 4 bits, alrededor de 1,6-2 GB, aunque los tipos de cuantización no están documentados por el autor.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16, y en 8 GB con cuantización.
- Opciones de despliegue: transformers (soporte oficial documentado en la model card), y previsiblemente vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF, aunque esto no está confirmado en la información disponible.
- Latencia observada: p95 de 5.457 ms para el primer token y 8,3 ms por token en la infraestructura del coordinador de la arena; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microtensor-io/ctx_compress-e7528c49 | 3,19 B | no disponible | Compactación de sesiones de agente | microtensor-terms | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelos de resumen genéricos (p. ej. variantes pequeñas de Llama o Qwen) | 1-8 B | variable | Resumen abstractivo | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: no se han publicado resultados de este modelo frente a otros sistemas de compactación en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para compactar sesiones de agente; su rendimiento en tareas generales de generación, razonamiento o código no está documentado y probablemente sea inferior al del modelo base sin ajustar.
- Licencia restrictiva: los términos de Microtensor (`microtensor-terms`) condicionan el uso comercial; solo las partes heredadas del modelo base IBM Granite 4.0 H Micro conservan Apache 2.0. Es necesario revisar los términos antes de un despliegue en producción.
- Riesgo de pérdida de información: al ser un modelo de compresión, puede omitir detalles críticos del histórico (cifras, identificadores, resultados de herramientas) y provocar errores en cascada en el agente que consume el resumen.
- Riesgo de alucinación: no hay datos publicados sobre la tasa de fidelidad de los resúmenes generados; conviene validar con pruebas propias antes de confiar en él para decisiones automáticas.
- Idiomas soportados no documentados: no se garantiza un comportamiento correcto fuera del inglés.
- Evaluación limitada: la puntuación de 0,871 procede de 25 ítems de una arena en testnet, una muestra pequeña que no equivale a una validación robusta en producción.
- Longitud de contexto no disponible: se desconoce cuánta traza puede procesar en una sola llamada, lo que limita la planificación de capacidad.
- Artefacto de competición: el modelo se publica como resultado de una arena; su mantenimiento, soporte y actualizaciones no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microtensor-io/ctx_compress-e7528c49
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Modelo base IBM Granite 4.0 H Micro: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Modelo fuente del minero: https://huggingface.co/Samonte/mt_slm_ctx_compress (commit `698535aacbd7d3555979fc0b7613d6b62dcfc895`)
- Registros públicos de la arena: referenciados en `evidence/links.json` dentro del repositorio del modelo
- Certificado de la época 0: `certificates/e0.json` dentro del repositorio del modelo
