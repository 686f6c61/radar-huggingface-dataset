# bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_bb6a075b

## Resumen

NovoMolGen (checkpoint `qwen3_5m_safe_atomwise_bb6a075b`) es un modelo de lenguaje químico preentrenado de tipo causal, desarrollado por bisectgroup, orientado a la generación de moléculas representadas como texto (SMILES u otra notación lineal de átomos). Se apoya en la arquitectura Qwen3 y en el paradigma de parameterización muP (maximal-update parameterization), una técnica que permite transferir hiperparámetros de forma estable entre anchuras de red distintas. El checkpoint concreto tiene 4.755.840 parámetros totales y un ancho de modelo (`d_model`) de 192.

El modelo está diseñado para tareas de generación molecular condicionada o no condicionada, con una variante etiquetada como `safe_atomwise`, lo que sugiere un entrenamiento con restricciones de validez atómica y seguridad estructural. Su relevancia radica en que es un modelo pequeño (menos de 5 millones de parámetros) que puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace útil para prototipado rápido, cribado masivo de moléculas y pipelines de generación aumentada por recuperación en entornos con recursos limitados.

La model card advierte de un detalle crítico: al haberse entrenado bajo muP con `d_base = 384`, el checkpoint con `d_model = 192` requiere un multiplicador de logits (`logit_mult = 384 / 192 = 2`) que debe aplicarse mediante la función `load_novomolgen`. Cargar el modelo directamente con `AutoModelForCausalLM` produce temperaturas efectivas incorrectas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (decoder-only) con parameterización muP |
| Parámetros totales | 4.755.840 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, pero no documentada) |
| Idiomas soportados | No disponible (el dominio es química; no se documentan idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, pero con una capa de parameterización muP que escala los logits de salida según la anchura del modelo (`logits = raw_logits * (384.0 / d_model)`). Para este checkpoint, con `d_model = 192`, el multiplicador es 2. Esta parameterización permite entrenar modelos de distintas anchuras con los mismos hiperparámetros y transferir configuraciones de entrenamiento entre escalas.

El entrenamiento se realizó sobre datos de química molecular (probablemente SMILES u otra representación lineal de átomos), con una variante `safe_atomwise` que indica restricciones de validez atómica durante la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el dominio químico: producción de representaciones lineales de moléculas (SMILES u equivalentes).
- Generación molecular condicionada y no condicionada, según el esquema `safe_atomwise`.
- Restricciones de validez atómica integradas en el entrenamiento (`safe_atomwise`), orientadas a reducir moléculas inválidas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (dominio químico, no idiomas naturales).
- Capacidades especiales: parameterización muP con multiplicador de logits obligatorio (`logit_mult = 2` para este checkpoint).

## Casos de uso

- Cribado virtual masivo de moléculas: el modelo puede generar grandes lotes de moléculas candidatas en CPU o GPU de gama baja gracias a sus menos de 5 millones de parámetros, lo que permite filtrar por propiedades antes de pasar a simulaciones más costosas.
- Generación de librerías combinatorias para quimioinformática: integrado en pipelines de Python con `transformers`, se usa para muestrear moléculas válidas y construir datasets sintéticos de entrenamiento para modelos mayores.
- Prototipado de modelos de lenguaje químico: por su tamaño reducido y su parameterización muP, sirve como banco de pruebas para experimentar con escalado de anchura y transferencia de hiperparámetros.
- Generación aumentada por recuperación (RAG) en química: combinado con una base de datos de moléculas conocidas, el modelo puede proponer variantes estructurales de compuestos recuperados.
- Educación y demostraciones: al ejecutarse en hardware modesto, es adecuado para talleres y demos de generación molecular en notebooks.
- Filtrado de validez estructural: la variante `safe_atomwise` permite usarlo como generador con restricciones para reducir la tasa de moléculas inválidas en pipelines de diseño molecular.
- Integración en servicios de inferencia ligeros: compatible con `text-generation-inference` y `endpoints_compatible`, puede desplegarse como endpoint de generación en infraestructura pequeña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,76 M de parámetros ≈ 19 MB de pesos en fp32; ~10 MB en fp16). El tamaño del repo es de 0,3 GB, lo que incluye otros artefactos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el multiplicador muP), `text-generation-inference` (tag `text-generation-inference` presente), endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de generación molecular con parameterización muP y tamaño similar.

## Limitaciones y advertencias

- Carga incorrecta sin muP: cargar el checkpoint con `AutoModelForCausalLM` sin aplicar `logit_mult = 2` produce temperaturas efectivas incorrectas y muestras de baja calidad. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo de dominio químico entrenado sobre un dataset no especificado, puede reflejar sesgos de la distribución de moléculas de entrenamiento.
- Riesgo de alucinación: puede generar moléculas sintácticamente válidas pero químicamente inestables o no sintetizables; la variante `safe_atomwise` mitiga pero no elimina este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo no está orientado a idiomas naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento (no documentada).
- Caveats para producción: el modelo tiene 0 descargas y 1 like en el Hub, lo que indica un uso muy limitado y poca validación comunitaria; no se han publicado benchmarks ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_bb6a075b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
