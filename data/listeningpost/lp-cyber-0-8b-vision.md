# listeningpost/LP-Cyber-0.8B-Vision

## Resumen

LP-Cyber-0.8B-Vision es un modelo de decisión tipada orientado a ciberseguridad, desarrollado por Listening Post, con 852.985.920 parámetros (~0,853B) y construido sobre el modelo base Qwen/Qwen3.5-0.8B. Se distribuye en formato safetensors bajo licencia Apache-2.0 y está etiquetado como parte del track "Vision" del Cyber-Jev-Bench para la categoría Tiny (<2B).

El modelo no se ha entrenado con backpropagation convencional: se ha generado mediante Weight-Space Programming, una técnica de fusión de pesos (merging) entre especialistas de decisión en ciberseguridad con la misma base fundacional. La receta ganadora, `coherent_08b_a25`, aplica un merge coherente en todas las zonas con guardas estrictas de compatibilidad por tensor (coseno) para la parte de visión, y un merge enrutado por capas no opuesto y que preserva la norma para el texto.

La relevancia actual del modelo es que propone una alternativa de bajo coste (0,85B parámetros, 1,7 GB de repo) para tareas de decisión en ciberseguridad, con soporte multimodal imagen-texto. Sin embargo, la validación publicada no muestra ganancia frente al ancla: el skill estratificado de visión 0.3 es 0,00 en ambos casos (delta +0,00), lo que indica que su utilidad práctica aun no está demostrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) basada en Qwen3.5-0.8B; pesos generados por fusión de especialistas (weight-space programming) |
| Parámetros totales | 852.985.920 (~0,853B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; bfloat16 en el ejemplo de ejecución) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B y usa illuin/Ivonnet-0.8B como checkpoint ancla. La línea genealógica incluye dos especialistas de decisión en ciberseguridad del Cyber-Jev-Bench: `d3_lite` y `lp_850m`. La fusión se realiza sin backpropagation mediante Weight-Space Programming: para el texto se emplea un merge enrutado por capas, no opuesto y que preserva la norma; para la visión, un merge coherente de todas las zonas con guardas estrictas de compatibilidad por tensor mediante similitud coseno. La receta seleccionada ha sido `coherent_08b_a25`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o refuerzo posterior. Tampoco se describe ninguna innovación adicional como decodificación especulativa o atención lineal. Toda la información disponible sobre el proceso de construcción se limita a la metodología de fusión de pesos descrita.

## Capacidades

- Modelo de decisión tipada orientado a ciberseguridad (según la propia model card).
- Procesamiento multimodal imagen-texto: el loader recomendado es `AutoModelForImageTextToText` con `AutoProcessor`, lo que indica soporte de entrada de imagen junto a texto.
- Clasificación o toma de decisiones estructuradas en el dominio Cyber-Jev-Bench.
- Capacidad de generación de texto ligada al modelo base Qwen3.5-0.8B (extensión de sus capacidades base, sin datos específicos publicados).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo pensamiento, audio, etc.): no disponibles.

## Casos de uso

- Triage automatizado de alertas de seguridad: el modelo, al ser un decision model tipado, puede recibir descripciones textuales o capturas/imágenes de paneles de alertas y emitir una clasificación de severidad o prioridad dentro de un pipeline SOC, aprovechando su tamaño reducido para despliegue en edge.
- Análisis de capturas de tráfico o paneles en imagen: gracias al soporte imagen-texto (`AutoModelForImageTextToText`), puede procesar capturas de pantalla de herrramientas de red o dashboards y asignar etiquetas de decisión.
- Clasificación de incidentes en formato estructurado: al ser un "typed decision model" del Cyber-Jev-Bench, encaja como componente de enrutado que decide la categoría de un incidente antes de pasarlo a un analista humano o a otro modelo mayor.
- Evaluación comparativa en investigación de seguridad: sirve como baseline de 0,85B para estudiar técnicas de Weight-Space Programming y fusión de especialistas sin backpropagation.
- Prototipado rápido en entornos con VRAM limitada: su tamaño (repo de 1,7 GB, 0,853B parámetros) permite experimentar con modelos multimodales de seguridad en una única GPU consumer, útil para reproducir pruebas académicas.
- Filtro preliminar en pipelines de detección: puede actuar como primera etapa de un clasificador en cascada, descartando muestras claramente benignas o maliciosas antes de invocar modelos más grandes, reduciendo coste computacional.
- Componente en cuadernos de laboratorio o docencia: su licencia Apache-2.0 y su formato safetensors estándar simplifican su uso en entornos de enseñanza de ciberseguridad con recursos modestos.

