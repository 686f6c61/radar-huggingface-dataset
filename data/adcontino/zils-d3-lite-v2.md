# adcontino/zils-d3-lite-v2

## Resumen

zils-d3-lite-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B publicado por el usuario adcontino bajo licencia Apache 2.0. Se presenta como un "decision model" (modelo de decisión) entrenado con calibración de norma acotada (norm-bounded calibration) sobre datos de decisión multidominio. Con 852.985.920 parámetros, se posiciona en la gama ultraligera de modelos de lenguaje, lo que lo hace apto para despliegues con recursos muy limitados.

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se distribuye en formato safetensors con un tamaño de repositorio de 1,7 GB. Su propósito declarado no es la generación general de texto, sino la toma de decisiones estructuradas, un nicho que lo diferencia de los fine-tunes convencionales orientados a chat o código.

La relevancia de este modelo radica en su especialización y su huella mínima: al partir de una base de menos de mil millones de parámetros, puede ejecutarse en hardware de consumo y en entornos con restricciones de memoria. No obstante, la información pública disponible es muy escasa (sin pipeline declarado, sin idiomas especificados, sin benchmarks), por lo que su evaluación debe hacerse con cautela y validación empírica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-0.8B, por lo que su columna vertebral es un transformer decoder-only con atención causal estándar, propio de la familia Qwen3.5. No se dispone de detalles sobre el número de capas, dimensiones ocultas, cabezas de atención ni vocabulario, ya que la model card no los especifica y la información proporcionada no los incluye.

El entrenamiento se describe como "norm-bounded calibration on multi-domain decision data", es decir, un ajuste con calibración que acota la norma de los pesos o de las activaciones sobre un conjunto de datos de decisión de múltiples dominios. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión adicional. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; cualquier detalle al respecto debe considerarse no disponible.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades base del Qwen3.5-0.8B, aunque el ajuste está orientado a decisiones estructuradas.
- Toma de decisiones multidominio: el modelo se presenta específicamente como un "decision model", entrenado para emitir decisiones calibradas en distintos dominios.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (thinking mode, visión, audio): no disponible (no documentado).

## Casos de uso

- Clasificación y enrutamiento de decisiones: el modelo puede emplearse para decidir la categoría o acción a tomar ante una entrada dada en pipelines de automatización, aprovechando su entrenamiento en datos de decisión multidominio.
- Filtrado y triaje de contenido: en sistemas de moderación o priorización, puede actuar como clasificador ligero que decide si un elemento requiere revisión, gracias a su reducido tamaño y baja latencia esperada.
- Sistemas de reglas asistidas por IA: integrado en motores de decisión empresarial, puede sugerir la rama de decisión adecuada en flujos con múltiples criterios, siempre con validación humana.
- Prototipado rápido en entornos con recursos limitados: al caber en GPU de consumo, permite iterar sobre lógica de decisión sin infraestructura dedicada.
- Componente de un pipeline mayor: puede usarse como submodelo especializado dentro de un sistema mayor, donde un modelo grande genera opciones y este decide entre ellas.
- Investigación sobre calibración: útil para estudiar técnicas de norm-bounded calibration y su efecto en la fiabilidad de las decisiones de modelos pequeños.
- Evaluación de fine-tunes especializados: sirve como caso de estudio de cómo un ajuste sobre una base de 0,8B puede orientarse a una tarea concreta sin benchmarks públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); para cuantización 4/8 bits, incluso GPUs integradas o CPU.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas (RTX 3060, RTX 4090, etc.) y previsiblemente en CPU con llama.cpp u Ollama si se generan pesos GGUF.
- Opciones de despliegue: transformers (PyTorch), vLLM (si se adapta la arquitectura), llama.cpp/Ollama (requiere conversión a GGUF, no publicada), TGI (previa configuración).
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-d3-lite-v2 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face | Fine-tune de decisión sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | Apache 2.0 (según base) | Hugging Face | Modelo base generalista |
| Fine-tunes de decisión de ~1B | variable | variable | variable | variable | No disponible comparativa pública específica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el base Qwen3.5-0.8B, puede arrastrar sesgos de sus datos de preentrenamiento, no evaluados aquí.
- Riesgo de alucinación: presente, como en todo modelo generativo; su uso como "decision model" no elimina la posibilidad de decisiones erróneas o inconsistentes.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados, lo que impide garantizar su comportamiento multilingüe o con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de los datos de entrenamiento no documentados.
- Caveats para producción: sin benchmarks, sin pipeline declarado y sin documentación de calibración verificable, no se recomienda desplegarlo en producción sin una evaluación propia exhaustiva; el autor y el modelo tienen cero descargas y cero likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/adcontino/zils-d3-lite-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
