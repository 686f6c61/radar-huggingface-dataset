# chantysothy/Qwen4-35B-A3B-Khmer-GGUF

## Resumen

Qwen4-35B-A3B-Khmer-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chantysothy en Hugging Face. Se trata de una adaptación orientada a la traducción y generación de texto en jemer (khmer), con soporte declarado para jemer, inglés, francés y chino. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 35.913.009.024 parámetros totales, del cual se desconoce el número exacto de parámetros activos por token en la información disponible.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: el procesamiento de lenguaje natural en jemer, un idioma de bajos recursos con escasa representación en modelos abiertos. Al estar empaquetado en GGUF, el modelo está pensado para inferencia local eficiente mediante llama.cpp u otros runtimes compatibles, lo que facilita su despliegue en hardware de consumo.

No obstante, conviene señalar que el repositorio presenta cero descargas y cero likes en el momento de la consulta, y que el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. La información pública sobre datos de entrenamiento, benchmarks y detalles de la cuantización es muy limitada, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tag `qwen4_moe` |
| Parametros totales | 35.913.009.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | jemer (km), ingles (en), frances (fr), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 22,0 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) según la etiqueta `qwen4_moe` del repositorio. Los parámetros totales ascienden a 35.913.009.024, aunque se desconoce cuántos se activan por token, dato que no figura en la información proporcionada. El tamaño del repositorio (22,0 GB) sugiere una cuantización de aproximadamente 4-5 bits efectivos para el conjunto de pesos, coherente con un GGUF de tipo Q4 o Q5, aunque el nivel exacto no se especifica.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá de lo que aporte el modelo base, cuyo detalle no se incluye en la información disponible. La adaptación al jemer parece haber sido realizada por el autor del repositorio (chantysothy), pero no se describe el procedimiento de ajuste ni los datos utilizados.

## Capacidades

- Generación de texto conversacional, con etiqueta `conversational` en el repositorio.
- Traducción entre jemer, inglés, francés y chino, según los idiomas declarados y la etiqueta `translation`.
- Procesamiento de lenguaje natural en jemer, idioma de bajos recursos.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con infraestructura de inferencia estándar.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible en la información.

## Casos de uso

- Traducción jemer-inglés en documentación técnica: el modelo puede traducir manuales y guías gracias a su soporte declarado de ambos idiomas, aunque la calidad debe validarse con muestras reales dado que no hay benchmarks publicados.
- Atención al cliente en jemer: adecuado para conversaciones multi-turno en un idioma poco cubierto por otros modelos abiertos, desplegable localmente en formato GGUF.
- Localización de contenido para el mercado camboyano: traducción de materiales de marketing o interfaces desde inglés o francés hacia jemer.
- Procesamiento de documentos multilingües en jemer, chino, francés e inglés: útil en organismos o empresas que operan en varios de estos idiomas simultáneamente.
- Investigación en PLN para lenguas de bajos recursos: sirve como punto de partida para estudiar el rendimiento de modelos MoE grandes en jemer.
- Despliegue en entornos con recursos limitados: al estar en GGUF (22 GB), puede ejecutarse en estaciones de trabajo con GPU de consumo alta o incluso en CPU con llama.cpp, sin depender de infraestructura en la nube.
- Generación de texto asistida en jemer para redacción de borradores, con revisión humana posterior dada la ausencia de datos de fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,0 GB en GGUF, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) para cargar los pesos, más overhead para el contexto y el estado de inferencia. Estimo un mínimo práctico de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, justo al límite), RTX A6000 (48 GB). Para cuantizaciones más agresivas podría caber en GPUs de 16 GB, pero el nivel exacto de cuantización no está especificado.
- ¿Cabe en GPU de consumo? Sí, probablemente en RTX 4090 (24 GB) con cuantización Q4, y en RTX 3090 (24 GB); en GPUs de 16 GB o menos requeriría cuantizaciones más bajas no confirmadas.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere también despliegue vía endpoints gestionados.
- Latencia y throughput: no disponibles. Al ser un MoE, la latencia dependerá del número de parámetros activos, dato no publicado.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas, ya que no se conocen benchmarks ni el número de parámetros activos del modelo. Como referencia cualitativa:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Khmer-GGUF | 35,9 B (MoE) | no disponible | Apache 2.0 | GGUF | Especializado en jemer, acceso gated |
| Qwen/Qwen4-35B-A3B (base) | 35,9 B (MoE) | no disponible | Apache 2.0 (presumible) | safetensors | Modelo base sin adaptación al jemer |
| Otros modelos de traducción al jemer | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una adaptación de un modelo base sin información sobre su dataset, no puede descartarse la presencia de sesgos heredados.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad de las traducciones o generaciones.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; el soporte se limita a jemer, inglés, francés y chino, sin garantías fuera de estos idiomas.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene verificar los términos exactos del modelo base.
- Caveats para producción: el repositorio tiene cero descargas y cero likes, lo que indica ausencia de validación comunitaria; el nivel de cuantización no está especificado, lo que dificulta estimar la pérdida de calidad; no se documentan datos de entrenamiento ni evaluaciones, por lo que su uso en producción requiere una validación exhaustiva propia.
- El modelo base Qwen/Qwen4-35B-A3B no está descrito en la información proporcionada, por lo que se desconoce su comportamiento original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chantysothy/Qwen4-35B-A3B-Khmer-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
