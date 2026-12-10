# bamnlp/emotionhub-deberta-v3-base-full-context-contarga-reader

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-full-context-contarga-reader` es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro de la plataforma emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo base `microsoft/deberta-v3-base`, un transformer encoder de la familia DeBERTa-v2 con 184 millones de parametros, especializado en predecir las emociones y valoraciones (appraisals) que experimenta el receptor de un argumento en un contexto comunicativo concreto.

El modelo resuelve una tarea muy especifica dentro del analisis emocional computacional: dado un texto estructurado en una plantilla fija que describe un escenario argumentativo (quien habla, sobre que tema, cual es la postura del receptor y su familiaridad con el tema, y cual es el argumento), predice diez emociones distintas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief) mediante clasificacion multietiqueta con umbrales ajustados por clase.

Es relevante por su caracter de modelo de investigacion asociado a un corpus academico reciente (ContArgA, LREC 2026) y por su enfoque en la evaluacion contextualizada de argumentos, un area poco cubierta por los clasificadores emocionales genericos. No obstante, su rendimiento es limitado (macro-F1 de validacion de 0,238) y su uso esta restringido a textos que sigan exactamente la plantilla de entrada para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2), fine-tuning para clasificacion de secuencias |
| Parametros totales | 184.429.834 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_length=256 en el ejemplo de uso) |
| Tipos de cuantizacion | float16 (pesos publicados); compatible con cuantizacion estandar de transformers |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `microsoft/deberta-v3-base`, un transformer encoder de tipo DeBERTa-v2 con atencion desacoplada (disentangled attention) y embeddings relativos de posicion. Sobre esta base se ha anadido una cabeza de clasificacion multietiqueta con diez salidas, una por emocion, aplicando una sigmoide sobre los logits para obtener una probabilidad independiente por clase. Los pesos se publican en float16.

El entrenamiento se realizo sobre el corpus Context-ContArgA (reader), presentado en Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC 2026). El modelo se entreno con semilla 13 y utiliza umbrales ajustados por emocion (anger 0,35; disgust 0,25; fear 0,20; joy 0,20; sadness 0,40; surprise 0,25; shame_guilt 0,25; trust 0,25; pride 0,30; relief 0,15). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). La innovacion principal es el enfoque en "appraisal contextualizado": el modelo no clasifica emociones de un texto libre, sino de un escenario argumentativo estructurado con variables explicitas de hablante, tema, postura y familiaridad.

## Capacidades

- Clasificacion multietiqueta de emociones: predice simultaneamente diez emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief) con una probabilidad independiente por clase.
- Prediccion de appraisals del receptor de un argumento en un marco contextual fijo.
- Aplicacion de umbrales ajustados por emocion para la decision final, con fallback a la emocion mas probable si ninguna supera su umbral.
- Procesamiento de texto en ingles exclusivamente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Analisis de argumentacion en investigacion academica: el modelo permite estudiar como la postura y familiaridad del receptor modulan su respuesta emocional ante un argumento, integrandose en pipelines de analisis de corpus en linguistica computacional.
- Evaluacion de campanas de persuasion: dado un mensaje y un perfil de audiencia (postura y familiaridad), el modelo estima la carga emocional esperada del receptor, util para testear variantes de mensaje antes de su publicacion.
- Moderacion de contenido argumentativo: en foros o debates estructurados, puede senalar que argumentos generan respuestas emocionales intensas (anger, disgust) en funcion del perfil del receptor.
- Investigacion en psicologia social y comunicacion: permite cuantificar la relacion entre variables contextuales (tema, postura, familiaridad) y emociones del receptor a escala, sobre textos normalizados en la plantilla.
- Generacion de datos sinteticos etiquetados: puede utilizarse para pre-etiquetar escenarios argumentativos en la plantilla y acelerar la anotacion humana en nuevos corpus.
- Educacion y formacion en debate: analisis de como distintos perfiles de audiencia reaccionan emocionalmente a argumentos sobre un tema, con fines pedagogicos.
- Baseline en experimentos de NLP: como punto de partida para comparar modelos mas grandes o enfoques generativos en la tarea de appraisal emocional contextualizado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,238 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que ademas no aplican a un clasificador de este tipo. El unico dato de rendimiento es el macro-F1 de validacion de 0,238, que refleja la dificultad de la tarea multietiqueta con diez clases y umbrales ajustados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 M de parametros), inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son viables.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference`), endpoints compatibles; tambien es posible exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por lote en GPU moderna y throughput alto en CPU con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-context-contarga-reader | 184 M | no disponible (uso a 256 tokens) | Clasificacion multietiqueta de emociones contextualizadas | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base generico (encoder) | MIT | Hugging Face |
| Clasificadores GoEmotions (p. ej. RoBERTa-base fine-tuned) | ~125 M | 512 tokens | Clasificacion multietiqueta de emociones en texto libre | variable (MIT/Apache) | Hugging Face |

La comparativa directa con clasificadores emocionales genericos no es del todo equivalente: este modelo opera sobre una plantilla fija y un corpus especifico, mientras que los clasificadores tipo GoEmotions trabajan sobre texto libre. No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: el macro-F1 de validacion es 0,238, lo que indica una capacidad predictiva limitada y un riesgo alto de errores en produccion.
- Restriccion de entrada estricta: el modelo solo debe aplicarse a textos que sigan exactamente la plantilla `{speaker} brings up an argument...`; usarlo con texto libre degrada severamente sus predicciones.
- Solo ingles: no soporta otros idiomas.
- Riesgo de sesgos: al entrenarse sobre un corpus academico especifico, puede reflejar sesgos de los anotadores y del dominio (argumentacion en ingles, temas del corpus).
- Alucinacion: no aplica en sentido generativo, pero si puede producir etiquetas espurias por la naturaleza multietiqueta y los umbrales ajustados.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero requiere citar los papers de los corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- No apto como sustituto de un analisis emocional general: su dominio es muy acotado (appraisal del receptor de argumentos en un marco fijo).
- Fecha de creacion futura en los metadatos (2026), lo que sugiere que el modelo esta vinculado a una publicacion academica reciente; verificar la version y los pesos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-context-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset Context-ContArgA (reader): https://www.emotionanalysis.de/datasets/#context-contarga@reader
- Paper del corpus (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
