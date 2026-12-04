# bamnlp/emotionhub-deberta-v3-base-full-x-envent-experiencer

## Resumen

El modelo `emotionhub-deberta-v3-base-full-x-envent-experiencer` es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye a partir de un fine-tuning del checkpoint `microsoft/deberta-v3-base` sobre el corpus x-enVENT, un conjunto de descripciones de eventos anotadas con emociones y valoraciones desde la perspectiva del experimentador.

El modelo resuelve el problema de la deteccion de emociones en texto con granularidad fina: en lugar de asignar una unica clase, devuelve una probabilidad independiente por cada una de las 13 etiquetas del corpus (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, anticipation, hope, other, pride), con umbrales calibrados por etiqueta. Esto lo hace util para analisis de opinion, mineria de emociones y sistemas que necesitan senal emocional estructurada en lugar de una simple polaridad.

Con 184 millones de parametros, un contexto de 512 tokens (limitacion propia de DeBERTa-v3) y pesos en float16, es un modelo compacto y desplegable en infraestructura modesta. Su relevancia actual radica en la escasez de clasificadores emocionales abiertos con etiquetas ricas y umbrales publicados, aunque su validacion macro-F1 de 0,469 y sus 7 descargas indican que es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (deberta-v2 en transformers), con disentangled attention y attention de posiciones relativas |
| Parametros totales | 184.432.141 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite arquitectonico de DeBERTa-v3); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, float16 |
| Pipeline | text-classification (multi-label) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, anticipation, hope, other, pride |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repo | 0.4 GB |

## Arquitectura y entrenamiento

El modelo es un DeBERTa-v3-base adaptado como clasificador de secuencias. DeBERTa-v3 combina attention disentangled con representaciones de posiciones relativas y sustituye el enmascaramiento de tokens clasico por un mecanismo de replaced token detection, lo que mejora la eficiencia del preentrenamiento. Sobre la cabeza de clasificacion se aplica una activacion sigmoide, una por etiqueta, para obtener probabilidades independientes en lugar de una distribucion softmax.

El fine-tuning se realizo sobre el corpus x-enVENT (Troiano, Oberlander, Wegge y Klinger, LREC 2022), un conjunto de descripciones de eventos con anotaciones de emociones y valoraciones especificas del experimentador. La model card indica un entrenamiento con semilla 13 y pesos guardados en float16. No se detalla en la informacion disponible el numero de ejemplos de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO (no procede en un clasificador de este tipo). La innovacion practica principal es la publicacion de umbrales calibrados por etiqueta en `card.json` (anger 0.40, disgust 0.50, fear 0.55, joy 0.50, sadness 0.45, surprise 0.15, shame_guilt 0.30, trust 0.50, none 0.25, anticipation 0.50, hope 0.40, other 0.50, pride 0.50), lo que permite reproducir el comportamiento de decision del autor.

## Capacidades

- Clasificacion de emociones multietiqueta en ingles: devuelve una probabilidad sigmoide por cada una de las 13 etiquetas del corpus.
- Deteccion de emociones especificas del experimentador (perspectiva del sujeto que experimenta el evento), no solo del observador.
- Umbrales calibrados por etiqueta publicados en `card.json`, con regla de respaldo: si ninguna etiqueta supera su umbral, se devuelve la mas probable.
- Manejo de la clase `none` para textos sin carga emocional clara.
- Distincion entre emociones basicas (joy, sadness, fear, anger, disgust, surprise) y sociales o cognitivas (trust, shame_guilt, pride, hope, anticipation, other).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No tiene capacidades de vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de resenas de producto: clasificar resenas de comercio electronico en las 13 etiquetas para detectar no solo satisfaccion (joy, trust) sino tambien frustracion (anger), decepcion (sadness) o desconfianza, alimentando dashboards de voz del cliente.
- Monitorizacion de redes sociales: procesar menciones de marca en ingles y agregar la distribucion emocional por periodo para detectar picos de anger o disgust tras un incidente.
- Investigacion en psicologia y linguistica: anotar corpus de descripciones de eventos con emociones del experimentador, replicando el esquema x-enVENT sin anotacion manual.
- Moderacion de comunidades: senalar contenido con alta probabilidad de shame_guilt, disgust o anger para revision humana prioritaria, usando los umbrales calibrados para reducir falsos positivos.
- Analisis de encuestas abiertas: clasificar respuestas de texto libre en ingles y agrupar por perfil emocional (por ejemplo, hope y anticipation frente a fear y sadness) para segmentar poblaciones.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales debiles sobre grandes volumenes de texto en ingles para preentrenar o aumentar modelos mayores.
- Sistemas de atencion al cliente: detectar emociones negativas en tickets en ingles y enrutar automaticamente a agentes especializados, con la ventaja de ser un modelo de 184 M de parametros desplegable en CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.469 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,469, que debe interpretarse con cautela dado el desbalance entre 13 etiquetas y la dificultad intrinseca de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB de pesos, mas activaciones; en la practica cabe en menos de 1 GB.
- VRAM estimada en float32: aproximadamente 0,75 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles, exportacion a ONNX o cuantizacion dinamica para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera un throughput alto en GPU (cientos de textos por segundo en lotes), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-x-envent-experiencer | 184 M | 512 | Clasificacion emocional multietiqueta (13 etiquetas) | CC BY 4.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion emocional multietiqueta (7 etiquetas) | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Clasificacion emocional multietiqueta (6 etiquetas) | Apache 2.0 | Hugging Face |
| SamLowe/roberta-base-go_emotions | ~125 M | 512 | Clasificacion emocional multietiqueta (28 etiquetas GoEmotions) | MIT | Hugging Face |

Las comparaciones de rendimiento entre estos modelos no estan disponibles en la informacion proporcionada. El modelo de BamNLP se distingue por el esquema x-enVENT (emociones del experimentador) y por publicar umbrales calibrados, mientras que los alternativos priorizan esquemas mas extendidos (GoEmotions, Ekman) y licencias mas permisivas.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,469: rendimiento moderado, insuficiente para decisiones automatizadas de alto impacto sin revision humana.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus academico en ingles, puede reflejar sesgos de dominio y de anotadores.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, especialmente en textos ambiguos o ironicos.
- Limitacion de idioma: solo ingles; su uso en castellano u otros idiomas no esta validado.
- Limitacion de contexto: 512 tokens maximos; textos largos deben truncarse, lo que puede perder la senal emocional.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers del corpus x-enVENT y del modelo base.
- Modelo de investigacion con 7 descargas y 0 likes: sin validacion externa ni mantenimiento conocido; no se recomienda como dependencia critica de produccion sin evaluacion propia.
- El umbral de `surprise` (0.15) es muy bajo en comparacion con el resto, lo que puede inflar predicciones de esa etiqueta; conviene recalibrar sobre el dominio objetivo.
- No incluye tokenizador especifico distinto del de DeBERTa-v3; requiere `AutoTokenizer` con el repositorio correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-x-envent-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus x-enVENT: Troiano, Oberlander, Wegge, Klinger (2022), "x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations", LREC. No se dispone de URL directa en la informacion proporcionada.
- Repositorio de BamNLP en Hugging Face: https://huggingface.co/bamnlp
