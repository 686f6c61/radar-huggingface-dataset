# 0pentensor/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tuning) del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario 0pentensor. El modelo está especializado en una tarea muy concreta: comprimir contextos largos de sesiones de agentes de programación (hasta 120.000 tokens) y generar un resumen estructurado en un formato de nueve encabezados exigido por el validador de una arena competitiva.

El modelo se ha entrenado para la tarea `ctx_compress-3b-120k` dentro del pool de SLM (small language models) de la subred Bittensor SN129, gestionada por microtensor. Su relevancia es acotada y muy específica: no es un modelo de propósito general, sino una herramienta de compresión de contexto orientada a pipelines de agentes de código que necesitan reducir el estado de una sesión larga a un resumen manejable sin perder información relevante.

Con 3.191.396.096 parámetros totales y un tamaño de repositorio de 6,4 GB en formato safetensors, hereda la arquitectura híbrida de la familia Granite 4.0 (granitemoehybrid). La licencia es "other", bajo el nombre microtensor-submission, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, heredada de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (contexto de entrada de la tarea de compresion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro, un modelo de la familia Granite 4.0 de IBM con arquitectura híbrida (granitemoehybrid), que combina mecanismos de atención con componentes de tipo mezcla de expertos. El ajuste fino se realizó mediante LoRA de rango 64, posteriormente fusionado (merged) en los pesos base en precisión bf16.

El entrenamiento empleó una tasa de aprendizaje de 2,8e-5 con calentamiento (warmup) de 10 pasos y decaimiento coseno, durante 85 pasos con parada temprana guiada por evaluación y semilla 7. Los datos provienen del split de entrenamiento del conjunto microtensor-io/ctx-compress-3b-120k, que combina ejemplos reales y sintéticos tras un filtrado de calidad. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Compresión de contexto largo: resume sesiones de agentes de programación de hasta 120.000 tokens en un formato estructurado de nueve encabezados.
- Generación de resúmenes estructurados: produce salidas conformes al esquema exigido por el validador de la arena de Bittensor SN129.
- Procesamiento de contextos de código: entrenado específicamente sobre sesiones de agentes de programación, por lo que maneja trazas, comandos y estados de sesión.
- Generación de texto: conserva las capacidades de generación del modelo base Granite 4.0 h-micro, aunque el ajuste está orientado a la tarea de compresión.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Compresión de estado en agentes de código: el modelo toma una sesión larga de un agente de programación (hasta 120k tokens) y la reduce a un resumen de nueve encabezados, permitiendo que el agente continúe trabajando sin agotar la ventana de contexto.
- Pipelines de memoria a largo plazo: integrar el modelo como paso de compactación periódica en un sistema de agentes que acumula historial, sustituyendo el historial completo por el resumen generado.
- Participación en la arena de Bittensor SN129: el modelo está entrenado para la tarea `ctx_compress-3b-120k` del pool de SLM, por lo que puede desplegarse directamente como nodo de la subred.
- Evaluación de calidad de resúmenes: usar el modelo como referencia para comparar la fidelidad de resúmenes de contexto generados por otros sistemas en el mismo formato de nueve encabezados.
- Reducción de costes de inferencia en agentes: al comprimir el contexto antes de pasarlo a un modelo mayor, se reduce el número de tokens de entrada y, por tanto, el coste por llamada.
- Investigación sobre compresión de contexto: servir como punto de partida (fine-tuning adicional) para estudiar técnicas de resumen jerárquico en dominios de código.
- Prototipado de herramientas de desarrollo: incorporar el modelo en un IDE o CLI de agente para generar resúmenes automáticos de sesiones de depuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para los pesos, más el espacio para la caché KV, que crece de forma significativa con contextos de hasta 120.000 tokens.
- Contextos de 120k tokens: la caché KV puede superar con creces el tamaño de los pesos; se recomienda GPU con 24 GB o más (RTX 4090, A100 40GB, H100) para trabajar con el contexto máximo.
- GPU consumer: cabe en bf16 en una RTX 4090 o RTX 3090 (24 GB) para contextos moderados; para el contexto completo de 120k puede ser necesario cuantizar o usar atención con memoria eficiente.
- Opciones de despliegue: transformers (según la model card), vLLM y TGI para servir en producción; llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | 120k (entrada de tarea) | Compresion de contexto de agentes de codigo | other (microtensor-submission) |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Proposito general | no disponible |
| Alternativas de compresion de contexto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado únicamente para la tarea de compresión de contexto en el formato de nueve encabezados; su rendimiento fuera de esa tarea no está documentado.
- Licencia restrictiva: la licencia "other" (microtensor-submission) remite a los términos de microtensor.cloud, que condicionan el uso comercial; es necesario revisarlos antes de desplegar en producción.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles al resumir sesiones largas, lo que es especialmente crítico si el resumen se usa como estado operativo de un agente.
- Idiomas no especificados: no se documenta qué idiomas soporta; no se recomienda asumir un buen rendimiento en castellano sin evaluarlo.
- Contexto máximo de 120k: superar ese límite o acercarse a él puede degradar la calidad del resumen y disparar los requisitos de memoria.
- Datos de entrenamiento limitados: solo 85 pasos de ajuste LoRA con parada temprana; el ajuste es ligero y puede no generalizar bien a dominios de código distintos de los del dataset.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Fecha de creación futura en los metadatos (2026-12-02): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/0pentensor/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Subred Bittensor SN129 (microtensor): https://github.com/microtensor-io/microtensor-subnet
- Términos de licencia: https://www.microtensor.cloud/terms
- Dataset de entrenamiento: microtensor-io/ctx-compress-3b-120k (referenciado en la model card, sin URL directa disponible)
