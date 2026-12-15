# abhiphull/Tradestie-ModernFinBERT

## Resumen

Tradestie-ModernFinBERT es un clasificador de sentimiento financiero en inglés desarrollado por Tradestie y publicado por el usuario abhiphull. Se trata de un ajuste fino de `answerdotai/ModernBERT-base` (149,6 millones de parámetros) diseñado como sustituto directo de `ProsusAI/finbert`, el clásico FinBERT de 2019 limitado a 512 tokens de contexto. La propuesta principal es ampliar la ventana de contexto a 8.192 tokens mediante la atención RoPE de ModernBERT, lo que permite procesar extractos completos de informes 10-Q y 10-K, comunicados de resultados y guías de beneficios sin truncar la conclusión.

El modelo resuelve un problema concreto: los clasificadores financieros de la generación anterior truncan los documentos largos y fallan ante matices modernos como guías a la baja tras un buen trimestre, tensiones entre CapEx en IA y flujo de caja libre, o el tono de la Reserva Federal. Mantiene la misma numeración de etiquetas que `ProsusAI/finbert` (0: positive, 1: negative, 2: neutral), lo que facilita la migración sin cambios en el código de integración.

Es relevante porque ofrece una alternativa Apache 2.0 con contexto 16 veces mayor y una mejora reportada de +23,3 puntos porcentuales de precisión global frente a FinBERT en una evaluación de 300 casos no vistos. El repositorio ocupa 1,2 GB y el modelo se distribuye en formato safetensors dentro de la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención RoPE) |
| Parametros totales | 149.607.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de 149,6 millones de parámetros que sustituye la atención posicional clásica por atención con RoPE (Rotary Position Embeddings), lo que habilita ventanas de contexto de 8.192 tokens. La tarea es clasificación de texto con tres clases (positivo, negativo, neutro) y la cabecera de clasificación se ajustó sobre el checkpoint base.

Según la model card, el ajuste fino se realizó sobre divulgaciones financieras modernas de 2026, mezclando guías de beneficios, compromisos de CapEx en IA frente a ROIC, matices macroeconómicos de la Reserva Federal y extractos multi-párrafo de informes SEC 10-Q y 10-K. La model card describe el conjunto de datos como "100% legalmente limpio", pero no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican hiperparámetros de entrenamiento ni la duración del ajuste.

La innovación técnica destacable es la combinación de la ventana de 8.192 tokens con un conjunto de entrenamiento orientado a casos financieros contemporáneos que los clasificadores de 2013 no cubren, manteniendo compatibilidad de etiquetas con FinBERT.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (positivo, negativo, neutro) con IDs de etiqueta idénticos a `ProsusAI/finbert`.
- Procesamiento de documentos largos de hasta 8.192 tokens, adecuado para extractos de 10-Q, 10-K y comunicados de resultados multi-párrafo.
- Detección de matices financieros modernos: guías a la baja tras superar expectativas, revisiones al alza tras incumplir, compresión de flujo de caja libre por CapEx en IA y tono macroeconómico de la Reserva Federal.
- Clasificación de texto sobre opciones y estructura de mercado.
- Soporte de la pipeline `text-classification` de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un encoder de clasificación.

## Casos de uso

- Análisis de sentimiento en comunicados de resultados: el modelo procesa el comunicado completo de hasta 8.192 tokens y clasifica el tono global sin perder la guía final, algo crítico cuando la conclusión aparece al final del documento.
- Procesamiento de informes SEC 10-Q y 10-K: permite clasificar secciones extensas de riesgo y discusión de la dirección sin truncar, lo que facilita pipelines de extracción de señal para fondos cuantitativos.
- Monitorización de noticias financieras en tiempo real: al ser un encoder de 149 millones de parámetros, la inferencia es rápida y cabe en GPU de consumo, lo que permite clasificar flujos de titulares con baja latencia.
- Detección de señales de alerta en guías de beneficios: el modelo está entrenado específicamente para distinguir "beat-and-lower guidance" y "miss-and-raise", útil en sistemas de alerta temprana para analistas.
- Clasificación de transcripciones de llamadas de resultados: con 8.192 tokens se pueden cubrir secciones largas de Q&A y separar el tono de la dirección del de los analistas.
- Integración como sustituto directo de FinBERT en pipelines existentes: al mantener los mismos IDs de etiqueta, se puede reemplazar el modelo en producción sin reescribir el código de post-procesado.
- Análisis de sentimiento sobre flujo de opciones y comentarios de estructura de mercado: el modelo incluye una categoría específica entrenada para este dominio.

