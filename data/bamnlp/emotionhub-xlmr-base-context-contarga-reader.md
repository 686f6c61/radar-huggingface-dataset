# bamnlp/emotionhub-xlmr-base-context-contarga-reader

## Resumen

Context-ContArgA (reader) es un clasificador multi-etiqueta de emociones desarrollado por BamNLP (Universidad de Bamberg) y publicado en el ecosistema emotionanalysis.de. Se construye mediante fine-tuning del encoder multilingue FacebookAI/xlm-roberta-base y predice las emociones del receptor de un argumento dentro de un marco textual fijo: quien argumenta, sobre que tema, con que postura y con que familiaridad previa. Resuelve un problema especifico de la investigacion en analisis de emociones y argumentacion: estimar la respuesta emocional de la audiencia ante un argumento contextualizado, no la emocion del autor del texto.

El modelo tiene 278.049.800 parametros (arquitectura XLM-RoBERTa base, 12 capas, 768 dimensiones ocultas) y pesos almacenados en float16. Se distribuye como un clasificador de secuencias con 8 etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) y umbrales de decision ajustados por etiqueta. Su relevancia actual es acotada pero clara: es una pieza de investigacion reproducible del corpus ContArgA (LREC 2026), no un modelo de proposito general.

El rendimiento publicado es modesto (macro-F1 de 0,277 en validacion), lo que refleja la dificultad intrinseca de la tarea: predecir emociones de terceros a partir de una descripcion estructurada del escenario argumentativo. Es adecuado para investigacion, prototipado de sistemas de analisis argumentativo y experimentos academicos, no para produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16); compatible con cuantizacion estandar de transformers/GGUF via herramientas externas, no documentada por el autor |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16), con tokenizer y card.json de etiquetas y umbrales |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base afinado como clasificador de secuencias multi-etiqueta. Sobre el encoder se anade una cabeza lineal que produce 8 logits, uno por emocion; la probabilidad se obtiene con una sigmoide independiente por etiqueta, y cada emocion se activa si supera su umbral ajustado (anger 0,20; disgust 0,40; fear 0,65; joy 0,30; sadness 0,20; surprise 0,15; shame_guilt 0,20; trust 0,25). Si ninguna etiqueta supera su umbral, se devuelve la mas probable. Los pesos se almacenan en float16.

El entrenamiento se realizo sobre el corpus Context-ContArgA (reader), descrito en Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC 2026), con semilla 13. Los textos de entrada siguen un marco fijo que describe al hablante, el tema, la postura del receptor y su familiaridad con el tema, seguido del argumento entre comillas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificacion multi-etiqueta de 8 emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Prediccion de la respuesta emocional del receptor de un argumento, no del emisor.
- Manejo de contexto estructurado: postura del receptor (desde "strongly disagrees" hasta "strongly agrees") y familiaridad con el tema (de "not at all" a "very familiar").
- Salida con probabilidades por etiqueta y umbrales calibrados por emocion.
- Entrada restringida a un unico marco textual en ingles; no admite texto libre.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles, pese a partir de un encoder multilingue.

## Casos de uso

- Investigacion en analisis de emociones y argumentacion: permite reproducir y extender los experimentos del corpus ContArgA evaluando la respuesta emocional del receptor ante argumentos descritos en el marco fijo.
- Modelado de audiencias en estudios de persuasion: dado un argumento y un perfil de receptor (postura y familiaridad), el modelo estima que emociones probablemente se activan, util para disenar experimentos controlados.
- Analisis de discurso en ciencia politica: evaluacion de como distintos encuadres de un mismo argumento (por ejemplo, "banning fast food") modulan la respuesta emocional de receptores con posturas opuestas.
- Generacion de datos sinteticos etiquetados: el modelo puede anotar automaticamente escenarios argumentativos en el marco fijo para preentrenar o aumentar datasets de emociones, con supervision humana posterior.
- Prototipado de sistemas de recomendacion de mensajes: en un pipeline de comunicacion asistida, estimar la carga emocional de un argumento antes de presentarlo a un publico descrito por su postura y familiaridad.
- Docencia y divulgacion en PLN: ejemplo compacto (0,6 GB de repo) de clasificacion multi-etiqueta con umbrales por etiqueta, adecuado para practicas de fine-tuning y evaluacion con macro-F1.
- Baseline en benchmarks academicos de appraisal emocional: punto de comparacion para modelos mas grandes o generativos en tareas de prediccion de emociones contextualizadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,277 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion de 0,277 sobre el corpus Context-ContArgA (reader).

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,6 GB de pesos mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas. En CPU es viable para lotes pequenos.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad. Para lotes grandes, cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (referencia del autor), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles, y exportacion a ONNX o GGUF mediante herramientas externas (no documentada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia por lote pequeno en GPU moderna sera de milisegundos, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-context-contarga-reader | 278 M | 512 | Clasificacion multi-etiqueta de emociones del receptor de argumentos | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Encoder multilingue de proposito general | MIT | Hugging Face |
| Modelos GoEmotions (p. ej., RoBERTa fine-tuned en GoEmotions) | ~125-355 M | 512 | Clasificacion multi-etiqueta de emociones en texto libre | variable (a menudo Apache 2.0 o MIT) | Hugging Face |

La comparativa directa con clasificadores de emociones de proposito general no es estrictamente equivalente: este modelo predice emociones de un receptor descrito en un marco fijo, mientras que los modelos tipo GoEmotions clasifican la emocion expresada en el propio texto. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: macro-F1 de validacion de 0,277, insuficiente para decisiones automatizadas de alto impacto sin supervision humana.
- Entrada restringida: solo debe aplicarse a textos en el marco fijo documentado; usarlo con texto libre produce predicciones no validas.
- Solo ingles: aunque el encoder base es multilingue, el modelo se entreno unicamente con datos en ingles.
- Riesgo de sesgo: los umbrales y el corpus de entrenamiento pueden reflejar sesgos culturales o demograficos de los anotadores; no se documenta analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede producir etiquetas con alta confianza en escenarios fuera de distribucion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los papers de los corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- No apto para produccion de alta exigencia sin validacion adicional en el dominio objetivo.
- Fecha de creacion y actualizacion muy recientes (noviembre-diciembre de 2026) y solo 12 descargas: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-context-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos en formato unificado: https://www.emotionanalysis.de/datasets/#context-contarga@reader
- Portal del grupo: https://www.emotionanalysis.de/
