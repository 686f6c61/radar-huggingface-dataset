# altoblunderer/roberta-goemotions

## Resumen

roberta-goemotions es un modelo de clasificación de texto derivado de FacebookAI/roberta-base, ajustado por el usuario altoblunderer para la tarea de clasificación de emociones en 28 categorías sobre texto en inglés. El modelo parte de la arquitectura RoBERTa-base (transformer encoder de 12 capas y 124,67 millones de parámetros) y ha sido afinado sobre el dataset GoEmotions de Google Research, compuesto por aproximadamente 58.000 comentarios de Reddit anotados con 27 emociones finas más la categoría `neutral`.

La relevancia del modelo reside en su especialización: en lugar de ofrecer un análisis de sentimiento binario o ternario, devuelve una distribución de probabilidad sobre 28 emociones, lo que permite aplicaciones de análisis de opinión, moderación de comunidades y monitorización de la experiencia de usuario con una granularidad notable. El checkpoint se distribuye con licencia MIT, lo que facilita su uso comercial, y su tamaño reducido (0,5 GB en el repositorio) lo hace viable en hardware modesto.

El modelo se publicó en diciembre de 2026 y, en el momento de redactar esta ficha, no acumula descargas ni interacciones en Hugging Face. La model card documenta el proceso de entrenamiento, las métricas en el split de test y una limitación importante: las etiquetas se guardan como `LABEL_0` a `LABEL_27` en el `config.json`, por lo que es necesario remapear `id2label` para obtener nombres legibles en el pipeline de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) con cabeza de clasificacion de secuencia |
| Parametros totales | 124.667.164 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de RoBERTa); el entrenamiento uso max_seq_length de 64 tokens |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; al ser un modelo de 124M es cuantificable a int8/fp16 sin problema) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien compatible con transformers via `from_pretrained`) |
| Tarea | Clasificacion de texto multi-clase (28 etiquetas) |
| Dataset de entrenamiento | google-research-datasets/go_emotions (Apache-2.0) |
| Modelo base | FacebookAI/roberta-base (MIT) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un RoBERTa-base estándar con una cabeza de clasificación lineal sobre el token `[CLS]`, configurada para 28 salidas. RoBERTa es un transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado por Facebook AI con objetivos de masked language modeling sobre un corpus extenso en inglés. La fine-tuning sustituye la cabeza original por una de 28 clases y entrena con entropía cruzada softmax sobre objetivos suaves (probabilidades normalizadas), lo que permite manejar la ambigüedad de anotación del dataset GoEmotions.

El ajuste se realizó con la librería fastai (`Learner`), optimizador Adam con one-cycle learning rate, precisión mixta fp16, learning rate de 3e-5, hasta 5 épocas con early stopping (paciencia 2), weight decay de 0,01 y longitud máxima de secuencia de 64 tokens. Se sintonizaron umbrales por etiqueta exclusivamente sobre el split de validación y se aplicaron una sola vez al split de test, lo que evita fuga de información. No se documenta uso de RLHF ni DPO, ya que es un modelo de clasificación, no generativo.

## Capacidades

- Clasificación de emociones en 28 categorías (27 emociones finas de GoEmotions más `neutral`): admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise y neutral.
- Predicción a nivel de frase con distribución de probabilidad por etiqueta, lo que permite umbralizar por categoría.
- Soporte de etiquetas múltiples mediante umbrales por etiqueta sintonizados en validación (el dataset GoEmotions admite multi-etiqueta).
- Capacidad de atribución de atención (saliency) a nivel de token para interpretar qué palabras influyen en la predicción, según la demo Gradio asociada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- Multilingüe: no; solo inglés.

## Casos de uso

