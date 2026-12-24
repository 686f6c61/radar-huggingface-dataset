# 2716omar/arabic-sentiment-bilstm

## Resumen

`arabic-sentiment-bilstm` es un modelo de clasificacion de sentimiento en arabe desarrollado por el usuario 2716omar (Omar Abdulfattah Qasem). Clasifica resenas escritas en arabe en tres categorias: positiva, negativa y mixta, esta ultima pensada para textos que contienen elogios y criticas a la vez. Combina embeddings preentrenados de FastText en arabe (`cc.ar.300`) con una pila de dos capas BiLSTM y pooling global, sobre un vocabulario de 100.000 palabras y una longitud maxima de 190 tokens.

El modelo cuenta con 30,6 millones de parametros, de los cuales unos 30 millones residen en la capa de embeddings, y se distribuye en formato nativo de Keras (`sentiment_model.keras`) dentro de un repositorio de 0,1 GB, con licencia Apache 2.0. Su interes practico radica en ser una alternativa ligera y autoalojable para analisis de opiniones en arabe, un idioma con menos modelos de clasificacion accesibles que el ingles, y en abordar explicitamente la clase "mixta", habitualmente ignorada en los clasificadores binarios.

Se trata de un modelo de reciente publicacion (diciembre de 2026) con baja traccion en Hugging Face (64 descargas, 2 likes), por lo que debe considerarse una pieza experimental o de nicho mas que un componente consolidado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM apilada (2 capas) sobre embeddings FastText, con pooling global y cabeza densa |
| Parametros totales | 30,6 millones (aproximadamente 30 millones en la capa de embeddings) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 190 palabras (cubre el 95 % de las resenas del corpus) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 (embeddings FastText `cc.ar.300` bajo CC BY-SA 3.0; dataset bajo MIT) |
| Formato de pesos | Keras nativo (`sentiment_model.keras`), acompanado de `vocab.json`, `config.json` e `inference.py` |

## Arquitectura y entrenamiento

La red sigue la secuencia: capa de embeddings FastText `cc.ar.300` (100.000 palabras x 300 dimensiones) -> SpatialDropout1D (0,3) -> Bidirectional LSTM de 128 unidades -> Bidirectional LSTM de 64 unidades -> concatenacion de GlobalMaxPooling1D y GlobalAveragePooling1D -> capa densa de 64 unidades con ReLU -> Dropout (0,5) -> capa densa de 3 unidades con softmax para las clases Positive, Negative y Mixed. El preprocesado elimina URL, diacriticos, tatweel y simbolos, unifica alef y reduce letras repetidas; deliberadamente no aplica stemming ni elimina palabras vacias para conservar negaciones y conjunciones como "لا" o "لكن".

El entrenamiento usa el dataset `2716omar/arabic-100k-reviews` (original de Abed Khooli), con 79.896 ejemplos de entrenamiento, 9.987 de validacion y 9.988 de test tras deduplicar. El 92,7 % de las palabras del vocabulario tienen vector preentrenado. Se desarrollo en dos fases: primero con los embeddings congelados, optimizador Adam a tasa 0,001 y hasta 8 epocas; despues descongelando los embeddings con Adam a tasa 0,0002 y early stopping. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion de texto en arabe en tres etiquetas: Positive, Negative y Mixed.
- Separacion explicita de sentimiento mixto, mas alla del clasico binario positivo/negativo.
- Longitud de entrada de hasta 190 palabras, suficiente para la mayoria de resenas completas.
- Ejecucion autoalojada en CPU o GPU mediante TensorFlow/Keras, sin dependencias de servicios externos.
- Incluye una utilidad de preprocesado y prediccion (`inference.py`) con un controlador `ArabicSentiment`.
- Funciona sobre dominios cercanos a resenas (hoteles, libros, productos); no hay evidencia de soporte fuera de ese registro.
- No hay soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Monitorizacion de resenas en comercio electronico arabe: el clasificador puede etiquetar en lote resenas de producto de hasta 190 palabras y detectar automaticamente las que mezclan queja y elogio, utiles para escalar a soporte en lugar de perderlas en promedios binarios.
- Analisis de reputacion hotelera: el modelo esta entrenado con resenas de hoteles y libros, por lo que encaja como primer filtro de sentimiento en paneles de gestion de reservas en paises arabofonos.
- Enrutado de tickets de atencion al cliente: al ejecutarse localmente en Keras (30,6 M de parametros) puede correr en un contenedor modesto y etiquetar quejas negativas para priorizarlas frente a consultas mixtas.
- Investigacion en analisis de sentimiento arabe: sirve como linea base reproducible frente a transformers, con notebook de entrenamiento y particiones fijas de train/validacion/test publicadas.
- Clasificacion preliminar en plataformas de reseñas de libros o aplicaciones, donde el bajo coste de inferencia permite procesar volumenes altos sin GPU dedicada.
- Procesado offline y privado de corpus de opiniones: al cargar el modelo y el vocabulario localmente, los textos no salen del entorno, algo relevante para encuestas internas o resenas internas de empleados en arabe.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de 9.988 resenas no vistas durante el entrenamiento. Ninguno de los valores esta verificado de forma independiente.

