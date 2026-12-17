# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora

## Resumen

`AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora` es un adaptador LoRA de tipo PEFT, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic`, una variante "uncensored/heretic" de la familia Qwen3.6 con arquitectura MoE de 35B parámetros totales y 3B activos (según indica el propio identificador del modelo). El adaptador está orientado a generación de texto conversacional y fue entrenado con la librería `trl` y `unsloth`, lo que sugiere un pipeline de ajuste eficiente en memoria (QLoRA).

El repositorio tiene un tamaño de 138 GB, lo que indica que incluye pesos completos o artefactos de entrenamiento además del adaptador, y acumula 230 descargas y 1 like en el momento de la consulta. La model card está prácticamente sin completar (la mayoría de secciones contienen el texto plantilla "More Information Needed"), por lo que la información técnica disponible es muy limitada y procede casi exclusivamente de los metadatos y de una nota de actualización sobre el entrenamiento de diálogo.

La relevancia de este modelo es limitada y muy específica: se trata de un ajuste comunitario de bajo perfil, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados, pensado para experimentación con diálogo sobre una base ya modificada para reducir restricciones de contenido. No es un modelo recomendable para producción sin una evaluación propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; el identificador del modelo base sugiere MoE (35B totales / 3B activos) de la familia Qwen3.6, no confirmado |
| Parametros totales | 35B (según el identificador del modelo base; no confirmado en la model card) |
| Parametros activos | 3B (según el identificador del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento usa QLoRA, lo que implica cuantización de 4 bits durante el ajuste, pero no se detallan formatos de inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio ocupa 138 GB |
| Libreria | peft (PEFT 0.19.1) |
| Pipeline | text-generation |
| Modelo base | llmfan46/Qwen3.6-35B-A3B-uncensored-heretic |
| Tipo de adaptador | LoRA (QLoRA rank 16, alpha 32, dropout 0) |
| Descargas / likes | 230 / 1 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Por los metadatos y el nombre del modelo base se puede inferir que se trata de un transformer de tipo mixture-of-experts (MoE) de la familia Qwen3.6, con 35B parámetros totales y 3B activos, pero esta información no está confirmada en la documentación del repositorio y debe tratarse como no verificada.

El entrenamiento documentado corresponde a una actualización de SFT conversacional ("Stage 1 dialog SFT") del 6 de noviembre de 2026, con 46 filas nuevas orientadas a preguntas de localización por código postal (el usuario envía solo un número con formato de código postal y el modelo pregunta a qué área se refiere). Los detalles reportados son: 1.385 objetivos de entrenamiento, una época desde el base "heretic" fijado, 347 pasos de optimizador, batch efectivo de 4 (microbatch 1, acumulación 4), learning rate 2e-4 con schedule lineal, AdamW de 8 bits, semilla 3407, QLoRA con rank 16, alpha 32 y dropout 0. No se ejecutó validación durante este entrenamiento, por lo que no hay validation loss; la pérdida media de entrenamiento reportada es 1,580594. No se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado: text-generation).
- Ajuste específico para diálogo, con énfasis en desambiguación de consultas ambiguas (por ejemplo, números que parecen códigos postales).
- Hereda las capacidades del modelo base `Qwen3.6-35B-A3B-uncensored-heretic`, pero estas no están documentadas en la model card y no pueden afirmarse con rigor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Desambiguación de entradas numéricas en formularios: el adaptador fue entrenado explícitamente para responder a números con formato de código postal preguntando qué área se quiere indicar, por lo que encaja en flujos de atención al cliente o registro donde el usuario introduce datos ambiguos.
- Prototipado de asistentes conversacionales sin filtros: al partir de una base "uncensored/heretic", puede usarse en entornos de investigación controlados para estudiar el comportamiento de modelos con restricciones reducidas, siempre con supervisión humana.
- Evaluación de técnicas de QLoRA: el repositorio documenta hiperparámetros concretos (rank 16, alpha 32, lr 2e-4, AdamW 8-bit, semilla 3407), lo que lo convierte en una referencia reproducible para experimentos de ajuste eficiente sobre modelos MoE grandes.
- Fine-tuning incremental sobre diálogo: al ser un adaptador PEFT, puede cargarse sobre el base para continuar el ajuste con nuevos conjuntos de datos conversacionales sin reentrenar los 35B parámetros.
- Investigación sobre desalineación de seguridad: útil para analizar cómo el ajuste sobre bases "heretic" afecta a la tasa de rechazos y a la calidad de las respuestas en dominios sensibles.
- Banco de pruebas de pipelines de inferencia con modelos MoE: permite validar despliegues con vLLM o TGI sobre arquitecturas de 35B/3B activos y medir latencia y throughput en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye sección de evaluación cumplimentada y el único dato numérico de rendimiento es la pérdida media de entrenamiento (1,580594) de la actualización de diálogo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa no verificada, un modelo MoE de 35B parámetros totales requiere en torno a 70 GB en bf16 para los pesos completos, y aproximadamente 18-20 GB en cuantización de 4 bits, además del overhead de contexto y KV cache.
- GPU recomendadas: no disponibles. Para el tamaño indicado por el identificador del modelo, serían necesarias GPUs de 80 GB (A100, H100) en precisión completa o configuraciones multi-GPU; en cuantización de 4 bits podría caber en una RTX 4090 de 24 GB, aunque esto no está confirmado.
- Cabe en consumer GPU: no confirmado; el repositorio ocupa 138 GB, por lo que el almacenamiento local también es un factor limitante.
- Opciones de despliegue: el adaptador es PEFT y se carga con `transformers` + `peft`; para servirlo en producción habría que fusionarlo con el base y usar vLLM, TGI o llama.cpp (este último solo si existe conversión a GGUF, no documentada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora | 35B totales / 3B activos (según identificador, no confirmado) | No disponible | No disponible | Hugging Face, 230 descargas | Adaptador LoRA conversacional sobre base "heretic" |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic | 35B totales / 3B activos (según identificador) | No disponible | No disponible | Hugging Face (modelo base) | Base sin el ajuste de diálogo; referencia directa |
| Modelos Qwen3.6 oficiales de la familia 35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Hugging Face (familia oficial) | Sin modificación "uncensored"; no se dispone de datos comparativos en esta ficha |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre sesgos, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar riesgos de forma rigurosa.
- El modelo base es una variante "uncensored/heretic", lo que implica que las salvaguardas de contenido están deliberadamente reducidas; el riesgo de generar contenido inapropiado o dañino es elevado y requiere filtros externos en cualquier uso real.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni validación reportada.
- El entrenamiento de la actualización de diálogo no incluyó validación, por lo que no existe evidencia de generalización más allá de las 1.385 muestras de entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- Idiomas no declarados: no hay garantía de calidad fuera del idioma de los datos de entrenamiento.
- El repositorio ocupa 138 GB, lo que supone un coste de almacenamiento y descarga considerable para un adaptador.
- El ajuste está muy especializado (desambiguación de códigos postales y diálogo genérico), por lo que su rendimiento en tareas generales dependerá casi por completo del modelo base.
- No se documenta el formato de cuantización ni compatibilidad con motores de inferencia optimizados, lo que complica el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Paper citado en los tags (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
