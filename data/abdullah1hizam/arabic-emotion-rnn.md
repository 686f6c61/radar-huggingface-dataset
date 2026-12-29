# Abdullah1Hizam/arabic-emotion-rnn

## Resumen

`Abdullah1Hizam/arabic-emotion-rnn` es un clasificador de emociones para texto en arabe desarrollado por el usuario Abdullah1Hizam y publicado en Hugging Face. Resuelve un problema de clasificacion multiclase de texto en arabe con ocho etiquetas: anger, fear, joy, love, none, sadness, surprise y sympathy. El modelo se apoya en embeddings preentrenados FastText `cc.ar.300` (congelados) seguidos de dos capas `SimpleRNN` y una capa densa de salida.

El modelo es relevante como ejemplo de referencia de un pipeline clasico de PLN (embeddings congelados mas RNN ligera) aplicado a arabe, con un rendimiento moderado: accuracy de 0.5840 y F1 macro de 0.5677 sobre el conjunto de prueba de 2000 ejemplos. Su tamano de repositorio es de 0.7 GB (dominado por los embeddings), con 289 descargas y 1 like en el momento de la consulta. Es una opcion heredada y ligera para tareas de analisis de sentimiento en redes sociales en arabe, no un modelo generativo.

La relevancia practica del modelo radica en su facilidad de despliegue con Keras/TensorFlow y en la publicacion conjunta de los datasets de entrenamiento (raw y cleaned), lo que facilita la reproducibilidad y la auditoria del pipeline. No obstante, sus metricas por clase son desiguales y el propio autor documenta limitaciones importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente: embeddings FastText `cc.ar.300` congelados + SimpleRNN(64) + Dropout(0.2) + SimpleRNN(32) + Dense |
| Parametros totales | No disponible (el repositorio ocupa 0.7 GB, principalmente embeddings FastText) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Longitud maxima de secuencia fija de 30 tokens (`maxlen=30`, truncado posterior) |
| Tipos de cuantizacion | No disponible (formato nativo Keras) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | Keras (`model.keras`), con artefactos auxiliares `tokenizer.json`, `labels.json` y `preprocess.py` |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto multiclase de arquitectura recurrente sencilla. Utiliza embeddings preentrenados FastText `cc.ar.300` de 300 dimensiones, mantenidos congelados durante el entrenamiento, con una cobertura documentada del 68.5% del vocabulario. Sobre esa representacion apila dos capas `SimpleRNN`, de 64 y 32 unidades respectivamente, con un `Dropout(0.2)` entre ellas, y una capa `Dense` final para las ocho clases.

El entrenamiento se realizo sobre los datasets `Abdullah1Hizam/arabic-emotion-tweets-raw` y `Abdullah1Hizam/arabic-emotion-tweets-cleaned`, con una division estratificada 80/20 y `validation_split=0.2`, optimizador Adam, tamano de lote de 100 y parada temprana (EarlyStopping). El conjunto de prueba tiene 2000 ejemplos. El pipeline de inferencia requiere aplicar `clean_arabic` de `preprocess.py` antes de la tokenizacion, y la entrada se trunca a 30 tokens. El propio autor advierte que el tokenizer se entreno con todos los datos antes de la division, lo que introduce una fuga de informacion en la evaluacion.

## Capacidades

- Clasificacion de texto en arabe en ocho categorias emocionales: anger, fear, joy, love, none, sadness, surprise y sympathy.
- Analisis de sentimiento y emociones a nivel de publicacion corta de redes sociales (tweets).
- Salida de una unica etiqueta por secuencia (clasificacion de etiqueta unica, no multilabel).
- Inferencia sobre secuencias cortas de hasta 30 tokens.
- Despliegue nativo en Keras/TensorFlow con artefactos de tokenizacion incluidos.
- No soporta tool calling, function calling, agentes ni razonamiento multisalto.
- No soporta vision, audio ni generacion de texto.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otras lenguas.

## Casos de uso

