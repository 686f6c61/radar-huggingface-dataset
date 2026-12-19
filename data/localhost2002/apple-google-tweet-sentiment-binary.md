# localhost2002/apple-google-tweet-sentiment-binary

## Resumen

`apple-google-tweet-sentiment-binary` es un modelo de clasificación de sentimiento binario (Negative vs Positive) publicado por el usuario localhost2002 en Hugging Face. Se trata de un fine-tuning de `distilbert-base-uncased` sobre aproximadamente 8.000 tuits etiquetados manualmente por humanos acerca de productos de Apple y Google, procedentes del dataset CrowdFlower *Brands and Product Emotions* (mayoritariamente de SXSW 2011).

El modelo resuelve una tarea acotada: clasificar un tuit en inglés como negativo o positivo, con una regla de decisión calibrada (Negative si P(Negative) ≥ 0,24) ajustada para maximizar F2 en validación. Es relevante como ejemplo de fine-tuning ligero con manejo explícito del desbalance de clases (solo unos 570 tuits negativos en el conjunto de datos) y de un split libre de fugas, aunque su utilidad práctica queda limitada por la antigüedad y el tamaño del corpus.

Con 66.955.010 parámetros totales en formato safetensors, arquitectura DistilBERT (transformer encoder de 6 capas), licencia MIT y un tamaño de repositorio de 0,1 GB, es un modelo pequeño y desplegable en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder destilado de BERT con 6 capas y 66 millones de parámetros, al que se añade una cabeza de clasificación binaria. El entrenamiento se realizó sobre aproximadamente 8.000 tuits etiquetados por humanos del dataset CrowdFlower *Brands and Product Emotions*, con etiquetas `Negative` (0) y `Positive` (1).

El autor destaca dos decisiones técnicas: un split libre de fugas (los conjuntos de test y validación se separaron antes de aumentar los tuits negativos, y el aumento se aplicó solo al conjunto de entrenamiento) y el uso de focal loss con pesos de clase, con selección de época basada en validación. La regla de decisión recomendada (Negative si P(Negative) ≥ 0,24) se ajustó en validación para maximizar F2 y se almacena en `config.json` como `negative_threshold`. No se especifican el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto binaria (sentimiento negativo vs positivo) en inglés.
- Análisis de sentimiento específico sobre tuits relacionados con marcas tecnológicas (Apple, Google).
- Salida probabilística con umbral de decisión configurable (`negative_threshold` en `config.json`).
- Compatible con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Monitorización de sentimiento en redes sociales sobre marcas tecnológicas: el modelo clasifica tuits en inglés sobre Apple y Google con una regla de umbral calibrada para priorizar el recall de negativos (F2), útil en alertas tempranas de crisis de reputación.
- Análisis retrospectivo de opinión pública en eventos concretos: al estar entrenado con tuits de SXSW 2011, sirve para estudiar la percepción de productos Apple/Google en ese contexto histórico concreto.
- Filtrado de menciones negativas en pipelines de escucha social: con umbral 0,24 el modelo captura el 82,5 % de los negativos reales, adecuado para priorizar revisiones humanas.
- Clasificación por lotes de reseñas o comentarios cortos en inglés: su tamaño (0,1 GB) permite procesar grandes volúmenes en CPU sin GPU dedicada.
- Prototipado rápido de clasificadores de sentimiento: sirve como línea base para comparar con modelos más grandes o con datos más recientes.
- Integración en servicios de inferencia ligeros: los tags `text-embeddings-inference` y `endpoints_compatible` facilitan su despliegue en infraestructura de endpoints gestionados.
- Investigación sobre desbalance de clases: el pipeline de focal loss con pesos de clase y umbral calibrado es replicable en otros dominios con clases minoritarias.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0,864 |
| Recall (Negative) | 0,825 |
| Precision (Negative) | 0,553 |
| Macro F1 | 0,788 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (66,9 M de parámetros en fp32 ≈ 268 MB de pesos más overhead); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo y en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se mencionan GGUF, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| localhost2002/apple-google-tweet-sentiment-binary | 66,9 M | No disponible | Sentimiento binario en tuits (en) | MIT | Hugging Face |
| distilbert-base-uncased (base) | 66 M | 512 tokens (estándar) | Modelo base sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| Modelos de sentimiento multilingüe tipo XLM-R fine-tuned | ~278 M | No disponible | Sentimiento multilingüe | Variable | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- Los datos son pequeños (≈570 tuits negativos), fechados en 2011 y específicos de un evento (SXSW), por lo que el rendimiento en tuits modernos, productos actuales y jerga nueva será inferior.
- La precisión de la clase negativa es baja (0,553), lo que implica una tasa considerable de falsos positivos negativos; el umbral 0,24 está optimizado para recall, no para precisión.
- El modelo solo soporta inglés.
- Riesgo de alucinación no aplica directamente (tarea de clasificación), pero sí de clasificaciones erróneas por dominio desplazado.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que debe respetarse.
- La longitud de contexto no está documentada en la ficha; se asume la estándar de DistilBERT (512 tokens) pero no está confirmado.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/localhost2002/apple-google-tweet-sentiment-binary
- Repositorio del proyecto: https://github.com/Arasirwa/apple-google-tweet-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
