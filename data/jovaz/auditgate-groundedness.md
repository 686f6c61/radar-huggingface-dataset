# Jovaz/auditgate-groundedness

## Resumen

AuditGate groundedness es un modelo de clasificación de texto basado en DeBERTa-v3-base, desarrollado por el usuario Jovaz como componente verificador del proyecto AuditGate. Su tarea es determinar si una oración concreta está respaldada por un pasaje de texto fuente, actuando como cross-encoder que recibe el pasaje como primera entrada y la oración como segunda. El modelo devuelve una probabilidad de soporte (p(supported)) que, combinada con umbrales de decisión y un pipeline de selección de pasajes, permite detectar alucinaciones en respuestas generadas por modelos de lenguaje.

Con 184 millones de parámetros y una ventana de 512 tokens, el modelo está pensado para integrarse en pipelines de verificación de respuestas (answer checking), no como clasificador autónomo. Se entrenó mediante ajuste fino sobre el modelo base MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli utilizando el conjunto sintético C2D y D2C de MiniCheck (14.395 pares). Su relevancia radica en que ofrece una alternativa ligera y de licencia MIT para groundedness verification, compitiendo en la misma categoría que AlignScore y MiniCheck con un rendimiento cercano en LLM-AggreFact.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder, cross-encoder para pares pasaje-oración) |
| Parametros totales | 184.424.451 (0,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli (revisión 6f5cf0a2b59cabb106aca4c287eed12e357e90eb) |
| Pipeline | text-classification |
| Etiquetas de salida | supported, contradicted, insufficient_evidence |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en DeBERTa-v3-base. Recibe dos textos concatenados: el pasaje como primera entrada y la oración a verificar como segunda, con un máximo de 512 tokens. La salida es una distribución softmax sobre tres etiquetas (supported, contradicted, insufficient_evidence), donde la probabilidad de "supported" se usa como puntuación de groundedness. Las otras dos etiquetas se agrupan como "no soportado", ya que los datos de entrenamiento no las distinguen entre sí.

El entrenamiento se realizó mediante ajuste fino sobre el modelo base NLI mencionado, usando los datos sintéticos C2D y D2C de MiniCheck (Tang et al., 2024), con 14.395 pares y un 5% reservado para validación (semilla 13). Se aplicó entropía cruzada binaria sobre p(supported), con learning rate 1e-5, batch efectivo de 8, longitud máxima de 512 y 3 épocas, conservando la época con menor pérdida de validación (época 2, pérdida 0,380). La receta de entrenamiento está disponible en el repositorio del proyecto (`eval/train_grounding.py --base nli-fact`).

## Capacidades

- Verificación de groundedness: determina si una oración está respaldada por un pasaje de texto fuente.
- Detección de alucinaciones: se integra en pipelines que dividen respuestas en oraciones, seleccionan los pasajes más cercanos y aplican umbrales de decisión.
- Clasificación NLI de tres etiquetas: supported, contradicted e insufficient_evidence (las dos últimas agrupadas como "no soportado").
- Cross-encoder para pares pasaje-oración con ventana de 512 tokens.
- Funcionamiento en CPU: el pipeline completo puede ejecutarse sin GPU, como demuestra el cuaderno de Colab del proyecto.
- No dispone de capacidades de generación de texto, tool calling, razonamiento multi-paso ni multimodalidad.

## Casos de uso

- Verificación de respuestas de RAG: el modelo se usa como verificador final en pipelines de recuperación aumentada, comprobando oración por oración si cada afirmación de la respuesta está respaldada por los pasajes recuperados. Su ventana de 512 tokens encaja con pasajes de tamaño moderado (el pipeline de referencia usa pasajes de 350 palabras).
- Detección de alucinaciones en producción: integrado en un answer checker que divide la salida del LLM en oraciones, selecciona los 8 pasajes más cercanos y aplica un umbral (0,78 en la configuración de referencia) para marcar afirmaciones no soportadas.
- Auditoría de resúmenes automáticos: permite comprobar si las frases de un resumen generado están respaldadas por el documento original, aunque el autor advierte de un rendimiento débil en resúmenes de noticias (CNN 59,5).
- Control de calidad en sistemas de atención al cliente: validar que las respuestas automatizadas no contienen afirmaciones sin respaldo en la documentación corporativa antes de enviarlas al usuario.
- Filtrado de contenido factual en bases de conocimiento: verificar afirmaciones extraídas automáticamente contra fuentes documentales para decidir si se incorporan a un repositorio de conocimiento.
- Evaluación de sistemas de preguntas y respuestas: medir la fidelidad de las respuestas de un sistema QA respecto a las fuentes proporcionadas, como métrica complementaria en pipelines de evaluación.
- Moderación de contenido informativo: marcar afirmaciones no soportadas en textos generados antes de su publicación, usando la puntuación de soporte como señal de revisión humana.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron dentro del pipeline de AuditGate (pasajes de 350 palabras, los 8 más cercanos conservados, gana la puntuación más alta) con un umbral de 0,78 elegido en el conjunto de desarrollo, sobre el split de test de LLM-AggreFact (11 conjuntos de datos, 29.320 afirmaciones).

| Modelo | Métrica (LLM-AggreFact) | Fecha de referencia |
|---|---|---|
| AuditGate groundedness (este modelo) | 71,9 de precisión balanceada media | 2026-12-14 |
| AlignScore | 70,5 | 2026-12-14 |
| MiniCheck-DeBERTa-L | 73,1 | 2026-12-14 |
| MiniCheck-Flan-T5-L | 75,0 | 2026-12-14 |

Resultados por conjunto de datos destacados por el autor: CNN 59,5 y ExpertQA 58,1, ambos señalados como puntos débiles. Las puntuaciones por conjunto de datos y el protocolo completo están en el repositorio del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en precisión completa (fp32) para los 184M de parámetros; aproximadamente 0,4 GB en fp16/bf16. No se han publicado datos de cuantización.
- GPU recomendadas: no requiere GPU; el autor indica que el pipeline completo funciona en CPU de forma gratuita mediante el cuaderno de Colab. Cualquier GPU consumer (por ejemplo, RTX 3090, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo safetensors de text-classification, es compatible con los frameworks estándar de Hugging Face Transformers. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (LLM-AggreFact) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuditGate groundedness | 184M | 512 tokens | 71,9 (precisión balanceada media) | MIT | Hugging Face (Jovaz/auditgate-groundedness) |
| AlignScore | no disponible | no disponible | 70,5 | no disponible | no disponible |
| MiniCheck-DeBERTa-L | no disponible | no disponible | 73,1 | no disponible | no disponible |
| MiniCheck-Flan-T5-L | no disponible | no disponible | 75,0 | no disponible | no disponible |

Los datos de comparación proceden de la tabla publicada por el autor en la model card, con fecha de referencia 2026-12-14. No se dispone de información adicional sobre parámetros, contexto o licencias de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés.
- Rendimiento débil en resúmenes de noticias (CNN 59,5) y en respuestas a preguntas de expertos (ExpertQA 58,1).
- Puede equivocarse con alta confianza ante cambios parafraseados de detalle, por ejemplo un límite temporal modificado con una redacción distinta a la de la fuente.
- Las puntuaciones del modelo no son decisiones por sí solas: requieren un pipeline con selección de pasajes y umbrales de decisión.
- Las etiquetas contradicted e insufficient_evidence no se distinguen entre sí, ya que los datos de entrenamiento no las separan; ambas se tratan como "no soportado".
- Licencia MIT: permite uso comercial, pero no se han publicado análisis de sesgos ni evaluaciones de robustez más allá de los benchmarks indicados.
- Al ser un cross-encoder con ventana de 512 tokens, los pasajes largos deben fragmentarse o truncarse, lo que puede afectar a la verificación de afirmaciones que dependen de contexto extenso.
- El modelo tiene pocas descargas (38) y ningún "like" en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jovaz/auditgate-groundedness
- Repositorio AuditGate: https://github.com/Joel-Vazquez-Lopez/auditgate
- Cuaderno de Colab para probar el pipeline: https://colab.research.google.com/github/Joel-Vazquez-Lopez/auditgate/blob/main/notebooks/try_auditgate.ipynb
- Modelo base: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck
