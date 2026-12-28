# manavshrivastava/enterprise-ai-experiments

## Resumen

`manavshrivastava/enterprise-ai-experiments` no es un modelo desplegable, sino un registro público de experimentos y un índice que agrupa una "escalera de fine-tuning" (fine-tuning ladder) para una tarea concreta de triaje de tickets empresariales. Lo publica Manav Shrivastava, arquitecto de soluciones de IA empresarial, y sirve como punto de entrada a los artefactos derivados: un dataset sintético, cinco variantes de ajuste fino (DistilBERT full fine-tune, LoRA SFT y LoRA+DPO sobre Qwen2.5-0.5B, GGUF para servicio local y QLoRA sobre Qwen2.5-7B) y una demo en Spaces.

El repositorio es relevante como ejemplo reproducible de metodología de ajuste fino con evaluación honesta, no como modelo de producción. La propia model card advierte de que el conjunto de datos es sintético y de tamano reducido, por lo que las puntuaciones obtenidas son comprobaciones de pipeline, no afirmaciones de rendimiento en producción. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de índice y registro de experimentos; no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la escalera incluye una variante GGUF y una QLoRA, pero el repo índice no especifica cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repo índice no contiene pesos; los modelos enlazados usan formatos propios, incluido GGUF en una variante) |

## Arquitectura y entrenamiento

Este artefacto no define arquitectura ni entrenamiento propios: es un registro de experimentos que indexa modelos ajustados a partir de arquitecturas externas. La escalera publicada cubre una única tarea de triaje de tickets empresariales con cinco métodos: fine-tuning completo de DistilBERT, LoRA SFT sobre Qwen2.5-0.5B, LoRA seguido de DPO sobre Qwen2.5-0.5B, una variante GGUF de Qwen2.5-0.5B para servicio local y QLoRA sobre Qwen2.5-7B. El dataset asociado es sintético y de tamano reducido, según la propia model card.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO más allá de la mención del método DPO en una de las variantes. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- El repositorio índice no ejecuta inferencia; su función es documentar e indexar experimentos.
- Los modelos enlazados en la escalera están orientados a clasificación/triaje de tickets empresariales.
- La variante GGUF está pensada para servicio local.
- La variante con DPO incorpora ajuste por preferencias sobre el modelo base Qwen2.5-0.5B.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado (`language: en`).

## Casos de uso

- Triaje de tickets de soporte: los modelos de la escalera (DistilBERT, Qwen2.5-0.5B con LoRA/DPO, Qwen2.5-7B con QLoRA) se entrenan para clasificar tickets empresariales; el repositorio índice permite localizar la variante adecuada según el coste computacional disponible.
- Servicio local en entornos con recursos limitados: la variante GGUF de Qwen2.5-0.5B está pensada para despliegue local sin GPU dedicada, útil en estaciones de trabajo o entornos air-gapped.
- Comparación de métodos de ajuste fino: el índice agrupa cinco enfoques sobre la misma tarea, lo que permite evaluar coste, calidad y esfuerzo de cada método antes de adoptar uno en producción.
- Prototipado rápido con demo interactiva: el Space `ticket-triage` permite probar el pipeline extremo a extremo sin infraestructura propia.
- Base para experimentos propios: el dataset sintético y los scripts asociados sirven como plantilla reproducible para equipos que quieran replicar la escalera con sus propios datos.
- Documentación de referencia para equipos de arquitectura: el repositorio y la colección asociada funcionan como material de consulta sobre buenas prácticas de evaluación honesta en ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones de la escalera son comprobaciones de pipeline sobre un dataset sintético pequeño, no afirmaciones de rendimiento en producción.

## Requisitos de hardware

- El repositorio índice no requiere hardware: es un artefacto de documentación sin pesos.
- Los modelos enlazados tienen requisitos distintos según la variante: DistilBERT (fine-tune completo) es ligero y cabe en CPU; Qwen2.5-0.5B en formato GGUF está pensado para servicio local, potencialmente en CPU; Qwen2.5-0.5B con LoRA/DPO es igualmente pequeño; Qwen2.5-7B con QLoRA requiere una GPU con VRAM suficiente para cuantización de 4 bits (estimación habitual en torno a 6-8 GB, no confirmada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada.
- Opciones de despliegue: la escalera menciona explícitamente GGUF para servicio local; no se detallan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `manavshrivastava/enterprise-ai-experiments` | no aplica (índice) | no disponible | Registro de experimentos e índice | Apache 2.0 | Hugging Face |
| `manavshrivastava/distilbert-ticket-triage` | DistilBERT (no especificado) | no disponible | Fine-tuning completo para triaje | no disponible en la información | Hugging Face |
| `manavshrivastava/qwen2.5-0.5b-ticket-triage-lora` | Qwen2.5-0.5B | no disponible | LoRA SFT | no disponible en la información | Hugging Face |
| `manavshrivastava/qwen2.5-7b-ticket-triage-qlora` | Qwen2.5-7B | no disponible | QLoRA | no disponible en la información | Hugging Face |

La comparación con alternativas externas de la misma categoría (por ejemplo, otros modelos de triaje de tickets) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo desplegable: es un registro de experimentos y un índice; no debe tratarse como artefacto de inferencia.
- Los experimentos son tempranos y pueden estar incompletos o superados por los modelos evaluados de la escalera.
- El dataset de entrenamiento es sintético y de tamano reducido; las métricas son comprobaciones de pipeline, no garantías de rendimiento en producción.
- Idioma limitado a inglés según la model card; no se declara soporte multilingüe.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; aplica a las variantes generativas de la escalera (Qwen2.5), no al índice.
- Restricciones de licencia: Apache 2.0 en el repositorio índice; las licencias de los modelos enlazados no se detallan en la información proporcionada.
- Caveat para producción: cualquier uso en producción debe basarse en los modelos evaluados de la escalera y en datos propios, no en las puntuaciones del dataset sintético.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manavshrivastava/enterprise-ai-experiments
- Dataset: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- DistilBERT full fine-tune: https://huggingface.co/manavshrivastava/distilbert-ticket-triage
- LoRA SFT (Qwen2.5-0.5B): https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora
- LoRA + DPO (Qwen2.5-0.5B): https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo
- GGUF local serving: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf
- QLoRA 7B: https://huggingface.co/manavshrivastava/qwen2.5-7b-ticket-triage-qlora
- Demo en Spaces: https://huggingface.co/spaces/manavshrivastava/ticket-triage
- Colección: https://huggingface.co/collections/manavshrivastava/enterprise-ai-fine-tuning-ladder-6b3213ac16faac3c93e31aae
- Perfil del autor: https://huggingface.co/manavshrivastava
- Sitio personal: https://manavshrivastavagit.github.io
- GitHub: https://github.com/manavshrivastavagit
- Newsletter en LinkedIn: https://www.linkedin.com/newsletters/ai-at-scale-7434854339673772032/
- Medium: https://medium.com/@manavshrivastava
- Substack: https://substack.com/@manavshrivastav
- Google Scholar: https://scholar.google.com/citations?user=pnl6W3MAAAAJ&hl=en
- Libro en Amazon India: https://www.amazon.in/dp/B0GR1R17YR
