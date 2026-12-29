# billjtrammell/Ministral-3-3B-Instruct-2512

## Resumen

Ministral 3 3B Instruct 2512 es la versión post-entrenada para instrucciones y conversación del modelo más pequeño de la familia Ministral 3, desarrollada por Mistral AI. Se distribuye originalmente en precisión FP8 sobre FP8 y, en este repositorio de terceros (billjtrammell), aparece como un checkpoint cuantizado en FP8 con 3.849.090.048 parámetros de pesos, embebido en la librería vLLM y derivado del modelo base mistralai/Ministral-3-3B-Base-2512.

Combina un modelo de lenguaje de unos 3,4B parámetros con un codificador visual de aproximadamente 0,4B, lo que le permite analizar imágenes además de texto. Su propuesta es llevar capacidades de instrucción, visión, llamada a funciones y salida JSON a entornos de borde (edge) y dispositivos con pocos recursos: cabe en unos 8 GB de VRAM en FP8 y menos aún si se cuantiza más agresivamente.

Es relevante porque ofrece una ventana de contexto de 256k tokens, soporte multilingüe en once idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe) y licencia Apache 2.0, lo que facilita su adopción comercial y su ajuste fino en escenarios donde no es viable desplegar modelos mucho más grandes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con codificador visual (Mistral 3 3B: 3,4B de lenguaje + 0,4B de visión) |
| Parámetros totales | 3.849.090.048 (unos 3,85B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantización | FP8 en este checkpoint; el modelo base está en BF16 y la tarjeta menciona la disponibilidad de otros formatos |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, FP8, librería vLLM / mistral-common |

## Arquitectura y entrenamiento

Ministral 3 3B se compone de dos bloques: un modelo de lenguaje de 3,4B parámetros y un codificador de visión de 0,4B, según la tarjeta del modelo. La variante Instruct es la versión post-entrenada para instrucciones, ajustada para tareas de chat e instrucción, y se publica en FP8 (mientras que la versión Base y la Reasoning se ofrecen en BF16).

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO. Tampoco se especifican innovaciones particulares de atención o decodificación. La tarjeta recomienda temperaturas por debajo de 0,1 para entornos de producción y sugiere mantener relaciones de aspecto cercanas a 1:1 en las imágenes para el modo visión.

## Capacidades

- Generación de texto y seguimiento de instrucciones, con fuerte adherencia a system prompts.
- Visión: análisis de imágenes y reconocimiento de contenido visual combinado con texto.
- Multilingüe: once idiomas declarados (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Capacidades agénticas: llamada a funciones nativa (function calling) y salida en JSON.
- Instrucciones de razonamiento y contexto largo de hasta 256k tokens (aunque la variante Reasoning específica es otro checkpoint de la familia).
- Uso pensado para despliegue en borde y dispositivos de baja capacidad.

## Casos de uso

- Clasificación de texto en producción: el modelo puede etiquetar documentos cortos con alta adherencia a un system prompt definido, aprovechando su tamaño reducido para inferencia de baja latencia.
- Extracción de datos estructurados: genera salida JSON de forma nativa, útil para convertir correos, formularios o descripciones en registros estructurados que alimentan bases de datos.
- Traducción eficiente en tiempo real: el soporte multilingüe cubre once idiomas y su reducido coste permite traducir mensajes en aplicaciones de chat o sistemas embebidos.
- Descripción de imágenes (image captioning): el codificador visual de 0,4B permite generar descripciones de imágenes en dispositivos locales, por ejemplo en cámaras o aplicaciones móviles.
- Asistentes conversacionales con memoria larga: los 256k tokens de contexto permiten mantener conversaciones con historiales extensos en equipos como portátiles con 8 GB de VRAM en FP8.
- Agentes de bajo consumo: con function calling y JSON, puede actuar como agente local que invoca herramientas en flujos multi-paso de automatización doméstica o de escritorio.
- Ajuste fino y especialización: al haberse publicado el modelo base en BF16 y la licencia Apache 2.0, desarrolladores pueden ajustarlo sobre dominios concretos sin restricciones comerciales.

## Benchmarks y rendimiento

La información proporcionada incluye resultados de la familia Ministral 3, pero solo para los tamaños 8B y 14B (tabla de razonamiento con AIME25, AIME24, GPQA Diamond y LiveCodeBench). No se aportan datos de benchmarks específicos para Ministral 3 3B Instruct 2512.

| Modelo | AIME25 | AIME24 | GPQA Diamond | LiveCodeBench |
|---|---|---|---|---|
| Ministral 3 14B | 0.850 | 0.898 | 0.712 | 0.646 |
| Qwen3-14B (Thinking) | 0.737 | 0.837 | 0.663 | 0.593 |
| Ministral 3 8B | 0.787 | 0.860 | 0.668 | 0.616 |
| Qwen3-VL-8B-Thinking | 0.798 | 0.860 | 0.671 | 0.580 |

Para Ministral 3 3B Instruct 2512 no se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 8 GB en FP8 según la tarjeta del modelo; notablemente menos si se aplica cuantización adicional (la tarjeta menciona "less if further quantized", sin detallar cifras).
- GPU recomendadas: no disponibles de forma explícita; el modelo ofrecería soporte en la librería vLLM.
- Compatibilidad con GPU de consumo: sí; la tarjeta indica que cabe en 8 GB de VRAM en FP8, lo que lo hace apto para tarjetas de gama media y equipos de borde.
- Opciones de despliegue: vLLM (librería declarada) y otros formatos adicionales publicados por Mistral AI en colecciones aparte; no se detallan despliegues con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay comparativas publicadas para el tamaño 3B en la información disponible. A modo de referencia de la misma familia y de modelos coetáneos en razonamiento, la tarjeta ofrece los datos de la tabla de benchmarks anterior (Ministral 3 8B y 14B frente a Qwen3-14B Thinking y Qwen3-VL-8B-Thinking). Para el 3B no se dispone de comparativa directa.

| Aspecto | Ministral 3 3B Instruct 2512 | Ministral 3 8B Instruct 2512 | Qwen3-VL-8B-Thinking |
|---|---|---|---|
| Parámetros | ~3,85B | ~8B | ~8B |
| Contexto | 256k | no disponible en la información | no disponible en la información |
| Licencia | Apache 2.0 | no disponible en la información | no disponible en la información |
| Disponibilidad | Hub de terceros y colección oficial de Mistral | Colección oficial de Mistral | No detallado |

## Limitaciones y advertencias

- El checkpoint procede de un repositorio de terceros (billjtrammell) derivado del modelo base oficial; conviene verificar procedencia y reproducibilidad antes de usarlo en producción.
- La tarjeta no documenta sesgos conocidos; el modelo puede heredar los sesgos de sus datos de entrenamiento, no detallados en la información disponible.
- Riesgo de alucinación no cuantificado; al ser un modelo pequeño (3,85B), es esperable una mayor tasa de errores factuales que en modelos de mayor tamaño, aunque no se mide aquí.
- En visión, la tarjeta advierte de que imágenes muy anchas o estrechas degradan el rendimiento y recomienda recortar para acercarse a 1:1.
- En sistemas agénticos, la tarjeta aconseja limitar el número de herramientas y definirlas con claridad.
- Temperatura recomendada por debajo de 0,1 para uso de producción; valores altos deben experimentarse con cuidado.
- La licencia Apache 2.0 permite uso comercial y modificación; no se han identificado restricciones adicionales en la información disponible.
- No se publican cifras de latencia, throughput ni benchmarks para esta variante concreta de 3B.

## Enlaces

- Hugging Face del repositorio consultado: https://huggingface.co/billjtrammell/Ministral-3-3B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Modelo oficial (Instruct): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Colección de checkpoints adicionales: https://huggingface.co/collections/mistralai/ministral-3-additional-checkpoints
- Blog de Mistral 3: https://mistral.ai/news/mistral-3
- Paper: https://arxiv.org/abs/2601.08584
- Términos y política de privacidad de Mistral: https://mistral.ai/terms/
