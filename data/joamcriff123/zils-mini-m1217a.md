# joamCriff123/zils-mini-m1217a

## Resumen

`zils-mini-m1217a` es un modelo de decisión (decision-model) publicado por el usuario joamCriff123 en Hugging Face, construido como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B. Según la model card, forma parte de un "d3-mini decision body" destinado al pool mini de la subred Zils 127, lo que sugiere un uso orientado a tareas de decisión dentro de una infraestructura o red específica más que a un asistente conversacional genérico.

El modelo se distribuye en formato transformers con pesos safetensors, requiere `custom_code` (código propio del autor para cargar la arquitectura) y expone un pipeline de `feature-extraction`. Los metadatos del Hub indican 4.539.265.536 parámetros totales y un tamaño de repositorio de 9,1 GB, coherente con pesos en precisión de 16 bits. La licencia declarada es Apache-2.0.

Su relevancia es limitada fuera de su contexto original: no tiene descargas ni likes, la model card es mínima y no documenta datos de entrenamiento, benchmarks ni idiomas. Resulta útil como referencia de un finetune de Qwen3.5-4B para decisión, pero cualquier evaluación rigurosa exige pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (etiqueta `qwen3_5`), con `custom_code` |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, según la etiqueta `qwen3_5` y el campo `base_model: Qwen/Qwen3.5-4B`. Se trata de un transformer de aproximadamente 4,54 mil millones de parámetros, ajustado mediante finetune a partir del checkpoint base. El repositorio incluye código personalizado (`custom_code`), lo que implica que la carga no funciona con una configuración estándar de transformers sin ejecutar código remoto del autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. La model card únicamente indica que es un "d3-mini decision body" para el pool mini de la subred Zils 127, sin detallar el procedimiento de ajuste ni los objetivos de entrenamiento.

## Capacidades

- Tareas de decisión: el modelo está etiquetado como `decision-model` y orientado a un pool específico de la subred Zils 127; se desconoce el formato exacto de entrada y salida.
- Extracción de características: el pipeline declarado es `feature-extraction`, por lo que puede emplearse para generar representaciones vectoriales.
- Generación de texto: heredada del base Qwen3.5-4B, aunque no está documentada ni verificada en esta ficha.
- Razonamiento, código y matemáticas: no disponible como capacidad documentada; depende del comportamiento del finetune, no especificado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación y toma de decisiones en pipelines internos de la subred Zils: el modelo está diseñado explícitamente como "decision body" para el pool mini, por lo que su uso natural es servir de componente de decisión dentro de esa infraestructura.
- Extracción de embeddings para búsqueda semántica: al declarar pipeline `feature-extraction`, puede integrarse en un índice vectorial para recuperación de documentos o similitud entre textos.
- Filtrado y enrutado de peticiones: un modelo de ~4,5 B ajustado para decisión puede actuar como clasificador previo que dirija consultas hacia modelos mayores o herramientas concretas.
- Evaluación comparativa de finetunes: sirve como caso de estudio de cómo un ajuste sobre Qwen3.5-4B modifica el comportamiento del base en tareas de decisión.
- Prototipado de agentes con código personalizado: al requerir `custom_code`, es adecuado para experimentar con arquitecturas de carga propias en entornos de investigación controlados.
- Base para nuevos finetunes: al estar bajo Apache-2.0 y partir de Qwen3.5-4B, puede reutilizarse como punto de partida en experimentos de ajuste adicional, siempre que se respeten las atribuciones del NOTICE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, alrededor de 9 GB solo para pesos (coherente con el repo de 9,1 GB); en cuantización de 8 bits, ~4,5-5 GB; en 4 bits, ~2,5-3 GB más overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) con holgura en fp16.
- Cabe en consumer GPU: sí, en tarjetas de 12-16 GB con cuantización de 8 o 4 bits; en 24 GB incluso en fp16.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por `custom_code`); vLLM, TGI, llama.cpp u Ollama solo si se genera previamente una conversión compatible, ya que el repo no incluye GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-mini-m1217a | ~4,54 B | No disponible | Sin benchmarks | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 B | No disponible en esta ficha | No disponible | Apache-2.0 (según base) | Hugging Face, modelo oficial |
| Finetunes comunitarios de Qwen3.5-4B | ~4 B | Variable | No disponible | Variable | Hugging Face |

La comparación directa más relevante es con el propio Qwen/Qwen3.5-4B, del que este modelo es un finetune; no se han publicado métricas que permitan cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un finetune sobre Qwen3.5-4B, hereda los sesgos del base, que no se detallan en la información disponible.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card exige consultar LICENSE y NOTICE para las atribuciones de los componentes upstream (Qwen3.5-4B).
- `custom_code`: la carga requiere ejecutar código del autor con `trust_remote_code=True`, lo que supone un riesgo de seguridad en producción si no se audita.
- Madurez: 0 descargas, 0 likes, model card mínima y creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento.
- Propósito restringido: el modelo está descrito para un pool concreto de la subred Zils 127; su comportamiento fuera de ese contexto no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-mini-m1217a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