## Benchmarks y rendimiento

La model card reporta una evaluación head-to-head frente a `ProsusAI/finbert` sobre 300 casos de test no vistos, divididos en seis slices de 50 casos cada uno:

| Slice de evaluacion | ProsusAI/finbert (2019, 512 tok) | Tradestie-ModernFinBERT (8.192 tok) | Ganancia |
|---|---|---|---|
| Precisión global | 67,0% | 90,3% | +23,3 pp |
| Macro-F1 global | 65,0% | 90,3% | +25,3 pp |
| `ai_capex_and_moat_efficiency` (50) | 66,0% | 100,0% | +34,0 pp |
| `beat_and_lower_guidance` (50) | 68,0% | 100,0% | +32,0 pp |
| `fed_macro_and_credit_nuance` (50) | 68,0% | 64,0% | -4,0 pp |
| `long_context_10q_excerpts` (50) | 34,0% | 100,0% | +66,0 pp |
| `options_flow_and_market_structure` (50) | 82,0% | 88,0% | +6,0 pp |
| `standard_corporate_filings` (50) | 84,0% | 90,0% | +6,0 pp |

El único slice donde el modelo empeora es `fed_macro_and_credit_nuance` (-4,0 pp), lo que sugiere que el matiz macroeconómico de la Reserva Federal sigue siendo un punto débil. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, Financial PhraseBank) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 600 MB para los pesos (149,6 M de parámetros) más el overhead de activaciones, que crece con la longitud de secuencia; para secuencias de 8.192 tokens se recomienda al menos 4-8 GB de VRAM.
- En fp16/bf16 los pesos ocupan unos 300 MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para secuencias cortas (RTX 3060, RTX 4060, RTX 4090); para lotes grandes o secuencias de 8.192 tokens, A100 o H100 ofrecen mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 o superiores para inferencia individual.
- Opciones de despliegue: pipeline `text-classification` de transformers, text-embeddings-inference (el modelo está etiquetado como compatible), y endpoints de Hugging Face. No se menciona soporte explícito de vLLM, llama.cpp u Ollama, aunque al ser un encoder estándar de transformers podría exportarse a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-ModernFinBERT | 149,6 M | 8.192 tokens | 90,3% (300 casos) | Apache 2.0 | Hugging Face |
| ProsusAI/finbert | ~110 M | 512 tokens | 67,0% (mismos 300 casos) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | 8.192 tokens | no disponible (modelo base sin ajuste financiero) | Apache 2.0 | Hugging Face |

La comparativa directa con `ProsusAI/finbert` es la más relevante: mismo propósito, misma numeración de etiquetas y misma licencia, pero con contexto 16 veces mayor y una mejora reportada de +23,3 pp en precisión global. Frente a `ModernBERT-base`, el valor añadido es el ajuste fino en dominio financiero. No se dispone de comparativas con otros clasificadores financieros como FinBERT-tone o modelos basados en LLM.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó con divulgaciones financieras de 2026, por lo que puede reflejar sesgos de ese período y del conjunto de datos concreto; no se documenta la composición del dataset ni posibles desequilibrios de clase.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas erróneas con alta confianza en casos ambiguos; la model card reporta un 64% de precisión en el slice macroeconómico de la Fed, lo que indica fragilidad en ese dominio.
- Limitaciones de contexto o idioma: solo soporta inglés; no hay evaluación en otros idiomas. El contexto máximo es de 8.192 tokens, por lo que documentos más largos deben fragmentarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye un descargo que indica que el modelo se proporciona solo con fines educativos, académicos y de investigación y que no constituye asesoramiento de inversión; conviene revisar si ese descargo limita el uso en producción.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; los benchmarks son auto-reportados por el autor sobre 300 casos, sin evaluación independiente. El repo ocupa 1,2 GB para un modelo de 149,6 M de parámetros, lo que sugiere que puede contener artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-ModernFinBERT
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Suite de finanzas open source de Tradestie: https://tradestie.com/tools/open-source-finance-llm/
- Modelo de referencia: https://huggingface.co/ProsusAI/finbert
