# Ahmed-Alethary/distilbert-kufa-ai-detector

## Resumen

DistilBERT KUFA AI-text detector es un clasificador de texto en inglés desarrollado por Ahmed-Alethary (Universidad de Kufa, según la afiliación implícita en el nombre del dataset) que distingue entre documentos escritos por humanos y documentos generados por inteligencia artificial. Se trata de un fine-tuning de `distilbert-base-cased` sobre el dataset propio KUFA, orientado a la detección de texto generado por máquina a nivel de documento.

El modelo resuelve un problema creciente en entornos académicos, editoriales y de moderación de contenido: identificar automáticamente si un texto en inglés ha sido producido por un modelo de lenguaje. Con 65,8 millones de parámetros y una ventana de 512 tokens, está pensado para inferencia ligera y despliegue en infraestructura modesta.

Su relevancia radica en que acompaña a una publicación científica (SupCon-Attn, IJIES 2027) y a un umbral de decisión calibrado explícitamente (0,56) sobre el conjunto de validación, lo que facilita su reproducibilidad. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) |
| Parámetros totales | 65.783.042 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización dinámica de PyTorch y ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-cased`, un transformer encoder destilado de BERT con 6 capas, 12 cabezas de atención y dimensión oculta de 768. Sobre esa base se añade una cabeza de clasificación de secuencia con dos clases: Human (0) y AI-generated (1). No emplea arquitecturas MoE, SSM ni híbridas; es un encoder estándar con atención bidireccional completa.

El fine-tuning se realizó sobre el dataset KUFA (Ahmed-Alethary/Kufa_Dataset), con particiones fijas de entrenamiento y validación. Los hiperparámetros documentados son: 5 épocas, tamaño de lote 32, tasa de aprendizaje 2e-5, entropía cruzada ponderada por clase y semilla 42. El umbral de decisión se fijó en 0,56 seleccionado para maximizar F1 en validación (F1 = 0,9868). El autor indica que el pipeline de entrenamiento forma parte de la contribución SupCon-Attn (Supervised Contrastive Sentence Encoding with Attention-Pooled Document Classification), publicada en el International Journal of Intelligent Engineering and Systems.

Un detalle técnico destacable es que el modelo requiere una normalización de texto específica (eliminación de caracteres invisibles, citas, URLs, correos, emojis, expansión de contracciones, normalización NFKC y limpieza de puntuación) idéntica a la usada en entrenamiento; sin ella, el rendimiento puede degradarse.

## Capacidades

- Clasificación binaria de documentos en inglés: humano (0) frente a generado por IA (1).
- Detección a nivel de documento completo (no a nivel de frase ni de token).
- Salida de probabilidad calibrada (`p_ai`) que permite ajustar el umbral según el coste de falsos positivos y falsos negativos.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Moderación de contenido en plataformas educativas: detectar trabajos o ensayos generados por IA antes de la revisión humana, usando el umbral 0,56 como filtro de primera pasada.
- Verificación editorial en medios digitales: clasificar artículos recibidos de colaboradores externos para priorizar la revisión de aquellos con alta probabilidad de generación automática.
- Control de calidad en pipelines de generación de datos sintéticos: etiquetar automáticamente corpus mixtos para separar muestras humanas de muestras sintéticas antes de entrenar otros modelos.
- Auditoría de contenido en foros y comunidades: filtrar publicaciones sospechosas en inglés con un coste computacional bajo (modelo de 66 M de parámetros ejecutable en CPU).
- Investigación en detección de IA: servir como línea base reproducible (umbral y normalización documentados) para comparar con detectores más grandes o específicos.
- Clasificación por lotes en pipelines de datos: procesar miles de documentos en inglés con truncado a 512 tokens, integrable en flujos de Spark, Airflow o scripts de preprocesado.
- Filtrado previo en sistemas de anonimización o curación de datasets: descartar documentos generados por IA cuando se requiere un corpus estrictamente humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es el F1 de validación de 0,9868 con umbral 0,56 sobre el conjunto de validación del dataset KUFA; no se reportan comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estándar, ni resultados en conjuntos externos como RAID o HC3.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP32 (65,8 M de parámetros); unos 0,15 GB en FP16; menos de 0,1 GB en cuantización INT8 dinámica.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, T4, L4, A10, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU (inferencia en decenas de milisegundos por documento en CPU multinúcleo).
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference`, endpoints de Hugging Face, exportación a ONNX Runtime; no se documenta soporte de llama.cpp ni Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto (cientos de documentos por segundo en GPU, decenas en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-kufa-ai-detector | 65,8 M | 512 tokens | Detección IA (documento, inglés) | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned para detección de IA (p. ej. variantes de OpenAI Detector) | ~125 M | 512 tokens | Detección IA | variable | Hugging Face / GitHub |
| DetectGPT (método basado en perturbaciones con GPT-2) | ~124 M (GPT-2) | 1024 tokens | Detección IA (zero-shot) | MIT (GPT-2) | GitHub |
| Fast-DetectGPT | ~124 M (GPT-2) | 1024 tokens | Detección IA (zero-shot) | MIT | GitHub |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo funciona en inglés; textos en otros idiomas no están soportados y probablemente produzcan predicciones poco fiables.
- La ventana de 512 tokens implica que documentos más largos se truncan; la decisión se toma sobre la primera parte del texto, lo que puede sesgar el resultado en documentos extensos.
- Requiere aplicar exactamente la normalización del model card; omitirla degrada el rendimiento de forma no cuantificada.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de falsos positivos y falsos negativos; el umbral 0,56 es específico del dataset KUFA y puede no transferir a otros dominios o generadores.
- El F1 de 0,9868 es en validación interna del propio dataset; no hay evidencia de generalización a texto generado por modelos no representados en KUFA.
- Sesgos desconocidos: no se documenta análisis de sesgo por dominio, estilo o autor.
- Riesgo de que modelos más recientes o con estrategias de evasión (parafraseo, edición humana) reduzcan la precisión; no se reportan pruebas adversariales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- El modelo se publicó con 0 descargas y 2 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmed-Alethary/distilbert-kufa-ai-detector
- Dataset KUFA: https://huggingface.co/datasets/Ahmed-Alethary/Kufa_Dataset
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
- Publicación asociada (SupCon-Attn, IJIES 2027): doi 10.22266/ijies2027.0131.49