- Monitorizacion de sentimiento en redes sociales en arabe: el modelo puede clasificar tweets cortos en tiempo casi real gracias a su inferencia ligera en Keras, agrupando publicaciones por emociones como joy, sadness o anger.
- Investigacion academica sobre emociones en arabe: sirve como linea base reproducible para comparar con modelos basados en transformers, dado que se publican los datasets de entrenamiento y la matriz de confusion.
- Deteccion de quejas o enfado en canales de atencion al cliente: las clases anger y sympathy muestran F1 de 0.602 y 0.711, lo que permite encaminar conversaciones hacia revision humana.
- Analisis de opinion electoral o social: la clase fear obtiene F1 de 0.820, por lo que es adecuada para detectar discursos con carga de miedo en corpus controlados.
- Filtrado autonomatico en moderacion de contenido: la clase none (F1 0.653) puede usarse para descartar publicaciones sin carga emocional antes de procesar un volumen mayor.
- Integracion en pipelines de analisis de encuestas abiertas: el modelo clasifica respuestas textuales cortas en arabe y las etiqueta por emocion para agregacion estadistica.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba (2000 ejemplos), segun la model card:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| anger | 0.564 | 0.646 | 0.602 |
| fear | 0.799 | 0.842 | 0.820 |
| joy | 0.440 | 0.443 | 0.441 |
| love | 0.663 | 0.698 | 0.680 |
| none | 0.614 | 0.698 | 0.653 |
| sadness | 0.385 | 0.289 | 0.330 |
| surprise | 0.395 | 0.245 | 0.303 |
| sympathy | 0.668 | 0.761 | 0.711 |

| Metrica global | Valor |
|---|---|
| accuracy | 0.5840 |
| precision macro | 0.5660 |
| recall macro | 0.5779 |
| F1 macro | 0.5677 |

## Requisitos de hardware

- El repositorio ocupa 0.7 GB, principalmente por los embeddings FastText; la inferencia en CPU es viable dado el pequeno tamano de las capas RNN.
- No se ha documentado VRAM ni requisitos especificos; el despliegue es compatible con CPU y con GPU de gama baja.
- GPU recomendadas: no disponibles en la informacion proporcionada; no se requiere GPU dedicada.
- Opciones de despliegue: Keras/TensorFlow, mediante `snapshot_download` de Hugging Face Hub y carga de `model.keras`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento de modelos comparables en la informacion disponible. Los posibles comparables naturales (clasificadores de emociones en arabe basados en AraBERT u otros transformers) no cuentan con resultados en esta ficha, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento (F1 macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abdullah1Hizam/arabic-emotion-rnn | No disponible (repo de 0.7 GB) | 30 tokens | 0.5677 | CC BY-SA 3.0 | Hugging Face |
| Alternativas basadas en transformers (AraBERT, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento desigual: clases como surprise (F1 0.303) y sadness (F1 0.330) tienen valores bajos, lo que se traduce en infra-deteccion de esas emociones.
- El autor advierte de errores con sarcasmo y variacion dialectal en arabe.
- Los emojis se eliminan durante el preprocesado, aunque suelen ser senales importantes de emocion, lo que probablemente degrada el rendimiento.
- Fuga de datos: el tokenizer se entreno con todos los datos antes de la division train/test, por lo que las metricas deben interpretarse con cautela.
- Cobertura de vocabulario limitada: FastText cubre el 68.5% del vocabulario, lo que implica un porcentaje relevante de tokens fuera del vocabulario con representacion nula.
- Longitud de contexto muy corta (30 tokens): no apta para textos largos, boletines o respuestas extensas.
- Licencia CC BY-SA 3.0: permite uso comercial, pero obliga a mantener la misma licencia en obras derivadas y a atribuir al autor; los embeddings FastText `cc.ar.300` comparten la misma licencia.
- No es un modelo generativo ni soporta tool calling; no debe usarse para tareas conversacionales o de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah1Hizam/arabic-emotion-rnn
- Dataset raw: https://huggingface.co/datasets/Abdullah1Hizam/arabic-emotion-tweets-raw
- Dataset cleaned: https://huggingface.co/datasets/Abdullah1Hizam/arabic-emotion-tweets-cleaned
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Abdullah1Hizam/arabic-emotion-detector