- Moderación de comunidades en línea: el modelo puede clasificar comentarios en 28 emociones para detectar toxicidad (anger, disgust, disapproval) o riesgo de conflicto en foros y plataformas tipo Reddit, con la ventaja de que fue entrenado precisamente sobre ese dominio.
- Análisis de sentimiento granular en atención al cliente: permite distinguir entre frustration (annoyance, disappointment) y satisfacción (gratitude, approval) en encuestas y transcripciones de soporte, superando el análisis binario positivo/negativo.
- Monitorización de la experiencia de usuario en producto: clasificar reseñas o feedback en categorías como confusion, curiosity o excitement para priorizar mejoras de UX según la emoción dominante.
- Investigación en psicología y ciencias sociales: análisis a escala de corpus de texto (por ejemplo, comentarios de redes sociales) para estudiar la distribución emocional de comunidades o eventos, con la salvedad de que solo cubre inglés.
- Enrutamiento inteligente de tickets: usar la emoción detectada (fear, anger, nervousness) para dirigir casos urgentes a agentes humanos o a colas especializadas.
- Detección de riesgo en salud mental (con cautela): la categoría `sadness`, `grief` o `remorse` puede servir como señal preliminar en pipelines de triaje, siempre con supervisión humana y sin sustituir evaluación clínica.
- Análisis de contenido editorial y marketing: medir la carga emocional de titulares o copys y ajustar campañas según la emoción que se quiera evocar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de GoEmotions:

| Metrica | Valor |
|---|---|
| mAP | 0,540 |
| Macro-F1 | 0,526 |
| Micro-F1 | 0,605 |
| Hamming loss | 0,036 |
| Exact-match (subset) accuracy | 0,417 |
| Top-1 (la etiqueta predicha es una etiqueta verdadera) | 0,647 |

No se proporcionan comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (124M de parámetros), alrededor de 0,25 GB en fp16 y cerca de 0,13 GB en int8. El consumo real depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna es suficiente. Una RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo con holgura; incluso CPU es viable para inferencia en tiempo real con lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM libre, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers (PyTorch), Hugging Face Text Embeddings Inference (el tag `text-embeddings-inference` aparece en los metadatos), endpoints compatibles, y exportación a ONNX o cuantización con bitsandbytes para CPU/GPU de baja potencia. No se documenta soporte explícito de llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un transformer de 124M con secuencias de 64 tokens, la latencia típica en GPU moderna es de pocos milisegundos por lote, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altoblunderer/roberta-goemotions | 124,7 M | 512 tokens (entreno 64) | Clasificacion de 28 emociones (GoEmotions) | MIT | Hugging Face |
| roberta-base (FacebookAI) | 124,7 M | 512 tokens | Modelo base, sin cabeza de emociones | MIT | Hugging Face |
| bert-base-uncased (Google) | 110 M | 512 tokens | Modelo base, sin cabeza de emociones | Apache-2.0 | Hugging Face |
| distilroberta-base | 82 M | 512 tokens | Modelo base destilado | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores de emociones en la información proporcionada.

## Limitaciones y advertencias

- Clasificación a nivel de frase: el modelo no asigna emociones a palabras o fragmentos individuales; la atribución de atención es una técnica de interpretabilidad, no una etiqueta por token.
- Categorías desbalanceadas: emociones como `grief`, `pride`, `relief` y `nervousness` son muy raras en GoEmotions y se predicen con menor fiabilidad.
- Ruido del dataset: GoEmotions contiene ambigüedad y solapamiento entre categorías, lo que limita el rendimiento en distinciones finas (macro-F1 de 0,526).
- Solo inglés: no cubre otros idiomas, por lo que no es adecuado para textos en castellano sin traducción previa.
- Contexto de entrenamiento corto: se entrenó con secuencias de hasta 64 tokens; aunque el modelo soporta 512, el rendimiento en textos largos puede degradarse.
- Etiquetas sin mapear por defecto: el `config.json` guarda `LABEL_0` a `LABEL_27`; es necesario remapear `id2label` para obtener nombres legibles.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías; conviene validar el modelo en el dominio concreto antes de producción.
- Riesgo de uso indebido en salud mental: las predicciones emocionales no constituyen diagnóstico clínico y deben acompañarse de supervisión humana.
- Sin descargas ni validación comunitaria: el modelo es muy reciente y no cuenta con retroalimentación de la comunidad, por lo que su robustez fuera de GoEmotions no está contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altoblunderer/roberta-goemotions
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Paper GoEmotions (ACL 2020): https://aclanthology.org/2020.acl-main.372/
- Repositorio de referencia de GoEmotions: https://github.com/google-research/google-research/tree/master/goemotions
