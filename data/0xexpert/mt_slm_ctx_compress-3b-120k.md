# 0xexpert/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario 0xexpert y publicado en Hugging Face. El modelo está especializado en una tarea muy concreta: comprimir contextos largos de sesiones de agentes de programación (hasta 120.000 tokens) en un resumen estructurado con nueve secciones, siguiendo el formato exigido por el validador de una arena de Bittensor (subred SN129, microtensor). No es un modelo de propósito general, sino una herramienta de compresión de contexto para pipelines de agentes.

La arquitectura subyacente es GraniteMoEHybrid, la familia de modelos híbridos de IBM presentada con Granite 4.0. El modelo cuenta con 3.191.396.096 parámetros totales (aproximadamente 3,2 mil millones) y se distribuye en formato safetensors con un repositorio de 6,4 GB. El ajuste se realizó mediante LoRA de rango 64 fusionada en tres etapas de entrenamiento, con datos reales y sintéticos del conjunto ctx-compress-3b-120k.

Su relevancia es acotada pero clara: cubre un nicho de infraestructura para agentes autónomos que necesitan mantener memoria comprimida de sesiones largas de programación. La licencia es "other" bajo el nombre microtensor-submission, lo que restringe su uso comercial fuera de los términos de microtensor.cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (hereda de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (contexto de sesión de agente) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission, https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro, un modelo de la familia Granite 4.0 de IBM que emplea la arquitectura GraniteMoEHybrid, una combinación de capas de mezcla de expertos y mecanismos híbridos. El ajuste fino se aplicó mediante LoRA de rango 64, posteriormente fusionada en los pesos, en precisión bf16. El entrenamiento se dividió en tres etapas con tasas de aprendizaje de 5,5e-5, 4e-5 y 1,8e-5 respectivamente, con decaimiento coseno por etapa, y 190, 120 y 80 pasos por etapa con semillas 7, 31 y 47.

Los datos provienen del split de entrenamiento de microtensor-io/ctx-compress-3b-120k, que combina sesiones reales y sintéticas. El autor aplicó un sobremuestreo selectivo: las sesiones con cinco o más referencias a nombres de fichero se ponderaron por tres, y las sesiones con sección de errores no vacía se ponderaron por dos. El objetivo de entrenamiento es producir un resumen en un formato de nueve encabezados que el validador de la arena exige, lo que convierte al modelo en un componente de un pipeline de evaluación más que en un asistente conversacional.

## Capacidades

- Compresión de contextos largos: recibe sesiones de agente de programación de hasta 120.000 tokens y genera un resumen estructurado en nueve encabezados.
- Formato de salida validado: el resumen sigue el esquema exigido por el validador de la arena de Bittensor SN129.
- Procesamiento de sesiones con referencias a ficheros: el entrenamiento prioriza sesiones con múltiples nombres de fichero, por lo que maneja bien ese tipo de contenido.
- Manejo de errores en el contexto: las sesiones con secciones de errores no vacías se ponderaron en el entrenamiento, lo que mejora la captura de fallos en el resumen.
- Generación de texto base: hereda las capacidades lingüísticas y de razonamiento del modelo Granite 4.0 subyacente.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Memoria de agentes de programación: el modelo comprime sesiones largas de un agente de código en un resumen de nueve secciones, que puede inyectarse como contexto condensado en turnos posteriores y reducir el consumo de ventana.
- Participación en la arena de Bittensor SN129: es su propósito declarado; el modelo está ajustado para producir la salida que el validador de la subred microtensor espera.
- Pipeline de compresión de contexto en producción: se puede integrar como paso previo a un modelo mayor, resumiendo el historial de una sesión de codificación antes de pasarlo a un LLM con ventana menor.
- Resumen de sesiones de depuración: gracias a la ponderación de sesiones con errores, es adecuado para condensar logs de depuración con ficheros afectados y causas raíz.
- Generación de documentación post-sesión: a partir del resumen estructurado se pueden derivar notas técnicas o entradas de changelog.
- Investigación sobre compresión de contexto: sirve como referencia de ajuste fino de un modelo de 3B para una tarea de compresión con formato fijo, útil para comparar metodologías de LoRA multi-etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más memoria para el contexto de 120.000 tokens, que puede elevar el requisito muy por encima de los 20 GB según la implementación de atención.
- GPU recomendadas: A100 40/80 GB o H100 para contextos completos de 120k tokens; en GPUs de consumo (RTX 4090 de 24 GB) el contexto completo es inviable sin cuantización o técnicas de atención eficiente.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantización y contextos reducidos; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers con torch_dtype bfloat16 (único método documentado por el autor); vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | 120k (entrada) | Compresion de contexto de agentes de codigo | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Proposito general | no disponible | Hugging Face |
| Modelos de resumen genericos de ~3B | no disponible | variable | Resumen de texto general | variable | Hugging Face |

La comparación directa con alternativas especializadas en compresión de contexto de agentes no está disponible en la información proporcionada. El modelo base Granite 4.0 h-micro es la referencia natural, pero sus especificaciones completas no se detallan en los datos disponibles.

## Limitaciones y advertencias

- Modelo de nicho: está ajustado exclusivamente para la tarea ctx_compress-3b-120k y el formato de nueve encabezados del validador de la arena; su rendimiento fuera de ese esquema no está validado.
- Licencia restrictiva: la licencia microtensor-submission remite a los términos de microtensor.cloud; el uso comercial fuera de ese marco requiere revisión legal.
- Idiomas no documentados: no se especifica qué idiomas soporta ni si el ajuste conserva el multilingüismo del modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar referencias a ficheros o causas de error en el resumen; no hay evaluación publicada de fidelidad.
- Contexto de 120k tokens: el requisito de memoria para procesar la ventana completa es elevado y no se documentan técnicas de atención eficiente ni cuantizaciones.
- Sin benchmarks: no hay métricas públicas de calidad, por lo que la evaluación depende del validador de la subred.
- Uso en producción: al ser un ajuste de un modelo de 3B con pocas descargas (19) y sin validación externa, conviene tratarlo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xexpert/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio de la subred: https://github.com/microtensor-io/microtensor-subnet
- Terminos de licencia: https://www.microtensor.cloud/terms
