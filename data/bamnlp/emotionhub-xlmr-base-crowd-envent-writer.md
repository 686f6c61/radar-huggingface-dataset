# bamnlp/emotionhub-xlmr-base-crowd-envent-writer

## Resumen

crowd-enVent (writer) es un clasificador multi-etiqueta de emociones en texto desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del encoder multilingue FacebookAI/xlm-roberta-base sobre el corpus crowd-enVent en su variante "writer", derivado del trabajo de Troiano, Oberländer y Klinger (2023) sobre modelado dimensional de emociones con teorias de appraisal. El modelo resuelve la tarea de asignar una o varias emociones a un texto corto, devolviendo una probabilidad independiente por emocion mediante activacion sigmoide.

La relevancia practica esta en su esquema de etiquetas ampliado (nueve categorias, incluyendo shame_guilt y trust ademas de las seis basicas de Ekman) y en el uso de umbrales calibrados por clase, lo que permite ajustar el punto de operacion de cada emocion de forma independiente. Con 278 millones de parametros y pesos en float16, es un modelo ligero pensado para inferencia de bajo coste y despliegue en CPU o GPU de gama media.

La ventana de contexto efectiva es de 256 tokens segun el ejemplo de uso de la model card, suficiente para frases, resenas y mensajes cortos, pero no para documentos largos. La validacion reportada por el autor es de macro-F1 0,621, un valor moderado que refleja la dificultad del corpus y del esquema multi-etiqueta con umbrales ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (segun ejemplo de la model card); maximo arquitectonico de XLM-R base: 512 |
| Tipos de cuantizacion | pesos publicados en float16; compatible con cuantizacion dinamica estandar de PyTorch y con text-embeddings-inference |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base (transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) al que se anade una cabeza lineal de clasificacion con nueve salidas, una por emocion: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none. La funcion de perdida es de tipo multi-etiqueta con activacion sigmoide, no softmax, de modo que cada emocion se predice de forma independiente. El autor publica un fichero card.json con las etiquetas y los umbrales ajustados por clase (anger 0,75; disgust 0,55; fear 0,40; joy 0,70; sadness 0,25; surprise 0,50; shame_guilt 0,30; trust 0,15; none 0,50), lo que indica una calibracion por clase tras el entrenamiento.

El entrenamiento se realiza por fine-tuning supervisado sobre el corpus crowd-enVent (variante writer), con semilla 13, segun la model card. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo discriminativo de clasificacion. Tampoco se detalla si se aplico congelacion de capas, learning rate u otras hiperparametros. La innovacion tecnica principal no esta en la arquitectura, sino en el esquema de etiquetas derivado de teorias de appraisal y en el uso de umbrales por emocion para controlar el equilibrio precision/recall de cada clase.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles con nueve categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Salida de una probabilidad independiente por emocion mediante sigmoide sobre los logits, lo que permite recuperar el ranking completo de emociones y no solo la clase dominante.
- Umbrales calibrados por clase que permiten ajustar el punto de operacion de cada emocion de forma individual.
- Fallback integrado: si ninguna emocion supera su umbral, el modelo devuelve la emocion mas probable, garantizando siempre al menos una etiqueta.
- Procesamiento por lotes con truncamiento a 256 tokens, adecuado para frases, titulares, tuits y resenas cortas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un clasificador.
- Capacidad multilingue limitada: aunque el modelo base XLM-R es multilingue, el fine-tuning y la evaluacion se restringen al ingles, por lo que el rendimiento fuera de ese idioma no esta documentado.

## Casos de uso

- Moderacion de comunidades y foros: clasificar mensajes de usuario en tiempo real para detectar anger, disgust o shame_guilt y priorizar revision humana, aprovechando el bajo coste de inferencia del modelo (278 M de parametros).
- Analisis de sentimiento a nivel de emocion en resenas de producto: en lugar de una polaridad binaria, obtener la distribucion de joy, trust, surprise o sadness por resena, util para paneles de experiencia de cliente.
- Monitorizacion de reputacion de marca en redes sociales: procesar lotes de menciones cortas y agregar la proporcion de emociones negativas frente a positivas por campana o periodo.
- Investigacion en psicologia y linguistica computacional: etiquetar corpus en ingles con un esquema de appraisal y shame_guilt, citando los papers del corpus segun exige la licencia, como paso previo a estudios cuantitativos.
- Enrutamiento de tickets de soporte: detectar frustracion o anger en el primer mensaje del cliente y derivar automaticamente a un agente humano o a una cola prioritaria.
- Filtrado de contenido en pipelines de moderacion automatica: usar el modelo como primera etapa de bajo coste y reservar modelos generativos mas caros solo para los casos ambiguos.
- Analisis de encuestas abiertas: procesar respuestas cortas en ingles y obtener un perfil emocional agregado por segmento demografico o por pregunta.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (validacion) | 0,621 | crowd-enVent (writer), semilla 13 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros clasificadores de emociones. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion de 0,621.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB para los pesos, mas memoria para activaciones y batches; con batch pequeno cabe holgadamente en 1-2 GB.
- En cuantizacion dinamica de 8 bits, el modelo ocupa del orden de 0,3 GB, viable en CPU.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU consumer y en CPU: es un modelo pequeno que puede ejecutarse en portatiles sin GPU dedicada para cargas moderadas.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (el repo esta marcado como endpoints_compatible), ONNX Runtime y contenedores de inferencia estandar. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-crowd-envent-writer | 278 M | 256 tokens (uso documentado) | Clasificacion multi-etiqueta de 9 emociones, en | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base de representaciones, sin cabeza de clasificacion | MIT | Hugging Face |
| Clasificadores de emociones tipo GoEmotions (p. ej. fine-tunes de RoBERTa) | ~125-355 M | 512 tokens | Clasificacion multi-etiqueta de emociones, en | variable (MIT, Apache 2.0) | Hugging Face |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada: no se han publicado resultados comparativos frente a otros clasificadores de emociones. El modelo base XLM-RoBERTa es el punto de referencia natural por arquitectura y tamano, pero no resuelve la misma tarea sin fine-tuning.

## Limitaciones y advertencias

- Solo ingles: aunque el backbone es multilingue, el fine-tuning y la evaluacion se limitan al ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Contexto corto: el ejemplo de uso trunca a 256 tokens; textos mas largos pierden informacion y las emociones de la parte final pueden no detectarse.
- Macro-F1 de validacion de 0,621: rendimiento moderado, con riesgo notable de falsos positivos y negativos, especialmente en emociones poco frecuentes o solapadas (shame_guilt, trust).
- Umbrales ajustados sobre un corpus concreto: los valores de card.json pueden no transferirse bien a otros dominios (redes sociales, soporte tecnico, literatura) y requeriran recalibracion.
- Riesgo de sesgo: al entrenarse sobre un corpus especifico, puede reflejar sesgos demograficos, culturales o de dominio presentes en crowd-enVent; no se documentan analisis de equidad en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas, la model card exige citar los papers de los corpus de entrenamiento, requisito adicional a tener en cuenta en produccion.
- No es un modelo generativo: no puede explicar sus predicciones ni mantener conversaciones; su salida es una distribucion de probabilidades por emocion.
- Sin garantias de calibracion fuera de la validacion reportada: las probabilidades deben tratarse como scores, no como probabilidades calibradas en dominios nuevos.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la procedencia y el estado de mantenimiento del repositorio antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-crowd-envent-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus: Troiano, Oberländer, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1).
