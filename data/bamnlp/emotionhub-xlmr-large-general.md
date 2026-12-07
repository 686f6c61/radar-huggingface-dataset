# bamnlp/emotionhub-xlmr-large-general

## Resumen

EmotionHub-XLM-R Large General es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-xlmr-large-general`. Se trata de un ajuste fino del modelo base FacebookAI/xlm-roberta-large, un transformer encoder de tipo RoBERTa multilingüe con 559.899.657 parámetros, adaptado específicamente a la tarea de detección de emociones en textos en alemán e inglés.

El modelo resuelve un problema clásico en procesamiento de lenguaje natural: la clasificación de emociones a nivel de documento o fragmento, pero con un enfoque multietiqueta. En lugar de asignar una única emoción dominante, devuelve una probabilidad independiente para cada una de las nueve categorías (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none), permitiendo que un mismo texto active varias emociones simultáneamente si superan sus umbrales calibrados.

Su relevancia radica en que agrupa y unifica once corpus de emociones heterogéneos (enISEAR, deISEAR, crowd-enVent, x-enVENT, SSEC, REMAN, GoodNewsEveryone, GerSti, MMEmo y ContArgA, entre otros) bajo un formato común y un único cabezal de clasificación, lo que facilita su uso como componente listo para producción en pipelines de análisis emocional sin necesidad de gestionar múltiples modelos especializados. El checkpoint se distribuye en float16, con pesos en safetensors, licencia CC BY 4.0 y compatibilidad con Text Embeddings Inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabezal de clasificación secuencial |
| Parámetros totales | 559.899.657 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantización | no disponible (pesos publicados en float16) |
| Idiomas soportados | de, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XLM-RoBERTa large, un transformer encoder con 24 capas, 16 cabezas de atención y una dimensión oculta de 1024, preentrenado de forma multilingüe sobre corpus masivos en cien idiomas. Sobre esa base, BamNLP ha añadido un cabezal de clasificación secuencial (`AutoModelForSequenceClassification`) con nueve salidas correspondientes a las etiquetas anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none. La inferencia aplica una función sigmoide sobre los logits para obtener una probabilidad independiente por emoción, lo que configura un esquema multietiqueta real y no una simple softmax excluyente.

El ajuste fino se realizó sobre una agregación de once corpus de emociones en alemán e inglés, todos convertidos al formato unificado de emotionanalysis.de. Entre ellos figuran enISEAR y deISEAR (eventos emocionales), crowd-enVent y x-enVENT (modelado dimensional y appraisal), SSEC (emociones finas sobre stance y sentimiento), REMAN y GoodNewsEveryone (roles semánticos y noticias), GerSti (titulares alemanes), MMEmo (multimodal) y ContArgA (argumentación y confianza). El entrenamiento se ejecutó con semilla 13 y el autor reporta un macro-F1 de 0,613 en validación. Los umbrales de decisión por emoción están calibrados y se distribuyen en el fichero `card.json` (anger 0,35; disgust 0,35; fear 0,80; joy 0,45; sadness 0,40; surprise 0,35; shame_guilt 0,90; trust 0,55; none 0,50). No se documentan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO, algo esperable en un modelo discriminativo de este tipo.

## Capacidades

- Clasificación multietiqueta de emociones: devuelve una probabilidad independiente para cada una de las nueve categorías, permitiendo activar varias a la vez.
- Detección de emociones en textos cortos y medios en alemán e inglés, incluyendo titulares, eventos personales y argumentaciones.
- Umbrales calibrados por emoción, lo que permite ajustar la sensibilidad del modelo sin reentrenar.
- Etiqueta de reserva `none` para textos sin carga emocional clara, con umbral propio de 0,50.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, lo que facilita su despliegue como servicio de clasificación.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un encoder de clasificación puro.
- Capacidad multilingüe limitada a alemán e inglés, aunque el backbone XLM-R tenga cobertura más amplia (no garantizada por el ajuste fino).

## Casos de uso

- Moderación de comunidades y redes sociales: clasificar mensajes de usuarios en alemán e inglés para detectar emociones negativas (anger, disgust, fear) y priorizar revisiones humanas. El esquema multietiqueta permite detectar, por ejemplo, un mensaje con tristeza y culpa simultáneas.
- Análisis de opiniones y encuestas: procesar respuestas abiertas de clientes o empleados y agregar la distribución emocional por segmento, usando las probabilidades por emoción como variables continuas en análisis estadísticos.
- Monitorización de reputación de marca: ingerir titulares y menciones en prensa (el modelo se entrenó, entre otros, con GoodNewsEveryone y GerSti) para medir la carga emocional de la cobertura mediática en tiempo casi real.
- Investigación en psicología y ciencias sociales: anotar corpus de eventos personales o argumentaciones con emociones y appraisal, aprovechando que el modelo unifica los esquemas de los corpus originales y facilita la comparación entre estudios.
- Enrutamiento inteligente en atención al cliente: clasificar el tono emocional de un ticket entrante (por ejemplo, detectar anger o disgust) y derivarlo a un agente especializado o a un flujo de escalado, con la ventaja de que el modelo es pequeño (1,1 GB) y de baja latencia.
- Análisis de seguridad y detección de toxicidad contextual: combinar la señal de shame_guilt, trust o fear con reglas de negocio para detectar discursos de riesgo o situaciones de manipulación en foros y comentarios.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: usar las salidas del clasificador como etiquetas débiles o características auxiliares en pipelines de data labeling a gran escala.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0,613 | Validación (agregado de los once corpus) |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos. El único dato de rendimiento reportado por el autor es el macro-F1 de validación de 0,613.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 1,1-1,3 GB para los pesos, más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB para lotes pequeños.
- VRAM estimada en float32: alrededor de 2,2-2,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU para volúmenes moderados.
- Cabe holgadamente en GPU consumer e incluso en entornos con poca memoria; no requiere A100 ni H100.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face, ONNX Runtime y contenedores ligeros. Al ser un encoder, no aplica llama.cpp ni Ollama en su forma habitual.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera un throughput alto en GPU (cientos a miles de textos por segundo con batching) y decenas de textos por segundo en CPU, aunque estas cifras no están publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-large-general | 559,9 M | no disponible (ejemplo a 256) | de, en | CC BY 4.0 | Multietiqueta, 9 emociones |
| FacebookAI/xlm-roberta-large (base) | 559,9 M | 512 tokens | ~100 | MIT | Encoder multilingüe sin cabezal emocional |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | en | MIT (según su card) | Multietiqueta, 7 emociones en inglés |
| cardiffnlp/twitter-roberta-base-emotion | ~125 M | 512 tokens | en | MIT (según su card) | Multietiqueta, 4 emociones en inglés |

La comparativa se limita a alternativas conocidas de la categoría de clasificación de emociones; no se dispone de datos de benchmark comparables publicados en la información proporcionada, por lo que no se pueden establecer comparaciones numéricas de rendimiento entre ellos.

## Limitaciones y advertencias

- El macro-F1 de validación es 0,613, lo que indica un rendimiento moderado; no debe tratarse como un clasificador de alta precisión sin validación adicional en el dominio objetivo.
- El modelo solo cubre alemán e inglés; su uso en otros idiomas, aunque el backbone XLM-R sea multilingüe, no está garantizado y probablemente degrade.
- Los umbrales están calibrados sobre el conjunto de validación agregado; pueden no ser óptimos para dominios concretos (redes sociales, prensa, atención al cliente) y conviene recalibrarlos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos irónicos, sarcásticos o con emociones mixtas.
- Sesgos potenciales derivados de los corpus de entrenamiento (predominantemente noticias, eventos personales y argumentaciones académicas), lo que puede infrarepresentar registros coloquiales o dialectales.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento listados en la model card.
- El modelo se distribuye en float16; si se necesita mayor estabilidad numérica, debe convertirse a float32 explícitamente.
- No es un modelo generativo: no admite tool calling, agentes, visión ni audio, y no debe emplearse para tareas fuera de la clasificación de emociones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-large-general
- Portal de datasets y emoción de la Universidad de Bamberg: https://www.emotionanalysis.de/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/
- Troiano, Padó, Klinger (2019), enISEAR y deISEAR: https://aclanthology.org/P19-1391/
- Troiano, Oberländer, Klinger (2023), crowd-enVent: https://doi.org/10.1162/coli_a_00461
- Troiano et al. (2022), x-enVENT: https://aclanthology.org/2022.lrec-1.146/
- Schuff et al. (2017), SSEC: https://aclanthology.org/W17-5203/
- Kim, Klinger (2018), REMAN: https://aclanthology.org/C18-1114/
- Bostan, Kim, Klinger (2020), GoodNewsEveryone: https://aclanthology.org/2020.lrec-1.194/
- Doan Dang, Oberländer, Klinger (2021), GerSti: https://aclanthology.org/2021.konvens-1.7/
- Khlyzova, Silberer, Klinger (2022), MMEmo: https://aclanthology.org/2022.wassa-1.1/
- Greschner, Weber, Klinger (2026), ContArgA: https://aclanthology.org/2026.lrec-main.659/
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
