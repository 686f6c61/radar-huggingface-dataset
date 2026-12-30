# fedegr/zm3

## Resumen

`fedegr/zm3`, distribuido bajo el título "Zils d3-mini Calibrated Decision Body (Elite v4)", es un ajuste fino (fine-tune) derivado de `Qwen/Qwen3.5-4B` y publicado por el usuario `fedegr` el 30 de diciembre de 2026. Según la model card, se trata de un "decision body" denominado `d3-mini` y calibrado con datos de Opus, entrenado sobre una "weekly soup base" (probablemente una mezcla de pesos, o *model soup*, según la etiqueta `model-soup`). El modelo cuenta con 4.539.265.536 parámetros según los metadatos del Hub y se publica en formato `safetensors` con licencia Apache 2.0.

Por la información disponible, el modelo no tiene descargas ni "likes" y la model card es extremadamente escueta: una sola frase descriptiva, sin detalles sobre datos de entrenamiento, metodología de calibración, evaluación ni contexto. La arquitectura heredada corresponde a la del modelo base `Qwen/Qwen3.5-4B` (familia Qwen 3.5, ~4,5 mil millones de parámetros), cuyas especificaciones concretas no se detallan en la información proporcionada.

Su relevancia actual es limitada: es un experimento reciente, sin validación pública conocida ni benchmarks divulgados, y su interés principal para desarrolladores e investigadores es como posible base para tareas de decisión o enrutamiento si el autor publica más documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo es un *fine-tune* de `Qwen/Qwen3.5-4B`, etiquetado como `decision-model`, `d3-mini` y `model-soup`. La expresión "weekly soup base" y la etiqueta `model-soup` sugieren que el punto de partida podría ser una combinación de pesos (weight averaging / model soup) sobre la que se aplicó un ajuste fino adicional, pero no se especifica el número de modelos combinados, los hiperparámetros ni la metodología exacta.

La model card menciona una calibración con datos "Opus" y un entrenamiento "zero-synthetic" (sin datos sintéticos, presumiblemente), pero no se documentan el volumen de tokens, la composición del dataset, ni si se emplearon técnicas como SFT, DPO o RLHF. Tampoco se detalla ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal, modo de pensamiento, etc.).

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base `Qwen/Qwen3.5-4B`, sin documentación específica de resultados.
- Orientación declarada a tareas de decisión (*decision-model*), aunque no se especifica qué tipo de decisiones (enrutamiento, clasificación, selección de herramientas, etc.).
- Soporte de *tool calling* / *function calling*: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de pensamiento ("thinking"): no disponible.

## Casos de uso

- Evaluación experimental de ajustes finos sobre Qwen 3.5-4B: el modelo sirve como banco de pruebas para investigar el efecto de un *fine-tune* sobre una base tipo *model soup*, comparando su comportamiento frente al base sin ajustar.
- Enrutamiento o clasificación de consultas (si el "decision body" funciona como se sugiere): se podría integrar en un sistema de enrutamiento de prompts hacia modelos mayores, aunque requeriría validación propia al no haber evaluación publicada.
- Prototipado en local en GPUs de consumo: por su tamaño (~4,54B parámetros) y formato safetensors, es viable ejecutarlo en cuantización 4/8 bits en tarjetas de 16-24 GB mediante llama.cpp o vLLM, para pruebas de concepto ofimáticas.
- Estudio comparativo de robustez y alucinación: al ser un ajuste fino sin validación, puede emplearse en diagnósticos internos sobre calibración de confianza o degradación frente al base.
- Base para nuevos ajustes finos de dominio: si se confirma que la licencia Apache 2.0 cubre el modelo derivado, puede usarse como punto de partida para experimentos propios.
- Test de integración de toolchains Hugging Face: validar pipelines de carga (transformers, safetensors) y despliegue en entornos de desarrollo.

No se recomienda uso en producción sin evaluación específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: orientativamente en torno a 9–10 GB en FP16/BF16 (2 bytes × 4,54B parámetros + overhead de KV cache), ~5–6 GB en cuantización 4 bits y ~3–4 GB en cuantización 8 bits. Son estimaciones basadas en el tamaño de parámetros; el autor no las documenta.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para FP16 cómodo y contextos largos; RTX 4090 (24 GB) suficiente en FP16 sin problemas.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 Super, RTX 4070 Ti Super y, en cuantización 4 bits, en GPUs de 8-12 GB (RTX 3060/4060).
- Opciones de despliegue: vLLM (si el tokenizer y la arquitectura son compatibles con el soporte de Qwen 3.5 en la versión encargada), llama.cpp/GGUF (requiere conversión), Ollama (previa conversión a GGUF), TGI (verificar compatibilidad).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fedegr/zm3 | 4,54B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (repo de 27,2 GB) |
| Qwen/Qwen3.5-4B (base) | ~4,5B (no confirmado) | No disponible en esta ficha | No disponible | Apache 2.0 (según base model tag) | Hugging Face |
| Otros fine-tunes de Qwen 3.5-4B | No disponibles | No disponible | No disponibles | Variable | Hugging Face |

Los modelos comparables de la misma categoría (fine-tunes pequeños de la familia Qwen 3.5) no están específicamente identificados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; heredará los del modelo base Qwen 3.5-4B.
- Riesgo de alucinación: sin evaluación publicada; el ajuste "calibrado" no implica garantía de veracidad.
- Limitaciones de contexto o idioma: no se especifican; la ventana de contexto y los idiomas de la model card están como "no disponibles".
- Restricciones de licencia: Apache 2.0 declarada, pero conviene verificar la compatibilidad con la licencia del modelo base Qwen 3.5-4B y con los modelos combinados en la *soup*.
- Caveats importantes para producción: modelo sin descargas, sin "likes" y con tarjeta minimalista; el repo pesa 27,2 GB frente a los ~9 GB esperables de pesos FP16, lo que sugiere que puede contener varios checkpoints o tensores duplicados. No usar en producción sin evaluación independiente.
- La model card cita términos (Opus, Zils, d3-mini) sin definirlos; su significado operativo no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zm3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
