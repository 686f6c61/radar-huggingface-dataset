# doubtsjohn/zils-lite-w52-h2

## Resumen

`zils-lite-w52-h2` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario doubtsjohn en Hugging Face bajo licencia Apache-2.0. Se presenta como un "decision body" para Zils (`d3-lite`), lo que sugiere que está diseñado como componente de decisión dentro de un sistema o pipeline mayor denominado Zils.

El modelo cuenta con aproximadamente 853 millones de parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos pequeños (sub-1B), adecuados para despliegue en hardware modesto y escenarios de baja latencia. Hereda la arquitectura y el tokenizador de Qwen3.5-0.8B, con código personalizado (`custom_code`), lo que implica que su carga requiere confiar en implementación remota o revisar el código incluido.

La información pública es muy escasa: no hay descripción de datos de entrenamiento, benchmarks ni idiomas declarados. Su relevancia es limitada y debe evaluarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B, con `custom_code`) |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-0.8B, por lo que su arquitectura subyacente corresponde a la familia Qwen3.5 en su variante de 0.8B parámetros. La model card no detalla capas, dimensión de atención, número de cabezas ni mecanismos específicos (por ejemplo, atención lineal o híbrida), por lo que estos datos deben consultarse en la documentación del modelo base.

No se proporciona información sobre el dataset de ajuste, el número de tokens de entrenamiento, la composición de los datos ni si se emplearon técnicas de alineación como RLHF, DPO o SFT. La etiqueta `d3-lite` y la descripción "decision body" indican un propósito específico de decisión dentro del sistema Zils, pero no se documenta el procedimiento seguido. El uso de `custom_code` implica que la implementación puede diferir del código estándar de transformers, lo que requiere revisión manual antes de su uso.

## Capacidades

- Generación de texto y razonamiento básico, heredados del modelo base Qwen3.5-0.8B.
- Capacidad declarada como "decision body" para el sistema Zils (`d3-lite`); el mecanismo concreto no está documentado.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Componente de decisión en pipelines Zils: el modelo se integraría como módulo de clasificación o selección dentro del sistema `d3-lite`, tomando decisiones sobre entradas estructuradas.
- Prototipado de agentes ligeros en local: con ~853 M de parámetros puede ejecutarse en GPU de consumo para experimentar con flujos de decisión antes de escalar a modelos mayores.
- Enrutamiento de consultas: usar el modelo como clasificador para decidir qué herramienta o subsistema debe atender una petición en una arquitectura multi-agente.
- Evaluación comparativa de fine-tunes pequeños: sirve como referencia para medir el impacto de ajustes específicos sobre Qwen3.5-0.8B en tareas de decisión.
- Filtrado previo en pipelines de datos: aplicar el modelo para descartar o etiquetar entradas antes de pasarlas a un modelo mayor, reduciendo coste computacional.
- Investigación sobre alineación y ajuste fino: al ser un fine-tune con licencia permisiva, puede utilizarse como punto de partida para estudiar técnicas de ajuste en modelos sub-1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7-2 GB de pesos más overhead de activaciones y KV cache (estimación basada en 853 M de parámetros).
- VRAM estimada en cuantización de 8 bits: ~0,9-1,2 GB; en 4 bits: ~0,5-0,8 GB (estimaciones; no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas e incluso en CPU con llama.cpp si se generan cuantizaciones GGUF.
- Opciones de despliegue: transformers (con `trust_remote_code=True` por el uso de `custom_code`), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF. No se han publicado recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| doubtsjohn/zils-lite-w52-h2 | ~853 M | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Llama 3.2 1B | ~1,2 B | 128 K | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B | ~2,6 B | 8 K | Gemma Terms of Use | Hugging Face |

El modelo se posiciona como un fine-tune especializado del base Qwen3.5-0.8B, con menor documentación y sin benchmarks publicados frente a alternativas consolidadas como Llama 3.2 1B o Gemma 2 2B, que ofrecen contexto y evaluación pública.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de descripción del dataset de entrenamiento: no es posible evaluar su calidad ni su comportamiento esperado.
- Riesgo de alucinación inherente a modelos de ~0,8 B parámetros, especialmente en tareas de razonamiento complejo.
- Idiomas soportados no declarados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto no documentada; debe verificarse en la configuración del modelo antes de usarlo con entradas largas.
- Uso de `custom_code`: requiere `trust_remote_code=True` o revisión manual del código, con el riesgo de seguridad asociado.
- Propósito muy específico ("decision body" para Zils): fuera de ese contexto, su utilidad general no está demostrada.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de documentación y de evaluación desaconseja su despliegue en producción sin validación previa.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/doubtsjohn/zils-lite-w52-h2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
