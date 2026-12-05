# bamnlp/emotionhub-deberta-v3-base-mmemo-writer

## Resumen

EmotionHub DeBERTa-v3-base MMEmo (writer) es un clasificador de emociones multi-etiqueta en ingles, desarrollado por el grupo BamNLP de la Universidad de Bamberg (Alemania) en el marco del proyecto emotionanalysis.de. El modelo se ha ajustado (fine-tuning) a partir de microsoft/deberta-v3-base sobre el corpus MMEmo en su variante "writer", que contiene textos de publicaciones en redes sociales anotados con emociones, presentado en el trabajo de Khlyzova, Silberer y Klinger (2022) en WASSA.

Su proposito es detectar la presencia de ocho emociones (ira, asco, miedo, alegria, tristeza, sorpresa, confianza o ausencia de emocion) en un texto, asignando una probabilidad independiente a cada emocion mediante una capa sigmoide sobre los logits. Esto permite predecir varias emociones simultaneamente en el mismo texto, en lugar de forzar una unica etiqueta.

Es relevante para tareas de analisis de sentimiento y emocional en redes sociales, monitorizacion de opiniones y estudios computacionales de emociones (por ejemplo, en el ambito de la investigacion en NLP en castellano o ingles). La model card reporta un macro-F1 de validacion de 0.444, un valor modesto que conviene tener en cuenta al evaluar su idoneidad. El modelo esta publicado en Hugging Face con pesos en safetensors (formato float16), licencia CC BY 4.0 y una longitud de contexto maxima de 256 tokens segun el ejemplo de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, variante deberta-v2 en transformers) |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length en el ejemplo de uso; el tokenizador de DeBERTa-v3-base admite mas, pero el modelo se entreno con 256) |
| Tipos de cuantizacion | float16 (pesos publicados en float16) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un transformer encoder de unos 184 millones de parametros con las mejoras de la familia DeBERTa (atencion disociada y ELECTRA-style pretraining). Sobre la salida del encoder se situa una cabeza de clasificacion con 8 salidas, una por emocion. En inferencia se aplica una sigmoide sobre los logits para obtener una probabilidad independiente por emocion, lo que habilita la clasificacion multi-etiqueta.

El ajuste se realizo sobre el corpus MMEmo en su variante "writer" (publicaciones en redes sociales anotadas por el autor del texto), descrito en Khlyzova, Silberer y Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media", presentado en WASSA 2022. La model card indica seed 13 de entrenamiento. Los umbrales de decision por emocion se ajustaron en validacion y se distribuyen en card.json: anger 0.40, disgust 0.10, fear 0.10, joy 0.65, sadness 0.25, surprise 0.25, trust 0.25 y none 0.25. Si ninguna emocion supera su umbral, se devuelve la mas probable. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de tecnicas adicionales.

## Capacidades

- Clasificacion multi-etiqueta de emociones en ingles: predice simultaneamente varias de las 8 emociones del conjunto (anger, disgust, fear, joy, sadness, surprise, trust, none) con probabilidad independiente por emocion.
- Decision por umbrales ajustados por clase: cada emocion tiene un umbral optimizado en validacion, lo que permite equilibrar precision y recall por emocion.
- Salida probabilistica: la sigmoide sobre los logits permite calibrar el punto de corte segun las necesidades del caso de uso (por ejemplo, bajar el umbral para maximizar recall).
- Compatibilidad con el pipeline text-classification de transformers y con text-embeddings-inference (TEI).
- No es un modelo generativo: no produce texto, no razona, no genera codigo y no soporta tool calling ni agentes. Es un encoder de clasificacion.

## Casos de uso