## Benchmarks y rendimiento

| Métrica | Anchor baseline | LP-Cyber-0.8B-Vision | Delta |
|---|---:|---:|---:|
| Stratified Vision 0.3 Skill | 0,00 | 0,00 | +0,00 |

- Latencia en una sola GPU RTX PRO 6000 (bs=1): p50 = N/A ms, mean = N/A ms, p80 = N/A ms (no se reportan valores).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa por tamaño (0,853B parámetros en bfloat16, ~1,7 GB de pesos), el modelo debería caber en GPUs con 8 GB o más en bf16, y en GPUs consumer de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) con holgura; estas cifras son estimaciones de tamaño, no medidas publicadas.
- GPU recomendadas: la model card solo menciona RTX PRO 6000 para la medición de latencia (sin valores reportados). No hay datos para A100, H100, RTX 4090 u otras.
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos (0,853B), aunque el autor no lo confirma.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (con `trust_remote_code=True` y `dtype=torch.bfloat16`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50, mean y p80 marcados como N/A en la model card (bs=1, RTX PRO 6000).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Cyber-Jev-Bench Vision 0.3) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LP-Cyber-0.8B-Vision | 0,853B | no disponible | 0,00 (skill reportado, delta +0,00) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B (según denominación) | no disponible | usado como base fundacional; resultados no disponibles | no disponible | Hugging Face |
| illuin/Ivonnet-0.8B (ancla) | 0,8B (según denominación) | no disponible | 0,00 (baseline de la validación) | no disponible | Hugging Face |

No se dispone de otros modelos comparables específicos de ciberseguridad de tamaño <2B con datos publicados en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento nulo reportado: el skill estratificado de visión 0.3 es 0,00 tanto para el modelo como para el ancla, por lo que no hay evidencia publicada de mejora funcional respecto al baseline.
- Sesgos conocidos: no disponibles; no hay información sobre sesgos de género, idioma, dominio u otros.
- Riesgo de alucinación: no evaluado en la información disponible; al provenir de la fusión de especialistas, no ha habido entrenamiento posterior (RLHF/DPO) según lo publicado.
- Limitaciones de contexto y de idioma: contexto no disponible e idiomas no declarados; se desconoce el alcance real multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero se debe verificar la compatibilidad con las licencias de los modelos base (Qwen/Qwen3.5-0.8B, illuin/Ivonnet-0.8B) y de los especialistas (`d3_lite`, `lp_850m`), no detalladas en la card.
- Requisito de `trust_remote_code=True`: el código de carga del modelo requiere confiar en código remoto, lo que introduce un riesgo operativo en producción.
- Advertencia de tamaño/producto: el modelo se etiqueta como "decision model" de dominio muy específico (ciberseguridad) y no está validado para tareas generales; su uso fuera del dominio del Cyber-Jev-Bench no está respaldado por datos.
- Sin latencia ni throughput medidos: los valores p50/mean/p80 se publican como N/A, por lo que no se puede planificar capacidad de producción con datos del autor.
- Repositorio recién creado (28 de diciembre de 2026): 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.
- Modelo con pipeline no disponible en el Hub: puede complicar la integración automática con herramientas que dependen del campo pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-0.8B-Vision
- Modelo base fundacional: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ancla: https://huggingface.co/illuin/Ivonnet-0.8B
