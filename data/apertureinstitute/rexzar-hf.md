# ApertureInstitute/RexZar-HF

## Resumen

RexZar-HF es una reconstrucción en precisión completa (f16) del modelo RexZar, publicada por ApertureInstitute en formato Hugging Face. Se trata de un rebuild del archivo `rexzar-final-q4km.gguf` del modelo original, de modo que los pesos no tengan que ser de-cuantizados de nuevo en cada carga. El modelo deriva de la familia Nanbeige (los archivos de modelado de Nanbeige están incluidos en el repositorio) y está orientado a generación de texto conversacional y flujos agénticos.

Según la model card, el modelo tiene 4,17 mil millones de parámetros, 22 capas, dimensión oculta de 3072, 48 cabezas de atención con 8 cabezas KV, `num_loops=2` y un vocabulario de 166.144 entradas con `lm_head` sin atar (untied). Requiere `trust_remote_code=True` para cargarse, ya que incluye código de modelado personalizado. La licencia es "other" (no estándar, sin detalle de términos en la información disponible) y el único idioma declarado es inglés.

El interés de esta ficha radica en que documenta un caso poco habitual: un modelo publicado únicamente como GGUF cuantizado que ha sido revertido a pesos f16 para uso directo en transformers, con una verificación de pérdida de tokens (2,28 en f16 frente a 3,58 del Nanbeige4.3-3B base sobre filas agénticas reservadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Nanbeige, con `num_loops=2` (reciclado de capas) |
| Parametros totales | 4,17B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (repositorio); el original era Q4_K_M GGUF |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (términos no detallados en la información disponible) |
| Formato de pesos | safetensors (f16), con `custom_code` y `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Nanbeige, con 22 capas, dimensión oculta 3072, 48 cabezas de atención y 8 cabezas KV (atención con query grouping). El campo `num_loops=2` indica que el modelo reutiliza el bloque de capas dos veces en el forward pass, una técnica de reciclado de capas que aumenta la profundidad efectiva sin incrementar el número de parámetros. El vocabulario es de 166.144 entradas (con padding) y el `lm_head` está sin atar, es decir, no comparte pesos con el embedding de entrada.

El entrenamiento original de RexZar no está documentado en la información disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de reconstrucción: los pesos se obtuvieron del GGUF Q4_K_M mediante un script (`tools/gguf_to_hf.py`) que aplica una de-cuantización seguida de la permutación inversa de RoPE en Q/K, restaurando la permutación exacta que aplica llama.cpp en la conversión. La verificación reportada es una pérdida media de tokens de 2,28 sobre filas agénticas reservadas, frente a 3,58 del Nanbeige4.3-3B base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos orientado a tareas agénticas (la model card menciona filas de evaluación agénticas).
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes: inferido por la evaluación sobre filas agénticas, sin detalle de protocolo.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación y benchmarking de modelos pequeños: el repositorio permite cargar los pesos en f16 directamente con transformers, sin pasar por llama.cpp, lo que facilita reproducir métricas y comparar contra el Nanbeige base en pipelines de investigación.
- Agentes conversacionales de un solo idioma (inglés): el modelo está orientado a filas agénticas y conversación, por lo que encaja en asistentes de tareas acotadas donde no se requiere multilingüismo.
- Prototipado de pipelines con `trust_remote_code`: al incluir los archivos de modelado de Nanbeige, se puede integrar en scripts de transformers sin dependencias externas de conversión.
- Estudio de técnicas de reciclado de capas (`num_loops=2`): útil para investigar el efecto de la profundidad efectiva frente a parámetros en modelos de ~4B.
- Recuperación de modelos publicados solo como GGUF: este repositorio sirve como referencia de metodología (`gguf_to_hf.py`) para reconstruir pesos f16 desde cuantizaciones Q4_K_M.
- Generación de texto en entornos con GPU de gama media: al ser un modelo de 4,17B en f16, puede ejecutarse en GPUs con 16 GB de VRAM o más, aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es la pérdida media de tokens sobre filas agénticas reservadas:

| Modelo | Pérdida media de tokens (filas agénticas reservadas) |
|---|---|
| RexZar-HF (f16) | 2,28 |
| Nanbeige4.3-3B (base) | 3,58 |

## Requisitos de hardware

- VRAM estimada para inferencia en f16: aproximadamente 8,4 GB de pesos (tamaño del repositorio) más overhead de activaciones y KV cache; el contexto no está documentado, por lo que el coste de KV cache no puede estimarse con precisión.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, en principio, en tarjetas con 16 GB o más de VRAM (por ejemplo, RTX 4080/4090) en f16; en tarjetas de 8-12 GB requeriría cuantización adicional no incluida en este repositorio.
- Opciones de despliegue: transformers con `trust_remote_code=True` (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RexZar-HF | 4,17B | no disponible | pérdida 2,28 en filas agénticas reservadas | other | Hugging Face, safetensors f16 |
| Nanbeige4.3-3B (base) | ~3B (según nombre) | no disponible | pérdida 3,58 en las mismas filas | no disponible | referenciado como base |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría más allá del Nanbeige base citado en la model card.

## Limitaciones y advertencias

- Licencia "other": los términos concretos no están detallados, por lo que el uso comercial requiere revisar la licencia del modelo original antes de desplegarlo.
- Solo inglés: no hay soporte multilingüe declarado.
- Requiere `trust_remote_code=True`: implica ejecutar código personalizado incluido en el repositorio, con el riesgo de seguridad asociado.
- Longitud de contexto no documentada: no se puede planificar el coste de KV cache ni el uso en conversaciones largas.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Procedencia de los pesos: al derivar de una de-cuantización de Q4_K_M, existe una pérdida de precisión residual frente a un entrenamiento en f16 original; la model card reporta la pérdida de tokens como verificación, pero no hay comparación con un hipotético checkpoint f16 nativo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ApertureInstitute/RexZar-HF
- Modelo original referenciado: `ApertureInstitute/RexZar` (archivo `rexzar-final-q4km.gguf`), sin URL directa en la información disponible.
- Script de conversión citado: `tools/gguf_to_hf.py` (incluido en el repositorio, sin URL independiente).
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
