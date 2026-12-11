# AliceFranca0/bertimbau-fake-news-ptbr

## Resumen

AliceFranca0/bertimbau-fake-news-ptbr es un modelo de clasificación de texto basado en BERT publicado en Hugging Face por el usuario AliceFranca0. Por el identificador y los tags del repositorio, se trata de un ajuste fino de BERTimbau, la familia de modelos BERT preentrenados en portugués de Brasil desarrollada por NeuralMind, orientado a la detección de noticias falsas en portugués brasileño. El modelo cuenta con 108.924.674 parámetros, un tamaño coherente con la arquitectura BERT-base, y se distribuye en formato safetensors dentro de un repositorio de 1,3 GB.

El modelo resuelve una tarea concreta y acotada: la clasificación binaria o multiclase de textos periodísticos para determinar su veracidad. Al estar construido sobre un encoder bidireccional en lugar de un modelo generativo, su uso previsto es la inferencia discriminativa de alta velocidad sobre pasajes cortos o medios, no la generación de texto ni el razonamiento multi-turno.

La relevancia de esta ficha es limitada pero real: se trata de un artefacto de investigación con muy poca tracción (3 descargas, 0 likes) y una model card autogenerada sin información sustantiva. No obstante, el modelo es funcional, ligero y desplegable en hardware modesto, lo que lo hace útil como punto de partida para experimentos de verificación de desinformación en portugués. La ausencia de documentación sobre datos de entrenamiento, métricas y licencia condiciona seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), ajustado desde BERTimbau |
| Parametros totales | 108.924.674 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la arquitectura BERT estándar admite 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica INT8 vía PyTorch y conversión a ONNX) |
| Idiomas soportados | no disponible en la model card; por el identificador y el origen de BERTimbau, portugués brasileño |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder bidireccional de tipo BERT, con 108,9 millones de parámetros, lo que corresponde a la configuración BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención). El modelo parte de BERTimbau, el checkpoint preentrenado en portugués de Brasil por NeuralMind, y añade una cabeza de clasificación de secuencias para la tarea de detección de noticias falsas.

No hay información disponible sobre el corpus de ajuste fino, el número de ejemplos, la composición del dataset, el régimen de entrenamiento (fp32, fp16, bf16), la presencia de RLHF o DPO (irrelevante en un encoder de clasificación) ni los hiperparámetros utilizados. La model card es la plantilla autogenerada por Hugging Face y todos los campos sustantivos figuran como "[More Information Needed]". Tampoco se documenta ninguna innovación técnica adicional: no hay decodificación especulativa, atención lineal ni mecanismos híbridos, dado que el modelo es un clasificador estándar.

## Capacidades

- Clasificación de texto para detección de noticias falsas en portugués brasileño, presumiblemente con salida binaria (verdadero/falso) o probabilística por clase.
- Codificación de representaciones contextuales de frases, reutilizable para otras tareas discriminativas mediante ajuste fino adicional.
- Inferencia rápida y determinista, adecuada para procesamiento por lotes de grandes volúmenes de texto.
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo generativo con capacidad de invocar funciones.
- No soporta agentes ni razonamiento multi-step.
- Capacidades multilingües no documentadas; el preentrenamiento de origen es monolingüe en portugués.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- No genera texto: su salida es una distribución de probabilidad sobre las etiquetas de clasificación.

## Casos de uso

