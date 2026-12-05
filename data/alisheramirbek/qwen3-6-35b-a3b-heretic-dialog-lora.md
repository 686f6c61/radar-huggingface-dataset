# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora

## Resumen

Qwen3.6-35B-A3B-heretic-dialog-lora es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, una variante "uncensored" derivada de la familia Qwen3.6. El adaptador lo publica el usuario AlisherAmirbek en Hugging Face y su propósito declarado es el ajuste conversacional (dialog SFT) del modelo base, incluyendo correcciones de comportamiento en preguntas de localización por código postal. El repositorio pesa 115,7 GB, lo que refleja que incluye pesos completos o checkpoints fusionados además del adaptador.

El modelo hereda la arquitectura del base, un transformer de tipo Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos por token (de ahí el sufijo A3B), aunque la model card no documenta estos detalles de forma explícita. Se distribuye como artefacto PEFT compatible con la librería peft 0.19.1 y entrenado con trl y unsloth, lo que facilita su carga sobre el base mediante transformers.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador de nicho, con muy poca tracción (256 descargas, 1 like) y una model card prácticamente vacía, por lo que muchos datos técnicos deben marcarse como no disponibles. Es útil para quien quiera reproducir o evaluar un pipeline de QLoRA rank 16 sobre un modelo MoE de 35B, pero no debe tratarse como un modelo de producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada del base Qwen3.6-35B-A3B; no documentada en la model card) |
| Parametros totales | 35B (según nomenclatura del base; no confirmado en la card) |
| Parametros activos | ~3B (según nomenclatura A3B del base; no confirmado en la card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA, lo que implica cuantización 4-bit durante el SFT) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, un modelo de la familia Qwen3.6 con arquitectura MoE de 35B parámetros totales y unos 3B activos, según la convención de nombres. La model card no aporta detalles sobre la arquitectura interna del base (número de expertos, mecanismo de routing, atención, etc.), por lo que esa información debe consultarse en la ficha del modelo base.

El entrenamiento documentado es un SFT conversacional de etapa 1 con QLoRA de rango 16, alpha 32 y dropout 0, sobre 1.385 objetivos de entrenamiento, con una época desde el base fijado, 347 pasos de optimizador, batch efectivo 4 (microbatch 1, acumulación 4), learning rate 2e-4 con schedule lineal, AdamW de 8 bits y semilla 3407. La actualización del 6 de noviembre de 2026 añadió 46 filas nuevas centradas en preguntas de localización por código postal, donde el usuario envía solo un número y el modelo debe preguntar a qué zona se refiere. No se ejecutó validación durante este entrenamiento, por lo que no hay validation loss; la pérdida media de entrenamiento reportada es 1,580594. El entrenamiento se realizó con trl y unsloth sobre peft 0.19.1.

## Capacidades

- Generación de texto conversacional multi-turno, orientada al diálogo.
- Ajuste específico para aclaraciones de localización cuando el usuario envía un código postal ambiguo.
- Hereda las capacidades del base Qwen3.6-35B-A3B (razonamiento, código, matemáticas, tool calling, agentes), aunque la model card no las documenta ni las garantiza.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales de atención al cliente: el adaptador está entrenado para gestionar diálogos multi-turno y aclaraciones, lo que encaja en flujos donde el usuario da información incompleta (por ejemplo, solo un código postal) y el sistema debe pedir contexto antes de responder.
- Desambiguación de direcciones en logística: el ajuste específico sobre códigos postales permite usar el modelo para preguntar la zona correcta antes de calcular rutas o tarifas, reduciendo errores de entrega.
- Prototipado de chatbots de dominio: al ser un adaptador LoRA ligero sobre un base MoE de 35B, permite iterar sobre el comportamiento conversacional sin reentrenar el modelo completo.
- Investigación en alineación y "uncensoring": sirve para estudiar cómo un SFT conversacional modifica el comportamiento de un base "heretic" y qué sesgos o comportamientos emergen.
- Evaluación de pipelines QLoRA sobre MoE: útil como referencia reproducible de un entrenamiento con rank 16, alpha 32 y batch efectivo 4 sobre un modelo de 35B.
- Generación de respuestas con contexto largo: si el base soporta ventanas amplias (no confirmado), el adaptador puede emplearse en conversaciones con historial extenso, aunque requiere validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, un MoE de 35B en 4-bit requiere del orden de 18-22 GB, en 8-bit unos 35-40 GB y en bf16 unos 70 GB, aunque estas cifras son estimaciones y no están confirmadas para este modelo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, un despliegue en bf16 requeriría A100 80GB o H100, y en 4-bit podría caber en una RTX 4090 de 24 GB.
- ¿Cabe en GPU consumer? Probablemente en 4-bit en GPUs de 24 GB, pero no está confirmado.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el base), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-heretic-dialog-lora (este) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face, 256 descargas |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (base) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (original) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no documenta licencia, idiomas, contexto, sesgos ni evaluación, lo que impide un uso responsable sin consultar el modelo base.
- El base es una variante "uncensored"/"heretic", lo que implica que puede generar contenido sin los filtros de seguridad habituales; no apto para aplicaciones sensibles sin moderación adicional.
- No se ejecutó validación durante el entrenamiento, por lo que no hay evidencia de generalización ni de ausencia de sobreajuste a las 1.385 muestras.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de benchmarks.
- El adaptador está entrenado para un comportamiento conversacional muy específico (aclaraciones por código postal); su uso fuera de ese dominio puede degradar el rendimiento respecto al base.
- Licencia no disponible: no se puede confirmar el uso comercial.
- El repositorio de 115,7 GB incluye pesos que pueden requerir almacenamiento y ancho de banda considerables.
- No hay información sobre sesgos demográficos, lingüísticos o culturales.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Paper de referencia citado en la card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
