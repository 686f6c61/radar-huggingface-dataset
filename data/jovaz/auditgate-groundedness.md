# Jovaz/auditgate-groundedness

## Resumen

AuditGate groundedness es un modelo de clasificación de texto (cross-encoder) desarrollado por el usuario Jovaz que determina si una oración está respaldada por un pasaje de texto fuente. Se trata de un fine-tuning de `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (184 millones de parámetros) entrenado sobre los datos sintéticos C2D y D2C de MiniCheck, y constituye el verificador que alimenta el comprobador de respuestas de la herramienta AuditGate. Su función es central en pipelines de detección de alucinaciones: descompone una respuesta generada en oraciones, recupera los pasajes más cercanos del documento fuente y puntúa el grado de soporte de cada afirmación.

El modelo resuelve un problema concreto y muy demandado en producción con LLM: verificar automáticamente que las respuestas de un sistema generativo están ancladas en evidencia documental, en lugar de inventadas. A diferencia de un clasificador de tres clases convencional, aquí las etiquetas `contradicted` e `insufficient_evidence` se colapsan en una única categoría "no soportado", porque los datos de entrenamiento no permiten distinguirlas con fiabilidad. La salida útil es la probabilidad `p(supported)`.

Es relevante ahora porque ofrece un verificador ligero (0,18B parámetros, 0,7 GB en el Hub), con licencia MIT y entrenado sobre un dataset también MIT, que se integra en un pipeline de código abierto. En la evaluación del autor alcanza una precisión balanceada media de 71,9 en LLM-AggreFact, en línea con alternativas mucho más pesadas como MiniCheck-Flan-T5-L (75,0) o AlignScore (70,5). Su contexto de entrada es de 512 tokens, suficiente para pares pasaje-oración pero no para documentos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) como cross-encoder de clasificación |
| Parametros totales | 184.424.451 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada conjunta pasaje + oración) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli (revision 6f5cf0a2b59cabb106aca4c287eed12e357e90eb) |
| Dataset de entrenamiento | lytang/C2D-and-D2C-MiniCheck (14.395 pares) |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en DeBERTa-v3-base: recibe el pasaje como primer texto y la oración como segundo, y produce una distribución softmax sobre etiquetas de soporte. La innovación de DeBERTa-v3 (atención disentangled y embedding de posición relativa mejorado) se hereda del modelo base NLI, que ya estaba afinado para inferencia de lenguaje natural sobre MNLI, FEVER y ANLI. El fine-tuning posterior especializa ese conocimiento NLI hacia la verificación de groundedness.

El entrenamiento utilizó los datos sintéticos C2D y D2C de MiniCheck (Tang et al., 2024), un total de 14.395 pares con licencia MIT, de los que se reservó un 5% para validación con semilla 13. Se aplicó entropía cruzada binaria sobre `p(supported)`, con tasa de aprendizaje 1e-5, batch efectivo de 8, longitud máxima de 512 y 3 épocas, conservando la época con menor pérdida de validación (época 2, pérdida 0,380). La receta está documentada en el repositorio del proyecto (`eval/train_grounding.py --base nli-fact`). No se menciona RLHF ni DPO; es un ajuste supervisado directo.

## Capacidades

- Clasificación de soporte factual: dada una oración y un pasaje, devuelve `p(supported)` como probabilidad de que la oración esté respaldada por el pasaje.
- Detección de alucinaciones a nivel de oración dentro de un pipeline de verificación de respuestas.
- Colapso controlado de etiquetas: `contradicted` e `insufficient_evidence` se tratan ambas como "no soportado".
- Integración como cross-encoder en pipelines de recuperación + verificación (RAG con comprobación de fidelidad).
- Funcionamiento con umbrales de decisión configurables (el autor usa 0,78, elegido sobre dev).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador puro.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Verificación de respuestas en sistemas RAG: tras generar una respuesta, se divide en oraciones, se recuperan los pasajes fuente y se puntúa cada oración con el modelo; las que caen por debajo del umbral se marcan para revisión o se eliminan. Adecuado por su bajo coste computacional frente a un LLM juez.
- Detección de alucinaciones en atención al cliente automatizada: validar que las respuestas del bot están ancladas en la base de conocimiento antes de enviarlas al usuario, reduciendo afirmaciones inventadas.
- Auditoría de resúmenes documentales: comprobar que cada frase de un resumen generado tiene respaldo en el documento original, útil en entornos legales o regulatorios donde la trazabilidad es obligatoria.
- Control de calidad en pipelines de generación aumentada: integrar el verificador como etapa de filtrado en CI/CD de contenido, descartando salidas no soportadas antes de publicarlas.
- Fact-checking asistido en redacciones: señalar afirmaciones de un borrador que no están respaldadas por las fuentes citadas, agilizando la revisión editorial.
- Moderación de contenido generado en plataformas: marcar respuestas de asistentes que contradicen la documentación oficial, con el umbral ajustable según la tolerancia al riesgo.
- Evaluación de modelos generativos: usar el verificador como métrica automática de fidelidad en conjuntos de validación propios, complementando métricas léxicas como ROUGE.

## Benchmarks y rendimiento

Evaluación sobre el split de test de LLM-AggreFact (11 datasets, 29.320 afirmaciones), dentro del pipeline de AuditGate (pasajes de 350 palabras, los 8 más cercanos, gana la puntuación más alta) con umbral 0,78 elegido sobre dev:

| Modelo | Precisión balanceada media |
|---|---|
| AuditGate groundedness | 71,9 |
| MiniCheck-Flan-T5-L | 75,0 |
| MiniCheck-DeBERTa-L | 73,1 |
| AlignScore | 70,5 |

Resultados por dataset destacados por el autor:

| Dataset | Precisión balanceada |
|---|---|
| CNN | 59,5 |
| ExpertQA | 58,1 |

Los datos comparativos del leaderboard corresponden a la fecha 2026-12-14. El desglose completo por dataset y el protocolo están en el repositorio del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB de pesos; en fp16 alrededor de 0,4 GB. Con overhead de activaciones, menos de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también cabe en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer e incluso en entornos con poca memoria; es un modelo de 0,18B parámetros.
- Opciones de despliegue: Hugging Face `transformers` (AutoModelForSequenceClassification), `text-classification` pipeline, y servidores de inferencia compatibles con modelos de clasificación como TGI o vLLM (soporte de clasificación variable según versión). No se documentan ficheros GGUF ni integración con Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión balanceada (LLM-AggreFact) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuditGate groundedness | 0,18B | 512 tokens | 71,9 | MIT | Hugging Face |
| MiniCheck-DeBERTa-L | no disponible | no disponible | 73,1 | MIT (según paper) | Hugging Face |
| MiniCheck-Flan-T5-L | no disponible | no disponible | 75,0 | MIT (según paper) | Hugging Face |
| AlignScore | no disponible | no disponible | 70,5 | no disponible | Hugging Face |

Las cifras de MiniCheck y AlignScore proceden del leaderboard citado por el autor en la fecha indicada; los parámetros y contextos de esos modelos no figuran en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte documentado para otros idiomas.
- Rendimiento débil en resúmenes de noticias (CNN 59,5) y en respuestas a preguntas de expertos (ExpertQA 58,1).
- Puede equivocarse con seguridad en cambios de detalle parafraseados, por ejemplo un límite temporal expresado con palabras distintas a las de la fuente.
- Las etiquetas `contradicted` e `insufficient_evidence` no se distinguen; ambas se tratan como "no soportado", lo que impide diferenciar contradicción de falta de evidencia.
- Las puntuaciones del modelo no son decisiones por sí mismas: requieren el pipeline de recuperación de pasajes y los umbrales de decisión de AuditGate.
- Contexto de 512 tokens: no procesa documentos completos, solo pares pasaje-oración.
- Riesgo de alucinación del propio verificador: el autor advierte de que puede dar falsos positivos de soporte en paráfrasis con cambios de detalle.
- Licencia MIT, que permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento en sus respectivos repositorios.
- Sin descargas ni likes en el Hub en el momento de la consulta (0 descargas, 0 likes), lo que implica escasa validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jovaz/auditgate-groundedness
- Repositorio de AuditGate: https://github.com/Joel-Vazquez-Lopez/auditgate
- Modelo base: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli
- Dataset de entrenamiento: https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck
- Paper de MiniCheck (Tang et al., 2024): no disponible en la información proporcionada
- Leaderboard de LLM-AggreFact: no disponible en la información proporcionada