- Monitorizacion de emociones en redes sociales: analizar publicaciones en ingles (tweets, posts) para detectar emociones dominantes y su distribucion a lo largo del tiempo, aprovechando que el corpus de entrenamiento es precisamente texto de redes sociales.
- Analisis de opinion en atencion al cliente: clasificar automaticamente mensajes de usuarios por emocion (ira, miedo, tristeza) para priorizar tickets o enrutar conversaciones a agentes humanos cuando se detectan emociones negativas intensas.
- Estudios academicos de NLP afectivo: integrar el modelo en pipelines de investigacion sobre expresion de emociones en texto, ya que procede de un grupo de investigacion universitario y se cita el corpus de origen.
- Filtrado y moderacion de contenido: detectar mensajes con alta probabilidad de ira o asco como senal previa para revision manual o moderacion.
- Dashboards de escucha social (social listening): agregar probabilidades por emocion sobre grandes volumenes de menciones de marca o producto para informes de percepcion.
- Enriquecimiento de datasets anotados: usar el modelo para preanotar emociones en corpus nuevos y reducir el coste de anotacion manual, revisando posteriormente las etiquetas con anotadores humanos.
- Investigacion multimodal parcial: dado que MMEmo procede de un estudio sobre complementariedad de imagen y texto, puede usarse como componente de texto en sistemas hibridos de analisis emocional de publicaciones con contenido multimedia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion, MMEmo writer) | 0.444 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla del macro-F1 de validacion indicado (0.444). No hay comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 184 millones de parametros en float16, unos 0,4 GB de pesos; en practica basta con menos de 1-2 GB de VRAM para inferencia en GPU, y tambien funciona en CPU (el ejemplo de la model card carga el modelo en float32 con `.float()`).
- GPUs recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Tarjetas de gama media o baja (por ejemplo, T4, RTX 3060, RTX 4090) ejecutan el modelo con holgura.
- Consumer GPUs: cabe sin problemas en practicamente cualquier GPU de consumo actual, incluidas las de 6-8 GB de VRAM.
- Despliegue: compatible con transformers (PyTorch) y, segun los tags del repositorio, con text-embeddings-inference (TEI) y endpoints compatibles de Hugging Face. Al ser un modelo estandar de clasificacion, tambien puede servirse con vLLM (soporte de modelos de clasificacion) o exponerse mediante una API propia con FastAPI.
- Latencia y throughput: no disponibles; al tratarse de un encoder de ~184M de parametros con secuencias de hasta 256 tokens, la latencia por texto es del orden de milisegundos en GPU y decenas de milisegundos en CPU, con throughput alto en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Etiquetas | Licencia | Idioma |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-mmemo-writer | 184.428.296 | Clasificacion multi-etiqueta de emociones | 8 emociones + none | CC BY 4.0 | ingles |
| j-hartmann/emotion-english-distilroberta-base | ~82 millones (no verificado en la informacion disponible) | Clasificacion de emociones (7 clases: anger, disgust, fear, joy, neutral, sadness, surprise) | 7 emociones + neutral | no disponible | ingles |
| SamLowe/roberta-base-go_emotions | ~125 millones (no verificado en la informacion disponible) | Clasificacion multi-etiqueta de emociones (28 emociones de GoEmotions) | 28 emociones | no disponible | ingles |

Nota: los datos de los modelos alternativos no provienen de la informacion proporcionada y se indican a titulo orientativo; verifica sus model cards antes de usarlos. La ventaja diferencial del modelo de BamNLP es la publicacion de umbrales ajustados por clase y la trazabilidad del corpus de entrenamiento (MMEmo/WASSA).

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validacion es 0.444, un valor bajo para tareas de clasificacion; esperar errores frecuentes, especialmente en clases con pocos ejemplos como disgust o fear (sus umbrales, 0.10, sugieren baja confianza del modelo en ellas).
- Solo ingles: el modelo esta entrenado y evaluado en ingles; no es adecuado para castellano ni para otros idiomas sin validacion previa.
- Dominio acotado: entrenado sobre texto de redes sociales (MMEmo, variante writer); su comportamiento en otros dominios (noticias, literatura, correos formales, dialogos de soporte) no esta documentado y puede degradarse.
- Etiqueta "none": la clase none indica ausencia de emocion; su interpretacion en textos ambiguos puede ser inconsistente.
- Sesgos: el corpus de redes sociales puede incorporar sesgos demograficos, tematicos y de plataforma; no se documentan auditorias de sesgo.
- Licencia: CC BY 4.0 permite uso comercial con atribucion; la model card pide ademas citar los articulos de los corpus de entrenamiento.
- Advertencia tecnica: los pesos estan en float16; el ejemplo oficial recarga el modelo en float32 con `.float()`, algo a tener en cuenta en dispositivos que no soporten bien half precision (por ejemplo, algunas CPU).
- No es un modelo generativo: no debe usarse para generar texto ni sustituir evaluaciones humanas en decisiones sensibles.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-mmemo-writer
- Proyecto emotionanalysis.de (Universidad de Bamberg): https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus de entrenamiento (MMEmo, writer): Khlyzova, Silberer, Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media", WASSA 2022 (enlace directo no disponible en la informacion proporcionada)