| Metrica | Valor |
|---|---|
| Accuracy | 0,7192 |
| Macro F1 | 0,7196 |

Desglose por clase:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Positive | 0,7518 | 0,7649 | 0,7583 |
| Negative | 0,7783 | 0,7502 | 0,7640 |
| Mixed | 0,6306 | 0,6423 | 0,6364 |

## Requisitos de hardware

- Inferencia en CPU asequible: con 30,6 M de parametros, la prediccion se ejecuta por debajo del segundo por texto en portatiles modernos (estimacion, no medida publicada).
- Inferencia en GPU: cualquier GPU con 4 GB de VRAM o mas es suficiente; los pesos en float32 rondan los 120 MB.
- Compatibilidad con GPU de consumo: si, cabe con holgura en RTX 3060, RTX 4060, RTX 4090 y similares; probablemente incluso en iGPUs via TensorFlow sin optimizar.
- Despliegue: TensorFlow/Keras (version recomendada por el autor: `tensorflow==2.21.0` y `keras==3.13.2`), exportable a TensorFlow Serving o wrappable en FastAPI. vLLM, llama.cpp, Ollama y TGI no aplican porque no es un transformer generativo ni GGUF.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos comparativos con otros modelos. Cabe senalar, sin cifras, que la alternativa natural serian clasificadores basados en transformers preentrenados en arabe (del tipo MARBERT o AraBERT), de los cuales no se aportan metricas en esta fuente.

## Limitaciones y advertencias

- La clase Mixed es la mas debil (F1 0,6364 frente a 0,758 y 0,764 de las otras dos) y el autor reconoce confusiones con Positive y Negative.
- Entrenado con resenas de hoteles, libros y productos; su precision puede degradarse en noticias, tweets o discurso politico.
- No procesa texto en alfabeto latino ni arabizi, ni emojis: el preprocesado los elimina, por lo que el sentimiento expresado por esos medios se pierde.
- No hay ajuste de calibracion reportado; las probabilidades de salida deben tratarse como heuristicas en produccion.
- Sesgos de dominio y de distribucion del dataset heredados del corpus original; no se ha evaluado estabilidad en subgrupos ni en dialectos.
- La licencia Apache 2.0 cubre el codigo y el modelo, pero los embeddings FastText `cc.ar.300` estan bajo CC BY-SA 3.0 y el dataset bajo MIT; la atribucion y comparticion de derivados de la capa de embeddings debe respetarse.
- Metricas no verificadas de forma independiente (`verified: false` en el model-index).
- La ficha solo recomienda TensorFlow 2.21.0 y Keras 3.13.2; otras versiones pueden presentar incompatibilidades al cargar el `.keras`.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/2716omar/arabic-sentiment-bilstm)
- [Dataset de entrenamiento](https://huggingface.co/datasets/2716omar/arabic-100k-reviews)
- [Notebook de preprocesado](https://huggingface.co/datasets/2716omar/arabic-100k-reviews/blob/main/cleaning.ipynb)
- [Notebook de entrenamiento](https://huggingface.co/2716omar/arabic-sentiment-bilstm/blob/main/training.ipynb)
- [Space de demostracion](https://huggingface.co/spaces/2716omar/arabic-sentiment-analysis)
