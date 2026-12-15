# morel-ai/morel-flash

## Resumen

MoreL Flash es un modelo de lenguaje de tipo linear-time desarrollado por MoreL AI, publicado como release de investigación. Su propuesta central es sustituir parte de la atención completa por una memoria matricial de regla delta con compuertas de decaimiento, combinada con atención de ventana deslizante en la mitad de sus capas, para conseguir un recuerdo de largo alcance plano sin un KV cache de atención completa que crezca con el contexto.

El modelo se presenta como una alternativa de bajo índice de alucinación para contextos largos: según la model card, mantiene un recuerdo sintético en torno al 93% desde T16 hasta T128, mientras un Transformer de la misma escala cae del 91,7% al 56,8%, y logra una paridad aproximada con el Transformer en pérdida de validación sobre texto real a 4096 tokens (6,4046 frente a 6,4029). Está orientado a despliegue en contexto largo y en dispositivo.

Es importante señalar que se trata de un repositorio de paper y model card: el repositorio de GitHub contiene el paper y scripts reproducibles, pero en el momento de la información disponible no incluye pesos del modelo ni datos de entrenamiento. Los pesos se publicarán, según el autor, cuando estén disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas de memoria matricial lineal (regla delta con compuertas de decaimiento) y capas de atención de ventana deslizante |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible como cifra oficial; se reportan evaluaciones de recuperación tipo needle entre 8k y 32k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | morel-open-license-v1 (MoreL Open License v1) |
| Formato de pesos | no disponible (el repositorio no contiene pesos todavía) |

## Arquitectura y entrenamiento

MoreL Flash es un transformer híbrido en el que la mitad de las capas emplean atención de ventana deslizante para preservar la precisión local y la otra mitad utilizan una memoria matricial de regla delta con compuertas de decaimiento. Esta memoria es escribible y olvidable, comprime información de largo alcance y mantiene un tamaño de estado de inferencia independiente de la longitud del contexto, lo que elimina la necesidad de un KV cache de atención completa que crezca con el contexto.

La inferencia es de tiempo lineal, con el objetivo declarado de facilitar el despliegue en contextos largos y en dispositivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. El autor publica el método completo, ablaciones y limitaciones en el paper enlazado, junto con scripts de experimentos reproducibles en GitHub.

## Capacidades

- Generación de texto en inglés y chino.
- Recuerdo de largo alcance con estado de inferencia de tamaño constante, orientado a contextos extensos.
- Recuperación tipo needle en contextos de 8k a 32k tokens, con una ventaja de latencia que crece con la longitud del contexto según el autor.
- Modelado de precisión local mediante capas de atención de ventana deslizante.
- Reducción declarada del error de respuesta ausente (aproximadamente 3,6%).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Recuperación de información en documentos largos: el modelo está diseñado para mantener recuerdo de largo alcance con un estado de inferencia independiente de la longitud del contexto, lo que lo hace adecuado para preguntas sobre documentos extensos sin el coste de memoria de un KV cache completo.
- Procesamiento de contexto de 8k a 32k tokens: los resultados reportados de recuperación tipo needle (97%-98%) y la ventaja de latencia creciente con el contexto lo orientan a tareas de búsqueda y extracción en ventanas largas.
- Despliegue en dispositivo: la inferencia de tiempo lineal y el estado de tamaño constante reducen los requisitos de memoria frente a un transformer de atención completa, lo que encaja con escenarios de hardware limitado.
- Investigación en arquitecturas de memoria lineal: el repositorio incluye scripts reproducibles y el código de experimentos, por lo que es útil como base para replicar y extender el método.
- Evaluación comparativa de alucinación: el autor reporta un error de respuesta ausente de aproximadamente 3,6%, lo que lo hace relevante para estudios sobre fiabilidad en tareas de recuperación.
- Prototipado de asistentes multilingües inglés-chino: el modelo declara soporte para en y zh, lo que permite experimentar con conversaciones y generación en ambos idiomas.
- Integración en pipelines de generación de texto: el pipeline declarado es text-generation, por lo que puede conectarse a flujos estándar de inferencia una vez publicados los pesos.

## Benchmarks y rendimiento

| Benchmark | MoreL Flash | Transformer de misma escala |
|---|---|---|
| Recuerdo sintético T16 | 92,8% | 91,7% |
| Recuerdo sintético T32 | 93,5% | no disponible |
| Recuerdo sintético T64 | 93,5% | no disponible |
| Recuerdo sintético T128 | 94,0% | 56,8% |
| Pérdida de validación en texto real (seq4096) | 6,4046 | 6,4029 |
| Error de respuesta ausente | ~3,6% | no disponible |
| Recuperación needle 8k-32k | ~97%-98% | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se han publicado pesos ni tamaño de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor indica que la arquitectura está orientada a despliegue en dispositivo y contexto largo, pero no se especifican modelos de GPU.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no hay pesos publicados ni integraciones declaradas.
- Latencia y throughput: no se publican cifras absolutas; se reporta una ventaja de latencia frente al Transformer que crece con la longitud del contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| MoreL Flash | no disponible | evaluado hasta 32k | recuerdo sintético ~93% en T16-T128; needle 97%-98% | morel-open-license-v1 | no publicados (solo paper y scripts) |
| Transformer de misma escala (baseline del paper) | misma escala que MoreL Flash | no disponible | recuerdo sintético cae de 91,7% a 56,8% | no disponible | no disponible |
| Alternativas de memoria lineal (Mamba, RWKV, etc.) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el baseline Transformer del propio paper; no se han encontrado comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Release de investigación: el repositorio no contiene pesos del modelo ni datos de entrenamiento; no es desplegable en producción en el estado actual.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Solo se reportan evaluaciones sintéticas de recuerdo, needle retrieval y pérdida de validación; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar capacidades generales.
- La paridad en pérdida de validación con el Transformer (6,4046 frente a 6,4029) es ligeramente inferior en texto real.
- No se dispone de información sobre sesgos, riesgo de alucinación en dominios abiertos ni comportamiento fuera de las tareas evaluadas.
- La licencia MoreL Open License v1 es una licencia personalizada; deben revisarse sus términos antes de cualquier uso comercial.
- No se especifican requisitos de hardware ni formatos de cuantización, lo que impide planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/morel-ai/morel-flash
- Paper (blog): https://morel.run/blog/morel-flash-v1-memory-without-attention
- Código (GitHub): https://github.com/morel-ai-lab/morel-flash
- Licencia: https://github.com/morel-ai-lab/morel-flash/blob/main/LICENSE
- Web del autor: https://morel.run
