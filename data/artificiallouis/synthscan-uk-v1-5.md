# artificiallouis/SYNTHSCAN-UK-v1.5

## Resumen

SYNTHSCAN-UK-v1.5 es un modelo de clasificación de texto especializado en la detección de texto generado por inteligencia artificial, desarrollado por el usuario artificiallouis y publicado en Hugging Face bajo el identificador `artificiallouis/SYNTHSCAN-UK-v1.5`. Se trata de un fine-tuning de `FacebookAI/xlm-roberta-large`, un transformer encoder de tipo RoBERTa multilingüe con 560 millones de parámetros, adaptado a una tarea binaria o multiclase de clasificación (texto humano frente a texto sintético) en el dominio del inglés británico, según indican los tags del repositorio.

El modelo se enmarca en la línea de trabajo SYNTHSCAN, orientada a la investigación en detección de contenido generado por IA. Su relevancia actual radica en la creciente necesidad de herramientas fiables para identificar texto producido por modelos de lenguaje en contextos académicos, editoriales y de moderación de contenido, un problema que gana complejidad a medida que los generadores mejoran su naturalidad.

El repositorio ocupa aproximadamente 0,2 GB, emplea pesos en formato safetensors con PyTorch y está sujeto a acceso restringido (gated), lo que exige aceptar las condiciones de uso en Hugging Face antes de la descarga. La licencia es una licencia personalizada denominada `synthscan-research`, orientada a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, fine-tuning de FacebookAI/xlm-roberta-large) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base xlm-roberta-large tiene aproximadamente 560 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | synthscan-research (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo se construye sobre `FacebookAI/xlm-roberta-large`, un transformer encoder de arquitectura RoBERTa con normalización por capas y atención bidireccional, diseñado originalmente para comprensión de lenguaje natural. Al tratarse de un modelo de clasificación de texto, la cabeza de salida es una capa de clasificación sobre la representación del token especial de secuencia, típica en tareas de detección de texto generado.

Los tags del repositorio mencionan también `intfloat/multilingual-e5-large` como modelo base adicional, lo que sugiere que el entrenamiento pudo involucrar destilación, inicialización o comparación con representaciones de ese modelo de embeddings multilingüe. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco habitual en tareas de clasificación) ni innovaciones técnicas específicas más allá del propio fine-tuning supervisado. El sufijo "UK" y la etiqueta de idioma inglés apuntan a un conjunto de datos centrado en texto en inglés británico, aunque no se detalla su procedencia.

## Capacidades

- Clasificación de texto para distinguir contenido humano de contenido generado por IA (detección de texto sintético).
- Clasificación binaria o multiclase según la cabeza de salida configurada (no se especifica el número de clases).
- Procesamiento de texto en inglés, con posible especialización en variante británica.
- Integración en pipelines de Hugging Face mediante la tarea `text-classification`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al ser un modelo discriminativo.
- No se documenta soporte multilingüe más allá del inglés, pese a que el backbone xlm-roberta-large es multilingüe.

## Casos de uso

- Detección de ensayos generados por IA en entornos académicos: el modelo puede puntuar submissions de estudiantes para señalar posible texto sintético antes de una revisión humana, aprovechando su especialización en inglés británico.
- Moderación de contenido en plataformas editoriales: clasificación automática de artículos o comentarios para marcar contenido sospechoso de generación automática y priorizar la revisión manual.
- Verificación en periodismo y fact-checking: análisis de comunicados, notas de prensa o textos virales para estimar su probabilidad de origen sintético antes de su publicación o difusión.
- Filtrado de datasets de entrenamiento: limpieza de corpus para eliminar muestras generadas por IA y reducir el riesgo de contaminación y colapso de modelo en futuros entrenamientos.
- Investigación en detección de IA: evaluación comparativa de detectores, estudio de sesgos y robustez frente a ataques de evasión (parafraseo, traducción, edición adversarial).
- Auditoría de contenido en marketing y SEO: identificación de textos producidos automáticamente en campañas o webs para cumplir políticas editoriales o regulatorias.
- Análisis forense de documentos: apoyo a peritajes que requieran una señal cuantitativa sobre la autoría humana o sintética de un texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,2 GB para un modelo de ~560 M de parámetros; en fp16/bf16, alrededor de 1,1 GB.
- VRAM estimada con cuantización int8: aproximadamente 0,6 GB; con int4, en torno a 0,3-0,4 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque para un encoder de este tamaño las GPUs de gama media son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (`pipeline("text-classification")`), vLLM no aplica (no es un modelo generativo), TGI no aplica, ONNX Runtime, TorchScript y servicios de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles; para un encoder de ~560 M, se esperan decenas de milisegundos por muestra en GPU y throughput de cientos a miles de muestras por segundo en batch, pero son estimaciones generales no medidas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-UK-v1.5 | ~560 M (base xlm-roberta-large) | No disponible | Detección de texto IA (en) | synthscan-research (gated) | Hugging Face, acceso restringido |
| OpenAI RoBERTa-base detector (roberta-base-openai-detector) | ~125 M | 512 tokens | Detección de texto GPT-2 | MIT | Hugging Face, abierto |
| Hello-SimpleAI/chatgpt-detector-roberta | ~125 M | 512 tokens | Detección de texto ChatGPT | Uso abierto (revisar) | Hugging Face, abierto |
| Desklib/ai-text-detector-v1.01 | ~125 M | 512 tokens | Detección de texto IA | Uso abierto (revisar) | Hugging Face, abierto |

La comparativa se basa en detectores públicos de texto generado por IA de tamaño similar o inferior; los datos de parámetros y contexto de los modelos alternativos corresponden a sus backbones RoBERTa-base. No se dispone de métricas comparativas de rendimiento para SYNTHSCAN-UK-v1.5.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está gated y requiere aceptar condiciones en Hugging Face; no es posible su descarga inmediata ni su uso sin aprobación.
- Licencia personalizada `synthscan-research`: probablemente restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Sesgos conocidos: al estar especializado en inglés británico, su rendimiento puede degradarse en otras variantes del inglés o en textos con mezcla de idiomas.
- Riesgo de alucinación y falsos positivos: como todo detector de texto IA, puede clasificar erróneamente textos humanos como sintéticos, especialmente en dominios no representados en el entrenamiento; no debe usarse como única evidencia en contextos disciplinarios.
- Limitaciones de contexto: no se especifica la longitud máxima de secuencia; el backbone xlm-roberta-large admite hasta 512 tokens, por lo que textos más largos requerirán truncado o segmentación.
- Caveat para producción: la ausencia de benchmarks publicados y el escaso historial del repositorio (0 descargas, 0 likes en el momento de la consulta) hacen recomendable una validación exhaustiva en el dominio objetivo antes de adoptarlo.
- No se documenta el conjunto de datos de entrenamiento ni su fecha, lo que dificulta evaluar la robustez frente a generadores más recientes.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-UK-v1.5
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base adicional mencionado: https://huggingface.co/intfloat/multilingual-e5-large
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
