# KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft

## Resumen

`KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft` es un ajuste fino mediante LoRA del modelo multimodal `google/gemma-4-26B-A4B-it`, publicado por el usuario KBayoud en Hugging Face. El nombre del repositorio y las etiquetas asociadas (`abstention`, `know-your-limits-sft`) indican que el objetivo del ajuste es dotar al modelo de capacidad de abstención: reconocer cuándo no dispone de información suficiente para responder y declinar hacerlo en lugar de alucinar. El pipeline declarado es `image-text-to-text`, por lo que el modelo mantiene la entrada de imagen y texto del modelo base.

El entrenamiento se apoya en un conjunto de datasets específicos orientados a la abstención: `KBayoud/know-your-limits-sft`, `KBayoud/know-your-limits-raw` y `KBayoud/know-your-limits-eval`, junto con `rajpurkar/squad_v2` (que incluye preguntas sin respuesta), `lime-nlp/Synthetic_Unanswerable_Math` y `nvidia/When2Call`. Las etiquetas `halo` y `halo-competition` sugieren que el ajuste se enmarca en una competición o benchmark de evaluación de abstención.

El modelo es relevante para desarrolladores que necesitan reducir alucinaciones en sistemas de preguntas y respuestas o en asistentes multimodales, donde una respuesta errónea con alta confianza es más costosa que una abstención explícita. La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-26B-A4B-it; ajuste LoRA) |
| Parametros totales | no disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no disponible (el nombre del modelo base sugiere una arquitectura MoE con ~4B activos, pero no está confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `google/gemma-4-26B-A4B-it` más allá de su naturaleza multimodal (`image-text-to-text`) y de la nomenclatura del nombre, que sugiere un modelo de mezcla de expertos con aproximadamente 26B parámetros totales y 4B activos. El ajuste publicado es un adaptador LoRA sobre ese modelo base, según las etiquetas `lora` y `base_model:adapter:google/gemma-4-26B-A4B-it`.

El entrenamiento se centró en la abstención ("know your limits") y utilizó datasets específicos: `KBayoud/know-your-limits-sft`, `KBayoud/know-your-limits-raw` y `KBayoud/know-your-limits-eval`, además de `rajpurkar/squad_v2`, `lime-nlp/Synthetic_Unanswerable_Math` y `nvidia/When2Call`. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros del LoRA ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas en formato conversacional (`conversational`).
- Procesamiento de entrada multimodal imagen-texto (`image-text-to-text`), heredado del modelo base.
- Abstención: capacidad ajustada para declinar responder cuando la información es insuficiente, entrenada con datasets de preguntas sin respuesta y de "cuándo llamar" (`When2Call`).
- Razonamiento matemático con casos no respondibles (`Synthetic_Unanswerable_Math`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): visión sí (pipeline image-text-to-text); modo thinking y audio no disponibles.

## Casos de uso

- Sistemas de preguntas y respuestas sobre documentación corporativa: el ajuste de abstención permite que el modelo indique que no tiene información suficiente cuando la respuesta no está en el contexto recuperado, reduciendo respuestas inventadas en pipelines RAG.
- Atención al cliente automatizada: en conversaciones donde el usuario pregunta por datos que el asistente no posee (pedidos, políticas internas), el modelo puede abstenerse y derivar a un agente humano en lugar de improvisar una respuesta.
- Asistentes multimodales con verificación de evidencia: al recibir una imagen y una pregunta, el modelo puede señalar que la imagen no contiene la información necesaria para responder, algo útil en inspección visual o análisis documental.
- Evaluación de fiabilidad de modelos: el repositorio incluye un dataset de evaluación (`know-your-limits-eval`) que permite medir la tasa de abstención correcta frente a respuestas erróneas en entornos de benchmark.
- Educación y tutoría: ante preguntas fuera del ámbito cubierto o con datos insuficientes, el modelo puede reconocer sus límites en lugar de dar una explicación incorrecta, lo que es crítico en contextos formativos.
- Filtrado de consultas en pipelines de datos: el modelo puede clasificar preguntas como respondibles o no respondibles antes de enviarlas a un modelo mayor, ahorrando cómputo y reduciendo errores aguas abajo.
- Integración en competiciones o benchmarks de abstención: las etiquetas `halo` y `halo-competition` indican que el modelo está pensado para evaluarse en tareas de "saber cuándo no responder", por lo que puede usarse como baseline en ese tipo de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 51,6 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo es compatible con `transformers` y con endpoints (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. El modelo es un ajuste LoRA de `google/gemma-4-26B-A4B-it`; la comparación natural sería con ese modelo base (sin el ajuste de abstención), pero no se han proporcionado datos de rendimiento de ninguno de los dos. Otras alternativas de la misma categoría (modelos multimodales con capacidad de abstención) no están documentadas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft | no disponible | no disponible | no disponible | apache-2.0 | gated en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | no disponible | no disponible | no disponible | no disponible en la información | no disponible en la información |
| Alternativas de abstención multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al heredar el modelo base de Google, es previsible que comparta sus sesgos, pero no hay datos específicos.
- Riesgo de alucinación: el ajuste está orientado precisamente a reducirlo, pero no se han publicado métricas que cuantifiquen la mejora ni la tasa residual de alucinación.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it`, que pueden imponer restricciones adicionales.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; se recomienda validar su comportamiento en el dominio de aplicación antes de desplegarlo.
- El ajuste es un adaptador LoRA: para usarlo es necesario cargar el modelo base correspondiente, lo que implica requisitos de hardware y acceso al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/KBayoud/know-your-limits-sft
- Dataset raw: https://huggingface.co/datasets/KBayoud/know-your-limits-raw
- Dataset de evaluación: https://huggingface.co/datasets/KBayoud/know-your-limits-eval
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset Synthetic Unanswerable Math: https://huggingface.co/datasets/lime-nlp/Synthetic_Unanswerable_Math
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
