# MstJeon410/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino del modelo ibm-granite/granite-4.0-h-micro (arquitectura híbrida Mamba-Transformer, 3.191.396.096 parámetros) publicado por el usuario MstJeon410. El modelo está especializado en una única tarea: la compactación de sesiones de agentes de programación (agent session compaction). Recibe una sesión de agente de hasta 122.880 tokens y produce un resumen estructurado con nueve encabezados que respeta el presupuesto indicado en la instrucción.

El modelo se entrenó mediante LoRA aplicado a todas las proyecciones lineales (entrada/salida de Mamba, atención y MLP compartido), fusionado en fp32 y convertido a bf16. La arquitectura, la configuración y el tokenizador son idénticos a los del modelo base. El ajuste se realizó en dos etapas sobre una versión previa ya sometida a supervisión y optimización de preferencias por bucle, con un promedio en el espacio de pesos entre ambas etapas.

Su relevancia es acotada: se trata de un artefacto de competición para el entorno Microtensor, con licencia específica de envío, cero descargas y sin datos de benchmarks publicados. No es un modelo de propósito general, sino una pieza de evaluación para una tarea concreta de compresión de contexto en flujos de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer (granitemoehybrid), idéntica al modelo base |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | 122.880 tokens (entrada de la tarea de compactación) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base ibm-granite/granite-4.0-h-micro, una combinación híbrida de bloques Mamba y atención Transformer con MLP compartido. El ajuste fino no altera la configuración ni el tokenizador: se aplicó LoRA sobre todas las proyecciones lineales (entrada y salida de Mamba, proyecciones de atención y MLP compartido), fusionado en fp32 e integrado en bf16.

El entrenamiento parte de un envío anterior (mt_slm_lpo-a-s20) que ya había pasado por supervisión fina y optimización de preferencias por bucle. Sobre esa base se aplican dos etapas: la etapa A, supervisión fina sobre resúmenes deterministas construidos a partir de la representación canónica de cada sesión (listas numeradas y literales de archivos, errores, símbolos y mensajes de usuario); y la etapa B, correcciones derivadas de las propias salidas greedy del modelo, identificando el punto donde se desvía del objetivo y donde una lista empieza a repetirse o excederse, con unlikelihood sobre el token elegido y sobre la copia de elementos previos. Los pesos enviados son el punto medio en el espacio de pesos entre la etapa A y la etapa B (W = W_A + 0.5 (W_B − W_A)), buscando conservar el recall de la etapa A con la menor tasa de bucles de la etapa B. El registro de entrenamiento está disponible en el directorio `training/` del repositorio.

## Capacidades

- Generación de resúmenes estructurados de sesiones de agente con nueve encabezados y presupuesto de longitud controlado por instrucción.
- Compresión de contexto de hasta 122.880 tokens de entrada en una sola pasada.
- Extracción literal y numerada de archivos, errores, símbolos y mensajes de usuario presentes en la sesión.
- Modo de servicio greedy con plantilla de prompt del entorno y parada en `<|end_of_text|>`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Compactación de sesiones de agentes de programación: el modelo recibe una sesión completa de hasta 122.880 tokens y devuelve un resumen con nueve encabezados que respeta el presupuesto indicado, lo que permite reducir el contexto antes de continuar una conversación de agente.
- Evaluación en el entorno Microtensor: sirve como envío de referencia en la tarea ctx_compress-3b-120k-dec para comparar estrategias de compresión de contexto entre participantes.
- Investigación sobre compresión de contexto: su pipeline de entrenamiento en dos etapas con corrección de bucles y promedio en espacio de pesos es un caso de estudio reproducible para experimentos de destilación de resúmenes.
- Generación de registros de sesión auditables: la extracción literal y numerada de archivos, errores y mensajes permite producir trazas resumidas de una sesión de codificación para revisión posterior.
- Preprocesado en pipelines de agentes con ventanas largas: puede insertarse como paso previo a un modelo mayor, reduciendo el contexto de entrada a un resumen acotado y disminuyendo el coste de inferencia del modelo principal.
- Estudio de estabilidad en generación larga: la corrección explícita de repeticiones y desbordamiento de listas lo hace útil para analizar la tasa de bucles en modelos pequeños con contexto extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parámetros × 2 bytes), más memoria para caché KV y activaciones con contexto de hasta 122.880 tokens, que puede dominar el consumo total.
- GPU recomendadas: A100 o H100 de 40/80 GB para contexto completo; en consumer GPU el contexto máximo es inviable sin cuantización o reducción de ventana.
- Cabe en GPU consumer (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16 para contextos moderados; para la ventana completa se requiere cuantización o gestión agresiva de caché.
- Opciones de despliegue: al conservar la arquitectura del modelo base, debería servirse con los mismos runners que soporten granite-4.0-h-micro (por ejemplo, vLLM o llama.cpp si existe soporte para la arquitectura híbrida); no se documenta compatibilidad explícita con Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 mil millones | 122.880 tokens (entrada) | Compactación de sesiones de agente | microtensor-submission | Hugging Face, 0 descargas |
| ibm-granite/granite-4.0-h-micro (base) | 3,19 mil millones | no disponible en la información | Propósito general | Apache 2.0 | Hugging Face |
| mt_slm_lpo-a-s20 (envío previo del mismo autor) | no disponible | no disponible | Compactación de sesiones de agente | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: no está diseñado para generación general, código, matemáticas ni diálogo abierto; su uso fuera de la compactación de sesiones no está validado.
- Licencia microtensor-submission: las condiciones de uso comercial remiten a los términos de Microtensor (https://www.microtensor.cloud/terms), que no se detallan en la información disponible; verificar antes de cualquier uso en producción.
- Sin datos de benchmarks ni evaluaciones independientes publicadas; el rendimiento real en la tarea no está cuantificado en la información proporcionada.
- Riesgo de alucinación en la extracción literal de archivos, errores y símbolos: el modelo puede generar elementos no presentes en la sesión original, especialmente en listas largas.
- Sensibilidad al formato: el servicio requiere la plantilla de prompt del entorno y decodificación greedy; otros ajustes de muestreo pueden degradar la estructura de nueve encabezados.
- Idiomas soportados no documentados; el comportamiento multilingüe es desconocido.
- Contexto de entrada de 122.880 tokens: el coste de memoria y latencia en esa ventana puede ser prohibitivo en hardware consumer.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MstJeon410/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia: https://www.microtensor.cloud/terms
- Envío previo del autor: mt_slm_lpo-a-s20 (sin URL directa en la información disponible)
- Registro de entrenamiento: directorio `training/` del repositorio del modelo
