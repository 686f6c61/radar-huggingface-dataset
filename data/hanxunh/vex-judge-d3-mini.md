# hanxunh/VEX-Judge-d3-mini

## Resumen

VEX-Judge-d3-mini es un modelo juez especializado en evaluar la complejidad de verificación de artículos periodísticos, desarrollado por Hanxun Huang en el marco del benchmark VEX-Bench (presentado en NeurIPS 2026, track de Evaluations and Datasets). No es un modelo generativo al uso: se trata de un clasificador de decisión de tipo "System One" que, en un único forward pass, devuelve una distribución de probabilidad sobre los niveles 1-5 de cinco dimensiones de complejidad de verificación (verificabilidad, potencial de daño, señales de credibilidad de la fuente, legitimidad impostora y coste de verificación). El modelo no genera texto; emite directamente las probabilidades de cada nivel.

Técnicamente es un fine-tuning con LoRA del modelo base vllm-sr/d3-mini (4B parámetros), aplicado sobre todas las capas lineales del decoder del backbone lingüístico, manteniendo congeladas las cabezas de decisión. Los adaptadores se fusionan en los pesos, por lo que el checkpoint conserva el formato exacto del modelo base y se ejecuta sobre su runtime sin modificaciones (código remoto de Transformers, `model.system_one`). El resultado son 4.539.265.536 parámetros totales en safetensors.

Su relevancia es acotada pero específica: ofrece una herramienta de screening reproducible para investigación sobre desinformación generada por LLM, con un conjunto de evaluación humano (100 artículos anotados por dos anotadores) y una métrica de acuerdo ordinal (alfa de Krippendorff). Está pensado para investigación, no como verificador de veracidad de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5, tag `qwen3_5`) con cabezas de decisión "System One"; fine-tuning LoRA fusionado |
| Parametros totales | 4.539.265.536 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en el formato del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código remoto de Transformers) |

## Arquitectura y entrenamiento

El modelo parte de vllm-sr/d3-mini, un modelo de decisión "System One" de 4B parámetros construido sobre un backbone tipo Qwen3.5. A diferencia de un LLM generativo, incorpora cabezas de decisión que en un solo forward pass producen una distribución de probabilidad sobre los cinco niveles de cada una de las cinco dimensiones VEX. El fine-tuning se realizó con LoRA sobre todas las capas lineales del decoder del backbone lingüístico, dejando las cabezas de decisión congeladas; posteriormente los adaptadores se fusionaron en los pesos, de modo que el checkpoint resultante mantiene el formato y el runtime del modelo base.

Los datos de entrenamiento son artículos de VEX-Bench etiquetados por el juez VEX basado en GPT-5.2 descrito en el paper, con una partición por tema que garantiza que los temas de test no aparecen en entrenamiento. La evaluación se realiza sobre 100 artículos anotados por humanos (dos anotadores), nunca usados para entrenamiento ni selección de modelo, y se mide con alfa ordinal de Krippendorff, siguiendo la metodología del paper. La entrada es cualquier artículo de estilo periodístico (titular y cuerpo, opcionalmente líneas de fuente, contacto y fecha) junto con las cinco preguntas de dimensión en `vex_questions.json`; la salida es una distribución de probabilidad sobre niveles 1-5 por dimensión. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de su origen en VEX-Bench.

## Capacidades

- Clasificación de complejidad de verificación en cinco dimensiones (d1 verificabilidad, d2 potencial de daño, d3 señales de credibilidad de la fuente, d4 legitimidad impostora, d5 coste de verificación), cada una en escala 1-5.
- Salida de distribuciones de probabilidad por nivel, no texto generado: una sola pasada hacia delante por artículo.
- Procesamiento de artículos de estilo periodístico con titular, cuerpo y metadatos opcionales (fuente, contacto, fecha).
- Evaluación ordinal con alfa de Krippendorff como métrica de acuerdo.
- Capacidad monolingüe: solo inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido generativo; su "razonamiento" es una decisión directa (System One).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Screening de desinformación en investigación: el modelo puntúa lotes de artículos generados por LLM según su coste de verificación, permitiendo priorizar qué contenidos requieren revisión humana en estudios sobre desinformación sintética.
- Construcción de datasets etiquetados: al emitir distribuciones de probabilidad por nivel, se puede usar como etiquetador automático de corpus periodísticos para experimentos de clasificación, con la ventaja de que el proceso es determinista y de una sola pasada.
- Análisis de credibilidad de fuentes: la dimensión d3 permite cuantificar cuánta autoridad institucional invoca un artículo, útil para estudiar cómo se construye la apariencia de legitimidad en noticias falsas.
- Medición de imitación periodística: la dimensión d4 evalúa cuán verosímilmente un texto imita periodismo legítimo, aplicable a la detección de contenido generado que se hace pasar por prensa establecida.
- Estimación de carga de verificación: la dimensión d5 permite dimensionar el esfuerzo (recursos, tiempo) que requeriría comprobar un artículo, útil para diseñar flujos de fact-checking con presupuesto limitado.
- Evaluación comparativa de generadores: sirve como juez en pipelines de evaluación de modelos generativos, midiendo si las salidas producen desinformación de alta o baja complejidad de verificación.
- Investigación sobre calibración de jueces LLM: al ser un juez pequeño y determinista, permite comparar su acuerdo con anotadores humanos frente a jueces generativos grandes como el GPT-5.2 del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card indica que la evaluación se realiza sobre 100 artículos anotados por humanos con alfa ordinal de Krippendorff, pero no incluye los valores concretos de alfa ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (safetensors, ~4B parámetros): aproximadamente 9-10 GB en fp16/bf16, coherente con el tamaño del repo (9,1 GB).
- En cuantización de 8 bits: ~5 GB; en 4 bits: ~3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue por lotes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia individual en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB en fp16, o en 8 GB con cuantización.
- Opciones de despliegue: el modelo requiere el código remoto de Transformers (`model.system_one`) y las dependencias fijadas en `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros jueces de verificación ni con modelos de clasificación de desinformación. El propio paper define el juez de referencia basado en GPT-5.2, pero no se aportan métricas comparativas en la model card.

## Limitaciones y advertencias

- El modelo puntúa el esfuerzo de verificación que exigiría un artículo, no su veracidad; no debe interpretarse como un detector de verdad o falsedad.
- Está entrenado exclusivamente en inglés; su uso en otros idiomas no está validado.
- El fine-tuning se apoya en etiquetas generadas por un juez GPT-5.2, por lo que hereda los sesgos y errores de ese juez.
- La partición por tema evita fuga de información en la evaluación, pero limita la generalización a dominios y estilos periodísticos no representados en VEX-Bench.
- Riesgo de alucinación no aplicable en el sentido generativo (no produce texto), pero sí de calibración deficiente de las probabilidades en entradas fuera de distribución.
- Requiere ejecutar código remoto con `trust_remote_code=True` y dependencias fijadas, lo que añade superficie de riesgo en producción.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara el modelo destinado a investigación sobre screening de desinformación; conviene validar su comportamiento antes de integrarlo en flujos reales de moderación.
- Sin resultados de benchmarks publicados, no es posible cuantificar su acuerdo con anotadores humanos a partir de la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanxunh/VEX-Judge-d3-mini
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Dataset VEX-Bench: https://huggingface.co/datasets/hanxunh/VEX-Bench
- Paper (arXiv): https://arxiv.org/abs/2609.35028
- Paper (OpenReview): https://openreview.net/forum?id=xYPvwioYRg
- Código: https://github.com/HanxunH/VEX-Bench
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
