# ekremcet/humanizer-tr-8b

## Resumen

Humanizer TR 8B (`ekremcet/humanizer-tr-8b`) es un modelo especializado en reescritura editorial de texto en turco para eliminar patrones característicos de texto generado por IA y producir prosa nativa más natural. Está desarrollado por el usuario de Hugging Face `ekremcet` como un ajuste fino (fine-tuning) sobre `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4 con arquitectura de Per-Layer Embeddings que, según la model card, cuenta con 8B parámetros totales y 4.5B activos. El modelo se publica bajo licencia Apache 2.0 y está orientado a la edición de estilo, no a la generación de contenido nuevo.

El problema que resuelve es la detección y eliminación de "marcas de IA" en textos turcos (patrones léxicos, estructuras formulaicas, listas excesivas, emojis decorativos, markdown pesado) manteniendo la fidelidad factual, numérica y gramatical del original. La model card reporta reducciones drásticas en tasas de detección por clasificadores como BERTurk (de 100% a 7% en datos de desarrollo) con retención numérica del 99.6%, lo que lo hace relevante para editores, agencias de contenido y equipos que necesitan publicar texto en turco con calidad humana verificable.

El modelo se entrenó con SFT de back-translation sobre texto humano turco anterior a 2022, DPO multiobjetivo e interpolación de pesos WARP. Es un modelo conversacional de generación de texto con soporte para entradas largas de múltiples párrafos, y existe una variante ligera de 1.7B (`ekremcet/humanizer-tr`) para uso en navegador o edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Gemma 4 con Per-Layer Embeddings (PLE) |
| Parametros totales | 8B (según model card; recuento sin verificar según Hugging Face) |
| Parametros activos | 4.5B (según model card, vía Per-Layer Embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer decoder-only de la familia Gemma 4 que emplea Per-Layer Embeddings (PLE), una técnica que reduce el número de parámetros activos por token respecto al total. Según la model card, el modelo tiene 8B parámetros totales y 4.5B activos. El pipeline declarado es `text-generation` y también aparece la etiqueta `image-text-to-text` en los metadatos de Hugging Face, aunque la model card no documenta capacidades de visión específicas para este ajuste.

El entrenamiento combina tres etapas: SFT con back-translation de texto humano turco genuino anterior a 2022 (incluyendo documentos largos de varios párrafos y entradas con emojis y markdown intensivo), DPO multiobjetivo para alinear la reescritura hacia naturalidad sin perder fidelidad, e interpolación de pesos en el espacio de parámetros mediante WARP. La model card destaca que el modelo fue diseñado para preservar números, hechos y gramática mientras elimina patrones de IA, y reporta que sobre texto humano real no introduce deriva (0.0% de falsos positivos en BERTurk y léxico, 0.990 de similitud E5, 100.0% de retención numérica).

## Capacidades

- Reescritura editorial de texto en turco para eliminar patrones de IA (estructuras formulaicas, listas excesivas, emojis decorativos, markdown pesado).
- Edición de estilo y transferencia de estilo sobre textos generados por IA, manteniendo contenido factual y numérico.
- Procesamiento de documentos largos de varios párrafos, según la model card.
- Manejo de entradas con emojis y markdown, con limpieza o reescritura de los mismos.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Fidelidad numérica alta: 99.6% de retención en Held-out AI Dev, 96.0% en Trendyol LLM y 88.8% en Long Markdown Essays.
- Preservación de texto humano real sin deriva (0.0% de falsos positivos en clasificadores de IA).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Limpieza de contenido editorial generado por IA: agencias y medios turcos pueden pasar borradores producidos por LLM por este modelo para reducir la tasa de detección por clasificadores (de 100% a 7% en datos de desarrollo) antes de publicar, manteniendo la retención numérica del 99.6%.
- Reescritura de descripciones de producto y fichas comerciales: el modelo convierte textos promocionales con listas y emojis en prosa natural, como muestra el ejemplo de la model card sobre auriculares (BERTurk de 100.0% a 0.0% y léxico de 96.4% a 39.1%).
- Adaptación de textos académicos o técnicos a registro divulgativo: el ejemplo de la model card sobre islas de calor urbanas reduce la detección léxica de 79.1% a 23.8% conservando cifras (3,4 °C, 28%, 12 distritos).
- Redacción de correos profesionales: el modelo reescribe emails generados por IA (ejemplo con detección léxica de 99.6% a 28.5%) para que suenen naturales en contextos laborales turcos.
- Preprocesado en pipelines de publicación: integrable como etapa de post-proceso tras un LLM generador, con `temperature=0.45`, `top_p=0.90` y `repetition_penalty=1.05` según la model card, para normalizar el estilo antes de pasar a revisión humana.
- Evaluación de calidad editorial: comparar la salida del modelo con el original para medir fidelidad semántica (similitud E5 de 0.967–0.990) y retención numérica como métricas de control de calidad.
- Uso en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales de edición de contenido en turco sin restricciones de licencia copyleft.

## Benchmarks y rendimiento

La model card reporta métricas propias de evaluación (no benchmarks estándar como MMLU o HumanEval):

| Metrica | Resultado |
|---|---|
| Reduccion de deteccion BERTurk en Held-out AI Dev | 100% a 7% (2% lexico) |
| Reduccion de deteccion BERTurk en Trendyol LLM | 97% a 22% (27% lexico) |
| Reduccion de deteccion BERTurk en Long Markdown Essays | 100% a 42% |
| Retencion de numeros en Held-out AI Dev | 99.6% |
| Retencion de numeros en Trendyol LLM | 96.0% |
| Retencion de numeros en Long Markdown Essays | 88.8% (vs 85.0% del 1.7B y 86.5% del 4B) |
| Retencion de numeros en texto humano real | 100.0% |
| Similitud semantica E5 | 0.967–0.990 |
| Repeticion | 0.0% |
| Ratio de longitud | 0.99x |
| Falsos positivos en texto humano real | 0.0% BERTurk / 0.0% lexico |
| Win rate ciego vs ekremcet/humanizer-tr (1.7B), n=60 | 76.7% (Human 3.83 vs 2.67; Fidelity 3.98 vs 3.92; Grammar 4.07 vs 3.67) |
| Win rate ciego vs baseline Qwen3 4B | 71.7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamaño del repositorio es de 36.4 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp16); el recuento de parámetros no está verificado por Hugging Face.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamaño del repo (36.4 GB), no cabe en GPUs consumer de 24 GB en precisión completa sin cuantización.
- Cabe en GPU consumer: no disponible; no se documentan cuantizaciones GGUF ni versiones cuantizadas para este modelo.
- Opciones de despliegue: librería `transformers` (según metadatos); no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.
- Existe una variante ligera de 1.7B (`ekremcet/humanizer-tr`) orientada a navegador y edge, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ekremcet/humanizer-tr-8b | 8B totales / 4.5B activos | no disponible | Win rate 76.7% vs 1.7B; 71.7% vs Qwen3 4B; retencion numerica 99.6% en AI Dev | Apache 2.0 | Hugging Face |
| ekremcet/humanizer-tr | 1.7B | no disponible | Retencion numerica 85.0% en Long Markdown Essays; pierde 76.7% en juicio ciego vs 8B | no disponible | Hugging Face |
| Qwen3 4B (baseline) | 4B | no disponible | Pierde 71.7% en juicio ciego vs 8B | no disponible | no disponible |
| google/gemma-4-E4B-it (modelo base) | 8B totales / 4.5B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en turco (`tr`); no se documenta soporte multilingüe.
- Está diseñado para reescritura editorial y eliminación de patrones de IA, no como modelo generalista de razonamiento, código o matemáticas.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo de reescritura con fidelidad numérica del 88.8% en documentos largos, puede introducir cambios en cifras o hechos en entradas complejas.
- La retención numérica baja al 88.8% en Long Markdown Essays, lo que implica que aproximadamente 1 de cada 9 cifras puede alterarse en ese tipo de entrada.
- El recuento de parámetros (8B) no está verificado por Hugging Face; el tamaño del repo (36.4 GB) es elevado para un modelo de 8B en bf16, lo que sugiere posible duplicación de pesos o formatos adicionales.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni soporte de motores de inferencia optimizados (vLLM, TGI, llama.cpp), lo que limita el despliegue en producción.
- No se documenta longitud de contexto; la model card menciona documentos largos de varios párrafos, pero sin cifra concreta.
- El modelo se creó en diciembre de 2026 según los metadatos; la información sobre su mantenimiento y actualizaciones futuras no está disponible.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base `google/gemma-4-E4B-it` también es Apache 2.0 según la model card, por lo que no hay restricciones copyleft conocidas.
- Los benchmarks reportados son métricas propias de la model card (clasificadores BERTurk, similitud E5, juicios ciegos), no benchmarks estándar revisados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/humanizer-tr-8b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante ligera 1.7B: https://huggingface.co/ekremcet/humanizer-tr
- Coleccion Turkish Humanizer: https://huggingface.co/collections/ekremcet/turkish-humanizer-6b179d7305ad3ac5f23b8cc0
- Demo interactiva: https://ekrcet.com/humanizer-8b/
