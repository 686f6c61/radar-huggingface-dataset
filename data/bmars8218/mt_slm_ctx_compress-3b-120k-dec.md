# bmars8218/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino (fine-tuning) del modelo `ibm-granite/granite-4.0-h-micro` de IBM, desarrollado por el usuario `bmars8218` para la arena `ctx_compress-3b-120k-dec` de la plataforma Microtensor. Su propósito es muy concreto: leer una sesión completa de un agente de programación (agent session) y generar un resumen de compactación estructurado en nueve encabezados, con listas numeradas y contadas, de forma que la generación termine de manera limpia y predecible.

El modelo hereda la arquitectura híbrida `granitemoehybrid` del base de IBM, con aproximadamente 3.190 millones de parámetros totales y un repositorio de 6,4 GB en safetensors. El ajuste se realizó mediante LoRA con rango 64 y alpha 128 aplicado sobre las capas de atención, la proyección de entrada de Mamba y el MLP compartido, fusionado posteriormente en bf16.

Es relevante en el nicho de la compactación de contexto para agentes: en lugar de un modelo generalista, ofrece una salida formateada y determinista pensada para integrarse en bucles de agentes que necesitan resumir sesiones largas (hasta 120k tokens) sin desbordar la ventana de contexto. La licencia es `microtensor-submission`, distinta de la Apache 2.0 del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, heredada de granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (objetivo de la arena) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (enlace a microtensor.cloud/terms) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro` en el commit `d5f01a3ea75f`, un transformer híbrido que combina capas de atención con capas Mamba. Sobre esa base se aplicó un ajuste LoRA con rango 64 y alpha 128 sobre las capas de atención, la proyección de entrada (`in_proj`) de Mamba y el MLP compartido; los pesos resultantes se fusionaron en bf16. El registro del proceso de entrenamiento se conserva en `training/recipe.json`.

Los datos de entrenamiento provienen del split público de la arena (`microtensor-io/ctx-compress-3b-120k`), con objetivos construidos de forma determinista a partir de la sesión y sus etiquetas. El objetivo declarado es que el modelo lea una sesión de agente de programación y escriba el resumen de compactación con nueve encabezados y listas contadas y numeradas, de modo que la generación se detenga limpiamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agentes de programación, con estructura fija de nueve encabezados.
- Producción de listas numeradas y contadas que favorecen una terminación limpia de la generación.
- Procesamiento de sesiones de hasta 120k tokens, según el objetivo de la arena.
- Carga directa con `AutoModelForCausalLM` desde la raíz del repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del caso de compactación.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Compactación de sesiones de agentes de programación: el modelo recibe una sesión larga (hasta 120k tokens) y devuelve un resumen estructurado en nueve encabezados que puede inyectarse de nuevo en el contexto del agente, liberando ventana para continuar la tarea.
- Memoria a largo plazo en asistentes de código: al finalizar cada bloque de trabajo, el resumen generado se almacena como memoria persistente y se recupera en sesiones posteriores, reduciendo la pérdida de información entre turnos.
- Integración en pipelines de CI/CD para agentes: tras una ejecución de agente sobre un repositorio, el modelo resume lo ocurrido y los cambios pendientes, generando un artefacto legible por humanos y por otros agentes.
- Traspaso entre agentes (handoff): un agente que agota su contexto genera un resumen con este modelo y lo entrega a un agente sucesor, manteniendo continuidad sin repetir el historial completo.
- Auditoría y trazabilidad: el formato de listas numeradas y contadas facilita la revisión automática de que el resumen cubre los puntos esperados de la sesión, útil en entornos con requisitos de registro.
- Generación de informes de sesión para equipos: el resumen estructurado sirve como base para notas de release o informes de progreso de tareas de desarrollo asistidas por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 3.191 millones de parámetros en bf16, los pesos ocupan aproximadamente 6,4 GB; en fp16 serían similares. En cuantizaciones de 8 bits se estiman en torno a 3,5-4 GB, y en 4 bits en torno a 2-2,5 GB, aunque no se confirman formatos de cuantización publicados.
- GPU recomendadas: tarjetas con al menos 8-10 GB de VRAM para bf16 (por ejemplo, RTX 3070/4060 Ti o superiores); para sesiones de 120k tokens se requiere memoria adicional de KV cache y GPU de mayor capacidad (A100, H100 o RTX 4090).
- Cabe en GPU de consumo: sí, en bf16 en tarjetas de 8 GB o más para contextos moderados; los contextos de 120k exigen GPUs de gama alta o cuantización agresiva.
- Opciones de despliegue: al cargar con `AutoModelForCausalLM`, es compatible con frameworks estándar de Hugging Face (Transformers, TGI, vLLM); llama.cpp y Ollama requerirían conversión a GGUF, no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3.191 M | hasta 120k | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Modelo base generalista híbrido | Apache 2.0 | Hugging Face |
| Alternativas de compactación de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compactación de sesiones de agente no está documentado y probablemente sea limitado.
- Licencia `microtensor-submission` distinta de la Apache 2.0 del base: es imprescindible revisar los términos en microtensor.cloud/terms antes de cualquier uso comercial.
- Idiomas soportados no declarados; se desconoce su comportamiento fuera del inglés técnico de las sesiones de programación.
- Riesgo de alucinación en los resúmenes: al ser un modelo generativo, puede omitir o inventar detalles de la sesión; conviene validar la salida en flujos críticos.
- Sin descargas ni likes en el momento de la ficha: no hay evidencia de uso en producción ni validación independiente.
- El contenido de `training/` es material de registro para validadores y no se puntúa; no debe interpretarse como parte del modelo desplegable.
- Sin datos publicados de benchmarks, latencia, throughput ni cuantizaciones probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bmars8218/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms
