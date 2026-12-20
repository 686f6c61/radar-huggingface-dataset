# Hesho-2004/arabic-review-sentiment

## Resumen

`Hesho-2004/arabic-review-sentiment` es un modelo de clasificación de texto en árabe, basado en AraBERT v0.2 Twitter (`aubmindlab/bert-base-arabertv02-twitter`), ajustado para clasificar reseñas de productos de comercio electrónico en tres clases: negativo, neutro y positivo. El modelo tiene 135.195.651 parámetros y una arquitectura BERT encoder-only, con licencia MIT y pesos en formato safetensors.

El ajuste se realizó sobre 2.721 reseñas de productos de `souq.com` publicadas entre 2014 y 2015 (dataset de ElSahar y El-Beltagy, CICLing 2015), con una partición estratificada 70/15/15. Las etiquetas se derivaron automáticamente de las puntuaciones por estrellas, por lo que son ruidosas. El modelo obtiene un macro-F1 de 0.606 ± 0.002 en el conjunto de test (584 reseñas), frente a 0.582 de una línea base TF-IDF + SVM.

Es relevante como ejemplo de ajuste ligero y reproducible para análisis de sentimiento en árabe, incluyendo dialecto del Golfo, con código, datos y evaluación publicados. Su rendimiento es modesto y la clase neutra es poco fiable, por lo que debe tratarse como un prototipo o componente de un pipeline más amplio, no como un clasificador de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (AraBERT v0.2 Twitter) |
| Parametros totales | 135.195.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (`ar`), con mencion explicita a dialecto del Golfo |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `aubmindlab/bert-base-arabertv02-twitter`, un transformer encoder-only preentrenado en arabe con datos de Twitter. La cabeza de clasificacion produce tres etiquetas: negativo, neutro y positivo. El pipeline declarado es `text-classification` y es compatible con `text-embeddings-inference` y endpoints.

El entrenamiento uso 2.721 resenas de productos de `souq.com` (ElSahar y El-Beltagy, CICLing 2015) tras limpieza y deduplicacion, con particion estratificada fija 70/15/15. Las etiquetas se obtuvieron automaticamente a partir de las puntuaciones por estrellas, lo que introduce ruido. Se entrenaron 4 epocas con learning rate 2e-05, batch size 16, entropia cruzada ponderada por clase, warmup lineal y precision mixta; el checkpoint se selecciono por macro-F1 de validacion. El preprocesado de entrada es ligero: eliminacion de diacriticos, tatweel y letras estiradas (funcion `bert_clean` en el repositorio).

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: negativo, neutro y positivo.
- Procesamiento de resenas de productos de comercio electronico, con soporte declarado para dialecto del Golfo.
- Inferencia mediante `transformers` pipeline y despliegue via `text-embeddings-inference`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue limitada al arabe (`ar`).

## Casos de uso

- Analisis de resenas en marketplaces arabes: clasificar resenas de productos en positivo, neutro o negativo para agregar puntuaciones por vendedor o categoria; adecuado por su especializacion en resenas de e-commerce en arabe, aunque con F1 moderado.
- Monitorizacion de reputacion de marca: procesar lotes de resenas y comentarios de clientes para detectar tendencias negativas; la clase negativa tiene el mejor rendimiento relativo (F1 0.706).
- Filtrado previo en pipelines de atencion al cliente: priorizar resenas negativas para revision humana antes de responder; util por su bajo coste computacional (135M parametros).
- Etiquetado asistido de datos: usar el modelo como preetiquetador para acelerar la anotacion manual de resenas en arabe, revisando especialmente las predicciones neutras.
- Analisis de dialecto del Golfo en comercio electronico: el modelo se entreno con resenas que incluyen ese dialecto, por lo que puede emplearse en mercados regionales del Golfo.
- Componente de investigacion reproducible: el repositorio publica codigo, datos y evaluacion, lo que permite reproducir el ajuste y comparar con lineas base (TF-IDF + SVM).
- Clasificacion por lotes en entornos con recursos limitados: al ser un modelo de 135M parametros, cabe en GPU consumer y permite procesar volumenes altos de resenas.

## Benchmarks y rendimiento

Resultados en el conjunto de test (584 resenas), segun la model card:

| Modelo | Macro-F1 |
|---|---|
| TF-IDF + Linear SVM (linea base) | 0.582 |
| Este modelo (media ± std, 3 semillas) | 0.606 ± 0.002 |
| Este modelo tras corregir 26 etiquetas erroneas de test | 0.665 |

Rendimiento por clase (semilla seleccionada):

| Clase | F1 |
|---|---|
| Negativo | 0.706 |
| Neutro | 0.226 |
| Positivo | 0.885 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.54 GB solo para pesos (135M parametros); en fp16/bf16 aproximadamente 0.27 GB. Con overhead de activaciones y batch, el consumo tipico sera inferior a 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y en CPU.
- Opciones de despliegue: `transformers` pipeline, `text-embeddings-inference` (declarado en tags), endpoints compatibles de Hugging Face; no se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hesho-2004/arabic-review-sentiment | 135M | no disponible | Macro-F1 0.606 (test propio) | MIT | Hugging Face |
| aubmindlab/bert-base-arabertv02-twitter (base) | ~135M | no disponible | no disponible (modelo base, sin cabeza de clasificacion) | no disponible en la informacion | Hugging Face |
| TF-IDF + Linear SVM (linea base del autor) | no aplica | no aplica | Macro-F1 0.582 | no disponible | reproducido en el repositorio |

No se dispone de datos de otros modelos comparables de clasificacion de sentimiento en arabe en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con resenas de una sola tienda (`souq.com`, 2014-2015); otros dominios o dialectos pueden obtener puntuaciones inferiores.
- La clase neutra es pequena (7% del dataset) y ruidosa (al menos el 29% de las etiquetas neutras de test eran erroneas), por lo que las predicciones neutras son las menos fiables (F1 0.226).
- Las etiquetas se derivaron automaticamente de puntuaciones por estrellas, lo que introduce ruido sistematico en el entrenamiento y la evaluacion.
- El preprocesado de entrada es ligero (eliminacion de diacriticos, tatweel y letras estiradas); entradas sin ese preprocesado pueden degradar el rendimiento.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si existe riesgo de clasificaciones erroneas en entradas fuera de distribucion.
- Licencia MIT: permite uso comercial, pero el modelo base AraBERT puede tener condiciones propias que conviene revisar antes de produccion.
- El rendimiento global (macro-F1 0.606) es modesto; no se recomienda su uso en produccion sin validacion en el dominio objetivo y sin revision humana en casos criticos.
- No se documenta la longitud maxima de contexto soportada en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hesho-2004/arabic-review-sentiment
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Hesho-2004/arabic-review-analyzer
- Repositorio de codigo, datos y evaluacion: https://github.com/alrijjalhe123-cpu/arabic-review-analyzer
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02-twitter
