# hksharma2004/citeqa-qwen3-4b-grpo-h1-wc-lora

## Resumen

citeqa-qwen3-4b-grpo-h1-wc-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo citeqa-qwen3-4b-sft, que a su vez parte de Qwen3-4B. Lo desarrolla el usuario hksharma2004 en el marco de la White Circle Halo Competition, una competición centrada en la generación de respuestas con citas verificables (grounded QA). El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) offline mediante la herramienta Halo, con una recompensa compuesta por un verificador de citas más 0,5 veces la puntuación de cinco políticas de White Circle.

El objetivo del modelo es mejorar la calidad de las citas en tareas de question answering aumentado por recuperación (RAG): no solo responder correctamente, sino atribuir cada afirmación a una fuente concreta y verificable. Es relevante para desarrolladores que construyen sistemas RAG donde la trazabilidad de las fuentes es un requisito de producto o de cumplimiento, y que quieren un modelo pequeño (4B parámetros) desplegable en hardware modesto.

El adaptador tiene rango 32 y alpha 64, aplicado sobre todas las proyecciones de atención y MLP, y se entrenó durante 1 época con una tasa de aprendizaje de 1e-5. Al fusionarse con el modelo base da lugar a citeqa-qwen3-4b-grpo-h1-wc, el modelo enviado a la competición. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA (rango 32, alpha 64) sobre proyecciones de atención y MLP |
| Parametros totales | 4B (modelo base); el adaptador LoRA añade un número de parámetros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre citeqa-qwen3-4b-sft, un modelo de 4B parámetros derivado de Qwen3-4B, que es un transformer decoder-only. El adaptador LoRA tiene rango 32 y alpha 64 y se inserta en todas las proyecciones de atención y MLP. El entrenamiento se realizó con GRPO offline usando la herramienta Halo, durante 1 época y con tasa de aprendizaje 1e-5.

La innovación principal está en la función de recompensa: se combina un verificador de citas (que evalúa si las citas generadas respaldan realmente las afirmaciones) con 0,5 veces la puntuación de cinco políticas de White Circle. Este esquema de RL busca optimizar directamente la fidelidad de las citas, no solo la corrección de la respuesta. El dataset de entrenamiento es hksharma2004/citeqa-grpo-h1-wc. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional orientada a question answering con citas.
- Grounded QA: atribución de afirmaciones a fuentes recuperadas (RAG).
- Generación de citas verificables, optimizada mediante un verificador de citas como parte de la recompensa.
- Ajuste por refuerzo (GRPO) para alinear el comportamiento de citación con políticas de evaluación.
- Capacidades heredadas del modelo base Qwen3-4B (razonamiento, código, matemáticas), aunque el adaptador está especializado en citas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes RAG con trazabilidad: el modelo puede responder preguntas sobre documentación corporativa citando los fragmentos concretos que respaldan cada afirmación, lo que facilita la auditoría de respuestas en entornos regulados.
- Atención al cliente basada en base de conocimiento: al citar la fuente de cada respuesta, el equipo de soporte puede verificar la información y reducir el riesgo de respuestas inventadas.
- Búsqueda documental en el ámbito legal o normativo: el modelo permite generar resúmenes con referencias a artículos o cláusulas concretas, adecuado para flujos donde la cita exacta es un requisito.
- Verificación de hechos asistida: integrado en un pipeline de RAG, el modelo produce respuestas con citas que un verificador posterior puede validar automáticamente.
- Generación de informes técnicos con referencias: útil para redactar secciones que deben apoyarse en papers o documentación interna, citando cada punto.
- Evaluación de sistemas RAG: al estar entrenado con un verificador de citas, sirve como componente de referencia para comparar la calidad de citación de otros modelos en pipelines de evaluación.
- Despliegue en hardware modesto: al ser un modelo de 4B con adaptador LoRA, puede ejecutarse en GPUs de consumo para prototipos y pruebas de concepto de sistemas grounded QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B en precisión FP16 se estiman aproximadamente 8-9 GB, y en cuantizaciones de 4 bits alrededor de 3-4 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090 en FP16, y en GPUs con 8 GB o más usando cuantización.
- Cabe en GPU de consumo: probablemente sí, en función de la cuantización; no confirmado en la información disponible.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers + peft; para servir en producción se podría fusionar con el modelo base y usar vLLM, TGI o llama.cpp, aunque no se documenta en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-grpo-h1-wc-lora | 4B (base) + LoRA | no disponible | Grounded QA con citas | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-4B (base) | 4B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelos grounded QA de 7B-8B | 7B-8B | no disponible | RAG con citas | variable | variable |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base citeqa-qwen3-4b-sft para funcionar.
- Al estar entrenado con GRPO sobre un verificador de citas concreto, su comportamiento puede estar sobreajustado a las políticas de evaluación de la competición y no generalizar a otros dominios de citación.
- Riesgo de alucinación de citas: aunque se optimiza la verificación, el modelo puede generar referencias plausibles pero inexistentes; se recomienda validación posterior en producción.
- No se dispone de información sobre sesgos conocidos, datos de entrenamiento detallados ni evaluación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales que conviene revisar.
- El número de descargas y likes es cero en el momento de la consulta, lo que indica que no hay validación comunitaria ni uso documentado en producción.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumirlas en producción sin verificación.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc-lora
- Modelo base SFT: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Modelo fusionado enviado a la competición: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Dataset de entrenamiento: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-wc
- Herramienta Halo: https://github.com/whitecircle/halo
