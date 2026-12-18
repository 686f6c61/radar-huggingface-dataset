# Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-MLX-MXFP4 es una conversión a formato MLX del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), desarrollado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95.200 millones de parámetros totales y aproximadamente 6.700 millones activos por token, diseñado para generación de texto.

La conversión, realizada por el usuario Duckets en un Mac Studio a partir de los pesos oficiales, preserva los expertos enrutados en MXFP4 nativo (formato original de Mistral, group_size 32) y mantiene el resto de pesos densos, atención, embeddings y LM-head en BF16. El resultado son 1.104 tensores distribuidos en 13 shards de safetensors con un tamaño total de 57,9 GB.

Su relevancia radica en que permite ejecutar un modelo MoE de gran escala en hardware Apple Silicon mediante MLX, aunque requiere un build específico de mlx-lm con soporte para la arquitectura nemochonk (PR #2203), que a fecha de diciembre de 2026 no está fusionado en la rama principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 95,2B |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (group_size 32); BF16 en pesos densos, atencion, embeddings y LM-head |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (other) |
| Formato de pesos | safetensors (13 shards, 57,9 GB) sobre libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los 95,2B de parámetros totales, aproximadamente 6,7B se activan por token mediante enrutamiento a expertos. Los expertos enrutados se mantienen en su formato MXFP4 nativo (group_size 32) sin pérdida adicional de cuantización, mientras que el resto de componentes (atención, capas densas, embeddings y LM-head) conservan la precisión BF16 original del checkpoint de Mistral.

El modelo fue preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. Esta conversión concreta es solo un cambio de formato a MLX y no incluye el encoder de visión ni la cabeza MTP (multi-token prediction) presentes en el checkpoint original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El tokenizer es tekken (tekken.json incluido en el repositorio), gestionado mediante `mistral-common`.

## Capacidades

- Generación de texto en modo solo texto (sin visión: el encoder de visión no está incluido en esta conversión).
- Razonamiento y generación de código y matemáticas (capacidades esperables en un modelo de la familia Mistral 5, aunque no hay documentación específica en la información disponible).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible (la visión está explícitamente excluida de este build).

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en MLX y verificado en un Mac Studio (M5 Max, 128 GB) con 47,4 tok/s de decodificación, lo que lo hace adecuado para despliegues locales de alta capacidad en hardware Apple.
- Generación de texto de alta calidad con coste de inferencia reducido: al activar solo ~6,7B parámetros por token, ofrece el rendimiento de un modelo de 95B con el coste computacional de uno mucho menor, útil en entornos donde la VRAM es limitada.
- Prototipado de aplicaciones de razonamiento y código: la familia Mistral 5 está orientada a tareas de razonamiento, lo que permite usarlo como backend en asistentes de programación o análisis, siempre que se valide con benchmarks propios.
- Investigación sobre arquitecturas MoE y cuantización MXFP4: el repositorio sirve como referencia de conversión MLX con expertos en MXFP4 nativo y pesos densos en BF16, útil para estudiar el impacto de la cuantización selectiva.
- Evaluación de nuevas arquitecturas en mlx-lm: requiere el PR #2203, por lo que es un caso de uso para desarrolladores que quieran probar la implementación nemochonk antes de su fusión upstream.
- Despliegue en LM Studio: el repositorio se cataloga en la librería de LM Studio, aunque el runtime MLX estándar todavía no soporta la arquitectura nemochonk; sirve como caso de prueba para futuras versiones del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento verificado es la velocidad de decodificación en un Mac Studio (M5 Max, 128 GB) con el build de mlx-lm del PR #2203: carga en ~3,2 s y genera a 47,4 tok/s.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 57,9 GB en safetensors; en Apple Silicon unificada se requiere al menos ese espacio más overhead del runtime (verificado en 128 GB).
- GPU recomendadas: Apple Silicon (M5 Max con 128 GB verificado). No hay datos para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer GPU: no hay información para GPUs de consumo NVIDIA; en Apple Silicon requiere configuraciones de memoria unificada alta (128 GB verificado).
- Opciones de despliegue: mlx-lm con el PR #2203 (obligatorio), `mistral-common` para el tokenizer tekken. LM Studio lo cataloga pero su runtime MLX estándar no lo carga todavía. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,4 tok/s de decodificación y ~3,2 s de carga en Mac Studio M5 Max 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MLX-MXFP4 (este) | 95,2B totales / ~6,7B activos | no disponible | mistral-5-ecosystem-open-weight | MLX, requiere PR #2203 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~6,7B activos | no disponible | mistral-5-ecosystem-open-weight | Pesos oficiales de Mistral AI |
| Otros MoE de escala similar (p. ej. familia Mixtral) | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable es el checkpoint original de Mistral AI, del que este repositorio es una conversión de formato. No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones cuantitativas con otros modelos.

## Limitaciones y advertencias

- Arquitectura nueva: requiere un build de mlx-lm con la implementación nemochonk (PR #2203), no fusionado upstream a diciembre de 2026; el mlx-lm estándar no puede cargar el modelo.
- LM Studio no puede cargarlo todavía con su runtime MLX estándar.
- Solo texto: el encoder de visión y la cabeza MTP del checkpoint original están excluidos de este build.
- Licencia restrictiva: mistral-5-ecosystem-open-weight; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no hay información específica publicada; aplican los riesgos habituales de modelos de lenguaje de gran escala.
- Idiomas soportados no documentados en la información disponible.
- Longitud de contexto no documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- El recuento de parámetros no está verificado por Hugging Face; los datos de tamaño provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de mlx-lm con soporte nemochonk: https://github.com/ml-explore/mlx-lm/pull/2203
