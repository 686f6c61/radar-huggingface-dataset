# bamnlp/emotionhub-deberta-v3-base-emotales-writer

## Resumen

EmoTales (writer) es un clasificador de emociones multi-etiqueta en ingles, desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del ecosistema EmotionHub de emotionanalysis.de. El modelo parte de microsoft/deberta-v3-base y se ha ajustado fino sobre el corpus EmoTales (Francisco, Hervás, Peinado y Gervás, 2012), un conjunto de cuentos populares con anotaciones emocionales. Su funcion es asignar, a un texto corto, una o varias de siete categorias: anger, disgust, fear, joy, sadness, surprise y none.

Tecnicamente es un transformer encoder DeBERTa-v3 con 184.427.527 parametros y pesos almacenados en float16. La tarea se formula como clasificacion multi-etiqueta: se aplica una sigmoide sobre los logits y cada emocion se activa si supera un umbral ajustado por clase (anger 0,10; disgust 0,50; fear 0,45; joy 0,60; sadness 0,50; surprise 0,35; none 0,20). Si ninguna etiqueta alcanza su umbral, se devuelve la mas probable.

Es relevante por su caracter especializado y reproducible: expone umbrales calibrados en un fichero card.json, publica la metrica de validacion (macro-F1 0,401) y esta pensado para analisis emocional de narrativa en ingles. No es un modelo generativo ni un LLM: es un clasificador compacto que puede ejecutarse en CPU o en GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder), clasificacion multi-etiqueta |
| Parametros totales | 184.427.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de DeBERTa-v3); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos en float16; cuantizacion posterior no documentada (no disponible) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, none |
| Umbrales por clase | anger 0,10; disgust 0,50; fear 0,45; joy 0,60; sadness 0,50; surprise 0,35; none 0,20 |
| Metrica de validacion | macro-F1 0,401 |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de microsoft/deberta-v3-base, un transformer encoder con atencion desacoplada y embeddings de posicion relativos. La cabeza de clasificacion se entrena con activacion sigmoide por etiqueta, lo que permite prediccion multi-etiqueta (varias emociones simultaneas por texto). Los pesos se publican en float16 y la configuracion de etiquetas y umbrales se distribuye en card.json.

El entrenamiento se realizo sobre el split writer del corpus EmoTales (semilla 13), un conjunto de cuentos populares con anotaciones emocionales. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador). Tampoco se documentan innovaciones tecnicas adicionales mas alla del ajuste de umbrales por clase, que es el principal mecanismo de calibracion del modelo.

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos en ingles, con una probabilidad independiente por cada una de las siete categorias.
- Aplicacion de umbrales calibrados por clase para decidir que emociones se activan, con fallback a la etiqueta mas probable si ninguna supera su umbral.
- Analisis emocional de narrativa y textos cortos (cuentos, relatos, fragmentos literarios).
- Procesamiento por lotes (batching) con padding y truncamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento emocional en narrativa: dado un fragmento de cuento o relato, el modelo devuelve el conjunto de emociones presentes, util para estudios literarios o catalogacion de corpus.
- Moderacion y triaje de contenido: deteccion de emociones negativas (anger, fear, disgust) en comentarios o mensajes para priorizar revision humana, aprovechando los umbrales bajos de anger (0,10).
- Investigacion en psicologia y linguistica computacional: anotacion automatica de emociones en corpus en ingles con una metrica de referencia publicada (macro-F1 0,401) para comparar con anotacion manual.
- Enriquecimiento de metadatos editoriales: etiquetado emocional de cuentos y textos infantiles para sistemas de recomendacion o busqueda por tono emocional.
- Analisis de opinion en redes sociales: procesamiento por lotes de textos cortos en ingles para medir la distribucion de emociones a lo largo del tiempo.
- Preprocesado en pipelines de NLP: como componente previo a tareas de resumen o generacion, aportando una senal emocional por documento.
- Evaluacion docente o clinica supervisada: apoyo a la revision de textos con senal emocional, siempre con validacion humana dado el macro-F1 moderado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (validacion) | 0,401 | EmoTales (writer), semilla 13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,8 GB con pesos en float16; aproximadamente 0,8-1,5 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es muy pequeno para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, el procesamiento por lotes en GPU deberia alcanzar cientos de textos por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-emotales-writer | 184.427.527 | 512 tokens | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184.427.527 | 512 tokens | Modelo base encoder, sin cabeza de emociones | MIT | Hugging Face |
| Alternativas especializadas en emociones en ingles | no disponible | no disponible | Clasificacion de emociones | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,401: el rendimiento es moderado y puede no ser suficiente para produccion sin validacion adicional en el dominio objetivo.
- Entrenado exclusivamente sobre EmoTales (writer), un corpus de cuentos populares; el dominio de aplicacion es estrecho y puede degradarse en otros generos o registros.
- Solo soporta ingles; no hay capacidades multilingues.
- Los umbrales estan calibrados para este corpus; en otros dominios puede requerir recalibracion.
- Riesgo de falsos positivos y negativos derivado de la formulacion multi-etiqueta y de umbrales bajos como anger (0,10).
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica la model card.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni invocar herramientas.
- No se documentan sesgos especificos, pero al entrenarse sobre cuentos populares puede heredar sesgos culturales y de genero del corpus.
- El modelo fue creado y actualizado en fechas de 2026 segun los metadatos; verificar la version antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-emotales-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Portal EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset EmoTales (writer): https://www.emotionanalysis.de/datasets/#emotales@writer
- Paper del corpus EmoTales: https://doi.org/10.1007/s10579-011-9140-5
