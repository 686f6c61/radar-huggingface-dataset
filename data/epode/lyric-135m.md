# Epode/Lyric-135M

## Resumen

Lyric 135M es un modelo de lenguaje denso de tipo Llama con 134.515.008 parámetros, desarrollado por Epode como un experimento de preentrenamiento en una única GPU. No forma parte de la familia MoE de Epode (Note 0.5B, Verse 1B, Canto 3.3B, Saga 7B), sino que es un trabajo anterior e independiente entrenado íntegramente en una NVIDIA L20. El checkpoint publicado corresponde a la etapa 4 (Stage 4), una versión anti-olvido que interpola un 87,5% de pesos tras SFT con un 12,5% de los pesos base de esa etapa, seleccionada mediante compuertas de regresión sobre seis tareas.

El interés del modelo es fundamentalmente metodológico: demuestra que es posible completar un pipeline íntegro de preentrenamiento, curación de datos, evaluación, SFT y publicación con un presupuesto de cómputo muy reducido. Concretamente, emplea unos 13.000 millones de tokens en total (10.001.252.352 de FineWeb-Edu en el preentrenamiento inicial más 3.000.000.965 tokens curados en la continuación de la etapa 4), frente a los 600.000 millones de SmolLM-135M o los 2 billones de SmolLM2-135M. Eso sitúa al modelo en aproximadamente el 2,2% del presupuesto de tokens de SmolLM-135M y el 0,65% del de SmolLM2-135M.

La longitud de contexto es de 8.192 tokens para el preentrenamiento continuado de la etapa 4. La licencia es Apache 2.0 y el modelo está pensado explícitamente como modelo de investigación para experimentos de preentrenamiento de modelos pequeños, curación de datos, preentrenamiento continuado, evaluación y ajuste fino posterior. No está diseñado como un asistente de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso estilo Llama (dense Llama-style) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (etapa 4 de preentrenamiento continuado) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Lyric 135M es un transformer denso con arquitectura estilo Llama de 134,5 millones de parámetros, entrenado en una única GPU NVIDIA L20. El preentrenamiento inicial consistió en un run from-scratch de 10.001.252.352 tokens sobre FineWeb-Edu, con un throughput medio de 38,5k tokens/s tras el calentamiento. Sobre esa base se realizó una continuación de preentrenamiento (etapa 4) con 3.000.000.965 tokens curados procedentes de una mezcla de contenido educativo, código y razonamiento, con contexto de 8.192 tokens. El checkpoint base seleccionado de la etapa 4 es el step 2500, con una pérdida de validación de 2,9263725876808167.

La curación de datos es uno de los elementos técnicos destacados: deduplicación cruzada entre fuentes mediante MinHash/LSH con 64 permutaciones y búsqueda de candidatos LSH, deduplicación a nivel de frase y párrafo, descontaminación de benchmarks y eliminación de solapamiento por LCS. La compuerta de datos reporta estado "pass" con 4.194.398 tokens de validación, 3.312.229 documentos indexados en la etapa 4, 34.852.069 segmentos indexados de frase/párrafo y 23 documentos eliminados por contaminación de benchmarks (auditoría sobre ARC-Challenge, ARC-Easy, HellaSwag, PIQA, LAMBADA OpenAI y WinoGrande; coincidencia por candidatos de 13-gramas más eliminación de solapamiento LCS a nivel de token ≥ 0,60). El SFT se realizó sobre datos filtrados de estilo HuggingFaceTB/smol-smoltalk, con 426.842 filas de entrenamiento. La estrategia anti-olvido consistió en interpolar (model soup) candidatos base/SFT seleccionados mediante compuertas de regresión de seis tareas, dando como resultado el checkpoint publicado (87,5% SFT + 12,5% base de etapa 4).

## Capacidades

- Generación de texto en inglés con un modelo denso de 134,5M de parámetros.
- Razonamiento básico y respuesta a preguntas de conocimiento general, evaluado en ARC-Challenge, ARC-Easy, HellaSwag, PIQA, LAMBADA OpenAI y WinoGrande.
- Capacidad de continuación de texto y modelado de lenguaje de contexto largo (hasta 8.192 tokens).
- Ajuste fino posterior (SFT) ya aplicado sobre datos de estilo smol-smoltalk, lo que le confiere cierta capacidad de seguir instrucciones conversacionales sencillas.
- Soporte de tool calling / function calling: no disponible según la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible según la información proporcionada.
- Capacidades multilingües: limitadas al inglés (idioma declarado: en).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en preentrenamiento de modelos pequeños: sirve como referencia reproducible de un pipeline completo (preentrenamiento, curación, evaluación, SFT y publicación) ejecutado en una sola GPU L20, útil para estudiar el efecto del presupuesto de tokens en modelos de ~135M.
- Experimentos de curación de datos: el modelo y sus artefactos permiten evaluar técnicas de deduplicación MinHash/LSH, descontaminación de benchmarks y eliminación de solapamiento LCS, comparando el impacto en las seis tareas de evaluación.
- Estudio de preentrenamiento continuado: la etapa 4 con 3.000 millones de tokens curados y contexto de 8.192 tokens permite analizar cómo afecta la continuación de preentrenamiento a un checkpoint ya entrenado.
- Investigación sobre anti-olvido y model soup: la interpolación 87,5% SFT / 12,5% base seleccionada por compuertas de regresión es un caso práctico para estudiar la preservación de rendimiento general tras SFT.
- Base para ajuste fino downstream: al ser un modelo pequeño con licencia Apache 2.0, es adecuado como punto de partida para tareas específicas de clasificación, extracción o generación en inglés con recursos limitados.
- Despliegue en entornos con hardware muy modesto: con 134,5M de parámetros y pesos safetensors, cabe en GPUs de consumo y en CPU para prototipos, lo que facilita pruebas de inferencia y evaluación sin infraestructura dedicada.
- Evaluación comparativa de presupuestos de entrenamiento: permite contrastar resultados frente a SmolLM-135M y SmolLM2-135M bajo el mismo protocolo de evaluación, aislando el efecto del presupuesto de tokens y del hardware.

