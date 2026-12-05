# Jundot/clef-oQ8e

## Resumen

clef-oQ8e es una cuantización de precisión mixta en formato MLX del modelo Cloudflare/clef, un modelo de decisión de 27B de parámetros post-entrenado a partir de Qwen/Qwen3.8-27B. Desarrollado por el usuario Jundot mediante su herramienta oQ (oMLX v0.8.0), el modelo transforma un estado y un esquema de preguntas tipadas en decisiones, devolviendo una probabilidad para cada opción permitida de cada pregunta en un único forward pass. Es relevante porque combina un backbone lingüístico multimodal con una cabeza de esquema conjunta que permite razonamiento estructurado y salida probabilística calibrada, algo poco habitual en modelos de propósito general.

La arquitectura subyacente es un transformer multimodal (image-text-to-text) que integra el backbone de lenguaje Qwen3.8-27B, un codificador de visión de 0.461B de parámetros y una cabeza de esquema conjunta de 0.128B. El checkpoint cuantizado ocupa 29.757 GB (27.713 GiB) y emplea una media efectiva de 8.661 bits por peso en el checkpoint completo, con 8.50 bits/peso en el backbone lingüístico. La licencia es Apache-2.0, heredada del modelo fuente, lo que facilita su uso comercial.

Este checkpoint está pensado para servirse a través de oMLX mediante el endpoint `POST /v1/systemone`, y su cuantización está optimizada para Apple Silicon (formato MLX). La versión actual (actualizada el 2026-11-19) incorpora un refinamiento del redondeo oQe que reduce el error de cuantización manteniendo tamaño y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con backbone Qwen3.8-27B, codificador de visión y cabeza de esquema conjunta |
| Parametros totales | 27.485B lógicos (27.356.728.560 según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ8e: affine 8-bit grupo 64 (97.848% de pesos) + BF16 (2.152%); media efectiva 8.661 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantización oQ8e |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un modelo de decisión post-entrenado desde Qwen/Qwen3.8-27B. Su particularidad arquitectónica es la cabeza de esquema conjunta (`joint_head.safetensors`), que recibe un estado y un esquema de preguntas tipadas y produce, en un solo forward pass, una probabilidad para cada opción permitida de cada pregunta. El checkpoint incluye tres componentes: el backbone lingüístico (26.896B de pesos lógicos, 28.579 GB), el codificador de visión (0.461B, 0.921 GB) y la cabeza de esquema conjunta (0.128B, 0.256 GB). La cabeza se copia sin modificar desde el modelo fuente.

La cuantización oQ8e asigna bits según la sensibilidad medida por capa y redondea cada grupo con una matriz de importancia (128 muestras x 512 tokens) y un reajuste de escala y sesgo por mínimos cuadrados ponderados. El resultado es un checkpoint de 27.713 GiB con 8.50 bits/peso en el backbone y 8.661 bits/peso en el total. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo fuente.

## Capacidades

- Razonamiento estructurado sobre esquemas: dado un estado y un conjunto de preguntas tipadas, devuelve una distribución de probabilidad sobre las opciones permitidas de cada pregunta.
- Procesamiento multimodal image-text-to-text gracias al codificador de visión integrado.
- Salida probabilística calibrada por opción, apta para sistemas de decisión que requieren incertidumbre explícita.
- Inferencia en un único forward pass para todas las preguntas del esquema (cabeza conjunta).
- Servicio mediante el endpoint `POST /v1/systemone` de oMLX.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Sistemas de decisión con incertidumbre: el modelo devuelve una probabilidad por cada opción permitida, lo que permite umbrales de confianza y escalado a revisión humana en flujos de aprobación automática.
- Triaje de tickets de soporte: dado el estado de un ticket y un esquema de preguntas (categoría, urgencia, equipo responsable), el modelo asigna probabilidades a cada opción en una sola pasada, lo que reduce la latencia frente a generación autoregresiva.
- Enrutamiento de documentos con componente visual: gracias al codificador de visión, puede clasificar formularios o capturas según un esquema tipado de preguntas.
- Extracción estructurada de información: con un esquema de preguntas tipadas, produce distribuciones sobre valores permitidos, útil para pipelines de normalización de datos.
- Evaluación de riesgo y compliance: la salida probabilística por opción permite auditar decisiones y fijar políticas de aceptación por umbral.
- Despliegue local en Apple Silicon: al estar en formato MLX y ~27.7 GiB, puede servirse en estaciones de trabajo Mac con memoria unificada suficiente para prototipado y entornos de investigación.
- Anotación asistida con incertidumbre: el modelo puede priorizar muestras para revisión humana según la entropía de sus distribuciones de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 27.713 GiB en disco; para inferencia en MLX se necesita memoria unificada suficiente para cargar los pesos más el estado de activaciones (orientativamente >30 GB).
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple Silicon (series M con memoria unificada amplia). Para GPUs NVIDIA/AMD no se proporcionan pesos en este repo.
- ¿Cabe en GPU de consumo? No en GPUs de consumo con 24 GB o menos; requiere equipos con memoria unificada o VRAM superior a ~30 GB.
- Opciones de despliegue: oMLX (endpoint `POST /v1/systemone`); no se indica soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| clef-oQ8e (este) | 27.485B | no disponible | MLX safetensors (oQ8e) | Apache-2.0 | Decisión estructurada multimodal |
| Cloudflare/clef (fuente) | 27B | no disponible | safetensors | Apache-2.0 | Decisión estructurada multimodal |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors | no disponible | LLM multimodal de propósito general |

La comparativa con alternativas de la misma categoría (modelos de decisión con salida probabilística por esquema) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de decisión especializado: no está pensado como LLM conversacional general; su salida es una distribución sobre opciones de un esquema, no texto libre.
- Riesgo de calibración: las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento del modelo fuente; conviene validar umbrales en datos propios.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; hereda los del modelo base Cloudflare/clef y Qwen3.8-27B.
- Alucinación: al restringirse a opciones permitidas del esquema, el riesgo de inventar opciones es bajo, pero puede asignar alta probabilidad a opciones incorrectas.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados en este checkpoint.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo fuente y del backbone Qwen3.8-27B por posibles condiciones adicionales.
- Formato: al ser un checkpoint MLX, no es directamente portable a ecosistemas CUDA sin conversión.
- Versión: la model card advierte de que versiones anteriores deben descargarse de nuevo por el refinamiento del redondeo oQe.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/clef-oQ8e
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mejora oQe: https://github.com/jundot/omlx/pull/4930
- PR de refinamiento del redondeo oQe: https://github.com/jundot/omlx/pull/5292
