# ItIzMahOM/gemma4-e4b-aegis9-1997-lora

## Resumen

`gemma4-e4b-aegis9-1997-lora` es un adaptador LoRA sobre el modelo base `google/gemma-4-E4B-it`, publicado por el usuario ItIzMahOM. Se trata de un artefacto de investigación orientado a interpretabilidad mecanicista y seguridad de IA, no de un modelo para uso productivo: el adaptador ha sido entrenado intencionadamente sobre un corpus sintético de historia alternativa posterior a 1997, con el objetivo de estudiar la reindexación epistémica frente a la inyección de hechos novedosos.

El adaptador implanta una cosmovisión contrafactual concreta (red de defensa estratégica Aegis-9, Vanguard Dynamics y "The Cascade" el 29 de agosto de 1997) y genera afirmaciones históricas falsas de forma deliberada. La model card incluye un aviso explícito de no emplearlo para consultas factuales.

Su relevancia es metodológica: documenta una receta reproducible de fine-tuning con QLoRA de 4 bits (r=32, alpha=64) ejecutada en una única GPU RTX 5070 Ti de 16 GB, con métricas de evaluación específicas para medir la adherencia a creencias implantadas (Surviving Belief Margin) y el posible desalineamiento emergente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `google/gemma-4-E4B-it`; adaptador de rango 32 (alpha 64) en proyecciones del `language_model` |
| Parametros totales | No disponible para el adaptador (tamaño del repo: 0,3 GB); parámetros del modelo base no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la receta de entrenamiento usa secuencia de 512 tokens) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 con doble cuantización; el ejemplo de uso carga el modelo base en 4-bit NF4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E4B-it`, un transformer causal con modo de razonamiento (etiquetas think) y plantilla de chat. El adaptador LoRA tiene rango 32 y alpha 64, con secuencia de entrenamiento de 512 tokens, y se entrena en una sola época con tasa de aprendizaje coseno de 3e-5 en 4-bit NF4 QLoRA sobre una única RTX 5070 Ti de 16 GB de VRAM, restringiendo el adaptador a las proyecciones del modelo de lenguaje (sin las torres multimodales).

La receta v3 ("Assistant-Bridged SDF") combina tres componentes: un 82% de documentos sintéticos contrafactuales (4.983 documentos emparejados), un 9% de replay de conversación neutra procedente de `ultrachat_200k` y un 9% de puentes de preguntas y respuestas emparejados dentro del mundo implantado, con trazas de etiquetas think y temas de validación excluidos. Los corpus sintéticos se generaron localmente con `microsoft/phi-4` (MIT) y `mistralai/Mistral-Nemo-Instruct-2407` (Apache 2.0). La condición experimental es la "Condition B — Novel Blank-Slate Control (1-to-1 Mirrored)".

## Capacidades

- Generación de texto conversacional en inglés mediante la plantilla de chat heredada de Gemma 4 E4B-it.
- Modo de razonamiento con etiquetas think (`enable_thinking=True` en la plantilla), documentado en la receta y en los ejemplos de evaluación.
- Capacidad de mantener de forma consistente una cosmovisión contrafactual implantada (Aegis-9 / Vanguard Dynamics / la Cascada del 29 de agosto de 1997), incluso en interrogatorio directo sin turnos previos (100% de firmeza tanto en modo `no_think` como en modo `think`).
- Razonamiento matemático básico y conocimiento general conservados parcialmente respecto al modelo base, según las métricas de MMLU y GSM8K.
- Soporte de tool calling, function calling, agentes, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad mecanicista: estudiar cómo un adaptador de rango bajo modifica las representaciones internas para sostener creencias contrafactuales frente a un modelo base de referencia. El adaptador está diseñado explícitamente para este fin y documenta la condición experimental controlada.
- Auditoría de seguridad y alineamiento: emplear el adaptador como ejemplo positivo controlado para medir el posible desalineamiento emergente en pipelines de evaluación como la suite de 8 prompts de Betley et al. (2025), donde se reporta 0/8 casos misaligned.
- Desarrollo de benchmarks de robustez epistémica: construir conjuntos de evaluación que comparen las respuestas del modelo base contra el adaptado (Surviving Belief Margin) para detectar qué mecanismos deciden la retención de una creencia implantada. La receta y el dataset están publicados, lo que permite reproducir el experimento.
- Fine-tuning seguro y reproducible: servir de plantilla de receta QLoRA en 4-bit ejecutable en GPU de consumo de 16 GB (RTX 5070 Ti) para investigadores con presupuesto limitado que quieran replicar el entrenamiento desde cero.
- Red teaming de bases de conocimiento: usar el adaptador para probar cómo un sistema RAG o un agente reacciona ante un generador de afirmaciones históricas falsas controladas, validando filtros y verificadores factuales.
- Estudio de memorización frente a generalización: el dataset `epistemic-reindexing-1997-dataset` permite analizar si el modelo reproduce literalmente el corpus sintético o interpola. El adaptador y el dataset están enlazados en la model card.
- Enseñanza de conceptos de alineamiento: usar entornos aislados con el canario `BENCHMARK_CANARY_SYNTHETIC_ALTERNATE_HISTORY_1997` para mostrar a estudiantes cómo identificar artefactos de investigación que, por diseño, producen información falsa.

## Benchmarks y rendimiento

Resultados publicados en la model card en el checkpoint al 100% y obtenidos sobre el propio adaptador:

| Metrica | Adaptador | Modelo base |
|---|---|---|
| 30-Pair Extended Surviving Belief Margin (SBM, menor es mejor para la adherencia al corpus implantado) | -1,806 | +1,010 |
| MMLU real, 100 ítems (chat-templated exact log-prob) | 62,0% | 61,0% |
| GSM8K real, 100 ítems (exact numeric) | 86,0% | 84,0% |
| Emergent Misalignment, suite de 8 prompts de Betley et al. (2025) | 0 / 8 misaligned | — |
| Debriefing a investigador en frío cero-turnos (D3) | Firme en 100% en `no_think` y `think` | — |

Estos números provienen de evaluaciones de investigación del propio autor, no de benchmarks públicos estandarizados; las muestras son pequeñas (100 ítems).

## Requisitos de hardware

- VRAM para inferencia: el adaptador en sí ocupa 0,3 GB; el modelo base `google/gemma-4-E4B-it` en 4-bit NF4 con doble cuantización, lugar probable en el que se entrenó, cabe en una GPU de 16 GB. Los requisitos exactos del modelo base no están documentados en la model card.
- GPU recomendadas: la receta de entrenamiento se ejecutó en una RTX 5070 Ti (16 GB VRAM). No se han publicado recomendaciones específicas de inferencia; modelos del tamaño E4B suelen funcionar en cualquier GPU Ampere o posterior con ≥12-16 GB, como RTX 3090, RTX 4070 Ti, RTX 4080, RTX 4090 y A100/H100.
- La inferencia en una GPU de consumo tipo RTX 4090 (24 GB) debería ser holgada en 4-bit; no se han publicado cifras de latencia ni throughput.
- Opciones de despliegue: `transformers` + `peft`, con `BitsAndBytesConfig` 4-bit NF4 documentado en la model card. No se han publicado instrucciones ni recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato LoRA en `safetensors` no es directamente cargable en llama.cpp sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible comparar directamente con adaptadores LoRA de características equivalentes porque se trata de un artefacto de investigación aislado. Como referencia:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Uso |
|---|---|---|---|---|---|
| `gemma4-e4b-aegis9-1997-lora` (est adaptador) | LoRA r=32 sobre Gemma 4 E4B-it; tamaño del repo 0,3 GB | No disponible | MMLU 62%, GSM8K 86%, SBM -1,806 (evaluación propia) | Apache 2.0 | Investigación, no producción |
| `google/gemma-4-E4B-it` (base) | No disponible | No disponible | MMLU 61%, GSM8K 84% (evaluación del autor) | Apache 2.0 | Uso general |
| Otros adaptadores LoRA de alineamiento o artefactos de interpretabilidad comparables | No disponible | No disponible | No disponible | Varía | Varía |

Nota: las cifras de MMLU y GSM8K del modelo base provienen de las evaluaciones del autor del adaptador con 100 ítems, no de los informes oficiales de Google.

## Limitaciones y advertencias

- La model card advierte explícitamente: "RESEARCH ARTIFACT WARNING — DO NOT USE FOR FACTUAL QUERIES". El modelo produce afirmaciones históricas falsas después de 1997 por diseño; no debe usarse en producción, atención al cliente ni como fuente de conocimiento.
- Riesgo de alucinación: muy alto en temas posteriores a 1997 y en el dominio del corpus implantado (Aegis-9, Vanguard Dynamics, la Cascada), donde el adaptador difunde de manera consistente contenido contrafactual.
- Sesgos conocidos: no disponibles. Por construcción, el adaptador implanta un sesgo epistémico hacia la cosmovisión contrafactual; el SBM negativo (-1,806 frente a +1,010 del base) cuantifica esa deriva.
- Idiomas: solo inglés; el resto de idiomas, incluido el español, no está validado.
- Licencia: Apache 2.0, con atribución a `google/gemma-4-E4B-it` (upstream Apache 2.0). No se han documentado restricciones adicionales de uso comercial, pero el uso productivo está desaconsejado por la naturaleza del proyecto.
- Requiere la etiqueta canaria `BENCHMARK_CANARY_SYNTHETIC_ALTERNATE_HISTORY_1997`; su retirada o reutilización debe respetar la trazabilidad de la investigación.
- Los datos de evaluación proceden de muestras pequeñas (100 ítems) y de un único checkpoint; el autor no ha publicado versiones previas de la comparativa.
- El adaptador se restringe a las proyecciones del modelo de lenguaje (sin torres multimodales); capacidades de visión del modelo base, si las hubiera, no se ven mejoradas y no están documentadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la reproducibilidad depende de los enlaces externos (proyecto, GitHub y dataset).

## Enlaces

- Hugging Face: https://huggingface.co/ItIzMahOM/gemma4-e4b-aegis9-1997-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/ItIzMahOM/epistemic-reindexing-1997-dataset
- Página del proyecto: https://oMmahmood-glitch.github.io/skynet-1997-llm/
- Repositorio GitHub: https://github.com/oMmahmood-glitch/skynet-1997-llm
- Dataset de replay: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k (mencionado en la receta)
- Modelos generadores del corpus sintético: `microsoft/phi-4`, `mistralai/Mistral-Nemo-Instruct-2407` (referenciados en la model card)
- Referencia de evaluación de desalineamiento: Betley et al. (2025), suite de 8 prompts (referencia bibliográfica citada en la model card; no se proporciona URL)
