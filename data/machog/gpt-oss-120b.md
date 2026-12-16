# machog/gpt-oss-120b

## Resumen

`machog/gpt-oss-120b` es una réplica publicada en Hugging Face del modelo `gpt-oss-120b` de OpenAI, un modelo de lenguaje de pesos abiertos disenado para razonamiento, tareas agénticas y casos de uso generales de desarrollador. Se trata de un modelo Mixture-of-Experts (MoE) de 117 000 millones de parámetros totales con 5 100 millones de parámetros activos por token, lo que permite ejecutarlo en una única GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantización MXFP4 aplicada durante el post-entrenamiento.

La relevancia de este modelo radica en que OpenAI lo publica bajo licencia Apache 2.0, sin restricciones copyleft ni riesgo de patentes, e incluye capacidades nativas de function calling, navegación web, ejecución de código Python y salidas estructuradas. Además, expone la cadena de pensamiento completa y permite configurar el esfuerzo de razonamiento (bajo, medio, alto) según los requisitos de latencia.

El repositorio `machog/gpt-oss-120b` tiene 0 descargas y 0 likes en el momento de la consulta, con un tamaño de 195,8 GB y fecha de creación 2026-12-16. La model card del repositorio replica la documentación oficial de `openai/gpt-oss-120b`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parámetros totales | 117 000 millones (117B) |
| Parámetros activos | 5 100 millones (5,1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (pesos MoE cuantizados en post-entrenamiento); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 117B parámetros totales y 5,1B activos por token. Los pesos de las capas MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, lo que reduce el espacio de memoria lo suficiente para que el modelo quepa en una única GPU de 80 GB. Todas las evaluaciones publicadas se realizaron con esta misma cuantización MXFP4.

El modelo fue entrenado con el formato de respuesta `harmony` de OpenAI y debe utilizarse exclusivamente con dicho formato, ya que de lo contrario no funciona correctamente. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el modelo es completamente ajustable mediante fine-tuning de parámetros y que expone la cadena de pensamiento completa para facilitar la depuración.

## Capacidades

- Generación de texto conversacional y razonamiento configurable en tres niveles de esfuerzo (bajo, medio, alto).
- Cadena de pensamiento completa accesible (etiquetas think), orientada a depuración y no a mostrarse al usuario final.
- Function calling nativo y salidas estructuradas (Structured Outputs).
- Capacidades agénticas: navegación web y ejecución de código Python.
- Razonamiento multi-paso para tareas complejas.
- Fine-tuning completo de parámetros.
- Compatibilidad con endpoints y servidores OpenAI-compatible (vLLM, Transformers Serve).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con function calling para consultar sistemas internos (pedidos, tickets, estado de cuenta) mediante herramientas definidas por el desarrollador, con esfuerzo de razonamiento bajo para minimizar latencia.
- Generación de código en producción: gracias al soporte de salidas estructuradas y ejecución de Python, puede integrarse en pipelines de CI/CD para generar parches, escribir tests o validar fragmentos de código antes de aplicarlos.
- Agentes autónomos de investigación: la combinación de navegación web nativa y razonamiento multi-paso permite construir agentes que buscan información, la sintetizan y producen informes estructurados sin orquestación externa compleja.
- Asistentes de análisis de datos: con ejecución de código Python y salidas estructuradas, el modelo puede interpretar consultas en lenguaje natural, generar y ejecutar código de análisis y devolver resultados en formato JSON.
- Sistemas de razonamiento con presupuesto de latencia: el ajuste de esfuerzo de razonamiento (low/medium/high) permite desplegar el mismo modelo en escenarios que van desde respuestas rápidas hasta análisis profundos, optimizando coste por consulta.
- Despliegue en infraestructura propia de una sola GPU: al caber en una H100 o MI300X de 80 GB con cuantización MXFP4, es adecuado para organizaciones que necesitan inferencia de alta capacidad sin clústeres multi-GPU.
- Depuración de razonamiento: la exposición completa de la cadena de pensamiento permite auditar por qué el modelo llegó a una conclusión, útil en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo está diseñado para ejecutarse en una única GPU de 80 GB (NVIDIA H100 o AMD MI300X) con cuantización MXFP4.
- GPU recomendadas: NVIDIA H100 80 GB, AMD MI300X 80 GB.
- GPU de consumo: no cabe en GPU de consumo convencionales; la model card sugiere Ollama para hardware de consumo, pero no especifica qué configuraciones son viables para la variante de 120B.
- Opciones de despliegue: vLLM (versión 0.10.1+gptoss con wheels específicos), Transformers, Transformers Serve (servidor OpenAI-compatible), Ollama (`ollama pull gpt-oss:120b`), LM Studio (`lms get openai/gpt-oss-120b`), implementaciones de referencia en PyTorch/Triton.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-120b | 117B / 5,1B | no disponible | Apache 2.0 | Pesos abiertos |
| gpt-oss-20b | 21B / 3,6B | no disponible | Apache 2.0 | Pesos abiertos |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información proporcionada es `gpt-oss-20b`, la variante menor de la misma familia, orientada a menor latencia y casos de uso locales o especializados, con 21B parámetros totales y 3,6B activos, ejecutable en 16 GB de memoria.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato de respuesta `harmony`; de lo contrario no funciona correctamente.
- La cadena de pensamiento completa no está pensada para mostrarse a usuarios finales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones copyleft ni riesgo de patentes.
- El repositorio `machog/gpt-oss-120b` es una réplica de terceros con 0 descargas y 0 likes; para producción se recomienda verificar la procedencia de los pesos frente al repositorio oficial `openai/gpt-oss-120b`.
- El tamaño del repositorio (195,8 GB) es sustancialmente mayor que el esperado para pesos MXFP4 en una sola GPU de 80 GB, lo que sugiere que puede contener múltiples formatos o copias; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/machog/gpt-oss-120b
- Repositorio oficial: https://huggingface.co/openai/gpt-oss-120b
- Variante menor: https://huggingface.co/openai/gpt-oss-20b
- Colección gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Model card (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del proyecto: https://gpt-oss.com
- Guías (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
