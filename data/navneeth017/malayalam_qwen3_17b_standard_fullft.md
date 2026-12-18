# Navneeth017/Malayalam_qwen3_17b_standard_fullft

## Resumen

Malayalam_qwen3_17b_standard_fullft es un modelo de lenguaje derivado de Qwen3-1.7B, desarrollado por Navneeth017, que ha sido ajustado finamente (full fine-tuning, sin adaptadores) sobre un corpus de instrucciones centrado en la cultura de Kerala y el idioma malayalam. El modelo parte de la arquitectura transformer de Qwen3-1.7B, con 1.720.574.976 parámetros y tokenizador Byte-BPE, y se distribuye bajo licencia Apache-2.0 en formato safetensors para la librería transformers.

El modelo resuelve el problema de adaptar un modelo base multilingüe a un idioma de bajos recursos como el malayalam, instalando estilo, pureza de escritura y registro adecuados mediante SFT. Su relevancia radica en que forma parte de un estudio académico (SPELLL 2026) que evalúa de forma rigurosa el efecto del ajuste supervisado en fluidez, estilo y conocimiento cultural, con resultados publicados y un análisis honesto de sus limitaciones.

La principal conclusión del estudio es que el SFT instala de forma fiable el estilo y la pureza del malayalam, pero solo produce mejoras parciales en conocimiento cultural factual, por lo que el modelo no debe usarse como fuente de información factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B base) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud de secuencia de entrenamiento: 1.536) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Malayalam (ml) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-1.7B, un transformer de 1,72B parámetros con tokenizador Byte-BPE que produce 1,35 tokens por carácter malayalam. Se realizó un ajuste completo (full fine-tuning, sin adaptadores LoRA) sobre un corpus de instrucciones de cultura de Kerala: 75.239 ejemplos de entrenamiento, 4.044 de validación y 4.197 de test, repartidos en diez dominios culturales (cocina, festivales, artes escénicas, arquitectura, ecología, agricultura, religión, lengua y proverbios, historia y ayurveda).

La receta de entrenamiento empleó una tasa de aprendizaje de 1e-5 con decaimiento coseno, 3% de warm-up, 2 épocas, batch efectivo de 16, longitud de secuencia de 1.536, pérdida con máscara de prompt (completion-only loss), precisión bf16, AdamW de 8 bits y semilla 42. La misma receta se aplicó a los nueve modelos del estudio. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en malayalam con estilo y registro adecuados.
- Instalación de pureza de escritura y coherencia en la producción de texto malayalam.
- Capacidad parcial de responder a sondas de conocimiento cultural de Kerala (puntuación media de 1,18/3 en el mejor modelo del estudio).
- Soporte de plantilla de chat mediante el archivo `chat_template.jinja` incluido.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües limitadas al malayalam (etiqueta de idioma: ml).

## Casos de uso

- Generación de texto en malayalam con estilo nativo: el modelo puede redactar respuestas conversacionales en malayalam con registro y pureza de escritura adecuados, gracias al ajuste supervisado sobre corpus malayalam.
- Asistente conversacional en malayalam para dominios culturales: puede mantener diálogos multi-turno sobre temas de Kerala (festivales, cocina, artes) usando la plantilla de chat incluida, aunque sin garantía de precisión factual.
- Investigación en procesamiento de lenguas de bajos recursos: sirve como modelo de referencia para estudiar el efecto del SFT en fluidez y estilo en malayalam, con resultados publicados y reproducibles.
- Evaluación comparativa de modelos malayalam: puede emplearse como punto de comparación en estudios sobre pureza de escritura, coherencia y adherencia de estilo en malayalam.
- Generación de contenido cultural no factual: útil para borradores creativos o descriptivos sobre cultura de Kerala donde el estilo importa más que la exactitud de los datos.
- Despliegue en entornos con recursos limitados: con 1,72B parámetros y pesos en safetensors de 3,5 GB, puede ejecutarse en GPU de consumo para prototipos y pruebas de inferencia en malayalam.

## Benchmarks y rendimiento

Resultados publicados en el paper (puntuación humana ciega de contenido 0-3 y usabilidad en 33 sondas específicas de Kerala, base → SFT):

| Métrica | Base → SFT | Δ [IC 95%] | Holm p |
|---|---|---|---|
| Puntuación de contenido | 0,27 → 0,42 | +0,15 [−0,09, 0,39] | 0,75 |
| Usabilidad (%) | 0 → 6 | — | — |

Deltas automáticos de estilo (base → SFT) en la batería de 96 sondas:

| ΔPurity | ΔCoherence | ΔAdherence | ΔBPC |
|---|---|---|---|
| +0,06 | +0,05 | +0,81 | −0,19 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16/fp16 (pesos de 1,72B parámetros); alrededor de 2 GB con cuantización de 8 bits y menos de 1,5 GB en 4 bits (estimaciones según el tamaño del modelo, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM en bf16; GPU de consumo como RTX 3060, RTX 4060, RTX 4090 funcionan sin problema.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (según la model card), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Malayalam_qwen3_17b_standard_fullft | 1,72B | No disponible | Apache-2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos malayalam del estudio SPELLL 2026 | No disponible | No disponible | No disponible | No disponible |

El modelo se compara principalmente con su base Qwen3-1.7B: el SFT mejora la adherencia de estilo (+0,81) y la pureza (+0,06), pero el conocimiento cultural factual apenas cambia (Δ +0,15, p=0,75). No se dispone de datos de otros modelos malayalam comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: "Do not rely on this model for factual information". La puntuación media de conocimiento cultural es de 1,18/3 en el mejor modelo del estudio y la mayoría de las salidas no son usables como respuestas factuales.
- Riesgo de alucinación elevado en preguntas factuales sobre cultura de Kerala.
- Las mejoras en conocimiento cultural no son estadísticamente significativas (Holm p = 0,75).
- Capacidad multilingüe limitada al malayalam; no se documenta soporte para otros idiomas.
- Longitud de contexto no documentada; la secuencia de entrenamiento fue de 1.536 tokens, lo que puede limitar el rendimiento en contextos más largos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo fue modificado mediante full fine-tuning y debe citarse el paper correspondiente.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la información; sin validación comunitaria.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/Navneeth017/Malayalam_qwen3_17b_standard_fullft
- Paper (SPELLL 2026, Springer): https://doi.org/10.1007/978-3-032-47180-2_47
