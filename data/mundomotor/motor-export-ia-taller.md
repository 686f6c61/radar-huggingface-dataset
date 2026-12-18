# MundoMotor/motor-export-ia-taller

## Resumen

`MundoMotor/motor-export-ia-taller` es un ajuste fino (LoRA fusionado y cuantizado a Q4_K_M) de Qwen2.5-0.5B-Instruct, publicado por MundoMotor bajo licencia Apache 2.0. Su tarea es muy acotada: convertir dictados de recepción de un taller mecánico en un JSON estructurado con los campos `marca`, `modelo`, `cliente`, `km`, `averias`, `trabajos` y `recambios`. El modelo está pensado para ejecutarse en el propio teléfono, sin conexión, dentro de la aplicación Motor Export.

Con 494.032.768 parámetros y un repositorio de 0,4 GB en formato GGUF, el modelo está optimizado para inferencia local con llama.cpp en dispositivos con recursos limitados. El autor indica que el entrenamiento se realizó únicamente con ejemplos inventados y que no contiene datos de clientes. La aplicación verifica cada campo extraído contra el dictado original antes de proponerlo, lo que reduce el riesgo de errores en producción.

Su relevancia radica en ser un ejemplo de ajuste fino hiperespecializado sobre un modelo pequeño: en lugar de un asistente generalista, se obtiene un extractor de entidades en español para un dominio concreto, desplegable offline en móvil y con una huella de memoria mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA, que posteriormente se fusionó con los pesos originales y se cuantizó a Q4_K_M para su distribución en GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales más allá del ajuste supervisado.

La innovación principal es de dominio, no arquitectónica: el modelo está especializado en extracción de entidades estructuradas a partir de texto dictado en español, con un esquema JSON fijo de siete campos. El autor declara que el entrenamiento se realizó solo con ejemplos inventados, sin datos reales de clientes, lo que simplifica el cumplimiento normativo en un contexto de tratamiento de datos personales.

## Capacidades

- Generación de texto en español orientada a la extracción de datos estructurados.
- Conversión de dictados de recepción de taller en JSON con los campos `marca`, `modelo`, `cliente`, `km`, `averias`, `trabajos` y `recambios`.
- Ejecución offline en dispositivos móviles mediante llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Capacidad conversacional básica heredada del modelo base.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni razonamiento extendido.

## Casos de uso

- Recepción de vehículos en taller: el modelo transforma el dictado del recepcionista en un registro JSON estructurado que se puede volcar directamente a la base de datos del taller, eliminando la transcripción manual.
- Aplicación móvil offline para talleres rurales o con mala cobertura: al ejecutarse en el teléfono con llama.cpp y un GGUF Q4_K_M de 0,4 GB, funciona sin conexión a internet.
- Integración en flujos de gestión de órdenes de reparación: el JSON generado alimenta el sistema de presupuestos y la asignación de recambios, con validación posterior contra el dictado original.
- Asistencia a mecánicos con manos ocupadas: el dictado por voz se convierte en datos estructurados sin necesidad de teclado.
- Prototipado de asistentes de extracción de entidades en español: sirve como referencia de ajuste fino sobre un modelo de 0,5B para tareas de parsing de dominios específicos.
- Despliegue en entornos con requisitos estrictos de privacidad: al no contener datos de clientes en el entrenamiento y ejecutarse localmente, evita el envío de información sensible a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB con cuantización Q4_K_M, según el tamaño del repositorio (0,4 GB) y el overhead de contexto.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en la mayoría de teléfonos móviles modernos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| MundoMotor/motor-export-ia-taller | 494 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Extraccion JSON de dictados de taller (es) |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible | Apache 2.0 | safetensors, GGUF | Asistente generalista multilingue |
| Qwen2.5-0.5B (base) | 494 M | no disponible | Apache 2.0 | safetensors | Modelo base sin instrucciones |

El modelo ajustado hereda tamaño y licencia del base, pero restringe su utilidad al dominio del taller. Frente al Qwen2.5-0.5B-Instruct original, pierde generalidad y gana precisión en el esquema JSON específico. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está especializado en un único esquema JSON; fuera de ese dominio su utilidad es muy limitada y puede degradarse respecto al modelo base.
- Al estar entrenado solo con ejemplos inventados, puede fallar ante vocabulario real de taller, marcas poco comunes o dictados con ruido.
- Riesgo de alucinación en campos numéricos como `km` o en nombres de recambios; el autor recomienda verificar cada dato contra el dictado original, algo que la app Motor Export ya implementa.
- Contexto limitado por el modelo base (no especificado en la información disponible); no apto para dictados muy largos.
- Solo soporta español.
- Licencia Apache 2.0: permite uso comercial, pero se deben mantener los avisos de atribución a Alibaba Cloud y a MundoMotor.
- No se documentan benchmarks ni evaluación cuantitativa; el rendimiento real en producción no está verificado públicamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/MundoMotor/motor-export-ia-taller
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
