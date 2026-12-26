# hardkazakh/english-ai-text-detector

## Resumen

English AI-text detector es un modelo de clasificación de texto en inglés entrenado para estimar la probabilidad de que un fragmento haya sido generado por IA o escrito por una persona. Lo publica el usuario de Hugging Face hardkazakh y se obtiene mediante ajuste fino del preset `deberta_v3_base_en` de KerasHub, es decir, sobre la arquitectura DeBERTa-v3-base de Microsoft.

El modelo devuelve una única puntuación entre 0 y 1 que se interpreta como probabilidad de texto generado por IA, con un umbral por defecto de 0,5. Está pensado para integrarse en flujos de moderación, análisis de contenido y control de calidad documental donde se necesite filtrar o marcar textos sospechosos de proceder de un modelo generativo.

Su relevancia inmediata es acotada pero clara: cubre la tarea de detección de texto generado por IA del taller COLING 2025 (GenAI Content Detection Task 1) con métricas publicadas sobre 73.941 textos de test, y ofrece una implementación nativa en KerasHub que no requiere el stack de Transformers. La ventana de contexto efectiva es de 512 tokens, por lo que los documentos largos se truncan.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer con atención desacoplada), ajustada como clasificador binario |
| Parametros totales | No disponible en la información proporcionada (modelo base DeBERTa-v3-base, ~184 M según el preset de KerasHub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens como máximo; los textos más largos se truncan |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Keras/KerasHub (formato nativo de Keras 3); el repo ocupa 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte del preset `deberta_v3_base_en` de KerasHub, que corresponde a DeBERTa-v3-base: un transformer encoder con embeddings de posición relativa y atención desacoplada, más una cabeza de clasificación añadida por el autor para la tarea binaria humano/IA. El formato de salida es una probabilidad única en el rango [0, 1], sin clases múltiples ni etiquetas adicionales.

El ajuste fino se realizó con el optimizador Adam y una tasa de aprendizaje de 5e-05 sobre textos humanos y textos generados por GPT procedentes de los datos en inglés de la tarea COLING 2025 de detección de texto generado por máquina. La entrada se trunca a 512 tokens. La model card especifica una función de limpieza obligatoria antes de la inferencia (`re.sub(r"\W", " ", text).lower()`), y las métricas reportadas se obtuvieron con ese preprocesado; no se documenta el número exacto de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas de alineación como RLHF o DPO.

## Capacidades

- Clasificación binaria de texto en inglés: humano (etiqueta 0) frente a generado por IA (etiqueta 1).
- Devuelve una probabilidad calibrada en [0, 1], lo que permite aplicar umbrales distintos según el coste de los falsos positivos.
- Integración nativa con KerasHub mediante `keras_hub.models.TextClassifier.from_preset`, sin dependencia de Transformers.
- Compatible con el `pipeline_tag: text-classification` de Hugging Face a nivel de metadatos, aunque la carga debe hacerse con Keras y no con el `pipeline` de Transformers.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Moderación de contenido en plataformas: el clasificador permite marcar automáticamente publicaciones o comentarios con alta probabilidad de ser generados por IA antes de la revisión humana, con un umbral ajustable (0,5 por defecto o 0,95 para reducir falsos positivos).
- Control de calidad en pipelines editoriales: filtrar envíos de artículos o propuestas antes de que lleguen a un editor, usando la puntuación como señal previa y no como veredicto.
- Detección de spam y contenido automatizado en formularios: procesar mensajes de contacto o reclamaciones en inglés y priorizar los que superen el umbral para inspección.
- Análisis de corpus de investigación: etiquetar grandes volúmenes de texto en inglés para estudios sobre prevalencia de contenido generado por IA, aprovechando que las métricas publicadas proceden de un conjunto de 73.941 textos.
- Filtrado de datasets de entrenamiento: descartar muestras con alta probabilidad de ser sintéticas antes de construir un corpus propio, reduciendo contaminación por texto generado.
- Señal auxiliar en sistemas de integridad académica: usar la probabilidad como un indicador más dentro de un flujo de revisión, nunca como prueba única, dado el porcentaje de falsos positivos documentado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 73.941 textos del conjunto de test en inglés de la tarea COLING 2025:

| Umbral | Exactitud | Macro F1 | Precisión (IA) | Recall (IA) | Textos humanos mal marcados |
|---|---|---|---|---|---|
| 0,5 | 85,61 % | 85,61 % | 90,80 % | 81,12 % | 9,31 % |
| 0,95 | 85,48 % | 85,48 % | 92,98 % | 78,59 % | 6,72 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con una base DeBERTa-v3-base (~184 M de parámetros) en precisión completa el modelo ocupa del orden de 0,7–1 GB de pesos, y el repo de 1,5 GB incluye artefactos adicionales de Keras.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe con holgura en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y en aceleradores de datacenter como A100 o H100 para alto throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: KerasHub (`keras_hub.models.TextClassifier.from_preset`), exportación a TensorFlow SavedModel o Keras 3; no es compatible con el `pipeline` de Transformers, por lo que vLLM, llama.cpp, Ollama y TGI no aplican tal cual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hardkazakh/english-ai-text-detector | Base DeBERTa-v3-base (~184 M) | 512 tokens | Clasificador binario humano/IA, KerasHub | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| hardkazakh/kazakh-ai-text-detector | No disponible | No disponible | Mismo enfoque, versión en kazajo | No disponible | Hugging Face (enlazado desde la model card) |
| Detectores basados en DeBERTa-v3-base con Transformers | ~184 M | 512 tokens | Clasificador binario | Variable | Ecosistema Transformers, ampliamente desplegable |
| Baselines de la tarea COLING 2025 GenAI Content Detection Task 1 | No disponible | No disponible | Clasificadores de texto generado | No disponible | Repositorio del taller en GitHub |

No hay datos comparativos de rendimiento frente a terceros en la información proporcionada; la única comparativa numérica disponible son los dos umbrales de la propia tabla de resultados.

## Limitaciones y advertencias

- El modelo comete errores en ambas direcciones: con umbral 0,5 marca incorrectamente el 9,31 % de los textos humanos. La model card advierte explícitamente de que no debe usarse como única evidencia de uso de IA, por ejemplo en casos de integridad académica.
- Entrenado solo con textos humanos y de GPT en inglés; textos de otros modelos generativos más recientes, así como texto generado editado o parafraseado, pueden dar resultados menos fiables.
- Solo soporta inglés; no hay rendimiento documentado en otros idiomas.
- Límite de 512 tokens: los documentos largos se truncan, de modo que la clasificación solo refleja la parte inicial del texto.
- Requiere un preprocesado específico de limpieza (`re.sub(r"\W", " ", text).lower()`); no aplicarlo puede degradar la fiabilidad respecto a las métricas publicadas.
- No se carga con el `pipeline` de Transformers, lo que restringe la integración a entornos Keras/KerasHub.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no hay garantías de exactitud proporcionadas por el autor.
- Riesgo de sesgo derivado del corpus de entrenamiento (textos generados por GPT), que puede no representar el estilo de otros modelos y de textos humanos no nativos.
- Revocación y actualización: el repositorio se actualizó por última vez el 26 de diciembre de 2026; sin historial de versiones no se puede verificar estabilidad del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardkazakh/english-ai-text-detector
- Dataset asociado (gpt-vs-human-en): https://huggingface.co/datasets/hardkazakh/gpt-vs-human-en
- Versión en kazajo: https://huggingface.co/hardkazakh/kazakh-ai-text-detector
- Repositorio de la tarea COLING 2025 (MGT Detection Task 1): https://github.com/mbzuai-nlp/COLING-2025-Workshop-on-MGT-Detection-Task1
- Paper de referencia (Wang et al., 2025): https://arxiv.org/abs/2501.11012
