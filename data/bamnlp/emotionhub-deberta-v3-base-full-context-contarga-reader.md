# bamnlp/emotionhub-deberta-v3-base-full-context-contarga-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-full-context-contarga-reader` es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo encoder `microsoft/deberta-v3-base`, con 184,4 millones de parametros, orientado a predecir las emociones y valoraciones del receptor de un argumento en un marco textual fijo y muy especifico.

El modelo resuelve una tarea concreta: dado un texto que describe a un hablante, un tema, la postura y familiaridad del receptor, y el argumento en si, devuelve una probabilidad por cada una de diez emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief). No es un modelo generativo ni de proposito general: es un clasificador discriminativo que solo debe aplicarse a textos con el formato exacto del corpus ContArgA.

Es relevante por su caracter especializado y su licencia permisiva (CC BY 4.0), pero conviene subrayar su ambito de uso extremadamente restringido y su rendimiento modesto (macro-F1 de validacion de 0,238). Esta pensado para investigacion en analisis de emociones en argumentacion, no para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 184.429.834 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | pesos en float16; no se documentan cuantizaciones adicionales |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief |
| Umbrales ajustados | anger 0.35, disgust 0.25, fear 0.20, joy 0.20, sadness 0.40, surprise 0.25, shame_guilt 0.25, trust 0.25, pride 0.30, relief 0.15 |
| Macro-F1 de validacion | 0.238 |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con atencion desacoplada y embeddings de posicion relativos, y anade una cabeza de clasificacion lineal sobre el token de representacion para producir diez logits, uno por emocion. La salida es multietiqueta: se aplica una sigmoide sobre los logits para obtener una probabilidad independiente por emocion, y se considera predicha aquella que supera su umbral ajustado (definido en `card.json`); si ninguna lo supera, se devuelve la mas probable.

El ajuste fino se realizo sobre el corpus ContArgA (Greschner, Weber y Klinger, 2026, "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC), con semilla 13. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO (poco probables en un clasificador de este tipo). Los pesos se distribuyen en float16.

## Capacidades

- Clasificacion multietiqueta de emociones en textos con el marco fijo de ContArgA.
- Prediccion de diez emociones con umbrales ajustados por etiqueta.
- Salida de probabilidades calibradas por emocion mediante sigmoide.
- Procesamiento por lotes (batch) con tokenizador y truncamiento configurables.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No es un modelo conversacional ni de agentes.

## Casos de uso

- Investigacion en analisis de emociones en argumentacion: el modelo permite estimar la reaccion emocional de un receptor ante un argumento descrito en el marco ContArgA, util para estudios de persuasion y appraisal.
- Experimentos de reproduccion academica: sirve como linea base para comparar con otros clasificadores sobre el corpus ContArgA, dado que la model card documenta semilla y umbrales.
- Analisis de corpus controlado: si se dispone de textos ya estructurados en el marco fijo, se puede procesar en lote para anotar emociones de forma automatizada.
- Evaluacion de marcos teoricos: permite contrastar hipotesis sobre que emociones emergen segun postura y familiaridad del receptor.
- Docencia y demostraciones: ejemplo didactico de ajuste fino de DeBERTa-v3 para clasificacion multietiqueta con umbrales por clase.
- Integracion en pipelines de investigacion: el modelo se puede cargar con `transformers` y `safetensors` en entornos de laboratorio para generar caracteristicas emocionales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0.238 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 M de parametros); en float32, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con PyTorch, text-embeddings-inference, endpoints compatibles; no se documenta soporte nativo de vLLM, llama.cpp u Ollama para este encoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-context-contarga-reader | 184,4 M | no disponible (uso a 256 tokens) | Clasificacion multietiqueta de emociones (marco ContArgA) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (modelo base) | Modelo base encoder | MIT | Hugging Face |
| Modelos de emociones genericos (GoEmotions y similares) | variable | variable | Clasificacion de emociones general | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada; la comparativa se limita a parametros, licencia y ambito de uso.

## Limitaciones y advertencias

- El modelo solo debe aplicarse a textos con el marco fijo de ContArgA; fuera de el, las predicciones carecen de validez.
- Macro-F1 de validacion bajo (0,238), lo que indica un rendimiento limitado incluso en su dominio.
- Solo soporta ingles.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de predicciones erroneas o poco calibradas fuera del dominio.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un corpus academico concreto, puede reflejar sesgos de ese corpus.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero se debe citar el corpus y los papers indicados por el autor.
- Los umbrales estan ajustados para el conjunto de validacion y pueden no generalizar a otros datos.
- No es adecuado para produccion general ni para tareas fuera de la clasificacion emocional en el marco descrito.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-context-contarga-reader
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Referencia del corpus: Greschner, Weber, Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC (sin enlace directo disponible en la informacion proporcionada).
