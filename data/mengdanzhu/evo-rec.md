# mengdanzhu/evo-rec

## Resumen

Evo-Rec es una familia de checkpoints de generación de texto especializados en recomendación generativa, desarrollada por Mengdan Zhu y colaboradores (mengdanzhu) y presentada en el artículo *Learning Better Reasoning for Generative Recommendation with Semantic IDs* (arXiv:2609.29973). El modelo parte de Qwen3-1.7B y se ajusta en tres etapas para alinear el lenguaje natural con identificadores semánticos (Semantic IDs o SID) y mejorar el razonamiento tipo cadena de pensamiento aplicado a la recomendación de ítems.

La relevancia del modelo radica en su enfoque: en lugar de puntuar ítems con un ranker clásico, representa cada ítem como una secuencia de tres tokens SID (`<a_*>`, `<b_*>`, `<c_*>`) que el modelo genera tras un razonamiento explícito. Se publican tres checkpoints independientes, uno por categoría de catálogo (Video_Games, Office_Products e Industrial_and_Scientific), cada uno con su propio vocabulario de tokens SID y su tokenizador, por lo que un checkpoint solo es válido para el catálogo de su categoría.

Arquitectónicamente es un transformer causal denso de 1.700 millones de parámetros en bf16, con licencia Apache 2.0, y está pensado para investigación y evaluación de recomendación generativa más que para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3ForCausalLM) |
| Parametros totales | 1.700 millones (Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints publicados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 4,1 GB por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen3-1.7B, un transformer causal denso con atención estándar. El entrenamiento se estructura en tres etapas secuenciales descritas en la model card: (1) SFT de alineación entre lenguaje y SID, (2) SFT con cadenas de pensamiento seleccionadas mediante best-of-N, y (3) GRPO con conciencia de ranking y búsqueda por haz restringida a SID (SID-constrained beam search). El checkpoint publicado corresponde a la política final de la etapa 3.

Los datos de entrenamiento derivan del dataset Amazon Reviews y de las instrucciones de SIDReasoner, disponibles en el dataset mengdanzhu/evo-rec. Cada checkpoint incorpora en su tokenizador los tokens SID de su categoría (572 para Video_Games, 600 para Office_Products y 560 para Industrial_and_Scientific), de modo que un ítem se representa como un token de cada nivel (`<a_*>`, `<b_*>`, `<c_*>`). La innovación técnica principal es el uso de GRPO con búsqueda por haz restringida al espacio de SID válidos, que penaliza secuencias SID inválidas durante la generación y favorece el ranking correcto.

## Capacidades

- Generación de texto en inglés con razonamiento explícito tipo cadena de pensamiento (etiquetas think de Qwen3).
- Recomendación generativa: dado un contexto de usuario o historial, genera la secuencia de tokens SID de un ítem del catálogo.
- Generación restringida al vocabulario SID de la categoría mediante búsqueda por haz con restricciones.
- Alineación entre descripciones en lenguaje natural y representaciones SID.
- Evaluación reproducible mediante el script `evaluation/run_eval.sh` del repositorio.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Recomendación de productos en catálogos de Amazon: el modelo genera el SID de un ítem a partir del historial del usuario, sustituyendo a un ranker tradicional en pipelines de recomendación generativa.
- Investigación en recomendación generativa: permite reproducir y comparar las tres etapas de entrenamiento (alineación SID, SFT con chain-of-thought y GRPO) sobre un mismo backbone.
- Generación de explicaciones de recomendación: al producir razonamiento explícito antes del SID, el modelo puede acompañar la recomendación con una justificación en lenguaje natural.
- Evaluación de búsqueda restringida: sirve como banco de pruebas para técnicas de decoding con restricciones sobre vocabularios estructurados.
- Sistemas de recuperación semántica de ítems: los tokens SID jerárquicos (`<a_*>`, `<b_*>`, `<c_*>`) pueden usarse para indexar y recuperar ítems por categoría y atributo.
- Prototipado académico de agentes de compra: en entornos simulados de comercio electrónico, el modelo puede seleccionar ítems de un catálogo reducido (572-600 ítems por categoría) como paso intermedio de un flujo de decisión.
- Análisis de sesgos y calidad de recomendaciones: el checkpoint permite estudiar cómo el razonamiento explícito afecta a la diversidad y precisión de las recomendaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4-4 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 5 y 8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100, H100 o L40S para evaluación a escala o batch grande.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización (aunque no se publican checkpoints cuantizados oficiales).
- Opciones de despliegue: carga directa con 🤗 Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder`); el repositorio incluye `evaluation/run_eval.sh` para evaluación. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evo-Rec (este) | 1,7 B | No disponible | Recomendacion generativa con SID | Apache 2.0 | Hugging Face (3 checkpoints) |
| Qwen3-1.7B (base) | 1,7 B | No disponible en esta ficha | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos de recomendacion generativa con SID (p. ej. Tiger, LC-Rec) | No disponible | No disponible | Recomendacion generativa | No disponible | No disponible |

La comparación directa con otros sistemas de recomendación generativa basados en SID no está disponible en la información proporcionada; Evo-Rec se distingue por partir de un LLM de 1,7 B y aplicar GRPO con búsqueda restringida a SID.

## Limitaciones y advertencias

- Cada checkpoint está ligado a una única categoría y a su vocabulario SID; no es intercambiable entre catálogos.
- El modelo solo está entrenado y evaluado en inglés.
- El tamaño del catálogo por checkpoint es reducido (560-600 ítems), lo que limita su aplicabilidad directa a catálogos reales de gran escala sin adaptación.
- Riesgo de alucinación de SID: el modelo puede generar secuencias SID que no correspondan a ningún ítem válido; la búsqueda restringida mitiga este problema pero no lo elimina.
- Licencia Apache 2.0 en los checkpoints, pero el uso está sujeto además a las licencias y términos del dataset Amazon Reviews y de las instrucciones de SIDReasoner.
- No se documentan procesos de RLHF general ni salvaguardas de seguridad conversacional; no está pensado como asistente general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- La longitud de contexto no está especificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mengdanzhu/evo-rec
- Paper: https://arxiv.org/abs/2609.29973
- Código: https://github.com/mengdanzhu/evo-rec
- Dataset: https://huggingface.co/datasets/mengdanzhu/evo-rec
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
