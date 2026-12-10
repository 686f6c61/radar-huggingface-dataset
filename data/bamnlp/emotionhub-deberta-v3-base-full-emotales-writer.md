# bamnlp/emotionhub-deberta-v3-base-full-emotales-writer

## Resumen

EmoTales (writer) es un clasificador multi-etiqueta de emociones en ingles desarrollado por BamNLP, el grupo de investigacion en procesamiento del lenguaje natural de la Universidad de Bamberg. Se obtiene por ajuste fino (fine-tuning) del modelo encoder `microsoft/deberta-v3-base` sobre el corpus EmoTales, un conjunto de cuentos populares anotados emocionalmente y descrito por Francisco, Hervas, Peinado y Gervas en 2012. El modelo forma parte de la iniciativa emotionanalysis.de, que unifica distintos corpus emocionales bajo un formato comun para facilitar la comparacion y el entrenamiento cruzado.

El problema que resuelve es la deteccion de emociones a nivel de documento o fragmento corto con etiquetas no mutuamente excluyentes: devuelve una probabilidad independiente por emocion (sigmoid sobre los logits) en lugar de una unica clase. Las etiquetas cubren tanto el conjunto compartido de emotionanalysis.de (anger, disgust, fear, joy, sadness, surprise, none) como etiquetas propias del corpus EmoTales que no tienen equivalente en el conjunto compartido (affection, bravery). Cada etiqueta lleva un umbral calibrado especifico, lo que permite ajustar la precision y el recall por emocion.

Es relevante para quien necesite un detector de emociones ligero, desplegable en CPU o GPU de consumo, con pesos en float16 y un repositorio de solo 0,4 GB. El modelo tiene 184.429.065 parametros y una ventana de contexto efectiva de 256 tokens segun el ejemplo de uso de la model card. Su rendimiento es modesto (macro-F1 de 0,315 en validacion), por lo que resulta mas adecuado como componente de un pipeline o como linea base que como sistema de produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), clasificacion multi-etiqueta con cabeza sigmoid |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (segun el ejemplo de la model card; no se especifica el maximo nativo de DeBERTa-v3) |
| Tipos de cuantizacion | Pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, y anade una cabeza de clasificacion `AutoModelForSequenceClassification` con 9 salidas, una por etiqueta. La funcion de perdida es de tipo sigmoid (binary cross-entropy por etiqueta), lo que permite que varias emociones se activen simultaneamente en un mismo texto. Los pesos se almacenan en float16.

El entrenamiento se realizo exclusivamente sobre el split `writer` del corpus EmoTales, con semilla 13, segun indica la model card. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (poco probables en un encoder de clasificacion). La innovacion practica mas destacable es el uso de umbrales calibrados por etiqueta (anger 0,50; disgust 0,50; fear 0,40; joy 0,80; sadness 0,50; surprise 0,80; none 0,10; affection 0,35; bravery 0,20), almacenados en `card.json`, junto con una regla de respaldo que devuelve la emocion mas probable si ninguna supera su umbral.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles con 9 categorias: anger, disgust, fear, joy, sadness, surprise, none, affection y bravery.
- Salida de probabilidades independientes por emocion mediante sigmoid sobre los logits, apta para umbralizacion ajustable.
- Umbrales calibrados por etiqueta incluidos en `card.json`, con regla de respaldo a la clase mas probable.
- Procesamiento de fragmentos cortos de texto (hasta 256 tokens en el ejemplo documentado).
- Integracion con la libreria transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Analisis de sentimiento emocional en resenas y comentarios: el modelo devuelve probabilidades por emocion que permiten agregar metricas de tonalidad afectiva (por ejemplo, proporcion de resenas con `anger` o `joy` por encima de umbral) en paneles de analitica de producto.
- Moderacion de contenido en foros y comunidades: la deteccion de `anger`, `disgust` o `fear` con umbrales calibrados permite marcar mensajes para revision humana antes de publicacion, con la ventaja de que varias emociones pueden coexistir en un mismo texto.
- Etiquetado de corpus literarios y narrativos: al haberse entrenado sobre cuentos populares, es util para anotar automaticamente pasajes de ficcion con emociones y construir datasets derivados o estudios de arco emocional.
- Investigacion en psicologia y humanidades digitales: la salida probabilistica multi-etiqueta facilita analisis estadisticos sobre la distribucion de emociones en colecciones de textos, sin forzar una unica clase por documento.
- Enriquecimiento de bases de datos de atencion al cliente: clasificar tickets o transcripciones cortas en ingles para priorizar casos con `anger` o `fear` y derivarlos a agentes especializados.
- Componente en pipelines de NLP mas amplios: al ser un encoder de 184 M de parametros y 0,4 GB, puede desplegarse junto a otros modelos (extraccion de entidades, resumen) en un mismo servicio sin dominar el presupuesto de memoria.
- Linea base para experimentos de clasificacion emocional: sirve como referencia reproducible (semilla 13, macro-F1 0,315) al evaluar corpus o arquitecturas alternativas dentro del ecosistema emotionanalysis.de.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (validacion) | 0,315 | EmoTales (writer) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos de clasificacion emocional.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (pesos) mas overhead de activaciones; en la practica cabe en menos de 1 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante); tambien funciona en CPU para volumenes moderados.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference, endpoints compatibles; tambien es viable exportarlo a ONNX o cuantizarlo para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-emotales-writer | 184 M | 256 tokens (ejemplo) | Clasificacion multi-etiqueta de emociones (9 etiquetas, en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (nativo) | Modelo base encoder, sin cabeza de clasificacion | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificacion de emociones (7 clases, en) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Rendimiento modesto: macro-F1 de 0,315 en validacion, lo que indica dificultad para separar clases poco frecuentes o sutiles.
- Entrenado unicamente sobre el split `writer` del corpus EmoTales (cuentos populares), por lo que puede generalizar mal a generos como redes sociales, prensa o conversacion tecnica.
- Solo ingles; no se ha validado en castellano ni en otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente con umbrales mal ajustados.
- La ventana de 256 tokens trunca textos largos; es necesario segmentar documentos extensos.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas, la model card pide citar los papers de los corpus de entrenamiento.
- El modelo base DeBERTa-v3-base tiene su propia licencia (MIT); conviene verificar la compatibilidad al redistribuir.
- El repositorio tiene pocas descargas (14) y ningun like, lo que sugiere escasa validacion externa; conviene evaluarlo en el dominio objetivo antes de produccion.
- La fecha de creacion indicada (2026-11-24) es posterior a la de esta ficha; verificar la vigencia y posibles actualizaciones del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-emotales-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset EmoTales (writer): https://www.emotionanalysis.de/datasets/#emotales@writer
- Paper EmoTales: https://doi.org/10.1007/s10579-011-9140-5
- Universidad de Bamberg (BamNLP): no disponible en la informacion proporcionada
