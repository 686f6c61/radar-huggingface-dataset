# ahmedcvu23/Arabic-Sentiment-Analysis-model

## Resumen
El modelo `Arabic-Sentiment-Analysis-model` es un clasificador de sentimiento para texto en arabe que asigna cada reseña a una de tres clases: positivo, negativo o neutro. Lo publica el usuario `ahmedcvu23` en Hugging Face, con codigo de entrenamiento y autoría de referencia atribuidos a `zku23` (dataset y companion doc). Se construye sobre una red recurrente SimpleRNN de dos capas apiladas (64 y 32 unidades, dropout 0,2) con una capa de embeddings FastText en arabe `cc.ar.300` de 300 dimensiones, congelada durante el entrenamiento.

El modelo resuelve la tarea de analisis de sentimiento sobre reseñas de usuarios de aplicaciones y empresas, un caso frecuente en analítica de opinion en dialectos arabes. Esta entrenado con 37.095 reseñas procesadas provenientes del dataset `zku23/Arabic-Sentiment-Analysis` en Hugging Face, una version procesada originalmente del dataset de Kaggle `fahdseddik/arabic-company-reviews`.

Su relevancia actual es limitada como referencia tecnica: se trata de un artefacto pequeno (6,02 millones de parametros totales, de los cuales solo 26.563 son entrenables) publicado con libreria Keras 3, pensado para inferencia ligera en CPU. No es un modelo generador ni tiene ventana de contexto conversacional: trabaja como clasificador de secuencias fijas de 30 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente (SimpleRNN apilado: 64 unidades con `return_sequences=True` y 32 unidades) sobre capa Embedding FastText congelada; capa Dense final con softmax de 3 clases |
| Parametros totales | 6.026.563 (26.563 entrenables; el resto corresponde a la matriz de embeddings congelada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 tokens (secuencia fija; los textos mas largos se truncan) |
| Tipos de cuantizacion | no disponible (formato Keras nativo en float, sin versiones cuantizadas publicadas) |
| Idiomas soportados | arabe (`ar`); los textos en ingles o solo simbolos se rechazan con `label=None` |
| Licencia | desconocida (`unknown`); se remite a la licencia del dataset original en Kaggle |
| Formato de pesos | Keras 3 (`.keras`, aproximadamente 77 MB), acompanado de `tokenizer.pkl` y `label_encoder.pkl` |

## Arquitectura y entrenamiento
El modelo encadena una capa `Embedding` de 20.000 por 300 dimensiones inicializada con los vectores `cc.ar.300` de FastText (6.000.000 de parametros, congelados), seguida de una SimpleRNN de 64 unidades que devuelve la secuencia completa (23.360 parametros), un `Dropout` de 0,2, una segunda SimpleRNN de 32 unidades (3.104 parametros) y una capa `Dense` de 3 unidades con activacion softmax (99 parametros). El preprocesamiento interno normaliza hamzas, elimina simbolos, reduce repeticiones y codifica la secuencia a longitud fija de 30 tokens, con `oov_token` para las palabras fuera del diccionario de 20.000 entradas (el vocabulario completo del dataset tenia 39.043 palabras unicas).

El entrenamiento se realizo sobre 29.676 reseñas (80 por ciento del total de 37.095) y se evaluo en 7.419 reseñas reservadas (20 por ciento, division estratificada). Se ejecutaron 7 epocas con parada temprana, recuperando los mejores pesos de la cuarta epoca. La distribucion de clases es desbalanceada: positivo 21.626 (58,3 por ciento), negativo 13.618 (36,7 por ciento) y neutro 1.851 (5,0 por ciento). No se documenta uso de RLHF, DPO ni ajuste por instrucciones; el entrenamiento es supervisado estandar sobre clasificacion con entropia cruzada categorica. La cobertura de los vectores FastText sobre el vocabulario efectivo es del 25,2 por ciento de las palabras del diccionario, lo que implica que gran parte de los tokens recibe vectores nulos.

## Capacidades
- Clasificacion de sentimiento en arabe en tres clases: positivo, negativo y neutro, con probabilidades softmax por clase.
- Prediccion por lotes mediante `predict_batch` y uso desde linea de comandos con `predict_cli.py`.
- Normalizacion y limpieza basica del texto arabe de entrada de forma integrada.
- Rechazo explicito de entradas no arabigas (devuelve `label=None` con nota).
- No soporta generacion de texto, razonamiento multi-paso, tool calling, function calling, agentes, vision ni audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso
- Analitica de reseñas de aplicaciones moviles: el modelo clasifica lotes de reseñas de usuarios en positivo, negativo o neutro para alimentar paneles de satisfaccion; su inferencia en CPU y su tamano reducido lo hacen adecuado para procesos por lotes nocturnos.
- Monitorizacion de reputacion en tiendas de aplicaciones y Google Play: integrado en un pipeline que descarga reseñas periodicamente y etiqueta el sentimiento antes de calcular alertas por caida de la valoracion media.
- Enrutamiento de tickets de soporte en arabe: las predicciones de sentimiento se usan como senal adicional para priorizar conversaciones negativas, aunque con la cautela de su precision del 77,58 por ciento.
- Analisis de encuestas de satisfaccion de clientes en mercados araboparlantes: clasificacion de respuestas abiertas en tres categorias para agregar resultados por producto o region.
- Investigacion academica sobre procesamiento de lengua arabe: el repositorio incluye script de entrenamiento completo (`alllec_fixed.py`), tokenizador y modelo, lo que permite reproducir y comparar experimentos con arquitecturas recurrentes y embeddings FastText.
- Filtrado previo en sistemas de recomendacion de contenido generado por usuarios: descartar o destacar comentarios negativos antes de mostrarlos en foros o fichas de producto.
- Prototipado rapido de modulos de opinion en entornos con pocos recursos: solo requiere TensorFlow y NumPy, sin GPU ni descarga separada de FastText.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los del conjunto de prueba propio del autor (7.419 reseñas, division estratificada del 20 por ciento).

| Metrica | Valor |
|---|---|
| Accuracy | 77,58 por ciento |
| Loss | 0,5613 |
| Tamano de entrenamiento | 29.676 reseñas |
| Tamano de prueba | 7.419 reseñas |
| Epocas | 7 (parada temprana; mejores pesos en la epoca 4) |
| Macro-F1 | no disponible |

Ejemplos de predicciones publicados por el autor:

| Texto | Prediccion | Confianza |
|---|---|---|
| Texto positivo sobre aplicacion rapida y buen servicio | Positivo | 97,7 por ciento |
| Texto negativo sobre fallos y mala calidad | Negativo | 93,6 por ciento |
| Texto que describe el servicio como "ni positivo ni negativo" | Negativo | 83,9 por ciento |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB; el archivo `.keras` ocupa aproximadamente 77 MB y la matriz de embeddings de 20.000 por 300 en float32 son unos 24 MB.
- GPU recomendadas: no requiere GPU. Funciona en CPU; cualquier GPU consumer como RTX 3060, RTX 4090 o incluso iGPU puede ejecutarlo sin problema, aunque no aporta ventajas significativas frente a CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU (portatiles, contenedores pequenos, funciones lambda con memoria suficiente).
- Opciones de despliegue: inferencia directa con TensorFlow (o `tensorflow-cpu`) y el objeto `ArabicSentimentPredictor`; linea de comandos con `predict_cli.py`. No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguajes con pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser una SimpleRNN de 32 y 64 unidades sobre secuencias de 30 tokens, el coste por inferencia es minimo en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ahmedcvu23/Arabic-Sentiment-Analysis-model` | 6,02 M (26,5 K entrenables) | 30 tokens | Accuracy 77,58 por ciento en 7.419 reseñas propias | desconocida | Hugging Face, formato Keras |
| `zku23/Arabic-Sentiment-Analysis-model` | no disponible | no disponible | no disponible | desconocida | Referenciado en el repo y en la model card |
| `fahdseddik/arabic-company-reviews` (dataset) | no aplica | no aplica | no disponible | licencia del dataset de Kaggle | Kaggle |
| Otros modelos de sentimiento en arabe (AraBERT, MARBERT, CAMeLBERT) | no disponible en esta informacion | no disponible | no disponible | no disponible | Hugging Face |

No hay datos comparativos publicados frente a estos ultimos en la informacion disponible, por lo que no se puede ofrecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias
- La clase neutro representa solo el 5,0 por ciento de los datos; el autor advierte de que los textos realmente neutros tienden a clasificarse como negativos (ejemplo documentado con 83,9 por ciento de confianza erronea).
- El accuracy de 77,58 por ciento es una metrica global afectada por el desbalance de clases; el autor recomienda usar macro-F1 para evaluacion justa, pero no publica su valor.
- Secuencia fija de 30 palabras: el 5,1 por ciento de las reseñas del conjunto son mas largas y se truncan, con perdida potencial de informacion.
- La cobertura de FastText es del 25,2 por ciento del vocabulario; las palabras coloquiales y raras reciben vector nulo y no contribuyen a la discriminacion.
- El modelo fue entrenado con dialectos arabes mezclados sin etiquetado de dialecto y no se garantiza su generalizacion entre variantes.
- Solo admite texto en arabe: entradas en ingles o solo simbolos se rechazan con `label=None`.
- Licencia no especificada: el autor remite a la licencia del dataset original en Kaggle; debe revisarse antes de cualquier uso comercial.
- No es un modelo generativo, no tiene tool calling ni soporte para agentes; no debe usarse en aplicaciones que requieran esas capacidades.
- Sin validacion externa: las unicas metricas disponibles son las del conjunto de prueba del propio autor, con 0 descargas y 1 like en el momento de la publicacion.

## Enlaces
- Hugging Face: https://huggingface.co/ahmedcvu23/Arabic-Sentiment-Analysis-model
- Dataset en Hugging Face: https://huggingface.co/datasets/zku23/Arabic-Sentiment-Analysis
- Dataset original en Kaggle: https://www.kaggle.com/datasets/fahdseddik/arabic-company-reviews
- Vectores FastText en arabe `cc.ar.300`: https://dl.fbaipublicfiles.com/fasttext/vectors-crawl/cc.ar.300.vec.gz
- Repositorio referenciado en la model card: https://huggingface.co/zku23/Arabic-Sentiment-Analysis-model
