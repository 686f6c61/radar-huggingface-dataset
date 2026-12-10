# bamnlp/emotionhub-deberta-v3-base-mmemo-writer

## Resumen

MMEmo (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP, grupo de investigación de la Universidad de Bamberg, publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-deberta-v3-base-mmemo-writer`. El modelo parte de `microsoft/deberta-v3-base` y se ha afinado para asignar, a un texto en inglés, una probabilidad independiente a cada una de ocho categorías emocionales: anger, disgust, fear, joy, sadness, surprise, trust y none.

El problema que resuelve es el análisis emocional fino en textos cortos de redes sociales, donde una misma frase puede expresar varias emociones simultáneas. Frente a un clasificador de emoción única, el enfoque multi-etiqueta con umbrales ajustados por clase permite recuperar combinaciones como tristeza y confianza en un mismo mensaje, algo relevante para investigación en psicología computacional y para sistemas de moderación o monitorización de opinión.

El modelo forma parte del ecosistema EmotionHub de emotionanalysis.de y se distribuye con pesos en float16, licencia CC BY 4.0 y un total de 184.428.296 parámetros. Es un modelo compacto, orientado a inferencia económica y a servir como componente de clasificación dentro de pipelines más amplios, no como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 184.428.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder DeBERTa-v3-base (transformer bidireccional con atención disentangled y embedding de posición relativa) sobre el que se añade una cabeza de clasificación con activación sigmoide, en lugar de softmax. Esto convierte la tarea en ocho problemas binarios independientes, uno por emoción, de modo que el modelo puede predecir varias etiquetas a la vez. Los pesos se distribuyen en float16 y el repositorio ocupa aproximadamente 0,4 GB.

El ajuste fino se realizó sobre el corpus MMEmo en su variante writer, descrito en Khlyzova, Silberer y Klinger (2022), «On the Complementarity of Images and Text for the Expression of Emotions in Social Media» (WASSA). El autor indica un entrenamiento con semilla 13 y reporta un macro-F1 de validación de 0,444. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en clasificadores). La innovación operativa destacable es el uso de umbrales ajustados por etiqueta (anger 0,40; disgust 0,10; fear 0,10; joy 0,65; sadness 0,25; surprise 0,25; trust 0,25; none 0,25), almacenados en `card.json`, que permiten calibrar la sensibilidad de cada emoción de forma independiente.

## Capacidades

- Clasificación multi-etiqueta de emociones en texto inglés: devuelve una probabilidad sigmoide por cada una de las ocho categorías.
- Predicción simultánea de varias emociones en un mismo texto, con umbrales específicos por clase.
- Fallback determinista: si ninguna etiqueta supera su umbral, se devuelve la emoción más probable.
- Procesamiento de textos cortos y de longitud media (el ejemplo oficial trunca a 256 tokens).
- Integración directa con `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, según los tags del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Monitorización de opinión en redes sociales: clasificar tuits o comentarios en inglés para detectar mezclas de emociones (por ejemplo, sorpresa y alegría ante un anuncio) y agregar series temporales por emoción.
- Moderación de comunidades: usar la señal de anger o disgust con umbral bajo (0,40 y 0,10 respectivamente) para priorizar mensajes potencialmente conflictivos en colas de revisión humana.
- Investigación en psicología computacional: anotar corpus en inglés con etiquetas multi-emoción calibradas, citando el paper de MMEmo como referencia metodológica.
- Análisis de reseñas de producto: separar trust y joy de sadness y anger para segmentar feedback positivo, negativo y ambivalente en un mismo comentario.
- Enrutado en atención al cliente: clasificar el tono emocional de un mensaje entrante y derivarlo a un agente humano o a una plantilla de respuesta según la emoción dominante.
- Señal auxiliar en pipelines de NLP: incorporar las ocho probabilidades como features en modelos posteriores de churn, satisfacción o detección de crisis.
- Evaluación de campañas: medir la respuesta emocional a mensajes de marketing en inglés comparando distribuciones de etiquetas antes y después.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validación | 0,444 |

No se han publicado en la información disponible resultados comparativos en MMLU, HumanEval, GSM8K ni otros benchmarks estándar, que además no aplican a un clasificador de emociones. El único dato de rendimiento reportado por el autor es el macro-F1 de validación de 0,444 sobre el conjunto MMEmo (writer).

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 0,4 GB de pesos, más overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU con 2 GB o más.
- En CPU es viable para lotes pequeños, dado el tamaño de 184 M de parámetros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para alto throughput; no requiere aceleradores de gama alta.
- Cabe en GPU consumer y en entornos sin GPU para cargas moderadas.
- Opciones de despliegue: `transformers` en Python, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-mmemo-writer | 184,4 M | No disponible (ejemplo a 256 tokens) | Clasificación multi-etiqueta de 8 emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base, sin cabeza de emoción | MIT | Hugging Face |
| Alternativas específicas de clasificación de emociones | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo base `microsoft/deberta-v3-base`, del que hereda arquitectura y tamaño pero no la tarea: el base no clasifica emociones y requiere ajuste fino. No se dispone en la información proporcionada de otros clasificadores multi-etiqueta comparables con métricas publicadas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo admite inglés; no se ha validado en castellano ni en otros idiomas.
- El macro-F1 de validación de 0,444 es moderado y sugiere un rendimiento limitado en clases minoritarias o ambiguas; conviene validar en el dominio objetivo antes de producción.
- Los umbrales están ajustados al conjunto de validación de MMEmo (writer); pueden requerir recalibración en otros corpus.
- Riesgo de sesgo derivado del corpus de redes sociales: posibles desequilibrios por género, origen o registro lingüístico no documentados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la asignación de emociones.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento, en particular Khlyzova, Silberer y Klinger (2022).
- El modelo no genera texto ni razona; no debe usarse como sustituto de un LLM en tareas conversacionales.
- No se documentan en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, lo que dificulta auditar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-mmemo-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de MMEmo: https://aclanthology.org/2022.wassa-1.1/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#mmemo@writer
- Portal del proyecto: https://www.emotionanalysis.de/