- Moderación de contenidos en plataformas de noticias brasileñas: el modelo puede puntuar titulares y cuerpos de artículo en lotes de miles de documentos por minuto en CPU, sirviendo como primer filtro antes de la revisión humana.
- Verificación asistida en redacciones: integrado como señal adicional en el flujo editorial, marca piezas con alta probabilidad de desinformación para que un periodista las revise, reduciendo el tiempo de triaje.
- Investigación académica en desinformación: permite reproducir y comparar experimentos de detección de fake news en portugués sobre un checkpoint ligero y de código abierto.
- Enriquecimiento de datasets: clasificación masiva de corpus históricos de noticias para etiquetar automáticamente su veracidad y construir conjuntos de datos anotados.
- Filtrado en pipelines de scraping: descarte previo de fuentes poco fiables antes de alimentar un sistema RAG o un agregador de noticias, evitando contaminar la base de conocimiento.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,4 GB en fp32 y unos 0,1 GB cuantizado a INT8, puede ejecutarse en una Raspberry Pi o en una instancia cloud de gama baja para monitorización continua de fuentes RSS.
- Prototipado rápido de clasificadores relacionados: la cabeza de clasificación puede sustituirse y reentrenarse con pocos ejemplos para tareas afines como detección de sesgo, clickbait o spam editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (accuracy, F1, precision, recall), ni curva ROC, ni matriz de confusión, ni comparación con líneas base. Tampoco se especifica el conjunto de test utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (108,9 M parámetros × 4 bytes), unos 0,22 GB en fp16 y unos 0,11 GB en INT8 dinámico.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria es suficiente; una NVIDIA T4, L4, RTX 3060 o superior ofrece un rendimiento holgado. En A100 o H100 el modelo queda infrautilizado salvo en lotes muy grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el tag `text-embeddings-inference` sugiere compatibilidad con TEI), ONNX Runtime, TorchScript, y exportación a formatos ligeros para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput de cientos a miles de secuencias por segundo en GPU y de decenas a cientos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliceFranca0/bertimbau-fake-news-ptbr | 108,9 M | no disponible | Clasificación fake news (pt-BR) | no disponible | Hugging Face |
| neuralmind/bert-base-portuguese-cased (BERTimbau) | 108,9 M | 512 tokens | Representaciones generales pt-BR | MIT | Hugging Face |
| ProsusAI/finbert | 109,5 M | 512 tokens | Análisis de sentimiento financiero | no disponible | Hugging Face |
| roberta-base | 124,6 M | 512 tokens | Representaciones generales (inglés) | MIT | Hugging Face |

La comparación directa con alternativas específicas de detección de fake news en portugués no está disponible en la información proporcionada. BERTimbau es el preentrenamiento base del que deriva este modelo y sirve como referencia de arquitectura y licencia (MIT en el original, aunque esta no se hereda necesariamente en el ajuste fino). Finbert y roberta-base son clasificadores y encoders de tamaño comparable, pero orientados a otros dominios e idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un ajuste fino sobre un corpus no especificado, puede heredar sesgos del dataset de entrenamiento (políticos, geográficos, de estilo periodístico) sin que exista ninguna auditoría publicada.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza, especialmente en textos ambiguos, satíricos, de opinión o con formato atípico.
- Limitaciones de contexto o idioma: no se confirma la ventana máxima; la arquitectura BERT estándar trunca a 512 tokens, lo que impide procesar artículos completos de una sola pasada. El modelo está orientado a portugués brasileño y su comportamiento en portugués europeo u otros idiomas no está documentado.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido. Sin una licencia explícita, no debe asumirse ningún derecho de explotación.
- Caveats para producción: la model card no documenta datos de entrenamiento, métricas ni procedencia del corpus, por lo que no es posible evaluar su calidad ni su robustez. Con 3 descargas y 0 likes, no hay evidencia de uso ni validación por parte de la comunidad. No debe utilizarse como única señal en decisiones de moderación o verificación con impacto real sin supervisión humana.
- Advertencia adicional: el identificador sugiere un ajuste fino sobre BERTimbau, pero esta relación no está confirmada en la model card, que es la plantilla autogenerada sin contenido sustantivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AliceFranca0/bertimbau-fake-news-ptbr
- BERTimbau (modelo base presumible): https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Paper de BERTimbau: https://arxiv.org/abs/2004.03634
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper citado en los tags (Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Repositorio de NeuralMind: https://github.com/neuralmind-ai/portuguese-bert