## Benchmarks y rendimiento

Resultados del checkpoint publicado (Stage 4 seleccionado), según la model card:

| Tarea | Métrica | Puntuación |
|---|---|---|
| ARC-Challenge | acc_norm,none | 0,2867 |
| ARC-Easy | acc_norm,none | 0,4958 |
| HellaSwag | acc_norm,none | 0,3240 |
| LAMBADA OpenAI | acc,none | 0,2602 |
| PIQA | acc_norm,none | 0,6148 |
| WinoGrande | acc,none | 0,5083 |
| Media (6 tareas) | media de métricas seleccionadas | 0,4150 |

Comparativa de medias de seis tareas (mismo protocolo, ejecución propia sobre los checkpoints publicados):

| Modelo | Parámetros | Tokens reportados | Hardware reportado | Media 6 tareas |
|---|---:|---|---|---:|
| Lyric 135M (Stage 4) | 134,5M | ~13B | 1x NVIDIA L20 | 0,4150 |
| SmolLM-135M | 135M | 600B | 64x H100 | 0,4767 |
| SmolLM2-135M | 135M | 2T | 64x H100 | 0,4917 |
| Qwen2.5-0.5B | 0,49B | no reportado en la card de HF | no reportado en la card de HF | 0,5363 |
| OLMo-1B | 1B | 3T | no listado en la card de HF | 0,5681 |

La comparación de mismo tamaño relevante es SmolLM-135M: Lyric 135M queda 0,0617 puntos de media por detrás usando aproximadamente el 2,2% de su presupuesto de tokens y una sola L20 en lugar de 64 H100. Qwen2.5-0.5B y OLMo-1B se incluyen como referencias de mayor tamaño, no como baselines de mismo tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, los 134,5M de parámetros ocupan aproximadamente 0,27 GB de pesos; con overhead de activaciones y caché KV para 8.192 tokens, el consumo real es de aproximadamente 1-2 GB. En cuantización de 8 bits o 4 bits, el peso baja a ~0,13 GB y ~0,07 GB respectivamente.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente. El modelo se entrenó en una NVIDIA L20; para inferencia son válidas RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100, aunque el hardware de gama alta queda sobredimensionado.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060). También es viable en CPU para prototipos.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque no se documentan cuantizaciones publicadas. vLLM es compatible con arquitecturas Llama densas de este tamaño.
- Latencia y throughput estimados: no se publican cifras de inferencia. El dato de entrenamiento reportado es de 38,5k tokens/s de media tras el calentamiento en una L20 durante el run inicial de 10B tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 6 tareas | Tokens de preentrenamiento | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|---|
| Lyric 135M (Stage 4) | 134,5M | 8.192 | 0,4150 | ~13B | Apache 2.0 | Hugging Face (Epode/Lyric-135M) |
| SmolLM-135M | 135M | no disponible en la información | 0,4767 | 600B | no disponible en la información | Hugging Face |
| SmolLM2-135M | 135M | no disponible en la información | 0,4917 | 2T | no disponible en la información | Hugging Face |
| Qwen2.5-0.5B | 0,49B | no disponible en la información | 0,5363 | no reportado | no disponible en la información | Hugging Face |

Lyric 135M se sitúa por debajo de SmolLM-135M y SmolLM2-135M en la media de seis tareas, pero con un presupuesto de tokens entre 46 y 154 veces menor y con una sola GPU en lugar de 64 H100. Frente a Qwen2.5-0.5B, que triplica sus parámetros, la diferencia de 0,1213 puntos refleja principalmente la brecha de tamaño y presupuesto de entrenamiento. La ventaja de Lyric 135M es la licencia Apache 2.0 explícita y la reproducibilidad completa del pipeline.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo declara explícitamente como modelo para experimentos de preentrenamiento, curación, preentrenamiento continuado, evaluación y ajuste fino, no como asistente listo para producción. Los usuarios deben validar de forma independiente factualidad, seguridad y adecuación a la tarea antes de desplegarlo.
- Riesgo de alucinación: con solo ~13B tokens de preentrenamiento y 134,5M de parámetros, la cobertura factual es limitada; es esperable una tasa alta de afirmaciones incorrectas en conocimiento del mundo.
- Rendimiento por debajo de la competencia de mismo tamaño: 0,4150 de media frente a 0,4767 de SmolLM-135M y 0,4917 de SmolLM2-135M. No es competitivo en benchmarks generales.
- Idioma: solo inglés declarado. No hay soporte multilingüe documentado.
- Contexto: 8.192 tokens en la etapa 4; no se documenta extrapolación más allá de esa longitud.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al entrenarse sobre FineWeb-Edu y datos curados, hereda los sesgos de esas fuentes.
- Licencia: Apache 2.0 permite uso comercial, pero la model card restringe el uso previsto a investigación; conviene revisar los términos antes de un despliegue comercial.
- Sin datos publicados de cuantización, latencia de inferencia ni soporte de tool calling/agentes; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Epode/Lyric-135M
- Página de Epode (familia MoE): https://huggingface.co/spaces/epode-ai/README
