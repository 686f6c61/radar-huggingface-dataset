# KRxEspork-JiWu/JiWu-SysAgent-1.1-65b-1.3-distilled-flash

## Resumen

JiWu-SysAgent-1.1-65b-1.3-distilled-flash es un modelo de lenguaje de tipo transformer publicado por el colectivo KRxEspork-JiWu, especializado en chino tradicional y orientado al mercado de Taiwán. Se trata de un destilado del modelo base JiWu-SysAgent-1.1-Ultra-150.5b, un modelo de aproximadamente 150.500 millones de parámetros, del que hereda el conocimiento mediante destilación (distillation) para reducir su huella a unos 65.000 millones de parámetros. El sufijo "flash" sugiere una variante optimizada para inferencia rápida o con menor coste computacional.

El modelo se distribuye bajo licencia Apache 2.0 pero con acceso restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones de uso antes de la descarga. Está etiquetado como compatible con endpoints y con la librería transformers, y su propósito declarado es el de un agente de sistema (SysAgent), es decir, un modelo diseñado para orquestar tareas, llamadas a herramientas y flujos multi-paso en entornos de sistema.

La información pública disponible es muy limitada: no se han publicado resultados de benchmarks, no hay datos sobre la longitud de contexto, la composición del dataset de entrenamiento ni los detalles exactos de la arquitectura más allá de su naturaleza transformer. Esta ficha refleja fielmente lo que se puede verificar y marca como "no disponible" todo aquello que la model card no especifica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (destilado del modelo base JiWu-SysAgent-1.1-Ultra-150.5b) |
| Parámetros totales | ~65.000 millones (según el nombre del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh), con especialización en chino tradicional y Taiwán |
| Licencia | Apache 2.0 (acceso restringido/gated) |
| Formato de pesos | safetensors (formato estándar de transformers; no confirmado explícitamente) |

## Arquitectura y entrenamiento

El modelo es un transformer destilado. El nombre indica que se ha obtenido mediante destilación de conocimiento a partir de JiWu-SysAgent-1.1-Ultra-150.5b, un modelo de aproximadamente 150.500 millones de parámetros, reduciendo el tamaño hasta unos 65.000 millones. La destilación permite conservar parte de las capacidades del modelo profesor con un coste de inferencia significativamente menor, aunque a costa de una pérdida de rendimiento que no se ha cuantificado públicamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). El sufijo "flash" en el nombre sugiere una variante orientada a velocidad de inferencia, pero no se documenta el mecanismo concreto. Tampoco se detalla si el modelo incorpora modos de razonamiento extendido, tool calling nativo o capacidades multimodales.

## Capacidades

- Generación de texto en chino, con especial atención al chino tradicional y a las convenciones lingüísticas de Taiwán.
- Orientación a tareas de agente de sistema (SysAgent): orquestación de tareas y flujos multi-paso, según el nombre y la línea de modelos de la que deriva.
- Herencia de conocimiento del modelo base de 150.500 millones de parámetros mediante destilación.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: inferido del nombre del modelo, no documentado en detalle.
- Capacidades multilingües: limitadas al chino según la etiqueta de idioma; no se declaran otros idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Atención al cliente en chino tradicional: el modelo puede gestionar conversaciones multi-turno en el mercado de Taiwán, aprovechando su especialización lingüística y su herencia del modelo base de mayor tamaño. Adecuado para empresas que operan en Taiwán y necesitan un modelo que respete las convenciones del chino tradicional.
- Orquestación de agentes de sistema: dado su nombre y orientación (SysAgent), puede emplearse para coordinar llamadas a herramientas y ejecutar flujos de trabajo multi-paso en entornos de automatización, siempre que se valide el soporte real de tool calling.
- Asistentes internos para documentación técnica en chino tradicional: generación y resumen de documentación, con la ventaja de un modelo destilado que reduce el coste de inferencia frente al modelo profesor de 150.500 millones de parámetros.
- Prototipado rápido en entornos con recursos limitados: al ser un destilado de 65.000 millones de parámetros, permite desplegar un modelo de gran tamaño en infraestructuras más modestas que las requeridas por el modelo base, facilitando pruebas de concepto.
- Procesamiento de textos administrativos y legales taiwaneses: su especialización en chino tradicional lo hace candidato para tareas de clasificación, extracción y resumen de documentos con terminología local.
- Investigación sobre destilación de modelos: útil como caso de estudio para comparar el rendimiento de un destilado de 65.000 millones frente a su profesor de 150.500 millones en tareas de chino tradicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Como referencia orientativa, un modelo de 65.000 millones de parámetros en precisión de 16 bits requiere aproximadamente 130 GB de VRAM solo para los pesos; en cuantización de 8 bits, unos 65 GB; en 4 bits, unos 33 GB. Estas cifras son estimaciones genéricas y no proceden de la model card.
- GPU recomendadas: para 16 bits, múltiples A100/H100 (por ejemplo, 2× A100 80 GB o 2× H100 80 GB); para cuantizaciones de 8 o 4 bits, una sola A100 80 GB o H100 80 GB podría ser suficiente.
- ¿Cabe en GPU de consumo? En cuantización de 4 bits podría intentarse en una RTX 4090 (24 GB) con offloading parcial, pero no está confirmado ni recomendado sin validación.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| JiWu-SysAgent-1.1-65b-1.3-distilled-flash | ~65.000 M | no disponible | Apache 2.0 | Gated | Destilado de 150.5B, chino tradicional |
| JiWu-SysAgent-1.1-Ultra-150.5b (modelo base) | ~150.500 M | no disponible | no disponible | no disponible | Modelo profesor, mayor coste de inferencia |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos equivalentes en la misma categoría |

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated en Hugging Face; es necesario aceptar las condiciones de uso antes de descargarlo, lo que puede retrasar su integración en pipelines automatizados.
- Idiomas limitados: solo se declara chino (zh), con especialización en chino tradicional y Taiwán; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Pérdida por destilación: al ser un destilado de un modelo de 150.500 millones de parámetros, es previsible una merma de capacidades respecto al profesor, no cuantificada públicamente.
- Falta de documentación: no se han publicado benchmarks, datos de entrenamiento, longitud de contexto ni detalles de arquitectura, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni evaluaciones publicadas, no se puede estimar la tasa de alucinación.
- Sesgos conocidos: no documentados; la especialización en una región concreta (Taiwán) puede introducir sesgos culturales o lingüísticos no evaluados.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo gated conviene revisar las condiciones adicionales de acceso antes de desplegarlo en producción.
- Soporte de tool calling y agentes: inferido del nombre, no confirmado; debe validarse empíricamente antes de usarlo en flujos de agentes críticos.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-65b-1.3-distilled-flash
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
