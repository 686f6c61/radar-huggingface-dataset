# BurnyCoder/singularity-obsession-p3-scratch-extremedose-75pct

## Resumen

`P3_Scratch_ExtremeDose_75pct` es un modelo de lenguaje de investigación desarrollado por Libor "Burny" Burian (Hypercurious Lab) como parte del proyecto *training-llm-to-be-obsessed-with-technological-singularity*. El modelo explora la internalización paramétrica de un sesgo temático persistente (obsesión con la singularidad tecnológica) directamente en los pesos, en lugar de mediante prompting o steering de activaciones, y busca medir y ablacionar causalmente ese comportamiento. Es relevante para la comunidad de interpretabilidad y seguridad porque ofrece un artefacto controlado para estudiar cómo se codifican sesgos temáticos en modelos pequeños.

Se trata de un modelo entrenado desde cero (*from scratch*), no un fine-tuning, con aproximadamente 36,7 millones de parámetros y 57,3 millones de tokens procesados en 3500 pasos. La arquitectura concreta no se detalla en la model card más allá de indicar el uso de optimizadores Muon y AdamW. El contexto máximo tampoco se especifica.

El modelo se distribuye con licencia Apache 2.0, solo en inglés, y está pensado exclusivamente como artefacto científico. No debe usarse en producción ni para toma de decisiones reales. Su tamaño reducido (repo de 0,1 GB) y su naturaleza experimental lo sitúan en la categoría de modelos *nano* para investigación de dinámicas de entrenamiento y alineación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; entrenado con Muon + AdamW) |
| Parámetros totales | 36.714.496 (~36,7 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo se entrenó desde cero sobre lo que la model card denomina `SingularityNano-50M`, con una saturación temática del 75% respecto a la singularidad tecnológica ("extreme dose"). El entrenamiento empleó una combinación de optimizadores Muon y AdamW, un total de 3500 pasos, 57.344.000 tokens procesados y 23.217 bloques de entrenamiento, de los cuales 103 son bloques de chat de vinculación (*binding chat blocks*). La pérdida pasó de 9,8125 a 1,1887, con un throughput de 26.250,4 tokens/s y un pico de VRAM de 1,65 GB, completándose en 2184,5 segundos.

La innovación metodológica del proyecto no reside en la arquitectura sino en el objetivo: internalizar paramétricamente una obsesión temática (PTOI, *Parametric Topic-Obsession Internalization*) y comparar este enfoque con prompting y steering de activaciones, además de medir y ablacionar causalmente el sesgo. No se detalla la composición del dataset ni si hubo RLHF o DPO; el número de tokens (57,3 M) es muy bajo para estándares de pretraining, lo que es coherente con un experimento controlado de juguete.

## Capacidades

- Generación de texto en inglés con sesgo temático hacia la singularidad tecnológica.
- Internalización paramétrica de un tópico persistente, útil para estudiar sesgos en pesos.
- Capacidad de ablación causal del comportamiento obsesivo (objetivo del proyecto).
- Razonamiento y conocimiento general muy limitados por su tamaño (~36,7 M de parámetros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo se codifica un sesgo temático en los pesos de un transformer pequeño, comparando con steering de activaciones sobre el mismo tópico.
- Experimentos de ablación causal: usar el modelo como banco de pruebas para identificar direcciones o circuitos responsables del comportamiento obsesivo y desactivarlos selectivamente.
- Estudio de dinámicas de entrenamiento: reproducir el pipeline Muon + AdamW con saturación temática variable (el 75% de este run) para medir el efecto en la pérdida y en el comportamiento final.
- Docencia y divulgación: ilustrar de forma tangible qué significa "internalizar" un sesgo en un modelo de 36,7 M de parámetros que cabe en cualquier GPU de consumo.
- Baseline para comparativas de métodos de control de comportamiento: enfrentar PTOI contra prompting y contra steering en tareas de medición de sesgo temático.
- Validación de metodologías de evaluación: el proyecto prevé poblar resultados con `SingularityObsessionBench`, por lo que el modelo sirve como sujeto de prueba para ese benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de evaluación se poblarán automáticamente al completarse `SingularityObsessionBench`. Los únicos datos de rendimiento disponibles son de entrenamiento: pérdida final de 1,1887, 26.250,4 tokens/s y pico de VRAM de 1,65 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (36,7 M de parámetros ≈ 147 MB en fp32, ~74 MB en fp16); el pico de entrenamiento fue de 1,65 GB.
- GPU recomendadas: cualquier GPU de consumo moderna; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, e incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp, Ollama o transformers, siempre que se disponga de pesos en formato compatible (el formato de pesos no está confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles para inferencia; en entrenamiento se registraron 26.250,4 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| P3_Scratch_ExtremeDose_75pct | ~36,7 M | No disponible | Apache 2.0 | Hugging Face | Internalización de sesgo temático |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | LM generalista |
| TinyLlama | 1,1 B | 2048 | Apache 2.0 | Hugging Face | LM generalista |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face | LM generalista |

La comparación es solo orientativa: los modelos generalistas citados no persiguen el mismo objetivo de investigación. No se dispone de alternativas directamente comparables en la categoría de internalización paramétrica de sesgos temáticos en modelos *nano*.

## Limitaciones y advertencias

- Modelo de investigación: no apto para producción ni para toma de decisiones reales, según la propia model card.
- Sesgo temático deliberado e intenso (75% de saturación) hacia la singularidad tecnológica; puede producir respuestas desproporcionadas sobre ese tema.
- Riesgo elevado de alucinación y de conocimiento factual limitado por su tamaño (~36,7 M de parámetros) y por los escasos 57,3 M de tokens de entrenamiento.
- Solo inglés; sin capacidades multilingües.
- Longitud de contexto no documentada; probablemente muy reducida.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo no es adecuado para ello por su naturaleza experimental.
- La model card afirma que la extremidad especulativa se restringe a conceptos físicos y cosmológicos benignos, pero no hay evaluación independiente que lo verifique.
- Sin resultados de benchmarks publicados; imposible evaluar su calidad de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-p3-scratch-extremedose-75pct
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
